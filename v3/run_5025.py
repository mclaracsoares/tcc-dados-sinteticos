"""Protocolo 50/25/25 (pedido do orientador, reunião de 18/10) para JELUD_TAH.

Split estratificado 50% treino / 25% validação / 25% teste (val e teste SEMPRE reais).
Cada unidade = (método, cenário, prevalência, modelo, partição):
  1. grid search sobre (parâmetros do gerador x parâmetros do classificador x limiar);
  2. cada configuração é treinada no treino (real, sintético ou ambos) e avaliada na VALIDAÇÃO real;
  3. escolhe-se o maior KAPPA na validação (desempate: AUC; depois o maior limiar);
  4. a configuração escolhida é avaliada UMA vez no teste.
Cada unidade grava DUAS seleções, para reportar sem rodar de novo:
  - "grid_limiar": limiar escolhido numa grade fixa;
  - "limiar_05"  : limiar fixo em 0,5.
Também grava as probabilidades previstas de validação e teste de cada seleção.
Gerador ajustado só no treino. Cada unidade é gravada ao concluir; reiniciar pula as feitas.

Uso: python v3/run_5025.py --metodos real adasyn copula --particoes 0
     python v3/run_5025.py --metodos copula --particoes 0 1 2 3 4 5 6 7 8 9 10 --jobs 4
     python v3/run_5025.py --cronometrar ...   (roda sem gravar)
"""
import argparse, hashlib, json, os, time, traceback, warnings
from pathlib import Path

os.environ.setdefault("LOKY_MAX_CPU_COUNT", "2")      # evita esgotar a memória virtual no Windows

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from sklearn.base import clone
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, cohen_kappa_score, confusion_matrix,
                             f1_score, recall_score, roc_auc_score)
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

BASE = Path(__file__).resolve().parent.parent
_PADRAO = "V3_OUT" not in os.environ          # V3_OUT só para testes (ex.: smoke test da retomada)
OUT = BASE / "results_v3" if _PADRAO else Path(os.environ["V3_OUT"])
UNIDADES = OUT / "unidades"
CACHE = OUT / "cache_geradores"
ERROS = OUT / "erros"
LOGS = BASE / "logs" if _PADRAO else OUT / "logs"
PAINEL = BASE / "painel.html" if _PADRAO else OUT / "painel.html"
ALVO = "JELUD_TAH"
SEED0 = 42
PERDAS = OUT / "perdas"

def memoria_livre():
    """RAM livre, memória virtual (arquivo de paginação) livre e VRAM livre, em MB, para o log."""
    import sys, ctypes
    class MS(ctypes.Structure):
        _fields_ = [("l", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [(n, ctypes.c_ulonglong) for n in
                    ("tf", "af", "tp", "ap", "tv", "av", "ae")]
    m = MS(); m.l = ctypes.sizeof(MS)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    txt = f"RAM livre {m.af // 2**20} MB | virtual livre {m.ap // 2**20} MB"
    if "torch" in sys.modules and sys.modules["torch"].cuda.is_available():
        txt += f" | VRAM livre {sys.modules['torch'].cuda.mem_get_info()[0] // 2**20} MB"
    return txt

def _versoes():
    import sys, importlib.metadata as im
    v = {"python": sys.version.split()[0]}
    for pk in ("sdv", "rdt", "ctgan", "torch", "scikit-learn", "imbalanced-learn", "numpy", "pandas",
               "be-great", "DataSynthesizer"):
        try: v[pk] = im.version(pk)
        except Exception: pass
    return v
VERSOES = _versoes()
HASH_SCRIPT = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:16]
LIMIARES = [0.5, 0.4, 0.3, 0.2, 0.1, 0.05]          # grade FIXA; 0,5 primeiro (preferido em empate)
CONTINUAS = ["AGE", "S_AD_KBRIG", "D_AD_KBRIG", "S_AD_ORIT", "D_AD_ORIT", "K_BLOOD",
             "Na_BLOOD", "ALT_BLOOD", "AST_BLOOD", "KFK_BLOOD", "L_BLOOD", "ROE"]
# hiperparâmetros fixos dos geradores neurais por classe (piloto fold 0, sem usar teste)
NEURAL = {0: dict(batch_size=500, epochs=300), 1: dict(batch_size=20, epochs=500)}

# ---------------------------------------------------------------- dados / partição
def carregar():
    df = pd.read_csv(BASE / "data" / "base_tratada_normalizada.csv")
    feats = list(df.columns[1:-12])
    assert len(feats) == 100, len(feats)
    return df[feats].values, df[ALVO].astype(int).values, feats

def particionar(X, y, p):
    """50/25/25 estratificado; semente 42 + partição."""
    s = SEED0 + p
    i = np.arange(len(y))
    tr, rest = train_test_split(i, test_size=0.5, stratify=y, random_state=s)
    va, te = train_test_split(rest, test_size=0.5, stratify=y[rest], random_state=s)
    return tr, va, te

# ---------------------------------------------------------------- classificadores
def grades_clf():
    log = [("logistic", LogisticRegression(max_iter=3000, random_state=SEED0, C=c), {"C": c})
           for c in [0.001, 0.01, 0.1, 1, 10, 100]]
    mlp = [("mlp", MLPClassifier(max_iter=1000, random_state=SEED0, early_stopping=True,
                                 hidden_layer_sizes=h, alpha=a),
            {"hidden_layer_sizes": list(h), "alpha": a})
           for h in [(32,), (64,), (64, 32)] for a in [1e-4, 1e-3, 1e-2]]
    return {"logistic": log, "mlp": mlp}

def metricas(y, pred, prob):
    tn, fp, fn, tp = confusion_matrix(y, pred, labels=[0, 1]).ravel()
    return dict(kappa=cohen_kappa_score(y, pred), auc=roc_auc_score(y, prob),
                f1=f1_score(y, pred, zero_division=0), sensibilidade=recall_score(y, pred, zero_division=0),
                especificidade=tn / (tn + fp), acuracia=accuracy_score(y, pred))

# ---------------------------------------------------------------- geradores
def pos_proc(amostra, X_tr, feats):
    """Mesmo pós-processamento da seção 4.5: arredonda categóricas e limita ao intervalo do treino."""
    for j, c in enumerate(feats):
        lo, hi = X_tr[:, j].min(), X_tr[:, j].max()
        if c not in CONTINUAS:
            amostra[c] = amostra[c].round()
        amostra[c] = amostra[c].clip(lo, hi)
    return amostra[feats].values

def dcr(Xs, Xr):
    """Distância ao registro real mais próximo (euclidiana) de cada linha sintética; referência = vizinho
    mais próximo entre os próprios reais (leave-one-out). Diagnóstico de memorização."""
    from scipy.spatial.distance import cdist
    d = cdist(Xs, Xr).min(axis=1)
    dr = cdist(Xr, Xr); np.fill_diagonal(dr, np.inf); dr = dr.min(axis=1)
    return dict(dcr_mediana=float(np.median(d)), dcr_min=float(d.min()), frac_copia=float((d < 1e-6).mean()),
                ref_real_mediana=float(np.median(dr)), n_sint=int(len(Xs)))

class Gerador:
    """Base: ajusta (por classe) só no treino e amostra para as duas prevalências.
    As amostras ficam em disco (cache_geradores/), então reiniciar não reajusta o gerador."""
    nome = ""
    cenarios = ("B", "C")
    prevalencias = ("real", "50%")
    grade = [{}]
    device = "cpu"

    def __init__(self, Xtr, ytr, feats, p):
        self.Xtr, self.ytr, self.feats, self.p = Xtr, ytr, feats, p
        self.df = pd.DataFrame(Xtr, columns=feats)
        self.modelos = {}

    def _arq(self, params, prev):
        h = hashlib.md5(json.dumps(params, sort_keys=True).encode()).hexdigest()[:8]
        return CACHE / f"{self.nome}_p{self.p}_{h}_{prev.replace('%', 'pc')}.npz"

    def n_amostras(self, classe, prev):
        n_neg = int((self.ytr == 0).sum())
        return n_neg if prev == "50%" else int((self.ytr == classe).sum())

    def ajustar(self, params):          # -> {classe: modelo}
        raise NotImplementedError

    def amostrar(self, mod, classe, n, semente):   # -> DataFrame com self.feats
        raise NotImplementedError

    def gerar(self, params, prev):
        arq = self._arq(params, prev)
        if arq.exists():
            z = np.load(arq)
            return z["X"], z["y"]
        k = json.dumps(params, sort_keys=True)
        if k not in self.modelos:
            self.modelos[k] = self.ajustar(params)
        Xs, ys = [], []
        for classe in (0, 1):
            n = self.n_amostras(classe, prev)
            a = self.amostrar(self.modelos[k][classe], classe, n, SEED0 + self.p + classe)
            Xs.append(pos_proc(a, self.Xtr, self.feats)); ys.append(np.full(n, classe))
        X, y = np.vstack(Xs), np.concatenate(ys)
        CACHE.mkdir(parents=True, exist_ok=True)
        diag = {f"c{c}": dcr(X[y == c], self.Xtr[self.ytr == c]) for c in (0, 1)}
        np.savez_compressed(arq, X=X, y=y, diag=json.dumps(diag), params=k_json(params))
        return X, y

    def _meta(self, Xc):
        from sdv.metadata import SingleTableMetadata
        meta = SingleTableMetadata(); meta.detect_from_dataframe(Xc)
        for c in self.feats:
            meta.update_column(c, sdtype="numerical")
        return meta

    def _classe(self, classe):
        return self.df[self.ytr == classe].reset_index(drop=True)

class Copula(Gerador):
    nome = "copula"
    grade = [{"distribuicao": d} for d in ("truncnorm", "norm")]

    def ajustar(self, params):
        from sdv.single_table import GaussianCopulaSynthesizer
        mods = {}
        for classe in (0, 1):
            Xc = self._classe(classe)
            s = GaussianCopulaSynthesizer(self._meta(Xc), default_distribution=params["distribuicao"])
            np.random.seed(SEED0 + self.p + classe)
            with warnings.catch_warnings():
                warnings.simplefilter("ignore"); s.fit(Xc)
            mods[classe] = s
        return mods

    def amostrar(self, mod, classe, n, semente):
        np.random.seed(semente)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore"); return mod.sample(num_rows=n)

class _Neural(Gerador):
    device = "cuda"
    classe_sdv = None

    def _extra(self, params):
        return {}

    def ajustar(self, params):
        import contextlib, io, torch
        assert torch.cuda.is_available(), "GPU indisponível: não rodar em CPU sem aviso"
        import sdv.single_table as st
        cls = getattr(st, self.classe_sdv)
        mods = {}
        for classe in (0, 1):
            Xc = self._classe(classe)
            torch.manual_seed(SEED0 + self.p + classe); np.random.seed(SEED0 + self.p + classe)
            s = cls(self._meta(Xc), cuda=True, verbose=False, **NEURAL[classe], **self._extra(params))
            with warnings.catch_warnings(), contextlib.redirect_stdout(io.StringIO()):
                warnings.simplefilter("ignore"); s.fit(Xc)
            mods[classe] = s
            try:
                PERDAS.mkdir(parents=True, exist_ok=True)
                h = hashlib.md5(json.dumps(params, sort_keys=True).encode()).hexdigest()[:8]
                s.get_loss_values().to_csv(PERDAS / f"{self.nome}_p{self.p}_{h}_classe{classe}.csv", index=False)
            except Exception:
                pass
        return mods

    def amostrar(self, mod, classe, n, semente):
        import torch
        torch.manual_seed(semente); np.random.seed(semente)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore"); return mod.sample(num_rows=n)

class VAE(_Neural):
    nome = "vae"
    classe_sdv = "TVAESynthesizer"
    grade = [{"embedding_dim": e} for e in (64, 128)]

    def _extra(self, params):
        return dict(embedding_dim=params["embedding_dim"])

class GAN(_Neural):
    nome = "gan"
    classe_sdv = "CTGANSynthesizer"
    grade = [{"discriminator_steps": d} for d in (1, 5)]

    def _extra(self, params):
        return dict(discriminator_steps=params["discriminator_steps"], pac=10)

class Adasyn(Gerador):
    nome = "adasyn"
    cenarios = ("C",)
    prevalencias = ("auto",)
    grade = [{"n_neighbors": k, "sampling_strategy": s} for k in (3, 5, 7) for s in (0.5, "auto")]

    def gerar(self, params, prev):
        from imblearn.over_sampling import ADASYN
        ad = ADASYN(random_state=SEED0 + self.p, **params)
        Xr, yr = ad.fit_resample(self.Xtr, self.ytr)
        return Xr[len(self.ytr):], yr[len(self.ytr):]     # só os sintéticos (todos positivos)

class Real(Gerador):
    nome = "real"
    cenarios = ("A",)
    prevalencias = ("-",)

METODOS = {"real": Real, "adasyn": Adasyn, "copula": Copula, "vae": VAE, "gan": GAN}
try:                                         # PrivBayes e GReaT: registrados em v3/geradores_extra.py
    from geradores_extra import registrar
    registrar(METODOS, Gerador, _Neural, SEED0, NEURAL, OUT, CONTINUAS)
except ImportError:
    pass

# ---------------------------------------------------------------- unidade
def k_json(params):
    return json.dumps(params, sort_keys=True)

def chave(metodo, cen, prev, modelo, p):
    return f"{metodo}__{cen}__{prev.replace('%', 'pc')}__{modelo}__p{p}"

def treino_do_cenario(cen, Xtr, ytr, Xs, ys):
    if cen == "A":
        return Xtr, ytr
    if cen == "B":
        return Xs, ys
    return np.vstack([Xtr, Xs]), np.concatenate([ytr, ys])

def _sel(cand, yte, Xte):
    """Avalia a seleção no teste (uma vez) e empacota params, métricas e probabilidades."""
    m, thr = cand["modelo"], cand["thr"]
    pt = m.predict_proba(Xte)[:, 1]
    mt = metricas(yte, (pt >= thr).astype(int), pt)
    return dict(gen_params=cand["gen"], clf_params=cand["clf"], limiar=thr,
                **{f"val_{k}": v for k, v in cand["val"].items()},
                **{f"teste_{k}": v for k, v in mt.items()},
                dif_kappa_val_menos_teste=cand["val"]["kappa"] - mt["kappa"],
                prob_val=np.round(cand["pv"], 5).tolist(), prob_teste=np.round(pt, 5).tolist())

def executar_unidade(metodo, cen, prev, modelo, p, ger, Xtr, ytr, Xva, yva, Xte, yte):
    t0 = time.time()
    clfs = grades_clf()[modelo]
    gen_grade = ger.grade if cen != "A" else [{}]
    best = {"grid_limiar": None, "limiar_05": None}
    n_cfg, falhas = 0, 0
    for gp in gen_grade:
        if cen == "A":
            Xs = ys = None
        else:
            try:
                Xs, ys = ger.gerar(gp, prev)
            except Exception:
                falhas += 1
                (ERROS).mkdir(parents=True, exist_ok=True)
                (ERROS / f"{chave(metodo, cen, prev, modelo, p)}__gerador.txt").write_text(
                    json.dumps(gp) + "\n" + traceback.format_exc(), encoding="utf8")
                continue
        Xt, yt = treino_do_cenario(cen, Xtr, ytr, Xs, ys)
        for _, clf, cp in clfs:
            m = clone(clf).fit(Xt, yt)
            pv = m.predict_proba(Xva)[:, 1]
            auc_v = roc_auc_score(yva, pv)
            n_cfg += 1
            for thr in LIMIARES:                     # 0,5 primeiro: estrito '>' preserva a preferência
                kv = cohen_kappa_score(yva, (pv >= thr).astype(int))
                cand = None
                for nome_sel in (["grid_limiar", "limiar_05"] if thr == 0.5 else ["grid_limiar"]):
                    b = best[nome_sel]
                    if b is None or (kv, auc_v) > (b["val"]["kappa"], b["val"]["auc"]):
                        if cand is None:
                            cand = dict(modelo=m, thr=thr, gen=gp, clf=cp, pv=pv,
                                        val=metricas(yva, (pv >= thr).astype(int), pv))
                        best[nome_sel] = cand
    if best["grid_limiar"] is None:
        raise RuntimeError("nenhuma configuração válida")
    return dict(metodo=metodo, cenario=cen, prevalencia=prev, modelo=modelo, particao=p,
                seed=SEED0 + p, n_configs=n_cfg, n_falhas_gerador=falhas,
                n_pos_treino=int(ytr.sum()), n_pos_val=int(yva.sum()), n_pos_teste=int(yte.sum()),
                limiares=LIMIARES, device=ger.device,
                grid_limiar=_sel(best["grid_limiar"], yte, Xte),
                limiar_05=_sel(best["limiar_05"], yte, Xte),
                versoes=VERSOES, hash_script=HASH_SCRIPT,
                tempo_s=round(time.time() - t0, 1))

def lista_unidades(metodos, p):
    for m in metodos:
        cl = METODOS[m]
        for cen in cl.cenarios:
            for prev in cl.prevalencias:
                for modelo in ("logistic", "mlp"):
                    yield m, cen, prev, modelo, p

# ---------------------------------------------------------------- painel / log
def painel():
    feitas = [json.loads(f.read_text(encoding="utf8")) for f in UNIDADES.glob("*.json")]
    erros = sorted(f.stem for f in ERROS.glob("*.txt")) if ERROS.exists() else []
    por = {}
    for r in feitas:
        d = por.setdefault(r["metodo"], [0, 0.0])
        d[0] += 1; d[1] += r["tempo_s"]
    plano = json.loads((OUT / "plano.json").read_text()) if (OUT / "plano.json").exists() else {}
    linhas, eta = [], 0.0
    for m, total in plano.items():
        n, t = por.get(m, [0, 0.0])
        medio = t / n if n else None
        rest = total - n
        if medio is not None:
            eta += rest * medio
        linhas.append(f"<tr><td>{m}</td><td>{n}/{total}</td><td>{'' if medio is None else f'{medio:.0f} s'}</td></tr>")
    ult = sorted(UNIDADES.glob("*.json"), key=lambda f: f.stat().st_mtime)[-8:]
    html = (f"<html><head><meta charset='utf-8'><meta http-equiv='refresh' content='15'>"
            f"<title>Painel 50/25/25</title></head><body style='font-family:sans-serif'>"
            f"<h2>Execução 50/25/25 — {time.strftime('%F %T')}</h2>"
            f"<p>Unidades concluídas: {len(feitas)} | erros: {len(erros)} | ETA aprox. (sequencial): {eta/3600:.1f} h</p>"
            f"<table border=1 cellpadding=4><tr><th>método</th><th>feitas</th><th>tempo médio/unidade</th></tr>"
            f"{''.join(linhas)}</table><h3>Últimas</h3><ul>{''.join(f'<li>{f.stem}</li>' for f in ult)}</ul>"
            f"<h3>Erros</h3><ul>{''.join(f'<li>{e}</li>' for e in erros)}</ul></body></html>")
    PAINEL.write_text(html, encoding="utf8")

def rodar_particao(p, metodos, cronometrar, barra):
    X, y, feats = carregar()
    tr, va, te = particionar(X, y, p)
    Xtr, ytr, Xva, yva, Xte, yte = X[tr], y[tr], X[va], y[va], X[te], y[te]
    for d in (LOGS, UNIDADES, CACHE, ERROS):
        d.mkdir(parents=True, exist_ok=True)
    log = open(LOGS / "execucao.log", "a", encoding="utf8")
    geradores = {}
    for (m, cen, prev, modelo, _) in [u for mm in metodos for u in lista_unidades([mm], p)]:
        f = UNIDADES / (chave(m, cen, prev, modelo, p) + ".json")
        if f.exists() and not cronometrar:
            if barra: barra.update(1)
            continue
        if m not in geradores:
            geradores[m] = METODOS[m](Xtr, ytr, feats, p)
        try:
            r = executar_unidade(m, cen, prev, modelo, p, geradores[m], Xtr, ytr, Xva, yva, Xte, yte)
            if not cronometrar:
                f.with_suffix(".tmp").write_text(json.dumps(r, ensure_ascii=False), encoding="utf8")
                f.with_suffix(".tmp").replace(f)        # gravação atômica: Ctrl+C não deixa JSON pela metade
            g, l5 = r["grid_limiar"], r["limiar_05"]
            for e in ERROS.glob(f.stem + "*.txt"):         # unidade refeita com sucesso: remove o erro antigo
                e.unlink()
            msg = (f"OK  {f.stem} {r['tempo_s']}s | {memoria_livre()} | grid: thr={g['limiar']} val_k={g['val_kappa']:.3f} "
                   f"teste_k={g['teste_kappa']:.3f} | thr0,5: val_k={l5['val_kappa']:.3f} teste_k={l5['teste_kappa']:.3f}")
        except Exception:
            msg = f"ERRO {f.stem} | {memoria_livre()}\n{traceback.format_exc()}"
            ERROS.mkdir(parents=True, exist_ok=True)
            (ERROS / f"{f.stem}.txt").write_text(msg, encoding="utf8")
        log.write(time.strftime("%F %T ") + msg + "\n"); log.flush()
        if barra:
            barra.write(msg.splitlines()[0]); barra.update(1)
        else:
            print(msg.splitlines()[0], flush=True)
        if not cronometrar:
            painel()

def consolidar():
    """Uma linha por unidade e por seleção (sem as probabilidades)."""
    linhas = []
    for f in sorted(UNIDADES.glob("*.json")):
        r = json.loads(f.read_text(encoding="utf8"))
        for sel in ("grid_limiar", "limiar_05"):
            s = {k: v for k, v in r[sel].items() if not k.startswith("prob_")}
            base = {k: v for k, v in r.items() if k not in ("grid_limiar", "limiar_05", "limiares")}
            linhas.append({"selecao": sel, **base, **{k: (json.dumps(v) if isinstance(v, (dict, list)) else v)
                                                      for k, v in s.items()}})
    diag = []
    for f in sorted(CACHE.glob("*.npz")) if CACHE.exists() else []:
        z = np.load(f)
        if "diag" in z.files:
            for c, v in json.loads(str(z["diag"])).items():
                diag.append(dict(arquivo=f.stem, classe=c, params=str(z["params"]), **v))
    if diag:
        pd.DataFrame(diag).to_csv(OUT / "diagnostico_dcr_geradores.csv", index=False)
    if linhas:
        pd.DataFrame(linhas).to_csv(OUT / "resultados_50_25_25_v3.csv", index=False)
    return len(linhas) // 2

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--metodos", nargs="+", default=["real", "adasyn", "copula"])
    ap.add_argument("--particoes", nargs="+", type=int, default=[0],
                    help="0 = partição principal; 1..10 = sensibilidade ao sorteio (semente 42+p)")
    ap.add_argument("--jobs", type=int, default=1, help="partições em paralelo (só CPU; geradores neurais usam 1)")
    ap.add_argument("--cronometrar", action="store_true", help="roda sem gravar unidades, só mede tempo")
    a = ap.parse_args()
    for m in a.metodos:
        assert m in METODOS, f"método desconhecido/indisponível: {m}"
    OUT.mkdir(exist_ok=True)
    pl = OUT / "plano.json"          # mescla: execuções simultâneas (GPU e CPU) não apagam o plano da outra
    plano = json.loads(pl.read_text()) if pl.exists() else {}
    plano.update({m: sum(1 for _ in lista_unidades([m], 0)) * len(a.particoes) for m in a.metodos})
    pl.write_text(json.dumps(plano))
    t0 = time.time()
    if a.jobs > 1:
        Parallel(n_jobs=a.jobs)(delayed(rodar_particao)(p, a.metodos, a.cronometrar, None) for p in a.particoes)
    else:
        from tqdm import tqdm
        n = sum(1 for m in a.metodos for p in a.particoes for _ in lista_unidades([m], p))
        with tqdm(total=n, unit="unid", dynamic_ncols=True) as barra:
            for p in a.particoes:
                rodar_particao(p, a.metodos, a.cronometrar, barra)
    print(f"unidades consolidadas: {consolidar()} | {time.time() - t0:.0f}s")
