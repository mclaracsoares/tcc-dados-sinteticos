"""Tabela consolidada das repetições (partições 1..10): média ± desvio por método, cenário, prevalência,
modelo e seleção. Partição 0 (principal) fica em tabela à parte. Sem ranking, sem IC.
Uso: python v3/tabela_consolidada.py
"""
import json
from pathlib import Path

import pandas as pd

OUT = Path(__file__).resolve().parent.parent / "results_v3"
MET = [("teste_kappa", "kappa teste"), ("dif", "dif (vk − tk)"), ("teste_auc", "AUC"),
       ("teste_f1", "F1"), ("teste_sensibilidade", "sensib."), ("teste_especificidade", "espec.")]
CHAVE = ["metodo", "cenario", "prevalencia", "modelo", "selecao"]
ORDEM = {"real": 0, "adasyn": 1, "copula": 2, "vae": 3, "gan": 4, "privbayes": 5, "great": 6}

linhas = []
for f in sorted((OUT / "unidades").glob("*.json")):
    r = json.loads(f.read_text(encoding="utf8"))
    for sel in ("grid_limiar", "limiar_05"):
        s = r[sel]
        linhas.append(dict(metodo=r["metodo"], cenario=r["cenario"], prevalencia=r["prevalencia"],
                           modelo=r["modelo"], selecao=sel, particao=r["particao"], hash=r["hash_script"],
                           dif=s["dif_kappa_val_menos_teste"],
                           **{k: s[k] for k, _ in MET if k != "dif"}))
d = pd.DataFrame(linhas)
d["_o"] = d.metodo.map(ORDEM)
d = d.sort_values(["_o", "cenario", "prevalencia", "modelo", "selecao", "particao"]).drop(columns="_o")
d.to_csv(OUT / "tabela_por_particao.csv", index=False)


def agrega(sub):
    g = sub.groupby(CHAVE, sort=False)
    m, sd = g[[k for k, _ in MET]].mean(), g[[k for k, _ in MET]].std(ddof=1)
    n = g.size().rename("n_particoes")
    out = m.join(sd, rsuffix="_dp").join(n).reset_index()
    for k, nome in MET:
        out[nome] = out[k].map("{:.3f}".format) + " ± " + out[k + "_dp"].map("{:.3f}".format)
    return out[CHAVE + ["n_particoes"] + [n for _, n in MET]]


def md(t):
    h = "| " + " | ".join(t.columns) + " |\n|" + "---|" * len(t.columns) + "\n"
    return h + "\n".join("| " + " | ".join(str(v) for v in r) + " |" for r in t.itertuples(index=False))


rep = agrega(d[d.particao >= 1])
rep.to_csv(OUT / "tabela_repeticoes_media_dp.csv", index=False)
p0 = d[d.particao == 0].drop(columns=["particao", "hash"]).round(3)
p0.to_csv(OUT / "tabela_particao0.csv", index=False)

with open(OUT / "tabela_consolidada.md", "w", encoding="utf8") as fh:
    fh.write("# Repetições 1..10 (média ± desvio-padrão amostral; sensibilidade ao sorteio, NÃO é IC)\n\n")
    fh.write("Seleção principal = grid_limiar; secundária = limiar_05. Sem ranking.\n\n")
    for sel in ("grid_limiar", "limiar_05"):
        fh.write(f"## Seleção: {sel}\n\n")
        t = rep[rep.selecao == sel].drop(columns="selecao")
        fh.write(md(t) + "\n\n")
    fh.write(f"Hashes de script nos JSONs: {sorted(d.hash.unique())}\n")
print(f"unidades-seleção: {len(d)} | hashes: {sorted(d.hash.unique())} | partições: {sorted(d.particao.unique())}")
