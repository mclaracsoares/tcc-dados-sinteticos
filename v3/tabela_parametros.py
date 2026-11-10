"""Parâmetros escolhidos (por seleção) nas unidades da v3: frequência de cada valor entre as 11 partições, por método, cenário,
prevalência, modelo e seleção. Lê results_v3/unidades/*.json. Saídas: results_v3/tabela_parametros_escolhidos.csv (longo) e .md."""
import json
from collections import Counter
from pathlib import Path

import pandas as pd

OUT = Path(__file__).resolve().parent.parent / "results_v3"
ORDEM = ["real", "adasyn", "copula", "vae", "gan", "privbayes", "great"]
acum = {}
import itertools
POR_PART = []
for f in sorted(itertools.chain((OUT / "unidades").glob("*.json"), (OUT / "unidades_clf_extra").glob("*.json"))):
    r = json.loads(f.read_text(encoding="utf8"))
    for sel in ("grid_limiar", "limiar_05"):
        s = r[sel]
        chave = (r["metodo"], r["cenario"], r["prevalencia"], r["modelo"], sel)
        d = acum.setdefault(chave, {"n": set(), "par": {}})
        d["n"].add(r["particao"])
        cpar = s.get("clf_params") or {}
        if cpar.get("kernel") == "linear":
            cpar = {**cpar, "gamma": "n/a (kernel linear)"}      # gamma só existe no rbf; mantém a soma das frequências = 11
        pars = {**{f"gerador.{k}": v for k, v in (s.get("gen_params") or {}).items()},
                **{f"classificador.{k}": v for k, v in cpar.items()}, "limiar": s["limiar"]}
        for k, v in pars.items():
            POR_PART.append(dict(metodo=r["metodo"], cenario=r["cenario"], prevalencia=r["prevalencia"], modelo=r["modelo"], selecao=sel, particao=r["particao"], parametro=k, valor=json.dumps(v) if isinstance(v, (list, dict)) else str(v)))
            d["par"].setdefault(k, Counter())[json.dumps(v) if isinstance(v, (list, dict)) else str(v)] += 1
linhas = []
for (m, c, p, mod, sel), d in acum.items():
    n = len(d["n"])
    for par, cnt in d["par"].items():
        for val, k in sorted(cnt.items(), key=lambda x: (-x[1], x[0])):
            linhas.append(dict(metodo=m, cenario=c, prevalencia=p, modelo=mod, selecao=sel, n_particoes=n, parametro=par, valor=val, frequencia=k))
T = pd.DataFrame(linhas)
MOD = ["mlp", "deepmlp", "svm", "c45"]
T["_o"] = T.metodo.map(ORDEM.index); T["_m"] = T.modelo.map(MOD.index)
T = T.sort_values(["selecao", "_o", "cenario", "prevalencia", "_m", "parametro", "frequencia"], ascending=[True, True, True, True, True, True, False]).drop(columns=["_o", "_m"])
T.to_csv(OUT / "tabela_parametros_escolhidos.csv", index=False)
PP = pd.DataFrame(POR_PART); PP["_o"] = PP.metodo.map(ORDEM.index); PP["_m"] = PP.modelo.map(MOD.index)
PP.sort_values(["selecao", "_o", "cenario", "prevalencia", "_m", "particao", "parametro"]).drop(columns=["_o", "_m"]).to_csv(OUT / "tabela_parametros_por_particao.csv", index=False)
# versão compacta: uma linha por (unidade-grupo, parâmetro), "valor (freq/n)"
G = (T.assign(txt=T.valor + " (" + T.frequencia.astype(str) + ")")
       .groupby(["metodo", "cenario", "prevalencia", "modelo", "selecao", "n_particoes", "parametro"], sort=False)
       .txt.agg("; ".join).reset_index())
cab = ["metodo", "cenario", "prevalencia", "modelo", "n_particoes", "parametro", "frequência por valor (nº de partições)"]
txt = ["# Parâmetros escolhidos por unidade, frequência entre as partições (n declarado)\n",
       "Cada valor aparece com o nº de partições em que foi escolhido (soma = n_particoes). Escolha = maior kappa na validação (desempate AUC). "
       "Descritivo: com ~11 positivos na validação a escolha é instável; não indica melhor parâmetro.\n"]
for sel, rot in (("grid_limiar", "principal (grade de limiar)"), ("limiar_05", "secundária (limiar 0,5)")):
    g = G[G.selecao == sel].drop(columns="selecao"); g.columns = cab
    txt += [f"\n## Seleção {rot}\n", "| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)] + \
           ["| " + " | ".join(str(v) for v in r) + " |" for r in g.itertuples(index=False)]
(OUT / "tabela_parametros_escolhidos.md").write_text("\n".join(txt), encoding="utf8")
print(len(T), "linhas;", sorted({d["n"].__len__() for d in acum.values()}), "partições por grupo")
