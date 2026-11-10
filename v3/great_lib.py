"""Funções do GReaT (be-great 0.0.14, distilgpt2) para a partição 0: treino com checkpoint por época
(retomável), amostragem incremental e retomável, e diagnósticos (cópias, DCR, momentos, faixa).
Desvios metodológicos a registrar na tese: nomes de coluna c1..c100, float_precision=2, amostragem guiada
(quando a padrão não produzir linhas válidas). Não usa validação nem teste.
"""
import json, os, sys, time
from pathlib import Path

os.environ.setdefault("LOKY_MAX_CPU_COUNT", "2")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import pandas as pd

import run_5025 as R

LLM, PREC, MAX_LEN = "distilgpt2", 2, 700
EFETIVO = 8                                  # batch efetivo (o do smoke 2)
CONT = R.CONTINUAS


def dados(classe, p=0):
    X, y, feats = R.carregar()
    tr, _, _ = R.particionar(X, y, p)
    Xtr, ytr = X[tr], y[tr]
    dic = pd.read_csv(R.OUT / "dicionario_colunas_great.csv").set_index("nome_original")["codigo"]
    df = pd.DataFrame(Xtr[ytr == classe], columns=feats).rename(columns=dic.to_dict())
    return df.reset_index(drop=True), Xtr, ytr, feats, dic


def ultimo_checkpoint(pasta):
    cks = sorted(Path(pasta).glob("checkpoint-*"), key=lambda d: int(d.name.split("-")[1]))
    return cks[-1] if cks else None


def treinar(df, epocas, batch_dev, accum, pasta, semente, checkpoint=True, prec=None):
    """Treina; retoma do último checkpoint em `pasta` se existir. batch efetivo = batch_dev * accum."""
    import torch
    from be_great import GReaT
    assert batch_dev * accum == EFETIVO
    torch.manual_seed(semente); np.random.seed(semente)
    kw = dict(save_strategy="epoch", save_total_limit=2) if checkpoint else dict(save_strategy="no")
    g = GReaT(llm=LLM, batch_size=batch_dev, epochs=epocas, float_precision=PREC if prec is None else prec, experiment_dir=str(pasta),
              report_to=[], gradient_accumulation_steps=accum, logging_steps=1, **kw)
    ck = ultimo_checkpoint(pasta) if checkpoint else None
    t0 = time.time()
    tr = g.fit(df, resume_from_checkpoint=str(ck) if ck else False)
    perdas = [h for h in tr.state.log_history if "loss" in h]
    return g, dict(retomou_de=ck.name if ck else None, passos_totais=int(tr.state.global_step),
                   tempo_s=round(time.time() - t0, 1), n_logs=len(perdas),
                   loss_inicio=perdas[0]["loss"], loss_fim=perdas[-1]["loss"],
                   loss_por_epoca=_loss_por_epoca(perdas))


def _loss_por_epoca(perdas):
    d = {}
    for h in perdas:
        d.setdefault(int(np.ceil(h["epoch"] - 1e-9)), []).append(h["loss"])
    return {str(k): round(float(np.mean(v)), 4) for k, v in sorted(d.items())}


def validas(amostra, cols):
    num = amostra.reindex(columns=cols).apply(pd.to_numeric, errors="coerce")
    return num[num.notna().all(axis=1)].reset_index(drop=True)


def amostrar(g, cols, n_alvo, guiada, pasta, semente_base, bloco, max_tentativas=None, temperatura=0.7,
             max_len=None, amostrador=None):
    """Amostragem incremental e retomável: cada bloco vira um CSV (gravação atômica); reiniciar pula os blocos
    prontos. As sementes dependem do índice do bloco, então o pool é determinístico e o início de um pool
    maior é igual ao pool menor. Devolve o DataFrame de linhas VÁLIDAS (as n_alvo primeiras) e as contagens."""
    import torch
    pasta = Path(pasta); pasta.mkdir(parents=True, exist_ok=True)
    max_tentativas = max_tentativas or int(np.ceil(n_alvo / bloco)) * 3
    linhas, pedidas, i = [], 0, 0
    while sum(len(l) for l in linhas) < n_alvo and i < max_tentativas:
        f = pasta / f"bloco_{i:04d}.csv"
        meta = pasta / f"bloco_{i:04d}.json"
        if not f.exists():
            torch.manual_seed(semente_base + i); np.random.seed(semente_base + i)
            import random; random.seed(semente_base + i)
            t0 = time.time()
            if amostrador is not None:
                a = amostrador(g, bloco, temperatura)
            else:
                a = g.sample(bloco, k=min(bloco, 30), max_length=max_len or MAX_LEN, device="cuda",
                             guided_sampling=guiada, temperature=temperatura)
            bl = a.attrs.get("brutos")
            if bl:
                tj = pasta / f"bloco_{i:04d}_texto.jsonl"
                tj.with_suffix(".tmp").write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in bl), encoding="utf8")
                tj.with_suffix(".tmp").replace(tj)
            v = validas(a, cols)
            v.to_csv(f.with_suffix(".tmp"), index=False); f.with_suffix(".tmp").replace(f)
            meta.write_text(json.dumps(dict(pedidas=bloco, retornadas=int(len(a)), validas=int(len(v)),
                                            tempo_s=round(time.time() - t0, 1))))
        try:
            v = pd.read_csv(f)
        except pd.errors.EmptyDataError:
            v = pd.DataFrame(columns=cols)
        linhas.append(v); pedidas += bloco; i += 1
    todas = pd.concat(linhas, ignore_index=True) if linhas else pd.DataFrame(columns=cols)
    mets = [json.loads((pasta / f"bloco_{j:04d}.json").read_text()) for j in range(i)]
    return todas.iloc[:n_alvo], dict(blocos=i, pedidas=pedidas, validas_total=int(len(todas)),
                                     tempo_amostragem_s=round(sum(m["tempo_s"] for m in mets), 1))


def diagnosticos(amostra_c, classe, Xtr, ytr, feats, dic):
    """Diagnósticos da amostra (colunas c1..c100) contra o treino real da classe."""
    inv = {v: k for k, v in dic.items()}
    A = amostra_c.rename(columns=inv)[feats].astype(float)
    Xr = Xtr[ytr == classe]
    Rr = pd.DataFrame(Xr, columns=feats)
    # cópias exatas: linha idêntica ao treino arredondado a 2 casas (precisão do GReaT)
    ref2 = {tuple(r) for r in np.round(Xr, 2)}
    copias = int(sum(tuple(np.round(r, 2)) in ref2 for r in A.values))
    # DCR com o mesmo pós-processamento dos demais geradores
    post = R.pos_proc(A.copy(), Xtr, feats)
    d = R.dcr(post, Xr)
    # score de momentos do piloto (contínuas): |Δ média| + |log(dp_sint / dp_real)|, médias entre as 12 colunas
    cont = [c for c in feats if c in CONT]
    dm = float((A[cont].mean() - Rr[cont].mean()).abs().mean())
    ds = float(np.abs(np.log((A[cont].std() + 1e-9) / (Rr[cont].std() + 1e-9))).mean())
    # faixa: fora do intervalo do treino inteiro (o do clip do pos_proc) e do intervalo da própria classe
    lo, hi = Xtr.min(0), Xtr.max(0)
    tol = 0.005
    fora_tr = (A.values < lo - tol) | (A.values > hi + tol)
    lo1, hi1 = Xr.min(0), Xr.max(0)
    fora_cl = (A.values < lo1 - tol) | (A.values > hi1 + tol)
    cat = [j for j, c in enumerate(feats) if c not in CONT]
    nao_int = int((np.abs(A.values[:, cat] - np.round(A.values[:, cat])) > 1e-9).sum())
    P = pd.DataFrame(post, columns=feats)       # pós-processamento dos demais geradores: arredonda categóricas, clip
    alt = np.abs(P.values - A.values) > 1e-12
    dmp = float((P[cont].mean() - Rr[cont].mean()).abs().mean())
    dsp = float(np.abs(np.log((P[cont].std() + 1e-9) / (Rr[cont].std() + 1e-9))).mean())
    return dict(classe=classe, n_amostras=int(len(A)), n_treino_classe=int(len(Xr)), copias_exatas=copias,
                celulas_alteradas_pos_proc=int(alt.sum()), linhas_alteradas_pos_proc=int(alt.any(1).sum()),
                score_momentos_pos_proc=round(dmp + dsp, 4),
                dcr_mediana=d["dcr_mediana"], dcr_min=d["dcr_min"], frac_dcr_lt_1e6=d["frac_copia"],
                referencia_real_real_mediana=d["ref_real_mediana"],
                momentos_d_media=round(dm, 4), momentos_d_logdp=round(ds, 4), score_momentos=round(dm + ds, 4),
                celulas_fora_faixa_treino=int(fora_tr.sum()), linhas_com_fora_faixa_treino=int(fora_tr.any(1).sum()),
                celulas_fora_faixa_classe=int(fora_cl.sum()), linhas_com_fora_faixa_classe=int(fora_cl.any(1).sum()),
                total_celulas=int(A.size), categoricas_nao_inteiras=nao_int)


def tabela_continuas(amostra_c, classe, Xtr, ytr, feats, dic):
    """Média e desvio por contínua: amostra contra treino da classe (sem validação/teste)."""
    inv = {v: k for k, v in dic.items()}
    A = amostra_c.rename(columns=inv)[feats].astype(float)
    Rr = pd.DataFrame(Xtr[ytr == classe], columns=feats)
    cont = [c for c in feats if c in CONT]
    t = pd.DataFrame({"media_treino": Rr[cont].mean(), "media_amostra": A[cont].mean(),
                      "dp_treino": Rr[cont].std(), "dp_amostra": A[cont].std()})
    t["d_media"] = (t.media_amostra - t.media_treino).abs()
    t["d_log_dp"] = np.abs(np.log((t.dp_amostra + 1e-9) / (t.dp_treino + 1e-9)))
    return t.round(4).rename_axis("coluna").reset_index()


def colapso_categoricas(amostra_c, classe, Xtr, ytr, feats, dic):
    """Colunas não contínuas: nº de valores distintos e fração do valor mais frequente, amostra vs treino."""
    inv = {v: k for k, v in dic.items()}
    A = amostra_c.rename(columns=inv)[feats].astype(float)
    Rr = pd.DataFrame(Xtr[ytr == classe], columns=feats)
    cat = [c for c in feats if c not in CONT]
    f = lambda D: D[cat].apply(lambda c: c.round(2).value_counts(normalize=True).iloc[0])
    return dict(n_categoricas=len(cat),
                constantes_amostra=int((A[cat].nunique() == 1).sum()), constantes_treino=int((Rr[cat].nunique() == 1).sum()),
                moda_frac_media_amostra=round(float(f(A).mean()), 3), moda_frac_media_treino=round(float(f(Rr).mean()), 3),
                valores_invalidos_binarias=int(((A[cat] > 1.5) | (A[cat] < -0.5)).sum().sum()))


def max_tokens(g, df):
    """Máximo de tokens por linha com a precisão do modelo (embaralhamento de colunas: 5 sorteios por linha)."""
    from be_great.great_dataset import GReaTDataset
    ds = GReaTDataset.from_pandas(df); ds.set_tokenizer(g.tokenizer, g.float_precision)
    return int(max(len(ds._getitem(i)["input_ids"]) for i in range(len(df)) for _ in range(5)))
