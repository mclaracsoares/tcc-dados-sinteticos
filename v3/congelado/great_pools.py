"""Pools completos do GReaT (partição 0): 829 linhas por classe, amostrador com vírgula, temperature 1.0,
float_precision=2, max_length=700. Classe 0: reaproveita o modelo do smoke (checkpoint-1040, 10 épocas); classe 1: reaproveita o
modelo salvo de 100 épocas. Grava o TEXTO BRUTO e os números; incremental e retomável (blocos de 20 linhas).
Avalia os pools completos, UMA rodada, com os critérios finais: 0 cópias; DCR mediana >= metade da referência real-real
(classe 0 >= 2,18; classe 1 >= 3,01); score de momentos PÓS-PROCESSADO <= 1,0. Saída 0 = passou; 3 = falhou (PARAR e reportar).
Grava results_v3/great_pools/ e great_pools_avaliacao.json."""
import json, sys
import numpy as np, pandas as pd, torch
import great_lib as L
from great_amostrador import guiado_virgula
R = L.R

POOLS = R.OUT / "great_pools"; POOLS.mkdir(exist_ok=True)
AV = R.OUT / "great_pools_avaliacao.json"
assert not AV.exists(), "great_pools_avaliacao.json já existe: não repetir (rodada única)"
assert torch.cuda.is_available()
N, TEMP = 829, 1.0
info = {}
for classe in (0, 1):
    df, Xtr, ytr, feats, dic = L.dados(classe)
    cols = list(df.columns)
    f_pool = POOLS / f"pool_classe{classe}.csv"
    if not f_pool.exists():
        if classe == 0:
            mdir = R.OUT / "_great_modelo_c0_e10"
            if (mdir / "config.json").exists():
                from be_great import GReaT
                g = GReaT.load_from_dir(str(mdir)); info["c0_modelo"] = "carregado de _great_modelo_c0_e10"
            else:
                g, tr = L.treinar(df, epocas=10, batch_dev=4, accum=2, pasta=R.OUT / "_great_ck_smoke3_classe0",
                                  semente=R.SEED0, checkpoint=True)
                assert tr["retomou_de"] == "checkpoint-1040" and tr["passos_totais"] == 1040, tr
                info["c0_modelo"] = f"reaproveitado do smoke via {tr['retomou_de']} (sem retreino; {tr['tempo_s']} s para remontar)"
                g.save(str(mdir))
        else:
            from be_great import GReaT
            g = GReaT.load_from_dir(str(R.OUT / "_great_modelo_c1_p2")); info["c1_modelo"] = "carregado de _great_modelo_c1_p2 (100 épocas)"
        pool, ca = L.amostrar(g, cols, n_alvo=N, guiada=True, pasta=POOLS / f"blocos_classe{classe}",
                              semente_base=R.SEED0 + (5000 if classe == 0 else 6000), bloco=20, temperatura=TEMP,
                              amostrador=lambda g_, n, t: guiado_virgula(g_, n, t))
        info[f"c{classe}_amostragem"] = ca
        pool.to_csv(f_pool, index=False)
        del g; torch.cuda.empty_cache()
    print(f"classe {classe}: pool pronto", flush=True)

res = dict(config=dict(temperatura=TEMP, float_precision=L.PREC, max_length=L.MAX_LEN, n_por_classe=N, amostrador="virgula"),
           info=info, classes={}, hash_script=R.HASH_SCRIPT)
ok = True
for classe in (0, 1):
    df, Xtr, ytr, feats, dic = L.dados(classe)
    pool = pd.read_csv(POOLS / f"pool_classe{classe}.csv")
    assert len(pool) == N, len(pool)
    dg = L.diagnosticos(pool, classe, Xtr, ytr, feats, dic)
    L.tabela_continuas(pool, classe, Xtr, ytr, feats, dic).to_csv(R.OUT / f"great_diag_pool_c{classe}_continuas.csv", index=False)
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
                 razao_dp_pos_proc_mediana=round(float((P[cont].std() / Rr[cont].std()).median()), 3),
                 colapso_categoricas=L.colapso_categoricas(pool, classe, Xtr, ytr, feats, dic))
    if classe == 1:       # as 21 primeiras linhas (prevalência real) também
        d21 = L.diagnosticos(pool.iloc[:21], 1, Xtr, ytr, feats, dic)
        extra["primeiras_21"] = {k: d21[k] for k in ("copias_exatas", "dcr_mediana", "score_momentos", "score_momentos_pos_proc")}
    res["classes"][str(classe)] = dict(diagnosticos=dg, criterios=crit, aprovado=all(crit.values()), extra=extra)
    ok &= all(crit.values())
res["aprovado"] = bool(ok)
AV.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf8")
print(json.dumps(res, ensure_ascii=False, indent=1))
sys.exit(0 if ok else 3)
