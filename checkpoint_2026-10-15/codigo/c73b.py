# 7.3 Nested CV para Cenários B e C (mesmos folds externos de A e ADASYN)
def rodar_copula(balanceado):
  linhas, diag = [], []
  for cenario in ("B", "C"):
      por_modelo = {m: [] for m in grids_base}
      for k, (tr, te) in enumerate(outer_cv.split(X_adasyn, y)):
          Xtr, ytr, Xte, yte = X_adasyn[tr], y[tr], X_adasyn[te], y[te]
          Xs, ys, info = sintetizar_copula(Xtr, ytr, semente=42 + k, balanceado=balanceado)      # gerador só vê o treino
          diag.append(dict(cenario=cenario, fold=k, pos_real=int(ytr.sum()),
                           pos_sint=int(ys.sum()), n_sint=len(ys),
                         rank_pos=info["rank_c1"], avisos_pos=info["avisos_c1"], avisos_neg=info["avisos_c0"]))

          X_pool = np.vstack([Xtr, Xs])                              # real primeiro, sintético depois
          y_pool = np.concatenate([ytr, ys])
          cv_int = splits_internos(ytr, len(ys), cenario)
          X_final, y_final = (Xs, ys) if cenario == "B" else (X_pool, y_pool)

          for nome, (clf, grade) in grids_base.items():
              grade_clf = {k_.replace("clf__", ""): v for k_, v in grade.items()}
              busca = GridSearchCV(clone(clf), grade_clf, cv=cv_int,
                                   scoring="roc_auc", refit=False, n_jobs=-1)
              busca.fit(X_pool, y_pool)
              modelo = clone(clf).set_params(**busca.best_params_).fit(X_final, y_final)
              por_modelo[nome].append(metricas(yte, modelo.predict(Xte),
                                               modelo.predict_proba(Xte)[:, 1]))
      for nome, folds in por_modelo.items():
          d = pd.DataFrame(folds)
          linhas.append({"Configuração": f"GaussianCopula | {nome} | original",
                         "Cenário": cenario,
                         **{c: f"{d[c].mean():.3f} ± {d[c].std():.3f}" for c in d.columns}})

  return pd.DataFrame(linhas), pd.DataFrame(diag)

res_v2, diag_v2 = rodar_copula(False)
res_v2.to_csv(RESULTS_DIR / "resultados_gaussian_copula_jelud_tah_v2.csv", index=False)
res_v3, diag_v3 = rodar_copula(True)
res_v3.to_csv(RESULTS_DIR / "resultados_gaussian_copula_jelud_tah_v3_balanceado.csv", index=False)
diag_v2.to_csv(RESULTS_DIR / "diagnostico_copula_v2_por_fold.csv", index=False)
diag_v3.to_csv(RESULTS_DIR / "diagnostico_copula_v3_por_fold.csv", index=False)
print("v2 (2,5%)"); print(diag_v2.to_string(index=False))
print("v3 (50%)"); print(diag_v3.to_string(index=False))
