# 7.1 Imports e geração sintética
from sdv.metadata import SingleTableMetadata
from sdv.single_table import GaussianCopulaSynthesizer
from sklearn.base import clone
from sklearn.metrics import (accuracy_score, cohen_kappa_score, recall_score,
                             f1_score, confusion_matrix, roc_auc_score)

CONT = [c for c in feat_original if c in CONTINUOUS_COLS]
CATEG = [c for c in feat_original if c not in CONT]

def sintetizar_copula(X_tr, y_tr, semente, balanceado=False):
    """Ajusta um Gaussian Copula por classe SÓ no treino real; devolve (X_syn, y_syn, info).
    balanceado=False: n_sint por classe = n da classe no treino real (~2,5% de positivos).
    balanceado=True : n_sint = nº de negativos do treino real para AS DUAS classes (50/50)."""
    import warnings as _w
    n_neg = int((y_tr == 0).sum())
    info = {}
    X_df = pd.DataFrame(X_tr, columns=feat_original)
    partes_X, partes_y = [], []
    for classe in (0, 1):
        Xc = X_df[y_tr == classe].reset_index(drop=True)
        meta = SingleTableMetadata()
        meta.detect_from_dataframe(Xc)
        for c in feat_original:
            meta.update_column(c, sdtype="numerical")
        sint = GaussianCopulaSynthesizer(meta, default_distribution="truncnorm")
        np.random.seed(semente + classe)
        with _w.catch_warnings(record=True) as w_:
            _w.simplefilter("always")
            sint.fit(Xc)
            n_out = n_neg if balanceado else len(Xc)
            amostra = sint.sample(num_rows=n_out)
        avisos = sorted({str(x.message)[:90] for x in w_ if "metadata using" not in str(x.message)})
        info[f"avisos_c{classe}"] = " | ".join(avisos) if avisos else "nenhum"
        info[f"rank_c{classe}"] = int(np.linalg.matrix_rank(Xc.values))
        for c in feat_original:                      # mesmo pós-processamento da seção 4.5
            lo, hi = X_df[c].min(), X_df[c].max()
            if c in CATEG:
                amostra[c] = amostra[c].round()
            amostra[c] = amostra[c].clip(lo, hi)
        partes_X.append(amostra[feat_original].values)
        partes_y.append(np.full(len(amostra), classe))
    return np.vstack(partes_X), np.concatenate(partes_y), info
