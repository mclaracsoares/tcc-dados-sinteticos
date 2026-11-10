# Resultados v3 (tabelas): só LÊ os CSV/JSON de results_v3/; nenhum número digitado e nenhum recálculo pesado.
# Mesma lógica da última célula do tcc_pipeline.ipynb. Saídas: results_v3/tabelas_para_analise.{md,xlsx}.
import json, re
from pathlib import Path

import numpy as np
import pandas as pd

try:
    from IPython.display import display
except ImportError:
    display = print

pd.set_option("display.max_rows", None)
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 250)
pd.set_option("display.max_colwidth", None)

BASE = Path.cwd()
if not (BASE / "results_v3").is_dir():
    BASE = BASE.parent
R = BASE / "results_v3"
assert R.is_dir(), f"results_v3 não encontrado a partir de {Path.cwd()}"

# ----------------------------------------------------------------- rótulos e ordem fixa
ORDEM = ["real", "adasyn", "copula", "vae", "gan", "privbayes", "great"]
NOME = {"real": "Baseline real (A)", "adasyn": "ADASYN", "copula": "Cópula", "vae": "VAE", "gan": "GAN",
        "privbayes": "PrivBayes", "great": "GReaT"}
MODELO = {"mlp": "MLP", "deepmlp": "Deep MLP", "svm": "SVM", "c45": "Árvore de Decisão (C4.5, aprox. CART)"}
SELECAO = {"grid_limiar": "Grade de limiar (principal)", "limiar_05": "Limiar 0,5 (secundária)"}
PREV = {"-": "-", "real": "real (~2,5%)", "50%": "50%", "auto": "auto (ADASYN)"}
ORD_PREV = {"-": 0, "real": 1, "50%": 2, "auto": 3}
VERSAO = {"pos": "pós-processado", "bruto": "bruto"}
PISO_ROTULO = "PISO DE RUÍDO (treino real x treino real)"
N_PART = 11
VERIF = []                      # linhas "OK" das verificações


def ok(msg):
    VERIF.append(msg)
    print("OK  ", msg)


def ms(s):
    return f"{s.mean():.3f} ± {s.std(ddof=1):.3f}"


def ler(nome, **kw):
    f = R / nome
    assert f.exists(), f"arquivo ausente: {f}"
    return pd.read_csv(f, **kw)


def media_do_texto(t):
    return float(str(t).split("±")[0])


def rot_config(s):
    return ", ".join(f"{k}={v}" for k, v in json.loads(s).items())


def ordenar(df, extra=()):
    d = df.copy()
    d["_m"] = d["metodo"].map({k: i for i, k in enumerate(ORDEM)})
    d = d.sort_values(["_m", *extra], kind="stable").drop(columns="_m")
    return d.reset_index(drop=True)


TABELAS = {}                    # nome da aba -> (título, nota, DataFrame)

# ----------------------------------------------------------------- (a) tabela final, 11 partições
P = ler("tabela_por_particao.csv")
CH = ["metodo", "cenario", "prevalencia", "modelo", "selecao"]
g = P.groupby(CH)
A = g.agg(n_part=("particao", "nunique"), kappa=("teste_kappa", ms), dif=("dif", ms), auc=("teste_auc", ms),
          f1=("teste_f1", ms), sens=("teste_sensibilidade", ms), espec=("teste_especificidade", ms),
          acc=("teste_acuracia", ms), prec=("teste_precisao", ms),
          kpos=("teste_kappa", lambda s: int((s > 0).sum()))).reset_index()
base = A[A.metodo == "real"][["modelo", "selecao", "kappa", "kpos"]].rename(columns={"kappa": "base_kappa", "kpos": "base_kpos"})
A = A.merge(base, on=["modelo", "selecao"], how="left")
assert (A.n_part == N_PART).all(), A[A.n_part != N_PART]
ok(f"(a) n = {N_PART} partições em todos os {len(A)} grupos método/cenário/prevalência/modelo/seleção")
assert len(A) == 176 and (A.groupby("selecao").size() == 88).all(), A.groupby("selecao").size()
ok("(a) 176 linhas na tabela de média ± desvio (88 por seleção = 22 combinações x 4 modelos)")
assert set(map(tuple, A[A.selecao == "grid_limiar"][["metodo", "cenario", "prevalencia", "modelo"]].values)) == set(map(tuple, A[A.selecao == "limiar_05"][["metodo", "cenario", "prevalencia", "modelo"]].values))
ok("(a) as duas tabelas (principal e limiar 0,5) têm as mesmas 88 chaves método/cenário/prevalência/modelo")
assert set(A.modelo) == set(MODELO) and "logistic" not in set(P.modelo)
ok("(a) apenas os 4 modelos oficiais (MLP, Deep MLP, SVM, C4.5); regressão logística ausente")
F11 = ler("tabela_final11_media_dp.csv")                     # conferência cruzada com a tabela já gerada
Z = A.merge(F11, on=CH, suffixes=("", "_f"), validate="1:1")
assert len(Z) == 176
for a_, b_ in (("kappa", "kappa_teste"), ("dif", "dif_vk_tk"), ("auc", "AUC"), ("kpos", "n_kappa_gt0")):
    assert (Z[a_].astype(str) == Z[b_].astype(str)).all(), f"divergência com tabela_final11_media_dp.csv em {a_}"
ok("(a) kappa, dif vk-tk, AUC e nº kappa>0 idênticos a tabela_final11_media_dp.csv (176 linhas)")
A["_s"] = A.selecao.map({k: i for i, k in enumerate(SELECAO)})
A["_p"] = A.prevalencia.map(ORD_PREV)
A["_mo"] = A.modelo.map({k: i for i, k in enumerate(MODELO)})
A = ordenar(A.sort_values(["_s", "cenario", "_p", "_mo"], kind="stable").drop(columns=["_s", "_p", "_mo"]))
A = A.sort_values("selecao", key=lambda s: s.map({k: i for i, k in enumerate(SELECAO)}), kind="stable").reset_index(drop=True)
Ta = pd.DataFrame({
    "Seleção": A.selecao.map(SELECAO), "Método": A.metodo.map(NOME), "Cenário": A.cenario,
    "Prevalência sintética": A.prevalencia.map(PREV), "Modelo": A.modelo.map(MODELO), "n partições": A.n_part,
    "Kappa teste": A.kappa, "Dif. kappa val − teste": A.dif, "AUC teste": A.auc, "F1 teste": A.f1,
    "Sensibilidade teste": A.sens, "Especificidade teste": A.espec, "Acurácia teste": A.acc, "Precisão teste": A.prec, "Partições com kappa>0": A.kpos,
    "Baseline A: kappa teste": A.base_kappa, "Baseline A: partições kappa>0": A.base_kpos})
TABELAS["a_final_11_particoes"] = (
    "(a) Tabela final, 11 partições (0-10): média ± desvio (ddof=1)",
    "Fonte: tabela_por_particao.csv (conferida contra tabela_final11_media_dp.csv). Baseline real A (mesmo modelo e seleção) nas duas últimas colunas. "
    "Sem ranking, sem IC: ~10 positivos no teste; AUC<0,5 é ruído.", Ta)

# ----------------------------------------------------------------- (b) pareada exploratória
B = ler("tabela_final11_pareada_exploratoria.csv")
assert (B.n_particoes == N_PART).all()
ok(f"(b) n = {N_PART} partições nas {len(B)} comparações pareadas")
B["_s"] = B.selecao.map({k: i for i, k in enumerate(SELECAO)})
B["_p"] = B.prevalencia.map(ORD_PREV); B["_mo"] = B.modelo.map({k: i for i, k in enumerate(MODELO)})
B = ordenar(B.sort_values(["_s", "cenario", "_p", "_mo"], kind="stable"))
B = B.sort_values("_s", kind="stable").reset_index(drop=True)
Tb = pd.DataFrame({
    "Seleção": B.selecao.map(SELECAO), "Método": B.metodo.map(NOME), "Cenário": B.cenario,
    "Prevalência sintética": B.prevalencia.map(PREV), "Modelo": B.modelo.map(MODELO), "n partições": B.n_particoes,
    "Dif. de kappa vs baseline A (média ± dp)": [f"{m:.3f} ± {d:.3f}" for m, d in zip(B.dif_media_vs_baseline, B.dp_dif)],
    "t (Nadeau-Bengio)": B.t_NB.map("{:.3f}".format), "p bruto (NB)": B.p_NB_bruto.map("{:.3f}".format),
    "Partições em que o método supera o baseline": B.n_partic_metodo_maior, "Empates": B.n_partic_empate})
TABELAS["b_pareada_exploratoria"] = (
    "(b) Tabela pareada EXPLORATÓRIA (Nadeau-Bengio, n_teste/n_treino = 0,5)",
    "EXPLORATÓRIA: SEM correção de multiplicidade (84 comparações por seleção), partições não independentes. Não é evidência de superioridade.", Tb)

# ----------------------------------------------------------------- (c) parâmetros escolhidos
Q = ler("tabela_parametros_escolhidos.csv", dtype={"valor": str})
assert (Q.n_particoes == N_PART).all()
ok(f"(c) n = {N_PART} partições em todos os {len(Q)} registros de parâmetros")
soma = Q.groupby(CH + ["parametro"]).frequencia.sum()
assert (soma == N_PART).all(), soma[soma != N_PART]
ok(f"(c) a frequência de cada parâmetro escolhido soma {N_PART} em todos os {len(soma)} grupos")
Q2 = (Q.sort_values(["frequencia", "valor"], ascending=[False, True], kind="stable")
        .groupby(CH + ["parametro"], sort=False)
        .apply(lambda d: "; ".join(f"{v} ({f})" for v, f in zip(d.valor, d.frequencia)), include_groups=False)
        .rename("Valores escolhidos (frequência nas 11)").reset_index())
Q2["_s"] = Q2.selecao.map({k: i for i, k in enumerate(SELECAO)})
Q2["_p"] = Q2.prevalencia.map(ORD_PREV); Q2["_mo"] = Q2.modelo.map({k: i for i, k in enumerate(MODELO)})
Q2 = ordenar(Q2.sort_values(["_s", "cenario", "_p", "_mo", "parametro"], kind="stable"))
Q2 = Q2.sort_values("_s", kind="stable").reset_index(drop=True)
Tc = pd.DataFrame({"Seleção": Q2.selecao.map(SELECAO), "Método": Q2.metodo.map(NOME), "Cenário": Q2.cenario,
                   "Prevalência sintética": Q2.prevalencia.map(PREV), "Modelo": Q2.modelo.map(MODELO),
                   "Parâmetro": Q2.parametro, "Valores escolhidos (frequência nas 11)": Q2.iloc[:, 6].values})
TABELAS["c_parametros_escolhidos"] = (
    "(c) Parâmetros escolhidos: frequência de cada valor entre as 11 partições",
    "Descritivo: a escolha é instável (~11 positivos na validação) e não indica o melhor parâmetro.", Tc)

# ----------------------------------------------------------------- (d) KS / JS, com piso de ruído
KJ = ler("fidelidade_ks_js_media_dp.csv"); JS = ler("fidelidade_js_separado_media_dp.csv")
PK = ler("fidelidade_ks_js_piso_media_dp.csv"); PJ = ler("fidelidade_js_separado_piso_media_dp.csv")
CHF = ["metodo", "config", "classe", "pool", "versao"]
assert (KJ.n_particoes == N_PART).all() and (JS.n_particoes == N_PART).all()
ok(f"(d) n = {N_PART} partições em todas as {len(KJ)} + {len(JS)} linhas de fidelidade (KS/JS e JS separado)")
M = KJ.merge(JS, on=CHF, validate="1:1", suffixes=("", "_s"))
assert len(M) == len(KJ) == len(JS)
w = (11 * M.js_dist_cont.map(media_do_texto) + 89 * M.js_dist_cat.map(media_do_texto)) / 100
dif = (w - M.JS_medio_colunas.map(media_do_texto)).abs()
assert dif.max() <= 0.002, M.assign(dif=dif)[dif > 0.002][CHF + ["dif"]]
ok(f"(d) média ponderada do JS (11 contínuas + 89 categóricas) reproduz o JS agregado nas {len(M)} configs (erro máx. {dif.max():.4f} ≤ 0,002)")
MP = PK.merge(PJ, on="classe", suffixes=("", "_s"), validate="1:1")
wp = (11 * MP.js_dist_cont.map(media_do_texto) + 89 * MP.js_dist_cat.map(media_do_texto)) / 100
assert (wp - MP.JS_medio_colunas.map(media_do_texto)).abs().max() <= 0.002
ok("(d) o mesmo vale para a linha de PISO DE RUÍDO de cada classe")


def com_piso(df, piso, colunas_piso, extras):
    """Ordena por classe, pool e método; acrescenta a linha do piso ao fim de cada (classe, pool)."""
    d = df.copy()
    d["_c"] = d.config.map(rot_config)
    out = []
    for (cl, pool), gr in d.groupby(["classe", "pool"], sort=True):
        gr = ordenar(gr, ["_c", "versao"])
        out.append(gr)
        pr = piso[piso.classe == cl].iloc[0]
        linha = {c: "" for c in gr.columns}
        linha.update(metodo=PISO_ROTULO, classe=cl, pool=pool, _c=f"n_real≈{pr.iloc[1]:.0f}, k={int(pr.k)}", versao="-", n_particoes=N_PART,
                     n_sint_medio="-", **{k: pr[v] for k, v in colunas_piso.items()}, **extras)
        out.append(pd.DataFrame([linha]))
    return pd.concat(out, ignore_index=True)


def rotular(d, cols):
    base = pd.DataFrame({"Classe": d.classe, "Pool": d.pool,
                         "Método": d.metodo.map(lambda m: NOME.get(m, m)), "Config (da coluna config)": d._c,
                         "Versão": d.versao.map(lambda v: VERSAO.get(v, v)), "n partições": d.n_particoes,
                         "Linhas sintéticas (média)": d.n_sint_medio})
    for novo, velho in cols.items():
        base[novo] = d[velho]
    return base


KJp = com_piso(KJ, PK, {"KS_medio_colunas": "KS_medio_colunas", "JS_medio_colunas": "JS_medio_colunas",
                        "JS_continuas": "JS_continuas", "JS_categoricas": "JS_categoricas"}, {})
Td1 = rotular(KJp, {"KS (média das 11 contínuas)": "KS_medio_colunas", "JS dist. (100 colunas)": "JS_medio_colunas",
                    "JS dist. contínuas": "JS_continuas", "JS dist. categóricas": "JS_categoricas"})
TABELAS["d1_ks_js_agregado"] = (
    "(d1) KS e JS agregados, com piso de ruído",
    "Referência = treino real da classe. JS = distância (base 2). Piso: classe 0 = metades do treino; classe 1 = bootstrap do treino (otimista); escala não "
    "diretamente comparável aos pools. Pool de 21 linhas (prevalência real da classe 1) é RUIDOSO. Pools com 'pós-processado' = os usados nos classificadores; "
    "ADASYN 'bruto' = versão executada (exceção ao pós-processamento).", Td1)
JSp = com_piso(JS, PJ, {"js_dist_cont": "js_dist_cont", "js_div_cont": "js_div_cont", "js_dist_cat": "js_dist_cat", "js_div_cat": "js_div_cat"}, {})
Td2 = rotular(JSp, {"JS dist. contínuas": "js_dist_cont", "JS div. contínuas": "js_div_cont",
                    "JS dist. categóricas": "js_dist_cat", "JS div. categóricas": "js_div_cat"})
TABELAS["d2_js_separado"] = (
    "(d2) JS separado em contínuas (discretizadas) e categóricas: distância e divergência, com piso de ruído",
    "Divergência = média das distâncias² por coluna (não o quadrado da média). 11 contínuas e 89 categóricas. Em ADASYN 'bruto', as categóricas não "
    "inteiras viram categorias extras: o JS categórico mede em parte o formato do dado.", Td2)

# ----------------------------------------------------------------- (e) ADASYN: executada x pós-processada
E = ler("adasyn_posproc/adasyn_posproc_media_dp.csv")
assert (E.n_particoes == N_PART).all()
ok(f"(e) n = {N_PART} partições nas {len(E)} linhas ADASYN (executada x pós-processada)")
E["_s"] = E.selecao.map({k: i for i, k in enumerate(SELECAO)}); E["_m"] = E.modelo.map({k: i for i, k in enumerate(MODELO)})
E = E.sort_values(["_s", "_m", "versao"], ascending=[True, True, False], kind="stable").reset_index(drop=True)
Te = pd.DataFrame({"Seleção": E.selecao.map(SELECAO), "Modelo": E.modelo.map(MODELO),
                   "Versão do ADASYN": E.versao.str.replace("principal (sem pós-proc.)", "executada (principal, sem pós-processamento)", regex=False)
                                                .str.replace("sensibilidade (com pós-proc.)", "pós-processada (sensibilidade)", regex=False),
                   "n partições": E.n_particoes, "Kappa validação": E.kappa_val, "Kappa teste": E.kappa_teste,
                   "Partições com kappa>0": E.n_kappa_teste_pos, "AUC teste": E.auc_teste, "F1 teste": E.f1_teste,
                   "Sensibilidade teste": E.sens_teste, "Especificidade teste": E.espec_teste, "Dif. kappa val − teste": E.dif_kappa_val_teste})
TABELAS["e_adasyn_sensibilidade"] = (
    "(e) ADASYN (cenário C): versão executada x pós-processada (sensibilidade)",
    "Média ± desvio (ddof=1) nas 11 partições. A executada é a principal; a pós-processada arredonda as categóricas e limita ao intervalo do treino. Sem IC.", Te)

# ----------------------------------------------------------------- (f) DCR e score de momentos
D = ler("diagnostico_dcr_geradores.csv")
D["metodo"] = D.arquivo.str.split("_").str[0]
D["particao"] = D.arquivo.str.extract(r"_p(\d+)_")[0].astype(int)
D["pool"] = D.arquivo.str.split("_").str[-1].map({"50pc": "50%", "real": "real (~2,5%)"})
D["classe_n"] = D.classe.str[1:].astype(int)
assert D.pool.notna().all()
gd = D.groupby(["metodo", "params", "pool", "classe_n"]).agg(
    n=("particao", "nunique"), dcr=("dcr_mediana", ms), dmin=("dcr_min", "min"), cop=("frac_copia", "max"), ref=("ref_real_mediana", ms)).reset_index()
gd = ordenar(gd, ["params", "pool", "classe_n"])
Tf1 = pd.DataFrame({"Método": gd.metodo.map(NOME), "Config (da coluna params)": gd.params.map(rot_config), "Pool (prevalência)": gd.pool,
                    "Classe": gd.classe_n, "n partições": gd.n, "DCR mediana (média ± dp)": gd.dcr,
                    "DCR mínima (menor entre partições)": gd.dmin.map("{:.3f}".format), "Fração de cópias (máx.)": gd.cop.map("{:.3f}".format),
                    "Referência real-real (mediana)": gd.ref})
fora = gd[gd.n != N_PART]
nota_dcr = ("DCR = distância euclidiana ao registro real mais próximo (100 features). Só os geradores com cache têm DCR registrado: ADASYN não tem. "
            "Score de momentos existe apenas para o GReaT (tabela f2); para os demais geradores não foi calculado.")
if len(fora):
    nota_dcr += " ATENÇÃO: grupos com n ≠ 11: " + "; ".join(f"{NOME[a]} {rot_config(b)}, pool {pl}, classe {c} ({n} partições)"
                                                          for a, b, pl, c, n in zip(fora.metodo, fora.params, fora.pool, fora.classe_n, fora.n)) + \
                " (no cache da partição 0 a Cópula não gravou o DCR)."
    print("AVISO (DCR):", nota_dcr[nota_dcr.index("ATENÇÃO"):])
TABELAS["f1_dcr_por_gerador"] = ("(f1) DCR por gerador", nota_dcr, Tf1)

lin = []
for f in sorted(R.glob("great_pools_avaliacao*.json")):
    m = re.search(r"_p(\d+)\.json$", f.name)
    p = int(m.group(1)) if m else 0
    j = json.loads(f.read_text(encoding="utf8"))
    for c in ("0", "1"):
        d, k, x = j["classes"][c]["diagnosticos"], j["classes"][c]["criterios"], j["classes"][c].get("extra", {})
        lin.append({"Partição": p, "Classe": int(c), "Linhas": d["n_amostras"], "Cópias exatas": d["copias_exatas"],
                    "Linhas duplicadas": x.get("linhas_duplicadas_no_pool", ""), "DCR mediana": f"{d['dcr_mediana']:.3f}",
                    "DCR mínima": f"{d['dcr_min']:.3f}", "Referência real-real": f"{d['referencia_real_real_mediana']:.3f}",
                    "Score de momentos (bruto)": f"{d['score_momentos']:.3f}", "Score de momentos (pós-proc.)": f"{d['score_momentos_pos_proc']:.3f}",
                    "Células alteradas pelo pós-proc.": d["celulas_alteradas_pos_proc"], "Total de células": d["total_celulas"],
                    "Critérios finais atendidos": "sim" if j["classes"][c]["aprovado"] else "não"})
Tf2 = pd.DataFrame(lin).sort_values(["Partição", "Classe"]).reset_index(drop=True)
assert Tf2["Partição"].nunique() == N_PART and len(Tf2) == 2 * N_PART
ok(f"(f2) avaliação do GReaT presente nas {N_PART} partições (classes 0 e 1: {len(Tf2)} linhas)")
TABELAS["f2_great_por_particao"] = (
    "(f2) GReaT: avaliação dos pools por partição (DCR e score de momentos)",
    "Critérios finais (fixados em 20/10, valem só para REPORTAR nas partições 1-10): 0 cópias; DCR mediana ≥ metade da referência real-real; score pós-processado ≤ 1,0. "
    "Score de momentos usa as 11 contínuas (|Δ média| + |log dp|). Aprovação não prova boa qualidade.", Tf2)

# ----------------------------------------------------------------- (g) resumo de execução
FONTES = {"MLP (run_5025.py)": (R / "unidades", "hash_script"), "ADASYN pós-processado, MLP (sensibilidade)": (R / "adasyn_posproc" / "unidades", "hash_script"),
          "SVM, C4.5, Deep MLP (classificadores_extra.py)": (R / "unidades_clf_extra", "hash_script_clf")}
un = []
for fonte, (pasta, kh) in FONTES.items():
    for f in sorted(pasta.glob("*.json")):
        j = json.loads(f.read_text(encoding="utf8"))
        un.append({"fonte": fonte, "metodo": j["metodo"], "modelo": j["modelo"], "particao": j["particao"], "hash": j[kh], "tempo_s": j["tempo_s"],
                   "falhas": j.get("n_falhas_gerador", 0), "arquivo": f.name})
U = pd.DataFrame(un)
assert "logistic" not in set(U.modelo)
erros = sorted(p_ for d_ in ("erros", "erros_clf_extra") if (R / d_).is_dir() for p_ in (R / d_).glob("*.txt"))
erros += sorted((R / "adasyn_posproc").glob("*_erro.txt"))
assert (U.groupby("fonte").hash.nunique() == 1).all(), U.groupby("fonte").hash.unique()
hashes = {f: U[U.fonte == f].hash.iloc[0] for f in FONTES}
ok("(g) um único hash de script por fonte: " + "; ".join(f"{f}: {h}" for f, h in hashes.items()))
assert len(erros) == 0 and U.falhas.sum() == 0, [e.name for e in erros]
ok("(g) erros = 0 (nenhum arquivo em erros/ ou erros_clf_extra/ e nenhuma falha de gerador nas unidades)")
assert (U.groupby(["fonte", "metodo"]).particao.nunique() == N_PART).all()
ok(f"(g) todas as unidades cobrem as {N_PART} partições em cada fonte e método")
assert (U.fonte == "MLP (run_5025.py)").sum() == 22 * N_PART and (U.fonte == "SVM, C4.5, Deep MLP (classificadores_extra.py)").sum() == 3 * 22 * N_PART
ok(f"(g) contagem de unidades: MLP {22 * N_PART} (= 22 combinações x 11 partições) e SVM/C4.5/Deep MLP {3 * 22 * N_PART} (= 3 modelos x 22 x 11)")
Tg = (U.groupby(["fonte", "metodo"]).agg(unidades=("arquivo", "size"), particoes=("particao", "nunique"), tempo_h=("tempo_s", lambda s: s.sum() / 3600),
                                          falhas=("falhas", "sum")).reset_index())
Tg = Tg.assign(_f=Tg.fonte.map(list(FONTES).index), _o=Tg.metodo.map(lambda m: ORDEM.index(m) if m in ORDEM else 99)).sort_values(["_f", "_o"])
Tg = pd.DataFrame({"Fonte": Tg.fonte, "Método": Tg.metodo.map(lambda m: "ADASYN pós-processado" if m == "adasyn_pos" else NOME[m]),
                   "Unidades gravadas": Tg.unidades, "Partições": Tg.particoes, "Tempo somado (h)": Tg.tempo_h.map("{:.2f}".format),
                   "Falhas de gerador": Tg.falhas, "Hash do script": Tg.fonte.map(hashes)})
Tg.loc[len(Tg)] = ["TOTAL", "", int(Tg["Unidades gravadas"].sum()), N_PART, f"{U.tempo_s.sum() / 3600:.2f}", int(U.falhas.sum()), f"erros: {len(erros)}"]
TABELAS["g_resumo_execucao"] = (
    "(g) Resumo de execução", "Unidades = (método, cenário, prevalência, modelo, partição). Tempo somado é a soma dos tempos por unidade (CPU/GPU, em sequência).", Tg)

# ----------------------------------------------------------------- exibição e gravação
TABELAS["verificacoes"] = ("Verificações (asserts)", "Todas passaram; se alguma falhasse, a célula pararia com AssertionError antes de gravar os arquivos.",
                           pd.DataFrame({"Verificação": VERIF, "Resultado": "OK"}))


def md_tabela(df):
    c = [str(x) for x in df.columns]
    lin = ["| " + " | ".join(c) + " |", "|" + "---|" * len(c)]
    for r in df.itertuples(index=False):
        lin.append("| " + " | ".join(str(v).replace("|", "\\|").replace("\n", " ") for v in r) + " |")
    return "\n".join(lin)


partes = ["# Tabelas para análise — resultados v3 (protocolo 50/25/25)\n",
          f"Gerado por v3/tabelas_celula.py (última célula de tcc_pipeline.ipynb) a partir dos CSV/JSON de results_v3/. Nenhum número digitado à mão. "
          f"Hashes dos scripts por fonte: {hashes}. Todas as tabelas completas, sem truncar.\n"]
with pd.option_context("display.max_rows", None, "display.max_columns", None, "display.width", 250, "display.max_colwidth", None):
    for aba, (titulo, nota, df) in TABELAS.items():
        print(f"\n===== {titulo}  [{len(df)} linhas] =====\n{nota}\n")
        display(df)
        partes += [f"\n## {titulo}\n", f"_{nota}_\n", md_tabela(df), ""]
(R / "tabelas_para_analise.md").write_text("\n".join(partes), encoding="utf8")
with pd.ExcelWriter(R / "tabelas_para_analise.xlsx", engine="openpyxl") as xw:
    for aba, (titulo, nota, df) in TABELAS.items():
        df.to_excel(xw, sheet_name=aba[:31], index=False)
        ws = xw.sheets[aba[:31]]
        for col in ws.columns:
            ws.column_dimensions[col[0].column_letter].width = min(60, max(10, max(len(str(c.value or "")) for c in col) + 2))
        ws.freeze_panes = "A2"
print("\nGravados:", R / "tabelas_para_analise.md", "e", R / "tabelas_para_analise.xlsx")
print("Linhas por tabela:", {k: len(v[2]) for k, v in TABELAS.items()})
