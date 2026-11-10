# 8.1 Geradores VAE (TVAE) e GAN (CTGAN): ajustados UMA vez por fold externo e por classe
import contextlib, io, time, warnings
import torch
from sdv.single_table import TVAESynthesizer, CTGANSynthesizer

assert torch.cuda.is_available(), "GPU indisponível: não rodar em CPU sem aviso"
print("GPU:", torch.cuda.get_device_name(0), "| torch", torch.__version__)

# Classe 0: definido pela autora. Classe 1: escolhido no piloto (fold 0, só treino externo),
# pelo menor score de momentos das contínuas, desempate pela estabilidade da loss.
CONFIG_GERADORES = pd.DataFrame([
    dict(metodo="VAE", classe=0, batch_size=500, epocas=300, origem="definido pela autora"),
    dict(metodo="VAE", classe=1, batch_size=20,  epocas=500, origem="piloto fold 0"),
    dict(metodo="GAN", classe=0, batch_size=500, epocas=300, origem="definido pela autora"),
    dict(metodo="GAN", classe=1, batch_size=20,  epocas=500, origem="piloto fold 0"),
])
CONFIG_GERADORES.to_csv(RESULTS_DIR / "configuracao_geradores_vae_gan.csv", index=False)

def _meta(df_):
    m = SingleTableMetadata()
    m.detect_from_dataframe(df_)
    for c in feat_original:
        m.update_column(c, sdtype="numerical")
    return m

def ajustar_gerador(X_tr, y_tr, semente, metodo):
    """Um modelo por classe, ajustado SÓ no treino externo. Devolve (modelos, tempos)."""
    X_df = pd.DataFrame(X_tr, columns=feat_original)
    cls = TVAESynthesizer if metodo == "VAE" else CTGANSynthesizer
    modelos, tempos = {}, {}
    for classe in (0, 1):
        cfg = CONFIG_GERADORES[(CONFIG_GERADORES.metodo == metodo) & (CONFIG_GERADORES.classe == classe)].iloc[0]
        Xc = X_df[y_tr == classe].reset_index(drop=True)
        torch.manual_seed(semente + classe)
        np.random.seed(semente + classe)
        s = cls(_meta(Xc), epochs=int(cfg.epocas), batch_size=int(cfg.batch_size), cuda=True, verbose=False)
        t0 = time.time()
        with warnings.catch_warnings(), contextlib.redirect_stdout(io.StringIO()):
            warnings.simplefilter("ignore")
            s.fit(Xc)
        modelos[classe], tempos[classe] = s, time.time() - t0
    return modelos, tempos

def amostrar_gerador(modelos, X_tr, y_tr, semente, balanceado):
    """balanceado=False: n por classe = n real da classe; True: n de negativos nas duas."""
    X_df = pd.DataFrame(X_tr, columns=feat_original)
    n_neg = int((y_tr == 0).sum())
    partes_X, partes_y = [], []
    for classe in (0, 1):
        n_out = n_neg if balanceado else int((y_tr == classe).sum())
        torch.manual_seed(semente + classe)
        np.random.seed(semente + classe)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            amostra = modelos[classe].sample(num_rows=n_out)
        for c in feat_original:                       # mesmo pós-processamento da seção 4.5
            lo, hi = X_df[c].min(), X_df[c].max()
            if c in CATEG:
                amostra[c] = amostra[c].round()
            amostra[c] = amostra[c].clip(lo, hi)
        partes_X.append(amostra[feat_original].values)
        partes_y.append(np.full(len(amostra), classe))
    return np.vstack(partes_X), np.concatenate(partes_y)

def avaliar_cenario(Xtr, ytr, Xte, yte, Xs, ys, cenario):
    """Mesma validação da seção 7: treino interno sintético (B) ou real+sintético (C);
    validação interna SEMPRE real. Teste externo só real."""
    X_pool = np.vstack([Xtr, Xs])
    y_pool = np.concatenate([ytr, ys])
    cv_int = splits_internos(ytr, len(ys), cenario)
    X_final, y_final = (Xs, ys) if cenario == "B" else (X_pool, y_pool)
    saida = {}
    for nome, (clf, grade) in grids_base.items():
        grade_clf = {k_.replace("clf__", ""): v for k_, v in grade.items()}
        busca = GridSearchCV(clone(clf), grade_clf, cv=cv_int, scoring="roc_auc", refit=False, n_jobs=-1)
        busca.fit(X_pool, y_pool)
        modelo = clone(clf).set_params(**busca.best_params_).fit(X_final, y_final)
        saida[nome] = metricas(yte, modelo.predict(Xte), modelo.predict_proba(Xte)[:, 1])
    return saida

def rodar_gerativo(metodo):
    acum = {(b, cen, m): [] for b in (False, True) for cen in ("B", "C") for m in grids_base}
    diag = []
    ic = [i for i, c in enumerate(feat_original) if c in CONT]
    for k, (tr, te) in enumerate(outer_cv.split(X_adasyn, y)):
        Xtr, ytr, Xte, yte = X_adasyn[tr], y[tr], X_adasyn[te], y[te]
        modelos, tempos = ajustar_gerador(Xtr, ytr, 42 + k, metodo)     # gerador só vê o treino
        for balanceado in (False, True):
            Xs, ys = amostrar_gerador(modelos, Xtr, ytr, 42 + k, balanceado)
            real1, sint1 = Xtr[ytr == 1], Xs[ys == 1]
            diag.append(dict(metodo=metodo, fold=k, prevalencia="50%" if balanceado else "real",
                             pos_real=int(ytr.sum()), pos_sint=int(ys.sum()), n_sint=len(ys),
                             tempo_fit_c0_s=round(tempos[0], 1), tempo_fit_c1_s=round(tempos[1], 1),
                             d_media_cont_c1=round(float(np.abs(sint1[:, ic].mean(0) - real1[:, ic].mean(0)).mean()), 3),
                             d_logstd_cont_c1=round(float(np.abs(np.log((sint1[:, ic].std(0) + 1e-9) / (real1[:, ic].std(0) + 1e-9))).mean()), 3)))
            for cenario in ("B", "C"):
                for nome, m in avaliar_cenario(Xtr, ytr, Xte, yte, Xs, ys, cenario).items():
                    acum[(balanceado, cenario, nome)].append(m)
        print(f"{metodo} fold {k} ok | fit c0 {tempos[0]:.0f}s, c1 {tempos[1]:.0f}s", flush=True)
    tabelas = {}
    for balanceado in (False, True):
        linhas = []
        for cenario in ("B", "C"):
            for nome in grids_base:
                d = pd.DataFrame(acum[(balanceado, cenario, nome)])
                linhas.append({"Configuração": f"{metodo} | {nome} | original", "Cenário": cenario,
                               **{c: f"{d[c].mean():.3f} ± {d[c].std():.3f}" for c in d.columns}})
        tabelas[balanceado] = pd.DataFrame(linhas)
    return tabelas[False], tabelas[True], pd.DataFrame(diag)
