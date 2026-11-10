"""Tabela e figura consolidadas dos seis métodos (+ baseline real), 11 partições (0-10) para TODOS os métodos.
Média ± desvio (ddof=1) de kappa de teste, dif (vk - tk) e AUC, por método, cenário, prevalência, modelo e seleção, com o
baseline real (cenário A, mesmo modelo e seleção) ao lado e a contagem de partições com kappa > 0. Sem ranking.
Tabela pareada EXPLORATÓRIA: diferença contra o baseline por partição + t corrigido de Nadeau-Bengio (n_teste/n_treino = 0,5),
sem correção de multiplicidade. Saídas: results_v3/tabela_final11_*.csv/.md e figures/kappa_teste_11particoes_*.png"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

RAIZ = Path(__file__).resolve().parent.parent
OUT = RAIZ / "results_v3"; FIG = RAIZ / "figures"; FIG.mkdir(exist_ok=True)
d = pd.read_csv(OUT / "tabela_por_particao.csv")
assert sorted(d.particao.unique()) == list(range(11)) and set(d.modelo) == {"mlp", "deepmlp", "svm", "c45"}
ORDEM = ["real", "adasyn", "copula", "vae", "gan", "privbayes", "great"]
NOME = {"real": "Real (A)", "adasyn": "ADASYN", "copula": "Gaussian Copula", "vae": "VAE", "gan": "GAN", "privbayes": "PrivBayes", "great": "GReaT"}
CHAVE = ["metodo", "cenario", "prevalencia", "modelo", "selecao"]
SEL = {"grid_limiar": "principal (grade de limiar)", "limiar_05": "secundária (limiar 0,5)"}
MODELOS = ["mlp", "deepmlp", "svm", "c45"]
NOME_MOD = {"mlp": "MLP", "deepmlp": "Deep MLP", "svm": "SVM", "c45": "C4.5 (aprox. CART)"}
ms = lambda s: f"{s.mean():.3f} ± {s.std(ddof=1):.3f}"

base = d[d.metodo == "real"].set_index(["modelo", "selecao", "particao"])
linhas = []
for k, g in d.groupby(CHAVE):
    g = g.sort_values("particao")
    b = base.loc[(k[3], k[4])].reindex(g.particao).teste_kappa
    linhas.append(dict(zip(CHAVE, k), n_particoes=len(g), kappa_teste=ms(g.teste_kappa), dif_vk_tk=ms(g.dif), AUC=ms(g.teste_auc), F1=ms(g.teste_f1), sensibilidade=ms(g.teste_sensibilidade), especificidade=ms(g.teste_especificidade),
                       acuracia=ms(g.teste_acuracia), precisao=ms(g.teste_precisao),
                       n_kappa_gt0=int((g.teste_kappa > 0).sum()),
                       baseline_kappa_teste=ms(b), baseline_n_kappa_gt0=int((b > 0).sum()),
                       mk=g.teste_kappa.mean(), sk=g.teste_kappa.std(ddof=1), bmk=b.mean(), bsk=b.std(ddof=1)))
T = pd.DataFrame(linhas)
T["_o"] = T.metodo.map(ORDEM.index); T["_m"] = T.modelo.map(MODELOS.index)
T = T.sort_values(["selecao", "_o", "cenario", "prevalencia", "_m"]).reset_index(drop=True)
pub = T.drop(columns=["mk", "sk", "bmk", "bsk", "_o", "_m"])
pub.to_csv(OUT / "tabela_final11_media_dp.csv", index=False)

# --- pareada exploratória (Nadeau-Bengio) ---
RAZAO = 0.5
par = []
for k, g in d[d.metodo != "real"].groupby(CHAVE):
    g = g.sort_values("particao")
    b = base.loc[(k[3], k[4])].reindex(g.particao).teste_kappa.values
    x = g.teste_kappa.values - b
    n = len(x); m = x.mean(); v = x.var(ddof=1)
    t = m / np.sqrt((1 / n + RAZAO) * v) if v > 0 else np.nan
    p = 2 * stats.t.sf(abs(t), n - 1) if v > 0 else np.nan
    par.append(dict(zip(CHAVE, k), n_particoes=n, dif_media_vs_baseline=round(m, 4), dp_dif=round(np.sqrt(v), 4),
                    t_NB=round(t, 3), p_NB_bruto=round(p, 3), n_partic_metodo_maior=int((x > 0).sum()), n_partic_empate=int((x == 0).sum())))
P = pd.DataFrame(par)
P["_o"] = P.metodo.map(ORDEM.index); P["_m"] = P.modelo.map(MODELOS.index)
P = P.sort_values(["selecao", "_o", "cenario", "prevalencia", "_m"]).drop(columns=["_o", "_m"]).reset_index(drop=True)
P.to_csv(OUT / "tabela_final11_pareada_exploratoria.csv", index=False)


def md(t):
    c = list(t.columns)
    return "\n".join(["| " + " | ".join(c) + " |", "|" + "---|" * len(c)] +
                     ["| " + " | ".join(str(v) for v in r) + " |" for r in t.itertuples(index=False)])


txt = ["# Tabela consolidada — 6 métodos + baseline real, 4 modelos, 11 partições (0-10) para TODOS os métodos\n",
       "Média ± desvio (ddof=1) entre as 11 partições (n declarado na coluna n_particoes; partição 0 incluída). Kappa de teste, "
       "dif = kappa validação − kappa teste, AUC de teste. Baseline = real, cenário A, mesmo modelo e mesma seleção. "
       "n_kappa_gt0 = nº de partições com kappa de teste > 0. Sem ranking nem afirmação de superioridade: ~10 positivos no teste "
       "por partição; AUC < 0,5 é ruído (EP ≈ 0,09). ADASYN só no cenário C.\n"]
for s, rot in SEL.items():
    txt += [f"\n## Seleção {rot}\n", md(pub[pub.selecao == s].drop(columns="selecao")), ""]
txt += ["\n# Tabela pareada EXPLORATÓRIA (diferença contra o baseline real por partição)\n",
        "Diferença = kappa de teste do método − kappa de teste do baseline real A (mesmo modelo, mesma seleção, mesma partição). "
        "Estatística t corrigida de Nadeau-Bengio com n_teste/n_treino = 0,5 (t = média / sqrt((1/n + 0,5)·variância), gl = n−1). "
        "EXPLORATÓRIA: **sem correção de multiplicidade** (84 comparações por seleção: 21 combinações x 4 modelos), as 11 partições não são independentes "
        "(os conjuntos de teste se sobrepõem) e há ~10 positivos de teste por partição. p-valores brutos NÃO são evidência de "
        "diferença; usar apenas descritivamente.\n"]
for s, rot in SEL.items():
    txt += [f"\n## Seleção {rot}\n", md(P[P.selecao == s].drop(columns="selecao")), ""]
(OUT / "tabela_final11.md").write_text("\n".join(txt), encoding="utf8")

# --- figura: kappa de teste (média ± dp) por método, facetas cenário/prevalência x modelo ---
CORES = {"adasyn": "#8c564b", "copula": "#1f77b4", "vae": "#2ca02c", "gan": "#d62728", "privbayes": "#9467bd", "great": "#ff7f0e"}
FAC = [("C", "auto", "C (ADASYN)"), ("B", "real", "B, prev. real"), ("B", "50%", "B, prev. 50%"),
       ("C", "real", "C, prev. real"), ("C", "50%", "C, prev. 50%")]
for s, rot in SEL.items():
    fig, ax = plt.subplots(len(FAC), 4, figsize=(20, 2.1 * len(FAC) + 1), sharey=True)
    for j, mod in enumerate(MODELOS):
        for i, (cen, prev, tit) in enumerate(FAC):
            a = ax[i, j]; sub = T[(T.selecao == s) & (T.modelo == mod) & (T.cenario == cen) & (T.prevalencia == prev) & (T.metodo != "real")]
            bm = T[(T.selecao == s) & (T.modelo == mod) & (T.metodo == "real")].iloc[0]
            a.axhspan(bm.bmk - bm.bsk, bm.bmk + bm.bsk, color="grey", alpha=.18, lw=0)
            a.axhline(bm.bmk, color="grey", lw=1, ls="--"); a.axhline(0, color="k", lw=.5)
            for x, r in enumerate(sub.itertuples()):
                a.errorbar(x, r.mk, yerr=r.sk, fmt="o", color=CORES[r.metodo], capsize=3)
                a.text(x, a.get_ylim()[0], f"{r.n_kappa_gt0}/{r.n_particoes}", ha="center", va="bottom", fontsize=7, color="dimgrey")
            a.set_xticks(range(len(sub))); a.set_xticklabels([NOME[m] for m in sub.metodo], fontsize=8)
            a.set_xlim(-.6, 5.6)
            if j == 0: a.set_ylabel("kappa teste")
            a.set_title(f"{tit} — {NOME_MOD[mod]}", fontsize=9)
    fig.suptitle(f"Kappa de teste, média ± desvio (11 partições). Seleção {rot}\n"
                 "faixa cinza = baseline real A (média ± dp); números = partições com kappa > 0; sem ranking", fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, .94))
    fig.savefig(FIG / f"kappa_teste_11particoes_{s}.png", dpi=150); plt.close(fig)
print("ok", len(pub), len(P))
