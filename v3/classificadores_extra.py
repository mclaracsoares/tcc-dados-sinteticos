"""Classificadores oficiais restantes da metodologia (seção 3.7, Tabela 4): SVM, Árvore de Decisão (aproximação do C4.5) e Deep MLP.
O MLP (sklearn) já foi executado por v3/run_5025.py (congelado) e NÃO é refeito. A regressão logística está fora do trabalho.

Mesmo protocolo do run_5025.py: split 50/25/25 (semente 42 + partição), geradores já ajustados (cache_geradores/, great_pools/: NADA é
regerado; ADASYN, que nunca esteve em cache, é recomputado de forma determinística), val e teste reais, grid search por
(parâmetros do gerador x parâmetros do classificador x limiar), maior KAPPA na validação (desempate AUC; depois ordem da grade),
teste usado UMA vez. Duas seleções por unidade: "grid_limiar" (principal) e "limiar_05" (secundária).
Grades e regras: v3/protocolo_classificadores_extra.md (fixadas ANTES de rodar). Saídas em results_v3/unidades_clf_extra/.

Uso: python v3/classificadores_extra.py --modelos svm c45 deepmlp --particoes 0 1 2 ... 10
     python v3/classificadores_extra.py --smoke        (partição 0, copula + real; NÃO calcula teste; grava em _smoke_clf_extra/)
"""
import argparse, hashlib, json, math, os, sys, time, traceback, warnings
from pathlib import Path

os.environ.setdefault("LOKY_MAX_CPU_COUNT", "2")
sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
from sklearn.metrics import (accuracy_score, cohen_kappa_score, confusion_matrix, f1_score, precision_score,
                             recall_score, roc_auc_score)
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

import run_5025 as R          # só importado (hash congelado bfedafaf3df4f522); nada nele é alterado

BASE = R.BASE
PROTO = Path(__file__).resolve().parent / "protocolo_classificadores_extra.md"
HASH_PROTO = hashlib.sha256(PROTO.read_bytes()).hexdigest()[:16] if PROTO.exists() else "sem_protocolo"
HASH_CLF = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:16]
SEED = R.SEED0
MODELOS = ("svm", "c45", "deepmlp")

# limiar do SVM: a grade de probabilidades do MLP transportada pela logit (0,5 -> 0 = predict padrão)
LIM_P = R.LIMIARES
LIM_SVM = [math.log(p / (1 - p)) for p in LIM_P]


# ---------------------------------------------------------------- Deep MLP (PyTorch)
class DeepMLP:
    """Camadas ocultas Linear-BatchNorm-ReLU-Dropout; saída 1 logit; BCE sem pesos de classe (como o MLP sklearn).
    Early stopping pela PERDA (BCE) na validação REAL (nunca o teste); restaura os pesos da melhor época."""
    MAX_EPOCAS, PACIENCIA, BATCH = 200, 15, 128

    def __init__(self, hidden, dropout, lr, wd, Xva, yva):
        self.hidden, self.dropout, self.lr, self.wd, self.Xva, self.yva = hidden, dropout, lr, wd, Xva, yva
        self.epocas_ = None

    def fit(self, X, y):
        import torch, torch.nn as nn
        dev = "cuda"
        assert torch.cuda.is_available(), "GPU indisponível: não rodar o Deep MLP em CPU sem aviso"
        torch.manual_seed(SEED); np.random.seed(SEED)
        cam, d = [], X.shape[1]
        for h in self.hidden:
            cam += [nn.Linear(d, h), nn.BatchNorm1d(h), nn.ReLU(), nn.Dropout(self.dropout)]
            d = h
        net = nn.Sequential(*cam, nn.Linear(d, 1)).to(dev)
        opt = torch.optim.Adam(net.parameters(), lr=self.lr, weight_decay=self.wd)
        lf = nn.BCEWithLogitsLoss()
        Xt = torch.tensor(X, dtype=torch.float32, device=dev); yt = torch.tensor(y, dtype=torch.float32, device=dev)
        Xv = torch.tensor(self.Xva, dtype=torch.float32, device=dev); yv = torch.tensor(self.yva, dtype=torch.float32, device=dev)
        g = torch.Generator(device="cpu"); g.manual_seed(SEED)
        melhor, estado, sem_melhora = float("inf"), None, 0
        for ep in range(self.MAX_EPOCAS):
            net.train()
            perm = torch.randperm(len(Xt), generator=g).to(dev)
            for i in range(0, len(perm), self.BATCH):
                idx = perm[i:i + self.BATCH]
                if len(idx) < 2:                      # BatchNorm exige >= 2 amostras
                    continue
                opt.zero_grad(); lf(net(Xt[idx]).squeeze(1), yt[idx]).backward(); opt.step()
            net.eval()
            with torch.no_grad():
                lv = lf(net(Xv).squeeze(1), yv).item()
            if lv < melhor:
                melhor, sem_melhora = lv, 0
                estado = {k: v.detach().clone() for k, v in net.state_dict().items()}
            else:
                sem_melhora += 1
                if sem_melhora >= self.PACIENCIA:
                    break
        net.load_state_dict(estado); net.eval()
        self.net, self.epocas_, self.melhor_perda_val_ = net, ep + 1, melhor
        return self

    def score(self, X):
        import torch
        with torch.no_grad():
            z = self.net(torch.tensor(X, dtype=torch.float32, device="cuda")).squeeze(1)
        return torch.sigmoid(z).cpu().numpy().astype(float)


# ---------------------------------------------------------------- grades (pré-declaradas)
def grade(modelo, Xva, yva):
    """-> lista de (construtor, params). Construtor() devolve um modelo novo."""
    if modelo == "svm":
        g = [(lambda C=C: SVC(kernel="linear", C=C, cache_size=1000), {"kernel": "linear", "C": C}) for C in (0.1, 1, 10, 100)]
        g += [(lambda C=C, ga=ga: SVC(kernel="rbf", C=C, gamma=ga, cache_size=1000), {"kernel": "rbf", "C": C, "gamma": ga})
              for C in (0.1, 1, 10, 100) for ga in ("scale", 0.01, 0.001)]
        return g
    if modelo == "c45":
        return [(lambda d=d, l=l, a=a: DecisionTreeClassifier(criterion="entropy", max_depth=d, min_samples_leaf=l, ccp_alpha=a,
                                                            random_state=SEED),
                 {"criterion": "entropy", "max_depth": d, "min_samples_leaf": l, "ccp_alpha": a})
                for d in (3, 5, 8, 12, None) for l in (1, 5, 10, 20) for a in (0, 0.001, 0.01)]
    if modelo == "deepmlp":
        return [(lambda h=h, dr=dr, lr=lr, wd=wd: DeepMLP(h, dr, lr, wd, Xva, yva),
                 {"hidden": list(h), "dropout": dr, "lr": lr, "weight_decay": wd})
                for h in ((128, 64, 32), (256, 128, 64)) for dr in (0.2, 0.4) for lr in (1e-3, 1e-4) for wd in (0, 1e-4)]
    raise ValueError(modelo)


def pontuar(modelo, m, X):
    """SVM: decision_function; árvore: predict_proba; Deep MLP: sigmoide da saída."""
    if modelo == "svm":
        return m.decision_function(X)
    if modelo == "c45":
        return m.predict_proba(X)[:, 1]
    return m.score(X)


def limiares(modelo):
    return LIM_SVM if modelo == "svm" else LIM_P


def prever(modelo, s, thr):
    """SVM no limiar 0 usa '>' (= predict padrão); os demais usam '>=' como o run_5025.py."""
    return (s > thr).astype(int) if modelo == "svm" else (s >= thr).astype(int)


def metricas(y, pred, s):
    tn, fp, fn, tp = confusion_matrix(y, pred, labels=[0, 1]).ravel()
    return dict(kappa=cohen_kappa_score(y, pred), auc=roc_auc_score(y, s), f1=f1_score(y, pred, zero_division=0),
                sensibilidade=recall_score(y, pred, zero_division=0), especificidade=tn / (tn + fp),
                acuracia=accuracy_score(y, pred), precisao=precision_score(y, pred, zero_division=0))


# ---------------------------------------------------------------- unidade
def _sel(modelo, cand, yte, Xte, smoke):
    thr = cand["thr"]
    out = dict(gen_params=cand["gen"], clf_params=cand["clf"], limiar=thr,
               **{f"val_{k}": v for k, v in cand["val"].items()})
    if smoke:                                               # smoke test: o teste NÃO é calculado
        return out
    st = pontuar(modelo, cand["modelo"], Xte)
    mt = metricas(yte, prever(modelo, st, thr), st)
    out.update({f"teste_{k}": v for k, v in mt.items()})
    out.update(dif_kappa_val_menos_teste=cand["val"]["kappa"] - mt["kappa"],
               tipo_score="decision_function" if modelo == "svm" else "probabilidade",
               score_val=np.asarray(cand["sv"], dtype=np.float64).tolist(), score_teste=np.asarray(st, dtype=np.float64).tolist())   # float64 completo, sem arredondar
    if modelo == "deepmlp":
        out["epocas_treinadas"] = cand["modelo"].epocas_
    return out


def executar_unidade(modelo, metodo, cen, prev, p, ger, Xtr, ytr, Xva, yva, Xte, yte, smoke=False):
    t0 = time.time()
    gen_grade = ger.grade if cen != "A" else [{}]
    best = {"grid_limiar": None, "limiar_05": None}
    n_cfg = 0
    for gp in gen_grade:
        if cen == "A":
            Xs = ys = None
        else:
            if metodo not in ("real", "adasyn"):
                assert ger._arq(gp, prev).exists(), f"conjunto sintético fora do cache (não regerar): {ger._arq(gp, prev).name}"
            Xs, ys = ger.gerar(gp, prev)
        Xt, yt = R.treino_do_cenario(cen, Xtr, ytr, Xs, ys)
        for ctor, cp in grade(modelo, Xva, yva):
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                m = ctor().fit(Xt, yt)
            sv = pontuar(modelo, m, Xva)
            auc_v = roc_auc_score(yva, sv)
            n_cfg += 1
            for thr in limiares(modelo):                    # primeiro limiar = padrão (0,5 ou 0); '>' estrito preserva a preferência
                pv = prever(modelo, sv, thr)
                kv = cohen_kappa_score(yva, pv)
                cand = None
                for nome_sel in (["grid_limiar", "limiar_05"] if thr == limiares(modelo)[0] else ["grid_limiar"]):
                    b = best[nome_sel]
                    if b is None or (kv, auc_v) > (b["val"]["kappa"], b["val"]["auc"]):
                        if cand is None:
                            cand = dict(modelo=m, thr=thr, gen=gp, clf=cp, sv=sv, val=metricas(yva, pv, sv))
                        best[nome_sel] = cand
    return dict(metodo=metodo, cenario=cen, prevalencia=prev, modelo=modelo, particao=p, seed=SEED + p, seed_classificador=SEED,
                n_configs=n_cfg, n_pos_treino=int(ytr.sum()), n_pos_val=int(yva.sum()), n_pos_teste=int(yte.sum()),
                limiares=limiares(modelo), device="cuda" if modelo == "deepmlp" else "cpu",
                grid_limiar=_sel(modelo, best["grid_limiar"], yte, Xte, smoke),
                limiar_05=_sel(modelo, best["limiar_05"], yte, Xte, smoke),
                versoes=R.VERSOES, hash_script_clf=HASH_CLF, hash_protocolo=HASH_PROTO, hash_run_5025=R.HASH_SCRIPT,
                tempo_s=round(time.time() - t0, 1))


def lista_unidades(metodos, modelos, p):
    for m in metodos:
        cl = R.METODOS[m]
        for cen in cl.cenarios:
            for prev in cl.prevalencias:
                for modelo in modelos:
                    yield m, cen, prev, modelo, p


def painel(un, pnl, total):
    n = len(list(un.glob("*.json")))
    pnl.write_text(f"<html><head><meta charset='utf-8'><meta http-equiv='refresh' content='15'></head><body>"
                   f"<h2>Classificadores extra — {time.strftime('%F %T')}</h2><p>Unidades: {n}/{total}</p></body></html>", encoding="utf8")


def rodar(modelos, metodos, particoes, smoke, barra):
    out = R.OUT / ("_smoke_clf_extra" if smoke else "unidades_clf_extra")
    err = R.OUT / ("_smoke_clf_extra" if smoke else "erros_clf_extra")
    for d in (out, err, R.LOGS):
        d.mkdir(parents=True, exist_ok=True)
    log = open(R.LOGS / ("smoke_clf_extra.log" if smoke else "execucao_clf_extra.log"), "a", encoding="utf8")
    X, y, feats = R.carregar()
    for p in particoes:
        tr, va, te = R.particionar(X, y, p)
        Xtr, ytr, Xva, yva, Xte, yte = X[tr], y[tr], X[va], y[va], X[te], y[te]
        gers = {}
        for (m, cen, prev, modelo, _) in lista_unidades(metodos, modelos, p):
            f = out / f"{m}__{cen}__{prev.replace('%', 'pc')}__{modelo}__p{p}.json"
            if f.exists():
                barra and barra.update(1); continue
            gers.setdefault(m, R.METODOS[m](Xtr, ytr, feats, p))
            try:
                r = executar_unidade(modelo, m, cen, prev, p, gers[m], Xtr, ytr, Xva, yva, Xte, yte, smoke)
                f.with_suffix(".tmp").write_text(json.dumps(r, ensure_ascii=False), encoding="utf8")
                f.with_suffix(".tmp").replace(f)
                (err / (f.stem + ".txt")).unlink(missing_ok=True)
                g, l5 = r["grid_limiar"], r["limiar_05"]
                msg = (f"OK  {f.stem} {r['tempo_s']}s ({r['n_configs']} cfg) | {R.memoria_livre()} | grid: thr={g['limiar']:.3f} "
                       f"val_k={g['val_kappa']:.3f} | thr padrão: val_k={l5['val_kappa']:.3f}")
            except Exception:
                msg = f"ERRO {f.stem} | {R.memoria_livre()}\n{traceback.format_exc()}"
                (err / (f.stem + ".txt")).write_text(msg, encoding="utf8")
            log.write(time.strftime("%F %T ") + msg + "\n"); log.flush()
            (barra.write if barra else print)(msg.splitlines()[0])
            barra and barra.update(1)
            if not smoke:
                painel(out, R.BASE / "painel_clf_extra.html", len(MODELOS) * 22 * 11)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelos", nargs="+", default=list(MODELOS), choices=MODELOS)
    ap.add_argument("--metodos", nargs="+", default=["real", "adasyn", "copula", "vae", "gan", "privbayes", "great"])
    ap.add_argument("--particoes", nargs="+", type=int, default=[0])
    ap.add_argument("--smoke", action="store_true")
    a = ap.parse_args()
    if a.smoke:
        a.metodos, a.particoes = ["real", "copula"], [0]
    from tqdm import tqdm
    n = sum(1 for p in a.particoes for _ in lista_unidades(a.metodos, a.modelos, p))
    t0 = time.time()
    with tqdm(total=n, unit="unid", dynamic_ncols=True) as barra:
        rodar(a.modelos, a.metodos, a.particoes, a.smoke, barra)
    print(f"concluído em {time.time() - t0:.0f}s")
