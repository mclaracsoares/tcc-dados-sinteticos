# Tabela (a) completa em uma célula: 6 métodos + baseline real A, 4 modelos, 11 partições, duas seleções (lê o que a célula anterior gravou).
import pandas as pd
from pathlib import Path
from IPython.display import display, Markdown

pd.set_option("display.max_rows", None); pd.set_option("display.max_columns", None)
pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", None)

R = Path.cwd() / "results_v3"
if not R.is_dir():
    R = Path.cwd().parent / "results_v3"
T = pd.read_excel(R / "tabelas_para_analise.xlsx", sheet_name="a_final_11_particoes")
assert len(T) == 176 and (T["n partições"] == 11).all(), "tabela (a) incompleta: rode antes a célula 'Resultados v3 (tabelas)'"
for sel, g in T.groupby("Seleção", sort=False):
    display(Markdown(f"### {sel} — {len(g)} linhas (média ± desvio nas 11 partições)"))
    display(g.drop(columns="Seleção").reset_index(drop=True))
print("OK: 176 linhas exibidas (88 por seleção).")
