"""Etapa 1: reexecuta a classe 1 (100 épocas, guided_sampling=True), SALVA as 60 amostras e calcula os
diagnósticos. Critérios definidos antes: 0 cópias; DCR mediana >= 3,0; score de momentos <= 1,0.
Saídas: results_v3/great_smoke3_classe1_amostras.csv (colunas c1..c100) e great_smoke3_classe1.json.
Código de saída 3 se algum critério falhar (então PARAR e reportar)."""
import json, sys, time
import torch
import great_lib as L
R = L.R

SJ = R.OUT / "great_smoke3_classe1.json"
assert not SJ.exists(), "great_smoke3_classe1.json já existe: não sobrescrever"
assert torch.cuda.is_available()
df, Xtr, ytr, feats, dic = L.dados(classe=1)
cols = list(df.columns)
torch.cuda.reset_peak_memory_stats()
g, tr = L.treinar(df, epocas=100, batch_dev=8, accum=1, pasta=R.OUT / "_great_ck_smoke3", semente=R.SEED0,
                  checkpoint=False)
vram = dict(pico_alocada_mb=int(torch.cuda.max_memory_allocated() / 2**20),
            pico_reservada_mb=int(torch.cuda.max_memory_reserved() / 2**20))
am, ca = L.amostrar(g, cols, n_alvo=60, guiada=True, pasta=R.OUT / "_great_amostras_smoke3_classe1",
                    semente_base=R.SEED0 + 2000, bloco=20)
am.to_csv(R.OUT / "great_smoke3_classe1_amostras.csv", index=False)
dg = L.diagnosticos(am, 1, Xtr, ytr, feats, dic)
crit = dict(copias_zero=dg["copias_exatas"] == 0, dcr_mediana_ge_3=dg["dcr_mediana"] >= 3.0,
            score_momentos_le_1=dg["score_momentos"] <= 1.0)
res = dict(config=dict(classe=1, epocas=100, batch=8, acumulacao=1, guided=True, float_precision=L.PREC,
                       max_length=L.MAX_LEN, n_linhas_treino=len(df)),
           treino=tr, vram=vram, amostragem=ca, diagnosticos=dg, criterios=crit, aprovado=all(crit.values()),
           memoria=R.memoria_livre(), hash_script=R.HASH_SCRIPT)
SJ.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf8")
print(json.dumps(dict(treino={k: v for k, v in tr.items() if k != "loss_por_epoca"}, vram=vram, amostragem=ca,
                      diag=dg, criterios=crit), ensure_ascii=False, indent=1))
sys.exit(0 if res["aprovado"] else 3)
