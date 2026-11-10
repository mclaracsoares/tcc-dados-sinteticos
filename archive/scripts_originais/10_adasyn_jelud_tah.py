"""
TCC - Fase 2, método 1/6: ADASYN

Compara Cenário A (só dado real -- nosso baseline já validado na fase
anterior) x Cenário C (híbrido: dado real + sintético via ADASYN), pro
alvo JELUD_TAH, usando a MESMA validação cruzada aninhada de antes.

Compromisso metodológico importante (já registrado no TCC): o conjunto de
TESTE em cada fold externo precisa ser SEMPRE só dado real, nunca visto
pelo gerador sintético. Pra garantir isso sem vazamento, uso
imblearn.pipeline.Pipeline (não o Pipeline padrão do sklearn!): o ADASYN só
roda durante o .fit() (treino), e é automaticamente pulado durante
.predict()/.score() -- ou seja, dentro de cada fold externo, o ADASYN só
enxerga o pedaço de treino daquele fold, nunca o pedaço de teste. Isso é
literalmente o Cenário C (híbrido) sendo avaliado com integridade.

ADASYN gera só exemplos da classe MINORITÁRIA (JELUD_TAH=1) -- não modela a
base inteira -- então ele não é aplicável ao Cenário B (100% sintético).
Isso é uma limitação do método em si, não um erro do experimento; os
próximos 5 métodos (GAN, VAE, Gaussian Copula, PrivBayes, GReaT) modelam a
base inteira e vão permitir testar os 3 cenários.

Parâmetros do ADASYN usados aqui: padrão (sampling_strategy='auto' --
balanceia a classe minoritária até igualar a majoritária -- e n_neighbors=5).
Fica registrado como ponto de ajuste fino numa iteração futura, se o
resultado pedir.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import StratifiedKFold, GridSearchCV, cross_validate
from imblearn.over_sampling import ADASYN
from imblearn.pipeline import Pipeline as ImbPipeline

_SANDBOX_OUTDIR = Path("/mnt/user-data/outputs")
OUT_DIR = _SANDBOX_OUTDIR if _SANDBOX_OUTDIR.exists() else Path(".")
_LOCAL_DIR = Path(__file__).resolve().parent
TRATADA_PATH = OUT_DIR / "base_tratada_normalizada.csv" if (OUT_DIR / "base_tratada_normalizada.csv").exists() else _LOCAL_DIR / "base_tratada_normalizada.csv"

ALVO = "JELUD_TAH"
OUTCOME_COLS = [
    "FIBR_PREDS", "PREDS_TAH", "JELUD_TAH", "FIBR_JELUD", "A_V_BLOK", "OTEK_LANC",
    "RAZRIV", "DRESSLER", "ZSN", "REC_IM", "P_IM_STEN", "LET_IS",
]

df_original = pd.read_csv(TRATADA_PATH)
feat_original = [c for c in df_original.columns if c not in ["ID"] + OUTCOME_COLS]
X = df_original[feat_original].values
y = df_original[ALVO].astype(int).values
print(f"Alvo: {ALVO} | positivos: {y.sum()} ({y.mean()*100:.2f}%) | features: {len(feat_original)} (originais, sem PCA)")

grids_base = {
    "logistic": (
        LogisticRegression(max_iter=3000, random_state=42),
        {"clf__C": [0.001, 0.01, 0.1, 1, 10, 100]},
    ),
    "mlp": (
        MLPClassifier(max_iter=1000, random_state=42, early_stopping=True),
        {
            "clf__hidden_layer_sizes": [(32,), (64,), (64, 32)],
            "clf__alpha": [0.0001, 0.001, 0.01],
        },
    ),
}

outer_cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
inner_cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scoring = {"auc": "roc_auc", "f1": "f1", "acuracia": "accuracy"}

# Cenário A (real, sem ADASYN) -- resultado já obtido na fase anterior,
# recalculado aqui só com o pipeline "original" pra ficar tudo junto na
# mesma tabela final
cenarios = {
    "A_real": None,  # sem sampler
    "C_hibrido_adasyn": ADASYN(random_state=42, n_neighbors=5),
}

resultados = []
for nome_cenario, sampler in cenarios.items():
    for nome_modelo, (clf, param_grid) in grids_base.items():
        print(f"\n{nome_cenario} | {nome_modelo} ...")
        steps = []
        if sampler is not None:
            steps.append(("adasyn", sampler))
        steps.append(("clf", clf))
        pipeline = ImbPipeline(steps)

        busca_interna = GridSearchCV(pipeline, param_grid, cv=inner_cv, scoring="roc_auc", n_jobs=-1)
        cv_result = cross_validate(
            busca_interna, X, y, cv=outer_cv, scoring=scoring, n_jobs=-1, return_estimator=False
        )

        linha = {"cenario": nome_cenario, "modelo": nome_modelo}
        for metrica in scoring:
            valores = cv_result[f"test_{metrica}"]
            linha[f"{metrica}_media"] = round(valores.mean(), 3)
            linha[f"{metrica}_desvio"] = round(valores.std(), 3)
            print(f"  {metrica}: {valores.round(3)} -> média={valores.mean():.3f} ± {valores.std():.3f}")
        resultados.append(linha)

resultados_df = pd.DataFrame(resultados)
resultados_df.to_csv(OUT_DIR / "resultados_adasyn_jelud_tah.csv", index=False)

print(f"\n=== Resumo: {ALVO}, Cenário A (real) x C (real + ADASYN) ===")
print(resultados_df[["cenario", "modelo", "auc_media", "auc_desvio", "f1_media", "f1_desvio"]].to_string(index=False))

# ---------------------------------------------------------------------------
# Gráfico comparativo: F1 é a métrica mais reveladora aqui (o problema real
# é não identificar os casos raros, não o AUC em si)
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
for ax, metrica, titulo in [(axes[0], "auc", "AUC-ROC"), (axes[1], "f1", "F1")]:
    labels = [f"{r['cenario']}\n({r['modelo']})" for r in resultados]
    cores = ["#9ecae1" if r["cenario"] == "A_real" else "#D85A30" for r in resultados]
    ax.bar(labels, resultados_df[f"{metrica}_media"], yerr=resultados_df[f"{metrica}_desvio"], capsize=5, color=cores)
    ax.set_title(titulo)
    ax.tick_params(axis="x", labelsize=8)
    if metrica == "auc":
        ax.axhline(0.5, color="grey", linestyle="--", linewidth=0.8)
fig.suptitle(f"{ALVO}: Cenário A (real) x C (real + ADASYN) -- média ± desvio, 5 folds externos")
plt.tight_layout()
plt.savefig(OUT_DIR / "grafico_adasyn_jelud_tah.png", dpi=150)
plt.close()

print("\nArquivos gerados: resultados_adasyn_jelud_tah.csv, grafico_adasyn_jelud_tah.png")

# Abre o gráfico automaticamente (só no Mac -- no sandbox/Linux essa parte é ignorada)
import sys
import subprocess
if sys.platform == "darwin":
    try:
        subprocess.run(["open", str(OUT_DIR / "grafico_adasyn_jelud_tah.png")])
    except Exception:
        pass