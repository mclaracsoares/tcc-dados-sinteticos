# 7.2 Validação interna: treino (real e/ou sintético) -> validação SEMPRE real
def splits_internos(y_real, n_syn, cenario):
    n_real = len(y_real)
    idx_syn = np.arange(n_real, n_real + n_syn)
    saida = []
    for tr_i, va_i in inner_cv.split(np.zeros(n_real), y_real):
        treino = idx_syn if cenario == "B" else np.concatenate([tr_i, idx_syn])
        saida.append((treino, va_i))
    return saida

def metricas(y_true, y_pred, y_prob):
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred, labels=[0, 1]).ravel()
    return dict(
        AUC=roc_auc_score(y_true, y_prob),
        Acuracia=accuracy_score(y_true, y_pred),
        Kappa=cohen_kappa_score(y_true, y_pred),
        Sensibilidade=recall_score(y_true, y_pred, zero_division=0),
        Especificidade=tn / (tn + fp),
        F1=f1_score(y_true, y_pred, zero_division=0),
    )
