"""Etapa 3: smoke da classe 0 (829 linhas): 10 épocas, batch 4 x acumulação 2 (efetivo 8), checkpoint por época.
Amostragem PADRÃO em 60 linhas; se >= 50% válidas, mantém a padrão; senão, guiada em 100 linhas.
Mesmos diagnósticos da etapa 1. Grava amostras e results_v3/great_smoke3_classe0.json. Retomável (checkpoint).
Temperatura 1.0. Critérios da classe 0 (definidos em 20/10): 0 cópias; DCR mediana >= 2,2 (ref. real-real 4,37);
score de momentos <= 1,0; entre 1,0 e 1,8: NÃO lançar nada, reportar.
Uso: python v3/great_etapa3_classe0.py [--guiado lib|virgula]"""
import argparse, json, sys, time
import torch
import great_lib as L
R = L.R
ap = argparse.ArgumentParser(); ap.add_argument('--guiado', default='lib', choices=['lib', 'virgula'])
a = ap.parse_args()
TEMP = 1.0

SJ = R.OUT / "great_smoke3_classe0.json"
CK = R.OUT / "_great_ck_smoke3_classe0"
assert not SJ.exists(), "great_smoke3_classe0.json já existe"
assert torch.cuda.is_available()
df, Xtr, ytr, feats, dic = L.dados(classe=0)
cols = list(df.columns)
torch.cuda.reset_peak_memory_stats()
g, tr = L.treinar(df, epocas=10, batch_dev=4, accum=2, pasta=CK, semente=R.SEED0, checkpoint=True)
vram = dict(pico_alocada_mb=int(torch.cuda.max_memory_allocated() / 2**20),
            pico_reservada_mb=int(torch.cuda.max_memory_reserved() / 2**20))
print("treino ok", tr["tempo_s"], vram, flush=True)
res = dict(temperatura=TEMP, guiado_se_necessario=a.guiado, config=dict(classe=0, epocas=10, batch_dispositivo=4, acumulacao=2, float_precision=L.PREC,
                       max_length=L.MAX_LEN, n_linhas_treino=len(df), checkpoint="a cada época"),
           treino=tr, vram=vram, hash_script=R.HASH_SCRIPT)

am, ca = L.amostrar(g, cols, n_alvo=60, guiada=False, pasta=R.OUT / "_great_amostras_smoke3_classe0_padrao",
                    semente_base=R.SEED0 + 3000, bloco=30, max_tentativas=2, temperatura=TEMP)
res["amostragem_padrao"] = dict(**ca, de=60, taxa_validas=ca["validas_total"] / 60)
print("padrão:", res["amostragem_padrao"], flush=True)
modo = "padrao"
if ca["validas_total"] / 60 < 0.5:
    modo = "guiada"
    amostr = None
    if a.guiado == "virgula":
        from great_amostrador import guiado_virgula
        amostr = lambda g_, n, t: guiado_virgula(g_, n, t)
    am, cg = L.amostrar(g, cols, n_alvo=100, guiada=True, pasta=R.OUT / "_great_amostras_smoke3_classe0_guiada",
                        semente_base=R.SEED0 + 3500, bloco=20, temperatura=TEMP, amostrador=amostr)
    res["amostragem_guiada"] = dict(**cg, de=100, taxa_validas=cg["validas_total"] / 100)
res["modo_escolhido"] = modo
if len(am):
    am.to_csv(R.OUT / f"great_smoke3_classe0_amostras_{modo}.csv", index=False)
    dg = L.diagnosticos(am, 0, Xtr, ytr, feats, dic)
    res["diagnosticos"] = dg
    am.to_csv(R.OUT / f"great_diag_c0_amostras_{modo}.csv", index=False)
    L.tabela_continuas(am, 0, Xtr, ytr, feats, dic).to_csv(R.OUT / "great_diag_c0_continuas.csv", index=False)
    res["colapso_categoricas"] = L.colapso_categoricas(am, 0, Xtr, ytr, feats, dic)
    sc = dg["score_momentos"]
    res["criterios"] = dict(copias_zero=dg["copias_exatas"] == 0, dcr_mediana_ge_2_2=dg["dcr_mediana"] >= 2.2,
                            score_momentos_le_1=sc <= 1.0)
    res["faixa_score"] = "aprovado" if sc <= 1.0 else ("INTERMEDIARIO 1,0-1,8: nao lancar, reportar" if sc <= 1.8
                                                       else "reprovado (> 1,8)")
    res["aprovado"] = all(res["criterios"].values())
res["memoria"] = R.memoria_livre()
SJ.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf8")
print(json.dumps({k: v for k, v in res.items() if k != "treino"}, ensure_ascii=False, indent=1))
