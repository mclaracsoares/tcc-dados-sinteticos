"""Matrizes de confusão EXATAS do TESTE (seleção grid_limiar), por LEITURA dos escores de teste e do limiar gravados (nada é retreinado).
Regra de decisão: score >= limiar (MLP, C4.5, Deep MLP); SVM: score > limiar. y_teste vem de particionar() (determinístico).
Confere sensibilidade, especificidade, acurácia (e kappa) recalculadas contra as gravadas nos JSONs E contra tabela_por_particao.csv;
qualquer divergência INTERROMPE. Avisa onde algum escore de teste é igual ao limiar (empate de fronteira).
Saídas (novas): results_v3/matrizes_confusao_por_particao.csv, matrizes_confusao.csv, matrizes_confusao.md"""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np, pandas as pd
from sklearn.metrics import cohen_kappa_score
import run_5025 as R

OUT = R.BASE / "results_v3"
for n in ("matrizes_confusao_por_particao.csv", "matrizes_confusao.csv", "matrizes_confusao.md"):
    assert not (OUT / n).exists(), f"{n} já existe (não sobrescrever)"
TOL = 1e-9
X, y, feats = R.carregar()
tp_ref = pd.read_csv(OUT / "tabela_por_particao.csv")
tp_ref = tp_ref[tp_ref.selecao == "grid_limiar"].set_index(["metodo", "cenario", "prevalencia", "modelo", "particao"])
fontes = {"mlp": R.UNIDADES, "svm": OUT / "unidades_clf_extra", "c45": OUT / "unidades_clf_extra", "deepmlp": OUT / "unidades_clf_extra"}
campo = {"mlp": "prob_teste"}
L, empates = [], []
for p in range(11):
    te = R.particionar(X, y, p)[2]; yt = y[te]
    assert len(yt) == 425 and yt.sum() in (10, 11), (p, len(yt), yt.sum())
    for modelo, pasta in fontes.items():
        for f in sorted(pasta.glob(f"*__{modelo}__p{p}.json")):
            r = json.loads(f.read_text(encoding="utf8")); s = r["grid_limiar"]
            assert r["n_pos_teste"] == yt.sum(), f.stem
            sc = np.array(s[campo.get(modelo, "score_teste")]); thr = s["limiar"]
            pred = (sc > thr) if modelo == "svm" else (sc >= thr)
            pred = pred.astype(int)
            tp = int(((pred == 1) & (yt == 1)).sum()); fn = int(((pred == 0) & (yt == 1)).sum())
            fp = int(((pred == 1) & (yt == 0)).sum()); tn = int(((pred == 0) & (yt == 0)).sum())
            sens, esp, acc = tp / (tp + fn), tn / (tn + fp), (tp + tn) / len(yt)
            k = cohen_kappa_score(yt, pred)
            ref = tp_ref.loc[(r["metodo"], r["cenario"], r["prevalencia"], modelo, p)]
            for nome, v in (("sens", sens), ("esp", esp), ("acc", acc), ("kappa", k)):
                col = {"sens": "teste_sensibilidade", "esp": "teste_especificidade", "acc": "teste_acuracia", "kappa": "teste_kappa"}[nome]
                for rotulo, g in (("JSON", s[col]), ("tabela_por_particao", ref[col])):
                    if abs(v - g) > TOL:
                        sys.exit(f"DIVERGE {f.stem} {nome}: recalculado {v!r} x {rotulo} {g!r}")
            n_eq = int((sc == thr).sum())
            if n_eq:
                empates.append((f.stem, thr, n_eq))
            L.append(dict(metodo=r["metodo"], cenario=r["cenario"], prevalencia=r["prevalencia"], modelo=modelo, particao=p,
                          limiar=thr, TP=tp, FN=fn, FP=fp, TN=tn, n_pos_teste=tp + fn, n_neg_teste=fp + tn, n_escores_iguais_ao_limiar=n_eq))
d = pd.DataFrame(L)
assert len(d) == 968, len(d)
d.to_csv(OUT / "matrizes_confusao_por_particao.csv", index=False)
ch = ["metodo", "cenario", "prevalencia", "modelo"]
ordem = pd.read_csv(OUT / "tabela_final11_media_dp.csv")
ordem = ordem[ordem.selecao == "grid_limiar"][ch].reset_index(drop=True)
g = d.groupby(ch, sort=False)
S = g[["TP", "FN", "FP", "TN"]].sum().add_suffix("_soma")
M = g[["TP", "FN", "FP", "TN"]].mean().round(2).add_suffix("_media")
A = pd.concat([S, M], axis=1).reset_index()
A.insert(4, "n_particoes", g.size().values)
A["sens_agregada"] = (A.TP_soma / (A.TP_soma + A.FN_soma)).round(4)
A["esp_agregada"] = (A.TN_soma / (A.TN_soma + A.FP_soma)).round(4)
A["acc_agregada"] = ((A.TP_soma + A.TN_soma) / A[["TP_soma", "FN_soma", "FP_soma", "TN_soma"]].sum(axis=1)).round(4)
A = ordem.merge(A, on=ch, how="left"); assert len(A) == 88 and A.n_particoes.eq(11).all()
A.to_csv(OUT / "matrizes_confusao.csv", index=False)
cab = "| " + " | ".join(["método", "cen.", "prev.", "modelo", "TP", "FN", "FP", "TN", "TP̄", "FN̄", "FP̄", "TN̄", "sens.", "esp.", "acur."]) + " |\n|" + "---|" * 15 + "\n"
md = ["# Matrizes de confusão do TESTE (seleção principal: grade de limiar), 11 partições\n",
      "Contagens exatas recalculadas a partir dos escores de teste e do limiar escolhido na validação, gravados (nada retreinado). "
      "Soma = 11 partições (11 × 425 = 4.675 casos); X̄ = média por partição. Sens./esp./acur. aqui são AGREGADAS (a partir das somas), "
      "portanto diferem da média das taxas por partição de tabela_final11.md. Positivos de teste por partição: 10 ou 11 (soma = "
      f"{int(A.TP_soma[0] + A.FN_soma[0])}). Por partição: matrizes_confusao_por_particao.csv. Sem ranking (~10 positivos por teste).\n"]
for _, r in A.iterrows():
    pass
linhas = [f"| {r.metodo} | {r.cenario} | {r.prevalencia} | {r.modelo} | {r.TP_soma} | {r.FN_soma} | {r.FP_soma} | {r.TN_soma} | "
          f"{r.TP_media:.2f} | {r.FN_media:.2f} | {r.FP_media:.2f} | {r.TN_media:.2f} | {r.sens_agregada:.3f} | {r.esp_agregada:.3f} | {r.acc_agregada:.3f} |" for r in A.itertuples()]
md.append(cab + "\n".join(linhas) + "\n")
if empates:
    md.append("\n## Avisos: escores de teste iguais ao limiar\n\n" + "\n".join(f"- {a}: limiar {b}, {c} caso(s)" for a, b, c in empates) + "\n")
else:
    md.append("\n## Avisos: escores de teste iguais ao limiar\n\nNenhum escore de teste é igual ao limiar escolhido em nenhuma das 968 unidades.\n")
(OUT / "matrizes_confusao.md").write_text("".join(md), encoding="utf8")
print("OK: 968 unidades conferidas (sens, esp, acc, kappa contra JSON e tabela_por_particao); 88 linhas agregadas")
print("empates escore==limiar:", len(empates)); [print(" ", e) for e in empates[:40]]
