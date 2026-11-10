"""Consolida os 4 modelos oficiais (MLP, Deep MLP, SVM, C4.5) em results_v3/tabela_por_particao.csv (uma linha por unidade e seleção).
MLP: results_v3/unidades/ (run_5025.py, congelado); acurácia já gravada e PRECISÃO por leitura (results_v3/mlp_metricas_leitura.csv).
SVM, C4.5, Deep MLP: results_v3/unidades_clf_extra/. LR: fora do trabalho (arquivada). Confere as contagens: 22 combinações x 4 modelos x 11 partições x 2 seleções."""
import json
from pathlib import Path
import pandas as pd

OUT = Path(__file__).resolve().parent.parent / "results_v3"
ORDEM = {"real": 0, "adasyn": 1, "copula": 2, "vae": 3, "gan": 4, "privbayes": 5, "great": 6}
MOD = {"mlp": 0, "deepmlp": 1, "svm": 2, "c45": 3}
MET = ["kappa", "auc", "f1", "sensibilidade", "especificidade", "acuracia", "precisao"]
leit = pd.read_csv(OUT / "mlp_metricas_leitura.csv").set_index(["chave", "selecao"])
linhas = []
for pasta, fonte in ((OUT / "unidades", "mlp"), (OUT / "unidades_clf_extra", "extra")):
    for f in sorted(pasta.glob("*.json")):
        r = json.loads(f.read_text(encoding="utf8"))
        assert r["modelo"] in MOD, f.name
        for sel in ("grid_limiar", "limiar_05"):
            s = r[sel]
            d = dict(metodo=r["metodo"], cenario=r["cenario"], prevalencia=r["prevalencia"], modelo=r["modelo"], selecao=sel, particao=r["particao"],
                     hash=r["hash_script"] if fonte == "mlp" else r["hash_script_clf"], fonte=fonte,
                     dif=s["dif_kappa_val_menos_teste"], limiar=s["limiar"], val_kappa=s["val_kappa"])
            for m in MET:
                d[f"teste_{m}"] = s[f"teste_{m}"] if m != "precisao" or fonte == "extra" else leit.loc[(f.stem, sel), "teste_precisao"]
            linhas.append(d)
d = pd.DataFrame(linhas)
assert len(d) == 22 * 4 * 11 * 2, len(d)
assert d.groupby(["metodo", "cenario", "prevalencia", "modelo", "selecao"]).particao.nunique().eq(11).all()
ch = lambda s: set(map(tuple, d[d.selecao == s][["metodo", "cenario", "prevalencia", "modelo"]].drop_duplicates().values))
assert ch("grid_limiar") == ch("limiar_05") and len(ch("grid_limiar")) == 88
assert d.teste_precisao.notna().all() and d.teste_acuracia.notna().all()
d["_o"] = d.metodo.map(ORDEM); d["_m"] = d.modelo.map(MOD)
d = d.sort_values(["_o", "cenario", "prevalencia", "_m", "selecao", "particao"]).drop(columns=["_o", "_m"])
d.to_csv(OUT / "tabela_por_particao.csv", index=False)
print("tabela_por_particao.csv:", len(d), "linhas | hashes:", d.groupby("fonte").hash.unique().to_dict())
