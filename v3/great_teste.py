"""Teste de diagnóstico do GReaT, classe 1, partição 0, SÓ contra o treino da classe 1 (nada de val/teste).
Critérios (fixos, não relaxar): 0 cópias; DCR mediana >= 3,0; score de momentos <= 1,0.
Uso: python v3/great_teste.py --tag t1 --prec 2 --temp 1.0 [--modelo PASTA] [--salvar-modelo PASTA] [--amostrador virgula]
Grava results_v3/great_diag_<tag>_amostras.csv, _continuas.csv e great_diag_<tag>.json. Saída 0 = passou; 3 = falhou."""
import argparse, json, sys
import torch
import great_lib as L
R = L.R

ap = argparse.ArgumentParser()
ap.add_argument("--tag", required=True); ap.add_argument("--prec", type=int, default=2)
ap.add_argument("--temp", type=float, default=0.7); ap.add_argument("--epocas", type=int, default=100)
ap.add_argument("--modelo"); ap.add_argument("--salvar-modelo")
ap.add_argument("--amostrador", default="lib", choices=["lib", "virgula"])
ap.add_argument("--max-len", type=int, default=L.MAX_LEN)
a = ap.parse_args()
SJ = R.OUT / f"great_diag_{a.tag}.json"
assert not SJ.exists(), f"{SJ.name} já existe"
assert torch.cuda.is_available()
df, Xtr, ytr, feats, dic = L.dados(classe=1)
cols = list(df.columns)
torch.cuda.reset_peak_memory_stats()
res = dict(tag=a.tag, prec=a.prec, temperatura=a.temp, epocas=a.epocas, amostrador=a.amostrador, hash_script=R.HASH_SCRIPT)
if a.modelo:
    from be_great import GReaT
    g = GReaT.load_from_dir(a.modelo); res["modelo_reaproveitado"] = a.modelo
else:
    g, tr = L.treinar(df, epocas=a.epocas, batch_dev=8, accum=1, pasta=R.OUT / f"_great_ck_{a.tag}", semente=R.SEED0,
                      checkpoint=False, prec=a.prec)
    res["treino"] = {k: v for k, v in tr.items() if k != "loss_por_epoca"}
    if a.salvar_modelo:
        g.save(a.salvar_modelo)
mt = L.max_tokens(g, df)
res["max_tokens_classe1"] = mt
assert mt <= 1000 and mt < a.max_len, f"tokens {mt} vs max_length {a.max_len}: PARAR"
amostrador = None
if a.amostrador == "virgula":
    from great_amostrador import guiado_virgula
    amostrador = lambda g_, n, t: guiado_virgula(g_, n, t)
am, ca = L.amostrar(g, cols, n_alvo=60, guiada=True, pasta=R.OUT / f"_great_amostras_{a.tag}",
                    semente_base=R.SEED0 + 4000, bloco=20, temperatura=a.temp, max_len=a.max_len, amostrador=amostrador)
am.to_csv(R.OUT / f"great_diag_{a.tag}_amostras.csv", index=False)
tab = L.tabela_continuas(am, 1, Xtr, ytr, feats, dic)
tab.to_csv(R.OUT / f"great_diag_{a.tag}_continuas.csv", index=False)
dg = L.diagnosticos(am, 1, Xtr, ytr, feats, dic)
crit = dict(copias_zero=dg["copias_exatas"] == 0, dcr_mediana_ge_3=dg["dcr_mediana"] >= 3.0,
            score_momentos_le_1=dg["score_momentos"] <= 1.0)
res.update(vram=dict(pico_alocada_mb=int(torch.cuda.max_memory_allocated() / 2**20),
                     pico_reservada_mb=int(torch.cuda.max_memory_reserved() / 2**20)),
           amostragem=ca, diagnosticos=dg, colapso_categoricas=L.colapso_categoricas(am, 1, Xtr, ytr, feats, dic),
           criterios=crit, aprovado=all(crit.values()), memoria=R.memoria_livre())
SJ.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf8")
print(json.dumps({k: v for k, v in res.items() if k != "memoria"}, ensure_ascii=False, indent=1))
print(tab.to_string(index=False))
sys.exit(0 if res["aprovado"] else 3)
