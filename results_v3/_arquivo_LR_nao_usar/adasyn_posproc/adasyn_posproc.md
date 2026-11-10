# ADASYN (cenário C): versão principal x sensibilidade com pós-processamento — 11 partições

Média ± desvio (ddof=1) entre as partições 0-10. Principal = executada, sem pós-processamento (categóricas não inteiras, sem corte). Sensibilidade = categóricas arredondadas e valores limitados ao intervalo do treino (igual aos demais geradores). Mesma grade e seleções. Sem ranking nem IC (~10 positivos no teste).

| selecao | modelo | versao | n_particoes | kappa_val | kappa_teste | n_kappa_teste_pos | auc_teste | f1_teste | sens_teste | espec_teste | dif_kappa_val_teste |
|---|---|---|---|---|---|---|---|---|---|---|---|
| grid_limiar | logistic | principal (sem pós-proc.) | 11 | 0.131 ± 0.052 | 0.067 ± 0.056 | 10 | 0.671 ± 0.086 | 0.101 ± 0.055 | 0.228 ± 0.130 | 0.920 ± 0.044 | 0.064 ± 0.096 |
| grid_limiar | logistic | sensibilidade (com pós-proc.) | 11 | 0.131 ± 0.059 | 0.054 ± 0.037 | 10 | 0.654 ± 0.087 | 0.089 ± 0.038 | 0.236 ± 0.127 | 0.904 ± 0.057 | 0.077 ± 0.073 |
| grid_limiar | mlp | principal (sem pós-proc.) | 11 | 0.160 ± 0.065 | 0.037 ± 0.055 | 8 | 0.647 ± 0.095 | 0.069 ± 0.053 | 0.149 ± 0.133 | 0.925 ± 0.067 | 0.123 ± 0.101 |
| grid_limiar | mlp | sensibilidade (com pós-proc.) | 11 | 0.155 ± 0.065 | 0.044 ± 0.071 | 7 | 0.623 ± 0.093 | 0.075 ± 0.067 | 0.126 ± 0.120 | 0.940 ± 0.044 | 0.110 ± 0.108 |
| limiar_05 | logistic | principal (sem pós-proc.) | 11 | 0.129 ± 0.054 | 0.066 ± 0.061 | 9 | 0.670 ± 0.086 | 0.097 ± 0.062 | 0.204 ± 0.134 | 0.934 ± 0.037 | 0.063 ± 0.092 |
| limiar_05 | logistic | sensibilidade (com pós-proc.) | 11 | 0.128 ± 0.060 | 0.046 ± 0.043 | 9 | 0.660 ± 0.086 | 0.078 ± 0.046 | 0.179 ± 0.123 | 0.931 ± 0.036 | 0.082 ± 0.073 |
| limiar_05 | mlp | principal (sem pós-proc.) | 11 | 0.151 ± 0.075 | 0.041 ± 0.071 | 7 | 0.633 ± 0.098 | 0.069 ± 0.067 | 0.080 ± 0.075 | 0.964 ± 0.013 | 0.110 ± 0.121 |
| limiar_05 | mlp | sensibilidade (com pós-proc.) | 11 | 0.149 ± 0.064 | 0.052 ± 0.081 | 7 | 0.626 ± 0.101 | 0.079 ± 0.078 | 0.107 ± 0.122 | 0.962 ± 0.020 | 0.098 ± 0.118 |
