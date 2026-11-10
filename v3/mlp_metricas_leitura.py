"""Acurácia e precisão do MLP (val e teste) por LEITURA das probabilidades e limiares gravados (nada é refeito).
Confere kappa e acurácia (val e teste) e, no teste, também F1, sensibilidade e especificidade contra os gravados. Única exceção conhecida
(decisão de 29/10, opção 1): copula__C__50pc__mlp__p10, limiar_05, VALIDAÇÃO — as probs foram gravadas com 5 casas e uma arredondou exatamente
para 0,5, alterando 1 previsão em 425; o kappa/acurácia de validação usados são os GRAVADOS e a precisão de validação dessa unidade leva a marca †.
Qualquer outra divergência interrompe. Saída: results_v3/mlp_metricas_leitura.csv"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import json
import numpy as np, pandas as pd
from sklearn.metrics import accuracy_score, cohen_kappa_score, confusion_matrix, f1_score, precision_score, recall_score
import run_5025 as R
EXC = ("copula__C__50pc__mlp__p10", "limiar_05", "val")
X, y, feats = R.carregar(); L = []; n = 0; excecoes = []
for p in range(11):
    tr, va, te = R.particionar(X, y, p)
    for f in sorted(R.UNIDADES.glob(f"*__mlp__p{p}.json")):
        r = json.loads(f.read_text(encoding="utf8"))
        for sel in ("grid_limiar", "limiar_05"):
            s = r[sel]; thr = s["limiar"]; d = dict(chave=f.stem, selecao=sel)
            for nome, yy, pr in (("val", y[va], np.array(s["prob_val"])), ("teste", y[te], np.array(s["prob_teste"]))):
                pred = (pr >= thr).astype(int)
                k, a = cohen_kappa_score(yy, pred), accuracy_score(yy, pred)
                tn, fp, fn, tp = confusion_matrix(yy, pred, labels=[0, 1]).ravel()
                ok = abs(k - s[f"{nome}_kappa"]) < 1e-9 and abs(a - s[f"{nome}_acuracia"]) < 1e-9
                if nome == "teste":
                    ok = ok and abs(f1_score(yy, pred, zero_division=0) - s["teste_f1"]) < 1e-9 \
                        and abs(recall_score(yy, pred, zero_division=0) - s["teste_sensibilidade"]) < 1e-9 \
                        and abs(tn / (tn + fp) - s["teste_especificidade"]) < 1e-9
                d[f"{nome}_precisao"] = precision_score(yy, pred, zero_division=0)
                d[f"{nome}_precisao_marca"] = ""
                if not ok:
                    if (f.stem, sel, nome) != EXC:
                        sys.exit(f"DIVERGE {f.stem} {sel} {nome}")
                    d[f"{nome}_precisao_marca"] = "†"; excecoes.append((f.stem, sel, nome, k, s[f"{nome}_kappa"]))
                n += 1
            L.append(d)
pd.DataFrame(L).to_csv(R.OUT / "mlp_metricas_leitura.csv", index=False)
print("conferências val+teste:", n, "| exceções:", excecoes)
