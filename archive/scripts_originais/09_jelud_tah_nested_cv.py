"""
TCC - Etapa 5 (versão com validação cruzada aninhada / nested CV)

Substitui o único split treino/teste (que tinha só ~11 casos positivos no
teste, resultado instável) por validação cruzada aninhada:

  - CICLO EXTERNO (outer_cv, 5 folds): divide os dados em 5 pedaços. Em cada
    rodada, 4 pedaços viram "treino+validação" e 1 pedaço vira "teste" --
    ao final das 5 rodadas, todo mundo (incluindo os 42 casos de JELUD_TAH)
    já foi testado exatamente uma vez.

  - CICLO INTERNO (inner_cv, 5 folds, dentro do GridSearchCV): para CADA
    rodada do ciclo externo, a escolha de hiperparâmetros (grid search) é
    feita usando só o "treino+validação" daquela rodada -- nunca vê o pedaço
    de teste da rodada. Isso evita a "cola" de escolher configuração olhando
    pro gabarito.

  - Resultado final: em vez de um número só, temos 5 números (um por rodada
    externa) por métrica -- reportamos média ± desvio-padrão, uma estimativa
    bem mais robusta com uma classe tão rara (42 positivos em 1700).

Implementação: sklearn.model_selection.cross_validate() rodando por fora um
sklearn.model_selection.GridSearchCV() -- é o padrão do scikit-learn pra
nested CV, o GridSearchCV cuida do ciclo interno sozinho a cada chamada do
ciclo externo.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import StratifiedKFold, GridSearchCV, cross_validate

_SANDBOX_OUTDIR = Path("/mnt/user-data/outputs")
OUT_DIR = _SANDBOX_OUTDIR if _SANDBOX_OUTDIR.exists() else Path(".")
_LOCAL_DIR = Path(__file__).resolve().parent
TRATADA_PATH = OUT_DIR / "base_tratada_normalizada.csv" if (OUT_DIR / "base_tratada_normalizada.csv").exists() else _LOCAL_DIR / "base_tratada_normalizada.csv"
PCA_PATH = OUT_DIR / "base_pca_componentes.csv" if (OUT_DIR / "base_pca_componentes.csv").exists() else _LOCAL_DIR / "base_pca_componentes.csv"

ALVO = "JELUD_TAH"
OUTCOME_COLS = [
    "FIBR_PREDS", "PREDS_TAH", "JELUD_TAH", "FIBR_JELUD", "A_V_BLOK", "OTEK_LANC",
    "RAZRIV", "DRESSLER", "ZSN", "REC_IM", "P_IM_STEN", "LET_IS",
]

df_original = pd.read_csv(TRATADA_PATH)
df_pca = pd.read_csv(PCA_PATH)

feat_original = [c for c in df_original.columns if c not in ["ID"] + OUTCOME_COLS]
feat_pca = [c for c in df_pca.columns if c.startswith("PC")]

y = df_original[ALVO].astype(int).values
print(f"Alvo: {ALVO} | positivos: {y.sum()} ({y.mean()*100:.2f}%)")

conjuntos_features = {
    "original": df_original[feat_original].values,
    "pca": df_pca[feat_pca].values,
}

grids = {
    "logistic": (
        LogisticRegression(max_iter=3000, random_state=42),
        {"C": [0.001, 0.01, 0.1, 1, 10, 100]},
    ),
    "mlp": (
        MLPClassifier(max_iter=1000, random_state=42, early_stopping=True),
        {
            "hidden_layer_sizes": [(32,), (64,), (64, 32)],
            "alpha": [0.0001, 0.001, 0.01],
        },
    ),
}

outer_cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
inner_cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scoring = {"auc": "roc_auc", "f1": "f1", "acuracia": "accuracy"}

resultados = []
for nome_feat, X in conjuntos_features.items():
    for nome_modelo, (estimador, param_grid) in grids.items():
        print(f"\nNested CV: {nome_modelo} | features = {nome_feat} ...")
        busca_interna = GridSearchCV(estimador, param_grid, cv=inner_cv, scoring="roc_auc", n_jobs=-1)
        cv_result = cross_validate(
            busca_interna, X, y, cv=outer_cv, scoring=scoring, n_jobs=-1, return_estimator=False
        )

        linha = {"modelo": nome_modelo, "features": nome_feat}
        for metrica in scoring:
            valores = cv_result[f"test_{metrica}"]
            linha[f"{metrica}_media"] = round(valores.mean(), 3)
            linha[f"{metrica}_desvio"] = round(valores.std(), 3)
            print(f"  {metrica}: {valores.round(3)} -> média={valores.mean():.3f} ± {valores.std():.3f}")
        resultados.append(linha)

resultados_df = pd.DataFrame(resultados)
resultados_df.to_csv(OUT_DIR / "resultados_jelud_tah_nested_cv.csv", index=False)

print(f"\n=== Resumo final nested CV (alvo: {ALVO}) ===")
print(resultados_df[["modelo", "features", "auc_media", "auc_desvio", "f1_media", "f1_desvio"]].to_string(index=False))

# ---------------------------------------------------------------------------
# Gráfico: AUC médio com barra de erro (desvio-padrão entre os 5 folds)
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 5))
labels = [f"{r['modelo']}\n({r['features']})" for r in resultados]
cores = ["#378ADD" if r["features"] == "pca" else "#D85A30" for r in resultados]
ax.bar(labels, resultados_df["auc_media"], yerr=resultados_df["auc_desvio"], capsize=5, color=cores)
ax.axhline(0.5, color="grey", linestyle="--", linewidth=0.8, label="AUC = 0.5 (aleatório)")
ax.set_ylabel("AUC-ROC (média ± desvio-padrão, 5 folds externos)")
ax.set_title(f"{ALVO}: nested CV -- Regressão Logística x MLP, PCA x original")
ax.legend()
plt.tight_layout()
plt.savefig(OUT_DIR / "grafico_jelud_tah_nested_cv.png", dpi=150)
plt.close()

print("\nArquivos gerados: resultados_jelud_tah_nested_cv.csv, grafico_jelud_tah_nested_cv.png")