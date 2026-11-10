"""Valida o ADASYN recomputado: kappa de VALIDAÇÃO do MLP com a configuração já escolhida x valor gravado (só validação, nunca o teste)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from sklearn.metrics import cohen_kappa_score
from sklearn.neural_network import MLPClassifier
import run_5025 as R
X, y, feats = R.carregar(); bad = 0
for p in range(11):
    tr, va, te = R.particionar(X, y, p)
    ger = R.Adasyn(X[tr], y[tr], feats, p)
    r = json.loads((R.UNIDADES / f"adasyn__C__auto__mlp__p{p}.json").read_text(encoding="utf8"))
    for sel in ("grid_limiar", "limiar_05"):
        s = r[sel]
        Xs, ys = ger.gerar(s["gen_params"], "auto")
        Xt, yt = R.treino_do_cenario("C", X[tr], y[tr], Xs, ys)
        cp = s["clf_params"]
        m = MLPClassifier(max_iter=1000, random_state=R.SEED0, early_stopping=True, hidden_layer_sizes=tuple(cp["hidden_layer_sizes"]), alpha=cp["alpha"]).fit(Xt, yt)
        pv = m.predict_proba(X[va])[:, 1]
        k = cohen_kappa_score(y[va], (pv >= s["limiar"]).astype(int))
        dp = float(np.abs(np.round(pv, 5) - np.array(s["prob_val"])).max())
        ok = abs(k - s["val_kappa"]) < 1e-9
        bad += not ok
        print(p, sel, f"kappa_val recalc {k:.6f} gravado {s['val_kappa']:.6f} max|dprob| {dp:.2e}", "OK" if ok else "DIVERGE", flush=True)
print("DIVERGENTES:", bad)
