"""Fidelidade marginal (26/10): Jensen-Shannon SEPARADO em contínuas (discretizadas) e categóricas, distância e divergência (=distância²), por método, nos MESMOS pools de fidelidade_ks_js.py.
Saídas novas: results_v3/fidelidade_js_separado*. (KS não é refeito; ver fidelidade_ks_js*.)
Original:
Decisões (21/10): referência = treino real da CLASSE, por partição. KS nas 11 contínuas; JS em todas as 100 colunas.
JS: contínuas discretizadas por quantis do treino real da classe (caixas das pontas abertas), k = min(10, floor(n_real/5));
categóricas pelas frequências (valores distintos, arredondados a 6 casas); suavização aditiva (pseudo-contagem ALFA em cada caixa/categoria).
Reportado: distância JS = sqrt(divergência JS) com base 2 (scipy), em [0,1]; divergência = distância².
Agregação: média sobre colunas por partição; depois média ± desvio entre as 11 partições. Sem ranking.
Pools: cache_geradores/*.npz (copula, vae, gan, privbayes, great; JÁ pós-processados) e, para o GReaT, os pools brutos de great_pools/;
ADASYN regerado em CPU (mesma semente SEED0+p, n_neighbors=5, sampling_strategy=0,5; só classe 1; pós-processado e bruto).
Piso de ruído: classe 0 = duas metades aleatórias do treino da classe (50 repetições); classe 1 = reamostragem (bootstrap, 200) do treino da classe contra o treino.
Não calcula ICO (aguarda o documento)."""
import json, sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial.distance import jensenshannon

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_5025 as R

OUT = R.OUT
ALFA = 0.5
CONT_ALL = set(R.CONTINUAS)
X, Y, FEATS = R.carregar()
CONT = [c for c in FEATS if c in CONT_ALL]
CONT_IDX = [FEATS.index(c) for c in CONT]
assert len(CONT) == 11, len(CONT)
DIC = pd.read_csv(OUT / "dicionario_colunas_great.csv").set_index("codigo")["nome_original"].to_dict()


def js_coluna(real, syn, eh_cont, k):
    if eh_cont:
        edges = np.unique(np.quantile(real, np.linspace(0, 1, k + 1)[1:-1]))
        K = len(edges) + 1
        cr = np.bincount(np.digitize(real, edges), minlength=K).astype(float)
        cs = np.bincount(np.digitize(syn, edges), minlength=K).astype(float)
    else:
        u = np.unique(np.round(np.concatenate([real, syn]), 6))
        K = len(u)
        cr = np.array([(np.round(real, 6) == v).sum() for v in u], float)
        cs = np.array([(np.round(syn, 6) == v).sum() for v in u], float)
    p = (cr + ALFA) / (cr.sum() + ALFA * K); q = (cs + ALFA) / (cs.sum() + ALFA * K)
    return float(jensenshannon(p, q, base=2))


def fidelidade(real, syn, k_ref=None):
    """real, syn: arrays (n, 100). Devolve DataFrame por coluna com distância JS e divergência (= distância²)."""
    k = min(10, int((len(real) if k_ref is None else k_ref) // 5))
    return _com_k(real, syn, k)


def _com_k(real, syn, k):
    linhas = []
    for j, c in enumerate(FEATS):
        eh = c in CONT_ALL
        d = js_coluna(real[:, j], syn[:, j], eh, k)
        linhas.append(dict(coluna=c, continua=eh, js_dist=d, js_div=d ** 2))
    return pd.DataFrame(linhas)


def resumo(t):
    """Contínuas (discretizadas) e categóricas SEPARADAS; divergência = média das divergências por coluna (não o quadrado da média)."""
    c, k = t[t.continua], t[~t.continua]
    return dict(js_dist_cont=float(c.js_dist.mean()), js_div_cont=float(c.js_div.mean()),
                js_dist_cat=float(k.js_dist.mean()), js_div_cat=float(k.js_div.mean()))


def piso(real, classe, rng):
    k = min(10, len(real) // 5)
    res = []
    if classe == 0:
        for _ in range(50):
            i = rng.permutation(len(real)); h = len(real) // 2
            res.append(resumo(_com_k(real[i[:h]], real[i[h:2 * h]], k)))
    else:
        for _ in range(200):
            res.append(resumo(_com_k(real, real[rng.integers(0, len(real), len(real))], k)))
    return {m: float(np.mean([r[m] for r in res])) for m in res[0]}


def ler_great_bruto(p, classe):
    d = pd.read_csv(OUT / "great_pools" / ("" if p == 0 else f"p{p}") / f"pool_classe{classe}.csv").rename(columns=DIC)[FEATS]
    assert len(d) == 829
    return d.values.astype(float)


linhas, colunas, pisos = [], [], []
for p in range(11):
    tr, _, _ = R.particionar(X, Y, p)
    Xtr, ytr = X[tr], Y[tr]
    real = {c: Xtr[ytr == c] for c in (0, 1)}
    rng = np.random.default_rng(R.SEED0 + p)
    for c in (0, 1):
        pisos.append(dict(particao=p, classe=c, n_real=len(real[c]), k=min(10, len(real[c]) // 5), **piso(real[c], c, rng)))

    def registrar(metodo, config, classe, pool, versao, S):
        t = fidelidade(real[classe], S)
        colunas.append(t.assign(particao=p, metodo=metodo, config=config, classe=classe, pool=pool, versao=versao))
        linhas.append(dict(particao=p, metodo=metodo, config=config, classe=classe, pool=pool, versao=versao, n_sint=len(S), **resumo(t)))

    # pools em cache (pós-processados)
    for f in sorted((OUT / "cache_geradores").glob(f"*_p{p}_*.npz")):
        metodo = f.name.split("_p")[0]
        metodo = {"gaussian": "copula"}.get(metodo, metodo)
        z = np.load(f, allow_pickle=True)
        Xs, ys = z["X"], z["y"]
        if "params" in z.files:
            config = str(z["params"])
        else:                                # cache da cópula não guarda params: hash md5 do json (conferido) -> grade
            config = json.dumps({"distribuicao": {"60a98a9c": "truncnorm", "9656723d": "norm"}[f.name.split("_")[2]]}, sort_keys=True)
        prev = "50%" if f.name.endswith("_50pc.npz") else "real"
        if prev == "50%":
            for c in (0, 1):
                registrar(metodo, config, c, "50%", "pos", Xs[ys == c])
        else:
            registrar(metodo, config, 1, "real (21 linhas, RUIDOSA)", "pos", Xs[ys == 1])
    # GReaT bruto
    for c in (0, 1):
        B = ler_great_bruto(p, c)
        cfg = json.dumps({"amostrador": "virgula", "float_precision": 2, "max_length": 700, "temperatura": 1.0}, sort_keys=True)
        registrar("great", cfg, c, "50%", "bruto", B)
        if c == 1:
            registrar("great", cfg, 1, "real (21 linhas, RUIDOSA)", "bruto", B[:int((ytr == 1).sum())])
    # ADASYN regerado em CPU: n_neighbors=5, sampling_strategy=0,5, só sintéticos (classe 1)
    from imblearn.over_sampling import ADASYN
    ad = ADASYN(random_state=R.SEED0 + p, n_neighbors=5, sampling_strategy=0.5)
    Xr, yr = ad.fit_resample(Xtr, ytr)
    Sad = Xr[len(ytr):]
    assert (yr[len(ytr):] == 1).all()
    cfg = json.dumps({"n_neighbors": 5, "sampling_strategy": 0.5}, sort_keys=True)
    registrar("adasyn", cfg, 1, "unica (todos os sintéticos)", "bruto", Sad)
    Sp = R.pos_proc(pd.DataFrame(Sad, columns=FEATS), Xtr, FEATS)
    registrar("adasyn", cfg, 1, "unica (todos os sintéticos)", "pos", Sp)
    print("partição", p, "ok", flush=True)

L = pd.DataFrame(linhas); C = pd.concat(colunas, ignore_index=True); P = pd.DataFrame(pisos)
L.to_csv(OUT / "fidelidade_js_separado_por_particao.csv", index=False)
C.to_csv(OUT / "fidelidade_js_separado_por_coluna.csv", index=False)
P.to_csv(OUT / "fidelidade_js_separado_piso_ruido.csv", index=False)

ORD = ["adasyn", "copula", "vae", "gan", "privbayes", "great"]
MET = ["js_dist_cont", "js_div_cont", "js_dist_cat", "js_div_cat"]
ms = lambda s: f"{s.mean():.3f} ± {s.std(ddof=1):.3f}"
ag = []
for k, g in L.groupby(["metodo", "config", "classe", "pool", "versao"]):
    ag.append(dict(zip(["metodo", "config", "classe", "pool", "versao"], k), n_particoes=g.particao.nunique(), n_sint_medio=round(g.n_sint.mean(), 1),
                   **{m: ms(g[m]) for m in MET}))
A = pd.DataFrame(ag); A["_o"] = A.metodo.map(ORD.index)
A = A.sort_values(["classe", "pool", "_o", "config", "versao"]).drop(columns="_o")
A.to_csv(OUT / "fidelidade_js_separado_media_dp.csv", index=False)
PA = P.groupby("classe").agg(n_real=("n_real", "mean"), k=("k", "first"), **{m: (m, ms) for m in MET}).reset_index()
PA.to_csv(OUT / "fidelidade_js_separado_piso_media_dp.csv", index=False)


def md(t):
    c = list(t.columns)
    return "\n".join(["| " + " | ".join(c) + " |", "|" + "---|" * len(c)] + ["| " + " | ".join(str(v) for v in r) + " |" for r in t.itertuples(index=False)])


txt = ["# Jensen-Shannon por tipo de coluna (contínuas discretizadas x categóricas) — 11 partições\n",
       "Referência: treino real da classe, por partição. Distância JS (base 2, em [0,1]) e divergência JS (= distância², exportada separadamente; é a média das "
       "divergências por coluna, não o quadrado da distância média). Contínuas (11): discretizadas por quantis do treino da classe (pontas abertas, "
       f"k = min(10, ⌊n_real/5⌋)); categóricas (89): pelas frequências. Suavização aditiva {ALFA}. Média sobre colunas por partição; depois média ± desvio (ddof=1) entre partições. Sem ranking.\n",
       "Pools idênticos aos de fidelidade_ks_js.md (pós-processados do cache; GReaT também bruto). ADASYN: versão `bruto` = a EXECUTADA (principal; exceção ao pós-processamento); "
       "`pos` = sensibilidade com o pós-processamento dos demais. Pool de prevalência real da classe 1 (21 linhas): RUIDOSO. Classe 1: n_real ≈ 21 (k = 4).\n",
       "\n## Piso de ruído (treino real contra ele mesmo; escala não diretamente comparável aos pools)\n", md(PA)]
for (cl, pool), g in A.groupby(["classe", "pool"], sort=True):
    pr = PA[PA.classe == cl].iloc[0]
    linha_piso = pd.DataFrame([dict(metodo="PISO DE RUÍDO (treino real x treino real)", config=f"n_real≈{pr.n_real:.0f}, k={int(pr.k)}", versao="-", n_particoes=11,
                                    n_sint_medio="-", **{m: pr[m] for m in MET})])
    txt += [f"\n## Classe {cl}, pool {pool}\n", md(pd.concat([g.drop(columns=["classe", "pool"]), linha_piso], ignore_index=True))]
(OUT / "fidelidade_js_separado.md").write_text("\n".join(txt), encoding="utf8")
print(len(L), len(C), "linhas; ok")
