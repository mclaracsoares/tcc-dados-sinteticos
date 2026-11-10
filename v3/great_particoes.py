"""GReaT nas partições 1..10 (uma de cada vez, nada em paralelo). Por partição: classe 0 (10 épocas, batch 4 x acum. 2,
checkpoint por época), classe 1 (100 épocas, batch 4 x acum. 2), 829 linhas por classe (amostrador com vírgula,
temperature 1.0, float_precision 2, max_length 700), texto bruto gravado, avaliação dos critérios finais SÓ PARA REPORTAR
(não bloqueia) e, por fim, as 8 unidades (run_5025.py --metodos great). Retomável por partição e por bloco.
Se a primeira partição passar de 2 h, PARA (saída 4) e deve ser reportada.
Uso: python v3/great_particoes.py 1 2 ... 10
"""
import json, os, subprocess, sys, time, traceback
from pathlib import Path

os.environ.setdefault("LOKY_MAX_CPU_COUNT", "2")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np, pandas as pd, torch
import great_lib as L
from great_amostrador import guiado_virgula
R = L.R
N, TEMP, LIMITE_1A_S = 829, 1.0, 7200
T_INICIO = time.time()


def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg} | mem={R.memoria_livre()}", flush=True)


def checa_tempo(p, t0, primeira):
    if primeira and time.time() - t0 > LIMITE_1A_S:
        log(f"PARTIÇÃO {p}: passou de 2 h ({(time.time() - t0) / 3600:.2f} h): PARANDO para reportar")
        sys.exit(4)


def pool_classe(p, classe, pasta, t0, primeira):
    f_pool = pasta / f"pool_classe{classe}.csv"
    if f_pool.exists():
        return {}
    df, Xtr, ytr, feats, dic = L.dados(classe, p)
    cols = list(df.columns)
    ck = R.OUT / "_great_ck_ext" / f"p{p}_c{classe}"
    ep = 10 if classe == 0 else 100
    log(f"p{p} classe {classe}: treino {ep} épocas (retoma de checkpoint se houver)")
    g, tr = L.treinar(df, epocas=ep, batch_dev=4, accum=2, pasta=ck, semente=R.SEED0 + p, checkpoint=True)
    log(f"p{p} classe {classe}: treino ok {tr['tempo_s']} s, retomou_de={tr['retomou_de']}, loss {tr['loss_inicio']:.3f}->{tr['loss_fim']:.3f}")
    checa_tempo(p, t0, primeira)
    base = R.SEED0 + p * 100000 + (5000 if classe == 0 else 6000)
    pool, ca = L.amostrar(g, cols, n_alvo=N, guiada=True, pasta=pasta / f"blocos_classe{classe}", semente_base=base,
                          bloco=20, temperatura=TEMP, amostrador=lambda g_, n, t: guiado_virgula(g_, n, t))
    assert len(pool) == N, f"p{p} classe {classe}: só {len(pool)} linhas válidas"
    pool.to_csv(f_pool, index=False)
    del g; torch.cuda.empty_cache()
    log(f"p{p} classe {classe}: pool pronto {ca}")
    checa_tempo(p, t0, primeira)
    return dict(treino=tr, amostragem=ca)


def avaliar(p, pasta, info):
    av = R.OUT / f"great_pools_avaliacao_p{p}.json"
    if av.exists():
        return json.loads(av.read_text())
    res = dict(partição=p, config=dict(temperatura=TEMP, float_precision=L.PREC, max_length=L.MAX_LEN, n_por_classe=N,
                                         amostrador="virgula", batch="4x2", epocas={"0": 10, "1": 100}),
               info=info, classes={}, hash_script=R.HASH_SCRIPT, nota="critérios só para REPORTAR (não bloqueiam)")
    for classe in (0, 1):
        df, Xtr, ytr, feats, dic = L.dados(classe, p)
        pool = pd.read_csv(pasta / f"pool_classe{classe}.csv")
        dg = L.diagnosticos(pool, classe, Xtr, ytr, feats, dic)
        L.tabela_continuas(pool, classe, Xtr, ytr, feats, dic).to_csv(R.OUT / f"great_diag_pool_p{p}_c{classe}_continuas.csv", index=False)
        inv = {v: k for k, v in dic.items()}
        A = pool.rename(columns=inv)[feats].astype(float)
        P = pd.DataFrame(R.pos_proc(A.copy(), Xtr, feats), columns=feats)
        Rr = pd.DataFrame(Xtr[ytr == classe], columns=feats); cont = [c for c in feats if c in L.CONT]
        ref = dg["referencia_real_real_mediana"]
        crit = dict(copias_zero=dg["copias_exatas"] == 0, dcr_mediana_ge_metade_ref=dg["dcr_mediana"] >= ref / 2,
                    score_pos_proc_le_1=dg["score_momentos_pos_proc"] <= 1.0)
        alt = np.abs(P.values - A.values) > 1e-12
        lo, hi = Xtr.min(0), Xtr.max(0)
        ic = [j for j, c in enumerate(feats) if c in L.CONT]
        extra = dict(limite_dcr=round(ref / 2, 3), linhas_duplicadas_no_pool=int(pool.round(2).duplicated().sum()),
                     celulas_alteradas_continuas=int(alt[:, ic].sum()), celulas_alteradas_categoricas=int(alt.sum() - alt[:, ic].sum()),
                     alteradas_no_limite_inferior=int((alt & (A.values < lo)).sum()),
                     alteradas_no_limite_superior=int((alt & (A.values > hi)).sum()),
                     vies_medio_continuas_bruto=round(float((A[cont].mean() - Rr[cont].mean()).mean()), 4),
                     vies_medio_continuas_pos_proc=round(float((P[cont].mean() - Rr[cont].mean()).mean()), 4),
                     abs_vies_medio_pos_proc=round(float((P[cont].mean() - Rr[cont].mean()).abs().mean()), 4),
                     razao_dp_pos_proc_mediana=round(float((P[cont].std() / Rr[cont].std()).median()), 3))
        if classe == 1:
            d21 = L.diagnosticos(pool.iloc[:21], 1, Xtr, ytr, feats, dic)
            extra["primeiras_21"] = {k: d21[k] for k in ("copias_exatas", "dcr_mediana", "score_momentos", "score_momentos_pos_proc")}
        res["classes"][str(classe)] = dict(diagnosticos=dg, criterios=crit, aprovado=bool(all(crit.values())), extra=extra)
    res["aprovado"] = bool(all(c["aprovado"] for c in res["classes"].values()))
    av.write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str), encoding="utf8")
    for c, v in res["classes"].items():
        d, e = v["diagnosticos"], v["extra"]
        flag = "OK" if v["aprovado"] else "*** FALHOU ***"
        log(f"p{p} AVALIAÇÃO classe {c} {flag}: cópias={d['copias_exatas']} DCR med={d['dcr_mediana']:.3f} (lim {e['limite_dcr']}) "
            f"score bruto={d['score_momentos']:.3f} pós={d['score_momentos_pos_proc']:.3f} dup={e['linhas_duplicadas_no_pool']} "
            f"céls alt={d['celulas_alteradas_pos_proc']} viés pós={e['vies_medio_continuas_pos_proc']}")
    return res


def particao(p, primeira):
    t0 = time.time()
    pasta = R.OUT / "great_pools" / f"p{p}"; pasta.mkdir(parents=True, exist_ok=True)
    info = {}
    for classe in (0, 1):
        info[f"c{classe}"] = pool_classe(p, classe, pasta, t0, primeira)
    infof = pasta / "info.json"
    if info["c0"] or info["c1"]:
        infof.write_text(json.dumps(info, default=str))
    elif infof.exists():
        info = json.loads(infof.read_text())
    avaliar(p, pasta, info)
    log(f"p{p}: pools+avaliação em {(time.time() - t0) / 60:.1f} min; rodando as 8 unidades")
    rc = subprocess.run([sys.executable, str(Path(__file__).resolve().parent / "run_5025.py"), "--metodos", "great",
                         "--particoes", str(p)], env={**os.environ, "PYTHONIOENCODING": "utf8"}).returncode
    erros = list((R.OUT / "unidades").glob(f"great*_p{p}*erro*")) if (R.OUT / "unidades").exists() else []
    log(f"p{p}: unidades rc={rc} | tempo total da partição {(time.time() - t0) / 60:.1f} min")
    checa_tempo(p, t0, primeira)
    return rc


if __name__ == "__main__":
    assert torch.cuda.is_available()
    ps = [int(a) for a in sys.argv[1:]]
    for i, p in enumerate(ps):
        try:
            particao(p, primeira=(i == 0 and ps[0] == 1))
            if i == 0 and ps[0] == 1:
                log(f"primeira partição concluída em {(time.time() - T_INICIO) / 3600:.2f} h (limite 2 h)")
        except SystemExit:
            raise
        except Exception:
            log(f"*** PARTIÇÃO {p} FALHOU (segue para a próxima) ***\n{traceback.format_exc()}")
            torch.cuda.empty_cache()
    log("fim")
