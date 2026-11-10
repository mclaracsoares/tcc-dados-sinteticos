# Tabelas para análise — resultados v3 (protocolo 50/25/25)

Gerado por v3/tabelas_celula.py (última célula de tcc_pipeline.ipynb) a partir dos CSV/JSON de results_v3/. Nenhum número digitado à mão. Hash do script das unidades: bfedafaf3df4f522. Todas as tabelas completas, sem truncar.


## (a) Tabela final, 11 partições (0-10): média ± desvio (ddof=1)

_Fonte: tabela_por_particao.csv (conferida contra tabela_final11_media_dp.csv). Baseline real A (mesmo modelo e seleção) nas duas últimas colunas. Sem ranking, sem IC: ~10 positivos no teste; AUC<0,5 é ruído._

| Seleção | Método | Cenário | Prevalência sintética | Modelo | n partições | Kappa teste | Dif. kappa val − teste | AUC teste | F1 teste | Sensibilidade teste | Especificidade teste | Partições com kappa>0 | Baseline A: kappa teste | Baseline A: partições kappa>0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grade de limiar (principal) | Baseline real (A) | A | - | Regressão logística | 11 | 0.053 ± 0.068 | 0.089 ± 0.113 | 0.702 ± 0.076 | 0.079 ± 0.071 | 0.130 ± 0.130 | 0.957 ± 0.034 | 7 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | Baseline real (A) | A | - | MLP | 11 | -0.002 ± 0.021 | 0.065 ± 0.067 | 0.493 ± 0.087 | 0.030 ± 0.032 | 0.261 ± 0.315 | 0.783 ± 0.216 | 3 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | ADASYN | C | auto (ADASYN) | Regressão logística | 11 | 0.067 ± 0.056 | 0.064 ± 0.096 | 0.671 ± 0.086 | 0.101 ± 0.055 | 0.228 ± 0.130 | 0.920 ± 0.044 | 10 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | ADASYN | C | auto (ADASYN) | MLP | 11 | 0.037 ± 0.055 | 0.123 ± 0.101 | 0.647 ± 0.095 | 0.069 ± 0.053 | 0.149 ± 0.133 | 0.925 ± 0.067 | 8 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | Cópula | B | real (~2,5%) | Regressão logística | 11 | 0.034 ± 0.058 | 0.089 ± 0.072 | 0.681 ± 0.083 | 0.059 ± 0.060 | 0.088 ± 0.101 | 0.961 ± 0.029 | 6 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | Cópula | B | real (~2,5%) | MLP | 11 | -0.011 ± 0.022 | 0.084 ± 0.056 | 0.461 ± 0.089 | 0.019 ± 0.028 | 0.087 ± 0.153 | 0.910 ± 0.127 | 3 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | Cópula | B | 50% | Regressão logística | 11 | 0.042 ± 0.029 | 0.037 ± 0.035 | 0.681 ± 0.074 | 0.084 ± 0.027 | 0.440 ± 0.165 | 0.774 ± 0.056 | 10 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | Cópula | B | 50% | MLP | 11 | 0.041 ± 0.036 | 0.048 ± 0.055 | 0.694 ± 0.086 | 0.083 ± 0.034 | 0.413 ± 0.203 | 0.782 ± 0.109 | 11 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | Cópula | C | real (~2,5%) | Regressão logística | 11 | 0.028 ± 0.053 | 0.109 ± 0.087 | 0.685 ± 0.080 | 0.053 ± 0.057 | 0.097 ± 0.125 | 0.958 ± 0.032 | 6 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | Cópula | C | real (~2,5%) | MLP | 11 | -0.002 ± 0.031 | 0.072 ± 0.064 | 0.483 ± 0.102 | 0.027 ± 0.036 | 0.166 ± 0.281 | 0.857 ± 0.192 | 2 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | Cópula | C | 50% | Regressão logística | 11 | 0.040 ± 0.054 | 0.079 ± 0.074 | 0.648 ± 0.063 | 0.075 ± 0.053 | 0.195 ± 0.160 | 0.909 ± 0.054 | 9 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | Cópula | C | 50% | MLP | 11 | 0.011 ± 0.053 | 0.101 ± 0.105 | 0.620 ± 0.099 | 0.045 ± 0.052 | 0.104 ± 0.121 | 0.923 ± 0.059 | 5 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | VAE | B | real (~2,5%) | Regressão logística | 11 | 0.017 ± 0.038 | 0.048 ± 0.063 | 0.547 ± 0.097 | 0.057 ± 0.038 | 0.310 ± 0.245 | 0.783 ± 0.140 | 8 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | VAE | B | real (~2,5%) | MLP | 11 | 0.007 ± 0.038 | 0.082 ± 0.074 | 0.553 ± 0.098 | 0.041 ± 0.043 | 0.155 ± 0.210 | 0.902 ± 0.090 | 6 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | VAE | B | 50% | Regressão logística | 11 | 0.012 ± 0.018 | 0.011 ± 0.016 | 0.614 ± 0.107 | 0.058 ± 0.017 | 0.736 ± 0.176 | 0.392 ± 0.146 | 9 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | VAE | B | 50% | MLP | 11 | 0.008 ± 0.009 | 0.006 ± 0.010 | 0.555 ± 0.084 | 0.054 ± 0.008 | 0.764 ± 0.220 | 0.329 ± 0.219 | 9 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | VAE | C | real (~2,5%) | Regressão logística | 11 | 0.067 ± 0.063 | 0.089 ± 0.089 | 0.664 ± 0.099 | 0.093 ± 0.066 | 0.149 ± 0.099 | 0.952 ± 0.037 | 9 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | VAE | C | real (~2,5%) | MLP | 11 | -0.008 ± 0.025 | 0.094 ± 0.064 | 0.505 ± 0.083 | 0.019 ± 0.034 | 0.169 ± 0.309 | 0.877 ± 0.178 | 3 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | VAE | C | 50% | Regressão logística | 11 | 0.069 ± 0.044 | 0.080 ± 0.089 | 0.641 ± 0.098 | 0.100 ± 0.040 | 0.175 ± 0.084 | 0.938 ± 0.041 | 11 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | VAE | C | 50% | MLP | 11 | 0.010 ± 0.033 | 0.096 ± 0.067 | 0.570 ± 0.086 | 0.041 ± 0.038 | 0.107 ± 0.112 | 0.928 ± 0.055 | 5 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | GAN | B | real (~2,5%) | Regressão logística | 11 | 0.025 ± 0.051 | 0.099 ± 0.050 | 0.612 ± 0.089 | 0.051 ± 0.050 | 0.080 ± 0.075 | 0.953 ± 0.040 | 6 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | GAN | B | real (~2,5%) | MLP | 11 | -0.015 ± 0.020 | 0.089 ± 0.057 | 0.453 ± 0.057 | 0.014 ± 0.025 | 0.141 ± 0.316 | 0.844 ± 0.290 | 3 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | GAN | B | 50% | Regressão logística | 11 | 0.043 ± 0.022 | 0.031 ± 0.043 | 0.641 ± 0.114 | 0.083 ± 0.022 | 0.368 ± 0.176 | 0.820 ± 0.076 | 11 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | GAN | B | 50% | MLP | 11 | 0.046 ± 0.035 | 0.026 ± 0.051 | 0.654 ± 0.080 | 0.086 ± 0.033 | 0.381 ± 0.183 | 0.815 ± 0.068 | 10 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | GAN | C | real (~2,5%) | Regressão logística | 11 | 0.061 ± 0.059 | 0.094 ± 0.090 | 0.674 ± 0.101 | 0.089 ± 0.061 | 0.149 ± 0.108 | 0.954 ± 0.030 | 8 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | GAN | C | real (~2,5%) | MLP | 11 | -0.011 ± 0.031 | 0.096 ± 0.061 | 0.485 ± 0.082 | 0.017 ± 0.032 | 0.141 ± 0.316 | 0.845 ± 0.293 | 3 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | GAN | C | 50% | Regressão logística | 11 | 0.039 ± 0.061 | 0.103 ± 0.091 | 0.630 ± 0.133 | 0.069 ± 0.060 | 0.142 ± 0.170 | 0.934 ± 0.063 | 8 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | GAN | C | 50% | MLP | 11 | 0.007 ± 0.046 | 0.114 ± 0.068 | 0.654 ± 0.119 | 0.037 ± 0.045 | 0.064 ± 0.081 | 0.952 ± 0.021 | 5 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | PrivBayes | B | real (~2,5%) | Regressão logística | 11 | 0.062 ± 0.071 | 0.116 ± 0.122 | 0.625 ± 0.111 | 0.080 ± 0.073 | 0.079 ± 0.075 | 0.981 ± 0.015 | 7 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | PrivBayes | B | real (~2,5%) | MLP | 11 | 0.006 ± 0.027 | 0.081 ± 0.077 | 0.491 ± 0.086 | 0.034 ± 0.035 | 0.163 ± 0.214 | 0.859 ± 0.191 | 5 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | PrivBayes | B | 50% | Regressão logística | 11 | 0.043 ± 0.064 | 0.099 ± 0.092 | 0.646 ± 0.067 | 0.066 ± 0.075 | 0.184 ± 0.232 | 0.941 ± 0.063 | 6 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | PrivBayes | B | 50% | MLP | 11 | 0.024 ± 0.056 | 0.116 ± 0.103 | 0.610 ± 0.085 | 0.056 ± 0.060 | 0.180 ± 0.229 | 0.916 ± 0.070 | 6 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | PrivBayes | C | real (~2,5%) | Regressão logística | 11 | 0.070 ± 0.087 | 0.102 ± 0.118 | 0.670 ± 0.076 | 0.093 ± 0.085 | 0.132 ± 0.110 | 0.959 ± 0.037 | 8 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | PrivBayes | C | real (~2,5%) | MLP | 11 | 0.018 ± 0.053 | 0.114 ± 0.084 | 0.490 ± 0.094 | 0.036 ± 0.056 | 0.044 ± 0.065 | 0.976 ± 0.024 | 4 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | PrivBayes | C | 50% | Regressão logística | 11 | 0.052 ± 0.045 | 0.125 ± 0.071 | 0.660 ± 0.082 | 0.076 ± 0.048 | 0.131 ± 0.135 | 0.951 ± 0.054 | 9 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | PrivBayes | C | 50% | MLP | 11 | 0.022 ± 0.045 | 0.155 ± 0.099 | 0.584 ± 0.081 | 0.043 ± 0.052 | 0.070 ± 0.088 | 0.968 ± 0.031 | 5 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | GReaT | B | real (~2,5%) | Regressão logística | 11 | 0.043 ± 0.071 | 0.061 ± 0.141 | 0.624 ± 0.083 | 0.064 ± 0.073 | 0.088 ± 0.103 | 0.968 ± 0.030 | 5 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | GReaT | B | real (~2,5%) | MLP | 11 | -0.022 ± 0.017 | 0.066 ± 0.041 | 0.463 ± 0.087 | 0.013 ± 0.023 | 0.162 ± 0.332 | 0.817 ± 0.274 | 2 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | GReaT | B | 50% | Regressão logística | 11 | 0.078 ± 0.049 | 0.044 ± 0.081 | 0.687 ± 0.065 | 0.115 ± 0.046 | 0.316 ± 0.114 | 0.891 ± 0.029 | 11 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | GReaT | B | 50% | MLP | 11 | 0.054 ± 0.040 | 0.065 ± 0.080 | 0.672 ± 0.071 | 0.092 ± 0.040 | 0.344 ± 0.219 | 0.864 ± 0.045 | 11 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | GReaT | C | real (~2,5%) | Regressão logística | 11 | 0.068 ± 0.070 | 0.081 ± 0.096 | 0.694 ± 0.104 | 0.097 ± 0.068 | 0.158 ± 0.130 | 0.950 ± 0.031 | 9 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | GReaT | C | real (~2,5%) | MLP | 11 | -0.011 ± 0.027 | 0.059 ± 0.047 | 0.470 ± 0.084 | 0.023 ± 0.030 | 0.213 ± 0.343 | 0.770 ± 0.336 | 3 | -0.002 ± 0.021 | 3 |
| Grade de limiar (principal) | GReaT | C | 50% | Regressão logística | 11 | 0.047 ± 0.059 | 0.092 ± 0.124 | 0.667 ± 0.072 | 0.083 ± 0.058 | 0.255 ± 0.207 | 0.896 ± 0.040 | 8 | 0.053 ± 0.068 | 7 |
| Grade de limiar (principal) | GReaT | C | 50% | MLP | 11 | 0.052 ± 0.065 | 0.086 ± 0.114 | 0.660 ± 0.063 | 0.086 ± 0.063 | 0.211 ± 0.162 | 0.906 ± 0.068 | 8 | -0.002 ± 0.021 | 3 |
| Limiar 0,5 (secundária) | Baseline real (A) | A | - | Regressão logística | 11 | 0.028 ± 0.056 | 0.063 ± 0.113 | 0.694 ± 0.067 | 0.040 ± 0.058 | 0.035 ± 0.048 | 0.988 ± 0.013 | 4 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | Baseline real (A) | A | - | MLP | 11 | -0.003 ± 0.004 | 0.031 ± 0.067 | 0.460 ± 0.113 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.998 ± 0.003 | 0 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | ADASYN | C | auto (ADASYN) | Regressão logística | 11 | 0.066 ± 0.061 | 0.063 ± 0.092 | 0.670 ± 0.086 | 0.097 ± 0.062 | 0.204 ± 0.134 | 0.934 ± 0.037 | 9 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | ADASYN | C | auto (ADASYN) | MLP | 11 | 0.041 ± 0.071 | 0.110 ± 0.121 | 0.633 ± 0.098 | 0.069 ± 0.067 | 0.080 ± 0.075 | 0.964 ± 0.013 | 7 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | Cópula | B | real (~2,5%) | Regressão logística | 11 | 0.047 ± 0.055 | 0.054 ± 0.085 | 0.680 ± 0.084 | 0.074 ± 0.052 | 0.096 ± 0.088 | 0.960 ± 0.021 | 8 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | Cópula | B | real (~2,5%) | MLP | 11 | -0.005 ± 0.008 | 0.029 ± 0.049 | 0.470 ± 0.101 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.996 ± 0.008 | 0 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | Cópula | B | 50% | Regressão logística | 11 | 0.045 ± 0.022 | 0.031 ± 0.028 | 0.679 ± 0.085 | 0.087 ± 0.021 | 0.396 ± 0.096 | 0.805 ± 0.036 | 11 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | Cópula | B | 50% | MLP | 11 | 0.040 ± 0.039 | 0.043 ± 0.068 | 0.682 ± 0.094 | 0.080 ± 0.038 | 0.281 ± 0.142 | 0.856 ± 0.028 | 10 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | Cópula | C | real (~2,5%) | Regressão logística | 11 | 0.040 ± 0.070 | 0.023 ± 0.088 | 0.685 ± 0.071 | 0.053 ± 0.078 | 0.063 ± 0.102 | 0.987 ± 0.014 | 4 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | Cópula | C | real (~2,5%) | MLP | 11 | -0.002 ± 0.004 | 0.029 ± 0.064 | 0.472 ± 0.128 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.998 ± 0.003 | 0 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | Cópula | C | 50% | Regressão logística | 11 | 0.054 ± 0.067 | 0.058 ± 0.098 | 0.640 ± 0.061 | 0.086 ± 0.065 | 0.160 ± 0.129 | 0.939 ± 0.021 | 9 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | Cópula | C | 50% | MLP | 11 | 0.024 ± 0.072 | 0.054 ± 0.124 | 0.630 ± 0.091 | 0.053 ± 0.069 | 0.070 ± 0.088 | 0.959 ± 0.016 | 5 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | VAE | B | real (~2,5%) | Regressão logística | 11 | 0.025 ± 0.032 | 0.022 ± 0.035 | 0.558 ± 0.089 | 0.067 ± 0.029 | 0.360 ± 0.201 | 0.760 ± 0.102 | 9 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | VAE | B | real (~2,5%) | MLP | 11 | -0.004 ± 0.042 | 0.078 ± 0.080 | 0.532 ± 0.113 | 0.028 ± 0.045 | 0.093 ± 0.191 | 0.915 ± 0.083 | 3 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | VAE | B | 50% | Regressão logística | 11 | 0.012 ± 0.016 | 0.009 ± 0.013 | 0.608 ± 0.097 | 0.058 ± 0.015 | 0.685 ± 0.162 | 0.438 ± 0.139 | 9 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | VAE | B | 50% | MLP | 11 | 0.008 ± 0.009 | 0.006 ± 0.010 | 0.556 ± 0.084 | 0.055 ± 0.008 | 0.764 ± 0.220 | 0.331 ± 0.219 | 9 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | VAE | C | real (~2,5%) | Regressão logística | 11 | 0.036 ± 0.061 | 0.066 ± 0.087 | 0.692 ± 0.099 | 0.052 ± 0.068 | 0.063 ± 0.092 | 0.983 ± 0.014 | 5 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | VAE | C | real (~2,5%) | MLP | 11 | -0.002 ± 0.002 | 0.031 ± 0.068 | 0.516 ± 0.102 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.999 ± 0.001 | 0 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | VAE | C | 50% | Regressão logística | 11 | 0.059 ± 0.063 | 0.055 ± 0.067 | 0.662 ± 0.088 | 0.085 ± 0.064 | 0.125 ± 0.110 | 0.964 ± 0.020 | 8 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | VAE | C | 50% | MLP | 11 | 0.004 ± 0.040 | 0.066 ± 0.097 | 0.577 ± 0.087 | 0.029 ± 0.041 | 0.036 ± 0.049 | 0.971 ± 0.014 | 4 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | GAN | B | real (~2,5%) | Regressão logística | 11 | 0.009 ± 0.042 | 0.097 ± 0.057 | 0.639 ± 0.075 | 0.036 ± 0.044 | 0.054 ± 0.068 | 0.964 ± 0.018 | 5 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | GAN | B | real (~2,5%) | MLP | 11 | -0.008 ± 0.011 | 0.036 ± 0.055 | 0.497 ± 0.109 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.993 ± 0.011 | 0 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | GAN | B | 50% | Regressão logística | 11 | 0.041 ± 0.027 | 0.029 ± 0.045 | 0.616 ± 0.111 | 0.081 ± 0.025 | 0.317 ± 0.150 | 0.839 ± 0.056 | 11 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | GAN | B | 50% | MLP | 11 | 0.048 ± 0.038 | 0.017 ± 0.057 | 0.639 ± 0.101 | 0.088 ± 0.036 | 0.364 ± 0.175 | 0.825 ± 0.066 | 9 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | GAN | C | real (~2,5%) | Regressão logística | 11 | 0.020 ± 0.056 | 0.049 ± 0.058 | 0.683 ± 0.090 | 0.029 ± 0.063 | 0.035 ± 0.077 | 0.991 ± 0.012 | 2 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | GAN | C | real (~2,5%) | MLP | 11 | -0.002 ± 0.004 | 0.015 ± 0.048 | 0.496 ± 0.102 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.999 ± 0.003 | 0 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | GAN | C | 50% | Regressão logística | 11 | 0.046 ± 0.058 | 0.077 ± 0.088 | 0.633 ± 0.125 | 0.071 ± 0.059 | 0.088 ± 0.067 | 0.969 ± 0.015 | 8 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | GAN | C | 50% | MLP | 11 | 0.007 ± 0.044 | 0.102 ± 0.071 | 0.650 ± 0.107 | 0.032 ± 0.045 | 0.045 ± 0.069 | 0.969 ± 0.014 | 4 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | PrivBayes | B | real (~2,5%) | Regressão logística | 11 | 0.027 ± 0.053 | 0.082 ± 0.086 | 0.642 ± 0.105 | 0.046 ± 0.058 | 0.063 ± 0.081 | 0.973 ± 0.027 | 5 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | PrivBayes | B | real (~2,5%) | MLP | 11 | -0.007 ± 0.010 | 0.060 ± 0.070 | 0.473 ± 0.110 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.994 ± 0.010 | 0 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | PrivBayes | B | 50% | Regressão logística | 11 | 0.032 ± 0.060 | 0.085 ± 0.100 | 0.653 ± 0.075 | 0.055 ± 0.071 | 0.193 ± 0.239 | 0.928 ± 0.079 | 5 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | PrivBayes | B | 50% | MLP | 11 | 0.019 ± 0.057 | 0.108 ± 0.112 | 0.607 ± 0.085 | 0.049 ± 0.061 | 0.113 ± 0.141 | 0.944 ± 0.031 | 5 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | PrivBayes | C | real (~2,5%) | Regressão logística | 11 | 0.017 ± 0.049 | 0.085 ± 0.097 | 0.674 ± 0.056 | 0.029 ± 0.052 | 0.026 ± 0.045 | 0.989 ± 0.012 | 3 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | PrivBayes | C | real (~2,5%) | MLP | 11 | -0.001 ± 0.003 | 0.031 ± 0.069 | 0.504 ± 0.101 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.999 ± 0.002 | 0 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | PrivBayes | C | 50% | Regressão logística | 11 | 0.048 ± 0.078 | 0.078 ± 0.121 | 0.690 ± 0.067 | 0.067 ± 0.083 | 0.126 ± 0.195 | 0.964 ± 0.040 | 5 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | PrivBayes | C | 50% | MLP | 11 | 0.019 ± 0.035 | 0.104 ± 0.091 | 0.611 ± 0.129 | 0.032 ± 0.046 | 0.045 ± 0.068 | 0.983 ± 0.021 | 4 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | GReaT | B | real (~2,5%) | Regressão logística | 11 | 0.016 ± 0.056 | 0.053 ± 0.131 | 0.624 ± 0.083 | 0.027 ± 0.060 | 0.027 ± 0.065 | 0.991 ± 0.010 | 2 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | GReaT | B | real (~2,5%) | MLP | 11 | -0.005 ± 0.010 | 0.014 ± 0.031 | 0.479 ± 0.078 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.995 ± 0.011 | 0 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | GReaT | B | 50% | Regressão logística | 11 | 0.063 ± 0.055 | 0.046 ± 0.094 | 0.671 ± 0.075 | 0.100 ± 0.052 | 0.255 ± 0.122 | 0.901 ± 0.020 | 10 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | GReaT | B | 50% | MLP | 11 | 0.054 ± 0.050 | 0.052 ± 0.101 | 0.672 ± 0.065 | 0.091 ± 0.049 | 0.255 ± 0.145 | 0.895 ± 0.025 | 11 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | GReaT | C | real (~2,5%) | Regressão logística | 11 | 0.068 ± 0.094 | 0.026 ± 0.115 | 0.695 ± 0.089 | 0.082 ± 0.095 | 0.069 ± 0.075 | 0.987 ± 0.010 | 6 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | GReaT | C | real (~2,5%) | MLP | 11 | -0.000 ± 0.001 | -0.000 ± 0.002 | 0.513 ± 0.088 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1.000 ± 0.001 | 0 | -0.003 ± 0.004 | 0 |
| Limiar 0,5 (secundária) | GReaT | C | 50% | Regressão logística | 11 | 0.036 ± 0.062 | 0.066 ± 0.138 | 0.652 ± 0.079 | 0.067 ± 0.060 | 0.096 ± 0.086 | 0.954 ± 0.011 | 7 | 0.028 ± 0.056 | 4 |
| Limiar 0,5 (secundária) | GReaT | C | 50% | MLP | 11 | 0.028 ± 0.061 | 0.079 ± 0.112 | 0.654 ± 0.069 | 0.058 ± 0.060 | 0.088 ± 0.113 | 0.956 ± 0.014 | 7 | -0.003 ± 0.004 | 0 |


## (b) Tabela pareada EXPLORATÓRIA (Nadeau-Bengio, n_teste/n_treino = 0,5)

_EXPLORATÓRIA: SEM correção de multiplicidade (84 comparações por seleção), partições não independentes. Não é evidência de superioridade._

| Seleção | Método | Cenário | Prevalência sintética | Modelo | n partições | Dif. de kappa vs baseline A (média ± dp) | t (Nadeau-Bengio) | p bruto (NB) | Partições em que o método supera o baseline | Empates |
|---|---|---|---|---|---|---|---|---|---|---|
| Grade de limiar (principal) | ADASYN | C | auto (ADASYN) | Regressão logística | 11 | 0.014 ± 0.066 | 0.274 | 0.790 | 6 | 0 |
| Grade de limiar (principal) | ADASYN | C | auto (ADASYN) | MLP | 11 | 0.039 ± 0.053 | 0.957 | 0.361 | 9 | 0 |
| Grade de limiar (principal) | Cópula | B | real (~2,5%) | Regressão logística | 11 | -0.019 ± 0.073 | -0.342 | 0.740 | 4 | 0 |
| Grade de limiar (principal) | Cópula | B | real (~2,5%) | MLP | 11 | -0.009 ± 0.017 | -0.672 | 0.517 | 2 | 2 |
| Grade de limiar (principal) | Cópula | B | 50% | Regressão logística | 11 | -0.011 ± 0.071 | -0.201 | 0.845 | 5 | 0 |
| Grade de limiar (principal) | Cópula | B | 50% | MLP | 11 | 0.044 ± 0.035 | 1.604 | 0.140 | 10 | 0 |
| Grade de limiar (principal) | Cópula | C | real (~2,5%) | Regressão logística | 11 | -0.026 ± 0.057 | -0.588 | 0.570 | 4 | 0 |
| Grade de limiar (principal) | Cópula | C | real (~2,5%) | MLP | 11 | 0.000 ± 0.020 | 0.014 | 0.989 | 2 | 3 |
| Grade de limiar (principal) | Cópula | C | 50% | Regressão logística | 11 | -0.013 ± 0.088 | -0.191 | 0.852 | 6 | 0 |
| Grade de limiar (principal) | Cópula | C | 50% | MLP | 11 | 0.013 ± 0.052 | 0.329 | 0.749 | 5 | 0 |
| Grade de limiar (principal) | VAE | B | real (~2,5%) | Regressão logística | 11 | -0.036 ± 0.067 | -0.702 | 0.499 | 3 | 0 |
| Grade de limiar (principal) | VAE | B | real (~2,5%) | MLP | 11 | 0.009 ± 0.044 | 0.282 | 0.784 | 6 | 0 |
| Grade de limiar (principal) | VAE | B | 50% | Regressão logística | 11 | -0.041 ± 0.063 | -0.850 | 0.415 | 3 | 0 |
| Grade de limiar (principal) | VAE | B | 50% | MLP | 11 | 0.010 ± 0.022 | 0.600 | 0.562 | 8 | 0 |
| Grade de limiar (principal) | VAE | C | real (~2,5%) | Regressão logística | 11 | 0.014 ± 0.062 | 0.296 | 0.773 | 7 | 0 |
| Grade de limiar (principal) | VAE | C | real (~2,5%) | MLP | 11 | -0.006 ± 0.018 | -0.408 | 0.692 | 5 | 0 |
| Grade de limiar (principal) | VAE | C | 50% | Regressão logística | 11 | 0.016 ± 0.079 | 0.264 | 0.797 | 5 | 0 |
| Grade de limiar (principal) | VAE | C | 50% | MLP | 11 | 0.012 ± 0.039 | 0.395 | 0.701 | 5 | 0 |
| Grade de limiar (principal) | GAN | B | real (~2,5%) | Regressão logística | 11 | -0.028 ± 0.092 | -0.402 | 0.696 | 5 | 0 |
| Grade de limiar (principal) | GAN | B | real (~2,5%) | MLP | 11 | -0.013 ± 0.022 | -0.771 | 0.459 | 4 | 0 |
| Grade de limiar (principal) | GAN | B | 50% | Regressão logística | 11 | -0.011 ± 0.057 | -0.241 | 0.814 | 5 | 0 |
| Grade de limiar (principal) | GAN | B | 50% | MLP | 11 | 0.048 ± 0.026 | 2.356 | 0.040 | 10 | 0 |
| Grade de limiar (principal) | GAN | C | real (~2,5%) | Regressão logística | 11 | 0.008 ± 0.091 | 0.115 | 0.911 | 6 | 0 |
| Grade de limiar (principal) | GAN | C | real (~2,5%) | MLP | 11 | -0.009 ± 0.029 | -0.393 | 0.702 | 3 | 1 |
| Grade de limiar (principal) | GAN | C | 50% | Regressão logística | 11 | -0.014 ± 0.077 | -0.233 | 0.820 | 5 | 0 |
| Grade de limiar (principal) | GAN | C | 50% | MLP | 11 | 0.009 ± 0.039 | 0.292 | 0.776 | 5 | 0 |
| Grade de limiar (principal) | PrivBayes | B | real (~2,5%) | Regressão logística | 11 | 0.009 ± 0.098 | 0.118 | 0.908 | 7 | 0 |
| Grade de limiar (principal) | PrivBayes | B | real (~2,5%) | MLP | 11 | 0.008 ± 0.042 | 0.236 | 0.818 | 5 | 1 |
| Grade de limiar (principal) | PrivBayes | B | 50% | Regressão logística | 11 | -0.010 ± 0.082 | -0.159 | 0.877 | 6 | 0 |
| Grade de limiar (principal) | PrivBayes | B | 50% | MLP | 11 | 0.026 ± 0.060 | 0.570 | 0.581 | 7 | 0 |
| Grade de limiar (principal) | PrivBayes | C | real (~2,5%) | Regressão logística | 11 | 0.017 ± 0.079 | 0.272 | 0.791 | 6 | 0 |
| Grade de limiar (principal) | PrivBayes | C | real (~2,5%) | MLP | 11 | 0.020 ± 0.059 | 0.436 | 0.672 | 7 | 0 |
| Grade de limiar (principal) | PrivBayes | C | 50% | Regressão logística | 11 | -0.001 ± 0.075 | -0.019 | 0.986 | 6 | 0 |
| Grade de limiar (principal) | PrivBayes | C | 50% | MLP | 11 | 0.024 ± 0.048 | 0.652 | 0.529 | 6 | 1 |
| Grade de limiar (principal) | GReaT | B | real (~2,5%) | Regressão logística | 11 | -0.010 ± 0.069 | -0.196 | 0.849 | 5 | 1 |
| Grade de limiar (principal) | GReaT | B | real (~2,5%) | MLP | 11 | -0.020 ± 0.017 | -1.553 | 0.152 | 1 | 0 |
| Grade de limiar (principal) | GReaT | B | 50% | Regressão logística | 11 | 0.025 ± 0.077 | 0.424 | 0.681 | 8 | 0 |
| Grade de limiar (principal) | GReaT | B | 50% | MLP | 11 | 0.056 ± 0.035 | 2.049 | 0.068 | 11 | 0 |
| Grade de limiar (principal) | GReaT | C | real (~2,5%) | Regressão logística | 11 | 0.015 ± 0.059 | 0.327 | 0.751 | 6 | 0 |
| Grade de limiar (principal) | GReaT | C | real (~2,5%) | MLP | 11 | -0.009 ± 0.026 | -0.467 | 0.650 | 4 | 0 |
| Grade de limiar (principal) | GReaT | C | 50% | Regressão logística | 11 | -0.007 ± 0.066 | -0.131 | 0.899 | 7 | 0 |
| Grade de limiar (principal) | GReaT | C | 50% | MLP | 11 | 0.054 ± 0.053 | 1.319 | 0.217 | 8 | 1 |
| Limiar 0,5 (secundária) | ADASYN | C | auto (ADASYN) | Regressão logística | 11 | 0.038 ± 0.107 | 0.462 | 0.654 | 8 | 0 |
| Limiar 0,5 (secundária) | ADASYN | C | auto (ADASYN) | MLP | 11 | 0.044 ± 0.069 | 0.819 | 0.432 | 7 | 0 |
| Limiar 0,5 (secundária) | Cópula | B | real (~2,5%) | Regressão logística | 11 | 0.019 ± 0.077 | 0.315 | 0.759 | 6 | 0 |
| Limiar 0,5 (secundária) | Cópula | B | real (~2,5%) | MLP | 11 | -0.003 ± 0.008 | -0.447 | 0.664 | 1 | 6 |
| Limiar 0,5 (secundária) | Cópula | B | 50% | Regressão logística | 11 | 0.018 ± 0.058 | 0.397 | 0.700 | 8 | 0 |
| Limiar 0,5 (secundária) | Cópula | B | 50% | MLP | 11 | 0.042 ± 0.038 | 1.466 | 0.173 | 10 | 0 |
| Limiar 0,5 (secundária) | Cópula | C | real (~2,5%) | Regressão logística | 11 | 0.013 ± 0.092 | 0.177 | 0.863 | 4 | 2 |
| Limiar 0,5 (secundária) | Cópula | C | real (~2,5%) | MLP | 11 | 0.000 ± 0.001 | 0.392 | 0.703 | 1 | 10 |
| Limiar 0,5 (secundária) | Cópula | C | 50% | Regressão logística | 11 | 0.026 ± 0.074 | 0.455 | 0.659 | 8 | 0 |
| Limiar 0,5 (secundária) | Cópula | C | 50% | MLP | 11 | 0.027 ± 0.071 | 0.489 | 0.636 | 5 | 0 |
| Limiar 0,5 (secundária) | VAE | B | real (~2,5%) | Regressão logística | 11 | -0.003 ± 0.065 | -0.050 | 0.961 | 5 | 0 |
| Limiar 0,5 (secundária) | VAE | B | real (~2,5%) | MLP | 11 | -0.002 ± 0.041 | -0.053 | 0.959 | 3 | 0 |
| Limiar 0,5 (secundária) | VAE | B | 50% | Regressão logística | 11 | -0.016 ± 0.055 | -0.370 | 0.719 | 7 | 0 |
| Limiar 0,5 (secundária) | VAE | B | 50% | MLP | 11 | 0.011 ± 0.010 | 1.361 | 0.203 | 10 | 0 |
| Limiar 0,5 (secundária) | VAE | C | real (~2,5%) | Regressão logística | 11 | 0.008 ± 0.085 | 0.127 | 0.901 | 5 | 1 |
| Limiar 0,5 (secundária) | VAE | C | real (~2,5%) | MLP | 11 | 0.001 ± 0.003 | 0.477 | 0.644 | 3 | 7 |
| Limiar 0,5 (secundária) | VAE | C | 50% | Regressão logística | 11 | 0.031 ± 0.081 | 0.503 | 0.626 | 5 | 0 |
| Limiar 0,5 (secundária) | VAE | C | 50% | MLP | 11 | 0.006 ± 0.039 | 0.213 | 0.836 | 4 | 0 |
| Limiar 0,5 (secundária) | GAN | B | real (~2,5%) | Regressão logística | 11 | -0.019 ± 0.082 | -0.302 | 0.769 | 5 | 0 |
| Limiar 0,5 (secundária) | GAN | B | real (~2,5%) | MLP | 11 | -0.005 ± 0.009 | -0.710 | 0.494 | 1 | 6 |
| Limiar 0,5 (secundária) | GAN | B | 50% | Regressão logística | 11 | 0.013 ± 0.071 | 0.238 | 0.816 | 8 | 0 |
| Limiar 0,5 (secundária) | GAN | B | 50% | MLP | 11 | 0.050 ± 0.040 | 1.625 | 0.135 | 9 | 0 |
| Limiar 0,5 (secundária) | GAN | C | real (~2,5%) | Regressão logística | 11 | -0.008 ± 0.076 | -0.143 | 0.889 | 4 | 3 |
| Limiar 0,5 (secundária) | GAN | C | real (~2,5%) | MLP | 11 | 0.001 ± 0.004 | 0.248 | 0.809 | 2 | 7 |
| Limiar 0,5 (secundária) | GAN | C | 50% | Regressão logística | 11 | 0.019 ± 0.096 | 0.253 | 0.806 | 6 | 0 |
| Limiar 0,5 (secundária) | GAN | C | 50% | MLP | 11 | 0.009 ± 0.044 | 0.274 | 0.790 | 4 | 0 |
| Limiar 0,5 (secundária) | PrivBayes | B | real (~2,5%) | Regressão logística | 11 | -0.000 ± 0.083 | -0.005 | 0.996 | 5 | 0 |
| Limiar 0,5 (secundária) | PrivBayes | B | real (~2,5%) | MLP | 11 | -0.004 ± 0.007 | -0.759 | 0.465 | 1 | 4 |
| Limiar 0,5 (secundária) | PrivBayes | B | 50% | Regressão logística | 11 | 0.004 ± 0.080 | 0.063 | 0.951 | 4 | 1 |
| Limiar 0,5 (secundária) | PrivBayes | B | 50% | MLP | 11 | 0.022 ± 0.058 | 0.495 | 0.631 | 5 | 0 |
| Limiar 0,5 (secundária) | PrivBayes | C | real (~2,5%) | Regressão logística | 11 | -0.011 ± 0.062 | -0.219 | 0.831 | 3 | 5 |
| Limiar 0,5 (secundária) | PrivBayes | C | real (~2,5%) | MLP | 11 | 0.001 ± 0.002 | 0.918 | 0.380 | 4 | 7 |
| Limiar 0,5 (secundária) | PrivBayes | C | 50% | Regressão logística | 11 | 0.020 ± 0.098 | 0.270 | 0.793 | 4 | 3 |
| Limiar 0,5 (secundária) | PrivBayes | C | 50% | MLP | 11 | 0.021 ± 0.034 | 0.825 | 0.429 | 6 | 1 |
| Limiar 0,5 (secundária) | GReaT | B | real (~2,5%) | Regressão logística | 11 | -0.012 ± 0.086 | -0.176 | 0.864 | 4 | 2 |
| Limiar 0,5 (secundária) | GReaT | B | real (~2,5%) | MLP | 11 | -0.002 ± 0.011 | -0.246 | 0.810 | 3 | 5 |
| Limiar 0,5 (secundária) | GReaT | B | 50% | Regressão logística | 11 | 0.035 ± 0.092 | 0.499 | 0.629 | 8 | 0 |
| Limiar 0,5 (secundária) | GReaT | B | 50% | MLP | 11 | 0.056 ± 0.050 | 1.469 | 0.173 | 11 | 0 |
| Limiar 0,5 (secundária) | GReaT | C | real (~2,5%) | Regressão logística | 11 | 0.040 ± 0.106 | 0.490 | 0.635 | 5 | 0 |
| Limiar 0,5 (secundária) | GReaT | C | real (~2,5%) | MLP | 11 | 0.002 ± 0.004 | 0.700 | 0.500 | 3 | 8 |
| Limiar 0,5 (secundária) | GReaT | C | 50% | Regressão logística | 11 | 0.008 ± 0.084 | 0.129 | 0.900 | 5 | 0 |
| Limiar 0,5 (secundária) | GReaT | C | 50% | MLP | 11 | 0.031 ± 0.061 | 0.655 | 0.528 | 7 | 0 |


## (c) Parâmetros escolhidos: frequência de cada valor entre as 11 partições

_Descritivo: a escolha é instável (~11 positivos na validação) e não indica o melhor parâmetro._

| Seleção | Método | Cenário | Prevalência sintética | Modelo | Parâmetro | Valores escolhidos (frequência nas 11) |
|---|---|---|---|---|---|---|
| Grade de limiar (principal) | Baseline real (A) | A | - | Regressão logística | classificador.C | 10 (4); 1 (3); 0.1 (2); 100 (2) |
| Grade de limiar (principal) | Baseline real (A) | A | - | Regressão logística | limiar | 0.5 (4); 0.1 (3); 0.2 (2); 0.05 (1); 0.4 (1) |
| Grade de limiar (principal) | Baseline real (A) | A | - | MLP | classificador.alpha | 0.001 (6); 0.0001 (4); 0.01 (1) |
| Grade de limiar (principal) | Baseline real (A) | A | - | MLP | classificador.hidden_layer_sizes | [64, 32] (6); [32] (4); [64] (1) |
| Grade de limiar (principal) | Baseline real (A) | A | - | MLP | limiar | 0.2 (5); 0.4 (3); 0.5 (2); 0.3 (1) |
| Grade de limiar (principal) | ADASYN | C | auto (ADASYN) | Regressão logística | classificador.C | 100 (4); 0.001 (2); 0.1 (2); 10 (2); 0.01 (1) |
| Grade de limiar (principal) | ADASYN | C | auto (ADASYN) | Regressão logística | gerador.n_neighbors | 5 (5); 3 (3); 7 (3) |
| Grade de limiar (principal) | ADASYN | C | auto (ADASYN) | Regressão logística | gerador.sampling_strategy | 0.5 (11) |
| Grade de limiar (principal) | ADASYN | C | auto (ADASYN) | Regressão logística | limiar | 0.5 (8); 0.4 (2); 0.3 (1) |
| Grade de limiar (principal) | ADASYN | C | auto (ADASYN) | MLP | classificador.alpha | 0.0001 (5); 0.01 (5); 0.001 (1) |
| Grade de limiar (principal) | ADASYN | C | auto (ADASYN) | MLP | classificador.hidden_layer_sizes | [32] (6); [64] (3); [64, 32] (2) |
| Grade de limiar (principal) | ADASYN | C | auto (ADASYN) | MLP | gerador.n_neighbors | 3 (6); 5 (3); 7 (2) |
| Grade de limiar (principal) | ADASYN | C | auto (ADASYN) | MLP | gerador.sampling_strategy | 0.5 (6); auto (5) |
| Grade de limiar (principal) | ADASYN | C | auto (ADASYN) | MLP | limiar | 0.5 (6); 0.3 (2); 0.4 (2); 0.05 (1) |
| Grade de limiar (principal) | Cópula | B | real (~2,5%) | Regressão logística | classificador.C | 1 (4); 100 (4); 0.01 (2); 0.1 (1) |
| Grade de limiar (principal) | Cópula | B | real (~2,5%) | Regressão logística | gerador.distribuicao | norm (7); truncnorm (4) |
| Grade de limiar (principal) | Cópula | B | real (~2,5%) | Regressão logística | limiar | 0.5 (6); 0.05 (2); 0.3 (2); 0.4 (1) |
| Grade de limiar (principal) | Cópula | B | real (~2,5%) | MLP | classificador.alpha | 0.01 (5); 0.0001 (4); 0.001 (2) |
| Grade de limiar (principal) | Cópula | B | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [32] (6); [64, 32] (3); [64] (2) |
| Grade de limiar (principal) | Cópula | B | real (~2,5%) | MLP | gerador.distribuicao | norm (8); truncnorm (3) |
| Grade de limiar (principal) | Cópula | B | real (~2,5%) | MLP | limiar | 0.4 (7); 0.5 (2); 0.2 (1); 0.3 (1) |
| Grade de limiar (principal) | Cópula | B | 50% | Regressão logística | classificador.C | 0.01 (3); 10 (3); 100 (2); 0.001 (1); 0.1 (1); 1 (1) |
| Grade de limiar (principal) | Cópula | B | 50% | Regressão logística | gerador.distribuicao | norm (9); truncnorm (2) |
| Grade de limiar (principal) | Cópula | B | 50% | Regressão logística | limiar | 0.5 (6); 0.4 (3); 0.2 (1); 0.3 (1) |
| Grade de limiar (principal) | Cópula | B | 50% | MLP | classificador.alpha | 0.0001 (6); 0.01 (4); 0.001 (1) |
| Grade de limiar (principal) | Cópula | B | 50% | MLP | classificador.hidden_layer_sizes | [64] (7); [32] (4) |
| Grade de limiar (principal) | Cópula | B | 50% | MLP | gerador.distribuicao | norm (8); truncnorm (3) |
| Grade de limiar (principal) | Cópula | B | 50% | MLP | limiar | 0.5 (6); 0.2 (2); 0.4 (2); 0.1 (1) |
| Grade de limiar (principal) | Cópula | C | real (~2,5%) | Regressão logística | classificador.C | 0.1 (3); 1 (3); 0.01 (2); 10 (2); 100 (1) |
| Grade de limiar (principal) | Cópula | C | real (~2,5%) | Regressão logística | gerador.distribuicao | truncnorm (6); norm (5) |
| Grade de limiar (principal) | Cópula | C | real (~2,5%) | Regressão logística | limiar | 0.05 (3); 0.1 (2); 0.2 (2); 0.3 (2); 0.4 (2) |
| Grade de limiar (principal) | Cópula | C | real (~2,5%) | MLP | classificador.alpha | 0.0001 (9); 0.001 (1); 0.01 (1) |
| Grade de limiar (principal) | Cópula | C | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [32] (5); [64, 32] (5); [64] (1) |
| Grade de limiar (principal) | Cópula | C | real (~2,5%) | MLP | gerador.distribuicao | norm (10); truncnorm (1) |
| Grade de limiar (principal) | Cópula | C | real (~2,5%) | MLP | limiar | 0.2 (4); 0.4 (3); 0.3 (2); 0.5 (2) |
| Grade de limiar (principal) | Cópula | C | 50% | Regressão logística | classificador.C | 0.001 (5); 1 (2); 10 (2); 100 (2) |
| Grade de limiar (principal) | Cópula | C | 50% | Regressão logística | gerador.distribuicao | truncnorm (6); norm (5) |
| Grade de limiar (principal) | Cópula | C | 50% | Regressão logística | limiar | 0.5 (8); 0.4 (2); 0.2 (1) |
| Grade de limiar (principal) | Cópula | C | 50% | MLP | classificador.alpha | 0.001 (5); 0.0001 (3); 0.01 (3) |
| Grade de limiar (principal) | Cópula | C | 50% | MLP | classificador.hidden_layer_sizes | [64] (5); [64, 32] (4); [32] (2) |
| Grade de limiar (principal) | Cópula | C | 50% | MLP | gerador.distribuicao | truncnorm (6); norm (5) |
| Grade de limiar (principal) | Cópula | C | 50% | MLP | limiar | 0.5 (4); 0.3 (2); 0.4 (2); 0.05 (1); 0.1 (1); 0.2 (1) |
| Grade de limiar (principal) | VAE | B | real (~2,5%) | Regressão logística | classificador.C | 0.01 (7); 0.1 (3); 10 (1) |
| Grade de limiar (principal) | VAE | B | real (~2,5%) | Regressão logística | gerador.embedding_dim | 128 (6); 64 (5) |
| Grade de limiar (principal) | VAE | B | real (~2,5%) | Regressão logística | limiar | 0.5 (5); 0.1 (2); 0.2 (2); 0.3 (2) |
| Grade de limiar (principal) | VAE | B | real (~2,5%) | MLP | classificador.alpha | 0.0001 (5); 0.01 (4); 0.001 (2) |
| Grade de limiar (principal) | VAE | B | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [32] (8); [64, 32] (2); [64] (1) |
| Grade de limiar (principal) | VAE | B | real (~2,5%) | MLP | gerador.embedding_dim | 64 (6); 128 (5) |
| Grade de limiar (principal) | VAE | B | real (~2,5%) | MLP | limiar | 0.5 (6); 0.4 (4); 0.3 (1) |
| Grade de limiar (principal) | VAE | B | 50% | Regressão logística | classificador.C | 100 (5); 10 (4); 0.1 (1); 1 (1) |
| Grade de limiar (principal) | VAE | B | 50% | Regressão logística | gerador.embedding_dim | 64 (7); 128 (4) |
| Grade de limiar (principal) | VAE | B | 50% | Regressão logística | limiar | 0.5 (5); 0.4 (2); 0.05 (1); 0.1 (1); 0.2 (1); 0.3 (1) |
| Grade de limiar (principal) | VAE | B | 50% | MLP | classificador.alpha | 0.01 (6); 0.001 (3); 0.0001 (2) |
| Grade de limiar (principal) | VAE | B | 50% | MLP | classificador.hidden_layer_sizes | [32] (9); [64, 32] (1); [64] (1) |
| Grade de limiar (principal) | VAE | B | 50% | MLP | gerador.embedding_dim | 64 (7); 128 (4) |
| Grade de limiar (principal) | VAE | B | 50% | MLP | limiar | 0.5 (9); 0.3 (1); 0.4 (1) |
| Grade de limiar (principal) | VAE | C | real (~2,5%) | Regressão logística | classificador.C | 0.1 (4); 1 (3); 100 (2); 0.01 (1); 10 (1) |
| Grade de limiar (principal) | VAE | C | real (~2,5%) | Regressão logística | gerador.embedding_dim | 64 (6); 128 (5) |
| Grade de limiar (principal) | VAE | C | real (~2,5%) | Regressão logística | limiar | 0.1 (3); 0.5 (3); 0.2 (2); 0.3 (2); 0.05 (1) |
| Grade de limiar (principal) | VAE | C | real (~2,5%) | MLP | classificador.alpha | 0.0001 (6); 0.001 (3); 0.01 (2) |
| Grade de limiar (principal) | VAE | C | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [32] (6); [64, 32] (3); [64] (2) |
| Grade de limiar (principal) | VAE | C | real (~2,5%) | MLP | gerador.embedding_dim | 128 (7); 64 (4) |
| Grade de limiar (principal) | VAE | C | real (~2,5%) | MLP | limiar | 0.3 (4); 0.2 (2); 0.4 (2); 0.5 (2); 0.1 (1) |
| Grade de limiar (principal) | VAE | C | 50% | Regressão logística | classificador.C | 100 (4); 0.001 (3); 1 (3); 10 (1) |
| Grade de limiar (principal) | VAE | C | 50% | Regressão logística | gerador.embedding_dim | 128 (8); 64 (3) |
| Grade de limiar (principal) | VAE | C | 50% | Regressão logística | limiar | 0.5 (6); 0.2 (2); 0.05 (1); 0.3 (1); 0.4 (1) |
| Grade de limiar (principal) | VAE | C | 50% | MLP | classificador.alpha | 0.0001 (4); 0.01 (4); 0.001 (3) |
| Grade de limiar (principal) | VAE | C | 50% | MLP | classificador.hidden_layer_sizes | [64, 32] (7); [32] (3); [64] (1) |
| Grade de limiar (principal) | VAE | C | 50% | MLP | gerador.embedding_dim | 128 (9); 64 (2) |
| Grade de limiar (principal) | VAE | C | 50% | MLP | limiar | 0.5 (5); 0.3 (3); 0.1 (2); 0.05 (1) |
| Grade de limiar (principal) | GAN | B | real (~2,5%) | Regressão logística | classificador.C | 1 (4); 0.1 (3); 10 (2); 0.01 (1); 100 (1) |
| Grade de limiar (principal) | GAN | B | real (~2,5%) | Regressão logística | gerador.discriminator_steps | 1 (9); 5 (2) |
| Grade de limiar (principal) | GAN | B | real (~2,5%) | Regressão logística | limiar | 0.4 (4); 0.1 (3); 0.5 (3); 0.3 (1) |
| Grade de limiar (principal) | GAN | B | real (~2,5%) | MLP | classificador.alpha | 0.0001 (6); 0.01 (4); 0.001 (1) |
| Grade de limiar (principal) | GAN | B | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [32] (7); [64, 32] (2); [64] (2) |
| Grade de limiar (principal) | GAN | B | real (~2,5%) | MLP | gerador.discriminator_steps | 1 (8); 5 (3) |
| Grade de limiar (principal) | GAN | B | real (~2,5%) | MLP | limiar | 0.4 (4); 0.2 (2); 0.3 (2); 0.5 (2); 0.05 (1) |
| Grade de limiar (principal) | GAN | B | 50% | Regressão logística | classificador.C | 0.01 (4); 0.1 (3); 1 (2); 10 (1); 100 (1) |
| Grade de limiar (principal) | GAN | B | 50% | Regressão logística | gerador.discriminator_steps | 5 (7); 1 (4) |
| Grade de limiar (principal) | GAN | B | 50% | Regressão logística | limiar | 0.5 (7); 0.4 (2); 0.1 (1); 0.3 (1) |
| Grade de limiar (principal) | GAN | B | 50% | MLP | classificador.alpha | 0.001 (4); 0.01 (4); 0.0001 (3) |
| Grade de limiar (principal) | GAN | B | 50% | MLP | classificador.hidden_layer_sizes | [64, 32] (7); [64] (3); [32] (1) |
| Grade de limiar (principal) | GAN | B | 50% | MLP | gerador.discriminator_steps | 5 (8); 1 (3) |
| Grade de limiar (principal) | GAN | B | 50% | MLP | limiar | 0.5 (6); 0.4 (4); 0.1 (1) |
| Grade de limiar (principal) | GAN | C | real (~2,5%) | Regressão logística | classificador.C | 10 (4); 100 (3); 1 (2); 0.01 (1); 0.1 (1) |
| Grade de limiar (principal) | GAN | C | real (~2,5%) | Regressão logística | gerador.discriminator_steps | 1 (9); 5 (2) |
| Grade de limiar (principal) | GAN | C | real (~2,5%) | Regressão logística | limiar | 0.1 (3); 0.05 (2); 0.2 (2); 0.4 (2); 0.5 (2) |
| Grade de limiar (principal) | GAN | C | real (~2,5%) | MLP | classificador.alpha | 0.0001 (9); 0.001 (1); 0.01 (1) |
| Grade de limiar (principal) | GAN | C | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [32] (6); [64, 32] (3); [64] (2) |
| Grade de limiar (principal) | GAN | C | real (~2,5%) | MLP | gerador.discriminator_steps | 1 (9); 5 (2) |
| Grade de limiar (principal) | GAN | C | real (~2,5%) | MLP | limiar | 0.2 (4); 0.3 (3); 0.4 (2); 0.05 (1); 0.5 (1) |
| Grade de limiar (principal) | GAN | C | 50% | Regressão logística | classificador.C | 0.001 (3); 0.1 (3); 10 (2); 100 (2); 0.01 (1) |
| Grade de limiar (principal) | GAN | C | 50% | Regressão logística | gerador.discriminator_steps | 1 (8); 5 (3) |
| Grade de limiar (principal) | GAN | C | 50% | Regressão logística | limiar | 0.4 (5); 0.5 (4); 0.05 (1); 0.2 (1) |
| Grade de limiar (principal) | GAN | C | 50% | MLP | classificador.alpha | 0.001 (5); 0.0001 (4); 0.01 (2) |
| Grade de limiar (principal) | GAN | C | 50% | MLP | classificador.hidden_layer_sizes | [64, 32] (4); [64] (4); [32] (3) |
| Grade de limiar (principal) | GAN | C | 50% | MLP | gerador.discriminator_steps | 1 (8); 5 (3) |
| Grade de limiar (principal) | GAN | C | 50% | MLP | limiar | 0.5 (6); 0.2 (2); 0.4 (2); 0.3 (1) |
| Grade de limiar (principal) | PrivBayes | B | real (~2,5%) | Regressão logística | classificador.C | 100 (4); 0.01 (2); 0.1 (2); 10 (2); 1 (1) |
| Grade de limiar (principal) | PrivBayes | B | real (~2,5%) | Regressão logística | gerador.epsilon | 10 (5); inf (5); 1 (1) |
| Grade de limiar (principal) | PrivBayes | B | real (~2,5%) | Regressão logística | gerador.k | 1 (11) |
| Grade de limiar (principal) | PrivBayes | B | real (~2,5%) | Regressão logística | limiar | 0.1 (3); 0.05 (2); 0.3 (2); 0.4 (2); 0.2 (1); 0.5 (1) |
| Grade de limiar (principal) | PrivBayes | B | real (~2,5%) | MLP | classificador.alpha | 0.0001 (5); 0.01 (4); 0.001 (2) |
| Grade de limiar (principal) | PrivBayes | B | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [32] (5); [64, 32] (3); [64] (3) |
| Grade de limiar (principal) | PrivBayes | B | real (~2,5%) | MLP | gerador.epsilon | inf (7); 10 (3); 1 (1) |
| Grade de limiar (principal) | PrivBayes | B | real (~2,5%) | MLP | gerador.k | 1 (11) |
| Grade de limiar (principal) | PrivBayes | B | real (~2,5%) | MLP | limiar | 0.5 (4); 0.2 (3); 0.1 (2); 0.4 (2) |
| Grade de limiar (principal) | PrivBayes | B | 50% | Regressão logística | classificador.C | 0.1 (4); 100 (4); 10 (2); 1 (1) |
| Grade de limiar (principal) | PrivBayes | B | 50% | Regressão logística | gerador.epsilon | 10 (7); inf (4) |
| Grade de limiar (principal) | PrivBayes | B | 50% | Regressão logística | gerador.k | 1 (11) |
| Grade de limiar (principal) | PrivBayes | B | 50% | Regressão logística | limiar | 0.5 (6); 0.2 (2); 0.3 (2); 0.1 (1) |
| Grade de limiar (principal) | PrivBayes | B | 50% | MLP | classificador.alpha | 0.0001 (6); 0.01 (4); 0.001 (1) |
| Grade de limiar (principal) | PrivBayes | B | 50% | MLP | classificador.hidden_layer_sizes | [64] (7); [64, 32] (3); [32] (1) |
| Grade de limiar (principal) | PrivBayes | B | 50% | MLP | gerador.epsilon | 10 (7); inf (4) |
| Grade de limiar (principal) | PrivBayes | B | 50% | MLP | gerador.k | 1 (11) |
| Grade de limiar (principal) | PrivBayes | B | 50% | MLP | limiar | 0.5 (5); 0.4 (3); 0.1 (1); 0.2 (1); 0.3 (1) |
| Grade de limiar (principal) | PrivBayes | C | real (~2,5%) | Regressão logística | classificador.C | 1 (3); 10 (3); 0.1 (2); 100 (2); 0.01 (1) |
| Grade de limiar (principal) | PrivBayes | C | real (~2,5%) | Regressão logística | gerador.epsilon | 1 (5); 10 (3); inf (3) |
| Grade de limiar (principal) | PrivBayes | C | real (~2,5%) | Regressão logística | gerador.k | 1 (11) |
| Grade de limiar (principal) | PrivBayes | C | real (~2,5%) | Regressão logística | limiar | 0.05 (3); 0.2 (3); 0.3 (3); 0.1 (2) |
| Grade de limiar (principal) | PrivBayes | C | real (~2,5%) | MLP | classificador.alpha | 0.0001 (5); 0.01 (5); 0.001 (1) |
| Grade de limiar (principal) | PrivBayes | C | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [64] (5); [32] (4); [64, 32] (2) |
| Grade de limiar (principal) | PrivBayes | C | real (~2,5%) | MLP | gerador.epsilon | 1 (5); 10 (4); inf (2) |
| Grade de limiar (principal) | PrivBayes | C | real (~2,5%) | MLP | gerador.k | 1 (11) |
| Grade de limiar (principal) | PrivBayes | C | real (~2,5%) | MLP | limiar | 0.2 (4); 0.1 (3); 0.5 (2); 0.3 (1); 0.4 (1) |
| Grade de limiar (principal) | PrivBayes | C | 50% | Regressão logística | classificador.C | 0.001 (3); 1 (3); 10 (3); 0.1 (2) |
| Grade de limiar (principal) | PrivBayes | C | 50% | Regressão logística | gerador.epsilon | 1 (5); 10 (4); inf (2) |
| Grade de limiar (principal) | PrivBayes | C | 50% | Regressão logística | gerador.k | 1 (11) |
| Grade de limiar (principal) | PrivBayes | C | 50% | Regressão logística | limiar | 0.1 (3); 0.4 (3); 0.3 (2); 0.05 (1); 0.2 (1); 0.5 (1) |
| Grade de limiar (principal) | PrivBayes | C | 50% | MLP | classificador.alpha | 0.001 (4); 0.01 (4); 0.0001 (3) |
| Grade de limiar (principal) | PrivBayes | C | 50% | MLP | classificador.hidden_layer_sizes | [32] (5); [64] (4); [64, 32] (2) |
| Grade de limiar (principal) | PrivBayes | C | 50% | MLP | gerador.epsilon | 1 (5); 10 (4); inf (2) |
| Grade de limiar (principal) | PrivBayes | C | 50% | MLP | gerador.k | 1 (11) |
| Grade de limiar (principal) | PrivBayes | C | 50% | MLP | limiar | 0.4 (4); 0.2 (3); 0.3 (2); 0.5 (2) |
| Grade de limiar (principal) | GReaT | B | real (~2,5%) | Regressão logística | classificador.C | 0.1 (4); 10 (3); 1 (2); 100 (2) |
| Grade de limiar (principal) | GReaT | B | real (~2,5%) | Regressão logística | gerador.amostrador | virgula (11) |
| Grade de limiar (principal) | GReaT | B | real (~2,5%) | Regressão logística | gerador.float_precision | 2 (11) |
| Grade de limiar (principal) | GReaT | B | real (~2,5%) | Regressão logística | gerador.max_length | 700 (11) |
| Grade de limiar (principal) | GReaT | B | real (~2,5%) | Regressão logística | gerador.temperatura | 1.0 (11) |
| Grade de limiar (principal) | GReaT | B | real (~2,5%) | Regressão logística | limiar | 0.05 (4); 0.5 (4); 0.2 (2); 0.1 (1) |
| Grade de limiar (principal) | GReaT | B | real (~2,5%) | MLP | classificador.alpha | 0.0001 (5); 0.001 (3); 0.01 (3) |
| Grade de limiar (principal) | GReaT | B | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [32] (5); [64, 32] (4); [64] (2) |
| Grade de limiar (principal) | GReaT | B | real (~2,5%) | MLP | gerador.amostrador | virgula (11) |
| Grade de limiar (principal) | GReaT | B | real (~2,5%) | MLP | gerador.float_precision | 2 (11) |
| Grade de limiar (principal) | GReaT | B | real (~2,5%) | MLP | gerador.max_length | 700 (11) |
| Grade de limiar (principal) | GReaT | B | real (~2,5%) | MLP | gerador.temperatura | 1.0 (11) |
| Grade de limiar (principal) | GReaT | B | real (~2,5%) | MLP | limiar | 0.4 (5); 0.3 (2); 0.5 (2); 0.1 (1); 0.2 (1) |
| Grade de limiar (principal) | GReaT | B | 50% | Regressão logística | classificador.C | 0.1 (4); 1 (2); 10 (2); 100 (2); 0.01 (1) |
| Grade de limiar (principal) | GReaT | B | 50% | Regressão logística | gerador.amostrador | virgula (11) |
| Grade de limiar (principal) | GReaT | B | 50% | Regressão logística | gerador.float_precision | 2 (11) |
| Grade de limiar (principal) | GReaT | B | 50% | Regressão logística | gerador.max_length | 700 (11) |
| Grade de limiar (principal) | GReaT | B | 50% | Regressão logística | gerador.temperatura | 1.0 (11) |
| Grade de limiar (principal) | GReaT | B | 50% | Regressão logística | limiar | 0.5 (6); 0.4 (3); 0.2 (1); 0.3 (1) |
| Grade de limiar (principal) | GReaT | B | 50% | MLP | classificador.alpha | 0.0001 (6); 0.001 (3); 0.01 (2) |
| Grade de limiar (principal) | GReaT | B | 50% | MLP | classificador.hidden_layer_sizes | [32] (4); [64] (4); [64, 32] (3) |
| Grade de limiar (principal) | GReaT | B | 50% | MLP | gerador.amostrador | virgula (11) |
| Grade de limiar (principal) | GReaT | B | 50% | MLP | gerador.float_precision | 2 (11) |
| Grade de limiar (principal) | GReaT | B | 50% | MLP | gerador.max_length | 700 (11) |
| Grade de limiar (principal) | GReaT | B | 50% | MLP | gerador.temperatura | 1.0 (11) |
| Grade de limiar (principal) | GReaT | B | 50% | MLP | limiar | 0.5 (7); 0.2 (2); 0.3 (2) |
| Grade de limiar (principal) | GReaT | C | real (~2,5%) | Regressão logística | classificador.C | 10 (4); 100 (4); 1 (2); 0.01 (1) |
| Grade de limiar (principal) | GReaT | C | real (~2,5%) | Regressão logística | gerador.amostrador | virgula (11) |
| Grade de limiar (principal) | GReaT | C | real (~2,5%) | Regressão logística | gerador.float_precision | 2 (11) |
| Grade de limiar (principal) | GReaT | C | real (~2,5%) | Regressão logística | gerador.max_length | 700 (11) |
| Grade de limiar (principal) | GReaT | C | real (~2,5%) | Regressão logística | gerador.temperatura | 1.0 (11) |
| Grade de limiar (principal) | GReaT | C | real (~2,5%) | Regressão logística | limiar | 0.05 (4); 0.5 (3); 0.1 (1); 0.2 (1); 0.3 (1); 0.4 (1) |
| Grade de limiar (principal) | GReaT | C | real (~2,5%) | MLP | classificador.alpha | 0.0001 (5); 0.001 (5); 0.01 (1) |
| Grade de limiar (principal) | GReaT | C | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [32] (6); [64, 32] (3); [64] (2) |
| Grade de limiar (principal) | GReaT | C | real (~2,5%) | MLP | gerador.amostrador | virgula (11) |
| Grade de limiar (principal) | GReaT | C | real (~2,5%) | MLP | gerador.float_precision | 2 (11) |
| Grade de limiar (principal) | GReaT | C | real (~2,5%) | MLP | gerador.max_length | 700 (11) |
| Grade de limiar (principal) | GReaT | C | real (~2,5%) | MLP | gerador.temperatura | 1.0 (11) |
| Grade de limiar (principal) | GReaT | C | real (~2,5%) | MLP | limiar | 0.4 (5); 0.2 (4); 0.1 (2) |
| Grade de limiar (principal) | GReaT | C | 50% | Regressão logística | classificador.C | 0.01 (3); 0.001 (2); 0.1 (2); 10 (2); 1 (1); 100 (1) |
| Grade de limiar (principal) | GReaT | C | 50% | Regressão logística | gerador.amostrador | virgula (11) |
| Grade de limiar (principal) | GReaT | C | 50% | Regressão logística | gerador.float_precision | 2 (11) |
| Grade de limiar (principal) | GReaT | C | 50% | Regressão logística | gerador.max_length | 700 (11) |
| Grade de limiar (principal) | GReaT | C | 50% | Regressão logística | gerador.temperatura | 1.0 (11) |
| Grade de limiar (principal) | GReaT | C | 50% | Regressão logística | limiar | 0.1 (3); 0.4 (3); 0.3 (2); 0.5 (2); 0.2 (1) |
| Grade de limiar (principal) | GReaT | C | 50% | MLP | classificador.alpha | 0.0001 (4); 0.01 (4); 0.001 (3) |
| Grade de limiar (principal) | GReaT | C | 50% | MLP | classificador.hidden_layer_sizes | [64, 32] (5); [32] (4); [64] (2) |
| Grade de limiar (principal) | GReaT | C | 50% | MLP | gerador.amostrador | virgula (11) |
| Grade de limiar (principal) | GReaT | C | 50% | MLP | gerador.float_precision | 2 (11) |
| Grade de limiar (principal) | GReaT | C | 50% | MLP | gerador.max_length | 700 (11) |
| Grade de limiar (principal) | GReaT | C | 50% | MLP | gerador.temperatura | 1.0 (11) |
| Grade de limiar (principal) | GReaT | C | 50% | MLP | limiar | 0.3 (3); 0.5 (3); 0.4 (2); 0.05 (1); 0.1 (1); 0.2 (1) |
| Limiar 0,5 (secundária) | Baseline real (A) | A | - | Regressão logística | classificador.C | 1 (4); 10 (3); 0.1 (2); 100 (2) |
| Limiar 0,5 (secundária) | Baseline real (A) | A | - | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | Baseline real (A) | A | - | MLP | classificador.alpha | 0.0001 (5); 0.001 (3); 0.01 (3) |
| Limiar 0,5 (secundária) | Baseline real (A) | A | - | MLP | classificador.hidden_layer_sizes | [64] (6); [64, 32] (3); [32] (2) |
| Limiar 0,5 (secundária) | Baseline real (A) | A | - | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | ADASYN | C | auto (ADASYN) | Regressão logística | classificador.C | 100 (4); 0.001 (2); 0.1 (2); 10 (2); 0.01 (1) |
| Limiar 0,5 (secundária) | ADASYN | C | auto (ADASYN) | Regressão logística | gerador.n_neighbors | 5 (5); 3 (4); 7 (2) |
| Limiar 0,5 (secundária) | ADASYN | C | auto (ADASYN) | Regressão logística | gerador.sampling_strategy | 0.5 (9); auto (2) |
| Limiar 0,5 (secundária) | ADASYN | C | auto (ADASYN) | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | ADASYN | C | auto (ADASYN) | MLP | classificador.alpha | 0.01 (8); 0.0001 (2); 0.001 (1) |
| Limiar 0,5 (secundária) | ADASYN | C | auto (ADASYN) | MLP | classificador.hidden_layer_sizes | [32] (5); [64, 32] (4); [64] (2) |
| Limiar 0,5 (secundária) | ADASYN | C | auto (ADASYN) | MLP | gerador.n_neighbors | 3 (5); 7 (5); 5 (1) |
| Limiar 0,5 (secundária) | ADASYN | C | auto (ADASYN) | MLP | gerador.sampling_strategy | 0.5 (7); auto (4) |
| Limiar 0,5 (secundária) | ADASYN | C | auto (ADASYN) | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | Cópula | B | real (~2,5%) | Regressão logística | classificador.C | 10 (4); 100 (4); 1 (3) |
| Limiar 0,5 (secundária) | Cópula | B | real (~2,5%) | Regressão logística | gerador.distribuicao | norm (6); truncnorm (5) |
| Limiar 0,5 (secundária) | Cópula | B | real (~2,5%) | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | Cópula | B | real (~2,5%) | MLP | classificador.alpha | 0.01 (5); 0.0001 (4); 0.001 (2) |
| Limiar 0,5 (secundária) | Cópula | B | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [32] (7); [64, 32] (3); [64] (1) |
| Limiar 0,5 (secundária) | Cópula | B | real (~2,5%) | MLP | gerador.distribuicao | norm (8); truncnorm (3) |
| Limiar 0,5 (secundária) | Cópula | B | real (~2,5%) | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | Cópula | B | 50% | Regressão logística | classificador.C | 100 (5); 0.01 (2); 1 (2); 0.001 (1); 10 (1) |
| Limiar 0,5 (secundária) | Cópula | B | 50% | Regressão logística | gerador.distribuicao | norm (9); truncnorm (2) |
| Limiar 0,5 (secundária) | Cópula | B | 50% | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | Cópula | B | 50% | MLP | classificador.alpha | 0.001 (4); 0.01 (4); 0.0001 (3) |
| Limiar 0,5 (secundária) | Cópula | B | 50% | MLP | classificador.hidden_layer_sizes | [64] (5); [32] (4); [64, 32] (2) |
| Limiar 0,5 (secundária) | Cópula | B | 50% | MLP | gerador.distribuicao | norm (8); truncnorm (3) |
| Limiar 0,5 (secundária) | Cópula | B | 50% | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | Cópula | C | real (~2,5%) | Regressão logística | classificador.C | 1 (3); 0.01 (2); 0.1 (2); 10 (2); 100 (2) |
| Limiar 0,5 (secundária) | Cópula | C | real (~2,5%) | Regressão logística | gerador.distribuicao | truncnorm (6); norm (5) |
| Limiar 0,5 (secundária) | Cópula | C | real (~2,5%) | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | Cópula | C | real (~2,5%) | MLP | classificador.alpha | 0.0001 (8); 0.001 (3) |
| Limiar 0,5 (secundária) | Cópula | C | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [64, 32] (4); [64] (4); [32] (3) |
| Limiar 0,5 (secundária) | Cópula | C | real (~2,5%) | MLP | gerador.distribuicao | norm (6); truncnorm (5) |
| Limiar 0,5 (secundária) | Cópula | C | real (~2,5%) | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | Cópula | C | 50% | Regressão logística | classificador.C | 0.001 (5); 100 (3); 10 (2); 1 (1) |
| Limiar 0,5 (secundária) | Cópula | C | 50% | Regressão logística | gerador.distribuicao | truncnorm (6); norm (5) |
| Limiar 0,5 (secundária) | Cópula | C | 50% | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | Cópula | C | 50% | MLP | classificador.alpha | 0.01 (6); 0.001 (3); 0.0001 (2) |
| Limiar 0,5 (secundária) | Cópula | C | 50% | MLP | classificador.hidden_layer_sizes | [64, 32] (5); [32] (3); [64] (3) |
| Limiar 0,5 (secundária) | Cópula | C | 50% | MLP | gerador.distribuicao | truncnorm (6); norm (5) |
| Limiar 0,5 (secundária) | Cópula | C | 50% | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | VAE | B | real (~2,5%) | Regressão logística | classificador.C | 0.1 (8); 0.01 (2); 10 (1) |
| Limiar 0,5 (secundária) | VAE | B | real (~2,5%) | Regressão logística | gerador.embedding_dim | 128 (6); 64 (5) |
| Limiar 0,5 (secundária) | VAE | B | real (~2,5%) | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | VAE | B | real (~2,5%) | MLP | classificador.alpha | 0.01 (5); 0.0001 (3); 0.001 (3) |
| Limiar 0,5 (secundária) | VAE | B | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [32] (7); [64, 32] (2); [64] (2) |
| Limiar 0,5 (secundária) | VAE | B | real (~2,5%) | MLP | gerador.embedding_dim | 64 (8); 128 (3) |
| Limiar 0,5 (secundária) | VAE | B | real (~2,5%) | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | VAE | B | 50% | Regressão logística | classificador.C | 100 (6); 1 (2); 0.001 (1); 0.1 (1); 10 (1) |
| Limiar 0,5 (secundária) | VAE | B | 50% | Regressão logística | gerador.embedding_dim | 64 (7); 128 (4) |
| Limiar 0,5 (secundária) | VAE | B | 50% | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | VAE | B | 50% | MLP | classificador.alpha | 0.01 (6); 0.001 (3); 0.0001 (2) |
| Limiar 0,5 (secundária) | VAE | B | 50% | MLP | classificador.hidden_layer_sizes | [32] (8); [64, 32] (2); [64] (1) |
| Limiar 0,5 (secundária) | VAE | B | 50% | MLP | gerador.embedding_dim | 64 (8); 128 (3) |
| Limiar 0,5 (secundária) | VAE | B | 50% | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | VAE | C | real (~2,5%) | Regressão logística | classificador.C | 1 (6); 10 (2); 100 (2); 0.1 (1) |
| Limiar 0,5 (secundária) | VAE | C | real (~2,5%) | Regressão logística | gerador.embedding_dim | 128 (7); 64 (4) |
| Limiar 0,5 (secundária) | VAE | C | real (~2,5%) | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | VAE | C | real (~2,5%) | MLP | classificador.alpha | 0.0001 (9); 0.001 (2) |
| Limiar 0,5 (secundária) | VAE | C | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [32] (5); [64, 32] (5); [64] (1) |
| Limiar 0,5 (secundária) | VAE | C | real (~2,5%) | MLP | gerador.embedding_dim | 128 (6); 64 (5) |
| Limiar 0,5 (secundária) | VAE | C | real (~2,5%) | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | VAE | C | 50% | Regressão logística | classificador.C | 1 (5); 100 (3); 0.001 (2); 10 (1) |
| Limiar 0,5 (secundária) | VAE | C | 50% | Regressão logística | gerador.embedding_dim | 128 (7); 64 (4) |
| Limiar 0,5 (secundária) | VAE | C | 50% | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | VAE | C | 50% | MLP | classificador.alpha | 0.01 (7); 0.001 (3); 0.0001 (1) |
| Limiar 0,5 (secundária) | VAE | C | 50% | MLP | classificador.hidden_layer_sizes | [64, 32] (7); [32] (2); [64] (2) |
| Limiar 0,5 (secundária) | VAE | C | 50% | MLP | gerador.embedding_dim | 128 (9); 64 (2) |
| Limiar 0,5 (secundária) | VAE | C | 50% | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | GAN | B | real (~2,5%) | Regressão logística | classificador.C | 10 (4); 100 (4); 1 (2); 0.1 (1) |
| Limiar 0,5 (secundária) | GAN | B | real (~2,5%) | Regressão logística | gerador.discriminator_steps | 1 (8); 5 (3) |
| Limiar 0,5 (secundária) | GAN | B | real (~2,5%) | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | GAN | B | real (~2,5%) | MLP | classificador.alpha | 0.01 (5); 0.0001 (3); 0.001 (3) |
| Limiar 0,5 (secundária) | GAN | B | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [64, 32] (5); [64] (4); [32] (2) |
| Limiar 0,5 (secundária) | GAN | B | real (~2,5%) | MLP | gerador.discriminator_steps | 1 (7); 5 (4) |
| Limiar 0,5 (secundária) | GAN | B | real (~2,5%) | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | GAN | B | 50% | Regressão logística | classificador.C | 0.01 (5); 0.1 (2); 1 (2); 10 (1); 100 (1) |
| Limiar 0,5 (secundária) | GAN | B | 50% | Regressão logística | gerador.discriminator_steps | 1 (7); 5 (4) |
| Limiar 0,5 (secundária) | GAN | B | 50% | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | GAN | B | 50% | MLP | classificador.alpha | 0.0001 (6); 0.01 (3); 0.001 (2) |
| Limiar 0,5 (secundária) | GAN | B | 50% | MLP | classificador.hidden_layer_sizes | [64, 32] (7); [64] (3); [32] (1) |
| Limiar 0,5 (secundária) | GAN | B | 50% | MLP | gerador.discriminator_steps | 5 (7); 1 (4) |
| Limiar 0,5 (secundária) | GAN | B | 50% | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | GAN | C | real (~2,5%) | Regressão logística | classificador.C | 0.1 (3); 0.01 (2); 1 (2); 10 (2); 100 (2) |
| Limiar 0,5 (secundária) | GAN | C | real (~2,5%) | Regressão logística | gerador.discriminator_steps | 1 (6); 5 (5) |
| Limiar 0,5 (secundária) | GAN | C | real (~2,5%) | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | GAN | C | real (~2,5%) | MLP | classificador.alpha | 0.0001 (7); 0.001 (2); 0.01 (2) |
| Limiar 0,5 (secundária) | GAN | C | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [32] (7); [64, 32] (4) |
| Limiar 0,5 (secundária) | GAN | C | real (~2,5%) | MLP | gerador.discriminator_steps | 1 (6); 5 (5) |
| Limiar 0,5 (secundária) | GAN | C | real (~2,5%) | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | GAN | C | 50% | Regressão logística | classificador.C | 0.1 (4); 1 (3); 100 (2); 0.001 (1); 10 (1) |
| Limiar 0,5 (secundária) | GAN | C | 50% | Regressão logística | gerador.discriminator_steps | 1 (9); 5 (2) |
| Limiar 0,5 (secundária) | GAN | C | 50% | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | GAN | C | 50% | MLP | classificador.alpha | 0.01 (5); 0.0001 (3); 0.001 (3) |
| Limiar 0,5 (secundária) | GAN | C | 50% | MLP | classificador.hidden_layer_sizes | [32] (5); [64, 32] (4); [64] (2) |
| Limiar 0,5 (secundária) | GAN | C | 50% | MLP | gerador.discriminator_steps | 1 (7); 5 (4) |
| Limiar 0,5 (secundária) | GAN | C | 50% | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | PrivBayes | B | real (~2,5%) | Regressão logística | classificador.C | 100 (6); 10 (3); 0.1 (2) |
| Limiar 0,5 (secundária) | PrivBayes | B | real (~2,5%) | Regressão logística | gerador.epsilon | inf (5); 10 (4); 1 (2) |
| Limiar 0,5 (secundária) | PrivBayes | B | real (~2,5%) | Regressão logística | gerador.k | 1 (11) |
| Limiar 0,5 (secundária) | PrivBayes | B | real (~2,5%) | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | PrivBayes | B | real (~2,5%) | MLP | classificador.alpha | 0.0001 (5); 0.01 (5); 0.001 (1) |
| Limiar 0,5 (secundária) | PrivBayes | B | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [32] (5); [64] (4); [64, 32] (2) |
| Limiar 0,5 (secundária) | PrivBayes | B | real (~2,5%) | MLP | gerador.epsilon | 10 (5); inf (5); 1 (1) |
| Limiar 0,5 (secundária) | PrivBayes | B | real (~2,5%) | MLP | gerador.k | 1 (11) |
| Limiar 0,5 (secundária) | PrivBayes | B | real (~2,5%) | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | PrivBayes | B | 50% | Regressão logística | classificador.C | 100 (4); 0.01 (2); 0.1 (2); 10 (2); 0.001 (1) |
| Limiar 0,5 (secundária) | PrivBayes | B | 50% | Regressão logística | gerador.epsilon | 10 (6); inf (5) |
| Limiar 0,5 (secundária) | PrivBayes | B | 50% | Regressão logística | gerador.k | 1 (11) |
| Limiar 0,5 (secundária) | PrivBayes | B | 50% | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | PrivBayes | B | 50% | MLP | classificador.alpha | 0.0001 (6); 0.01 (4); 0.001 (1) |
| Limiar 0,5 (secundária) | PrivBayes | B | 50% | MLP | classificador.hidden_layer_sizes | [64] (8); [64, 32] (3) |
| Limiar 0,5 (secundária) | PrivBayes | B | 50% | MLP | gerador.epsilon | 10 (6); inf (5) |
| Limiar 0,5 (secundária) | PrivBayes | B | 50% | MLP | gerador.k | 1 (11) |
| Limiar 0,5 (secundária) | PrivBayes | B | 50% | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | PrivBayes | C | real (~2,5%) | Regressão logística | classificador.C | 0.1 (3); 10 (3); 100 (3); 0.01 (1); 1 (1) |
| Limiar 0,5 (secundária) | PrivBayes | C | real (~2,5%) | Regressão logística | gerador.epsilon | 10 (6); 1 (4); inf (1) |
| Limiar 0,5 (secundária) | PrivBayes | C | real (~2,5%) | Regressão logística | gerador.k | 1 (11) |
| Limiar 0,5 (secundária) | PrivBayes | C | real (~2,5%) | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | PrivBayes | C | real (~2,5%) | MLP | classificador.alpha | 0.0001 (6); 0.01 (3); 0.001 (2) |
| Limiar 0,5 (secundária) | PrivBayes | C | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [32] (4); [64, 32] (4); [64] (3) |
| Limiar 0,5 (secundária) | PrivBayes | C | real (~2,5%) | MLP | gerador.epsilon | 1 (5); 10 (4); inf (2) |
| Limiar 0,5 (secundária) | PrivBayes | C | real (~2,5%) | MLP | gerador.k | 1 (11) |
| Limiar 0,5 (secundária) | PrivBayes | C | real (~2,5%) | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | PrivBayes | C | 50% | Regressão logística | classificador.C | 1 (3); 10 (3); 0.1 (2); 0.001 (1); 0.01 (1); 100 (1) |
| Limiar 0,5 (secundária) | PrivBayes | C | 50% | Regressão logística | gerador.epsilon | 1 (6); inf (4); 10 (1) |
| Limiar 0,5 (secundária) | PrivBayes | C | 50% | Regressão logística | gerador.k | 1 (11) |
| Limiar 0,5 (secundária) | PrivBayes | C | 50% | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | PrivBayes | C | 50% | MLP | classificador.alpha | 0.0001 (4); 0.001 (4); 0.01 (3) |
| Limiar 0,5 (secundária) | PrivBayes | C | 50% | MLP | classificador.hidden_layer_sizes | [32] (6); [64] (5) |
| Limiar 0,5 (secundária) | PrivBayes | C | 50% | MLP | gerador.epsilon | 10 (4); inf (4); 1 (3) |
| Limiar 0,5 (secundária) | PrivBayes | C | 50% | MLP | gerador.k | 1 (11) |
| Limiar 0,5 (secundária) | PrivBayes | C | 50% | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | GReaT | B | real (~2,5%) | Regressão logística | classificador.C | 0.1 (4); 100 (3); 10 (2); 0.01 (1); 1 (1) |
| Limiar 0,5 (secundária) | GReaT | B | real (~2,5%) | Regressão logística | gerador.amostrador | virgula (11) |
| Limiar 0,5 (secundária) | GReaT | B | real (~2,5%) | Regressão logística | gerador.float_precision | 2 (11) |
| Limiar 0,5 (secundária) | GReaT | B | real (~2,5%) | Regressão logística | gerador.max_length | 700 (11) |
| Limiar 0,5 (secundária) | GReaT | B | real (~2,5%) | Regressão logística | gerador.temperatura | 1.0 (11) |
| Limiar 0,5 (secundária) | GReaT | B | real (~2,5%) | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | GReaT | B | real (~2,5%) | MLP | classificador.alpha | 0.001 (4); 0.01 (4); 0.0001 (3) |
| Limiar 0,5 (secundária) | GReaT | B | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [32] (5); [64, 32] (4); [64] (2) |
| Limiar 0,5 (secundária) | GReaT | B | real (~2,5%) | MLP | gerador.amostrador | virgula (11) |
| Limiar 0,5 (secundária) | GReaT | B | real (~2,5%) | MLP | gerador.float_precision | 2 (11) |
| Limiar 0,5 (secundária) | GReaT | B | real (~2,5%) | MLP | gerador.max_length | 700 (11) |
| Limiar 0,5 (secundária) | GReaT | B | real (~2,5%) | MLP | gerador.temperatura | 1.0 (11) |
| Limiar 0,5 (secundária) | GReaT | B | real (~2,5%) | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | GReaT | B | 50% | Regressão logística | classificador.C | 0.01 (4); 0.1 (3); 1 (2); 10 (1); 100 (1) |
| Limiar 0,5 (secundária) | GReaT | B | 50% | Regressão logística | gerador.amostrador | virgula (11) |
| Limiar 0,5 (secundária) | GReaT | B | 50% | Regressão logística | gerador.float_precision | 2 (11) |
| Limiar 0,5 (secundária) | GReaT | B | 50% | Regressão logística | gerador.max_length | 700 (11) |
| Limiar 0,5 (secundária) | GReaT | B | 50% | Regressão logística | gerador.temperatura | 1.0 (11) |
| Limiar 0,5 (secundária) | GReaT | B | 50% | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | GReaT | B | 50% | MLP | classificador.alpha | 0.001 (4); 0.01 (4); 0.0001 (3) |
| Limiar 0,5 (secundária) | GReaT | B | 50% | MLP | classificador.hidden_layer_sizes | [64] (5); [32] (3); [64, 32] (3) |
| Limiar 0,5 (secundária) | GReaT | B | 50% | MLP | gerador.amostrador | virgula (11) |
| Limiar 0,5 (secundária) | GReaT | B | 50% | MLP | gerador.float_precision | 2 (11) |
| Limiar 0,5 (secundária) | GReaT | B | 50% | MLP | gerador.max_length | 700 (11) |
| Limiar 0,5 (secundária) | GReaT | B | 50% | MLP | gerador.temperatura | 1.0 (11) |
| Limiar 0,5 (secundária) | GReaT | B | 50% | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | GReaT | C | real (~2,5%) | Regressão logística | classificador.C | 10 (4); 100 (4); 0.01 (1); 0.1 (1); 1 (1) |
| Limiar 0,5 (secundária) | GReaT | C | real (~2,5%) | Regressão logística | gerador.amostrador | virgula (11) |
| Limiar 0,5 (secundária) | GReaT | C | real (~2,5%) | Regressão logística | gerador.float_precision | 2 (11) |
| Limiar 0,5 (secundária) | GReaT | C | real (~2,5%) | Regressão logística | gerador.max_length | 700 (11) |
| Limiar 0,5 (secundária) | GReaT | C | real (~2,5%) | Regressão logística | gerador.temperatura | 1.0 (11) |
| Limiar 0,5 (secundária) | GReaT | C | real (~2,5%) | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | GReaT | C | real (~2,5%) | MLP | classificador.alpha | 0.0001 (6); 0.001 (4); 0.01 (1) |
| Limiar 0,5 (secundária) | GReaT | C | real (~2,5%) | MLP | classificador.hidden_layer_sizes | [64, 32] (7); [32] (2); [64] (2) |
| Limiar 0,5 (secundária) | GReaT | C | real (~2,5%) | MLP | gerador.amostrador | virgula (11) |
| Limiar 0,5 (secundária) | GReaT | C | real (~2,5%) | MLP | gerador.float_precision | 2 (11) |
| Limiar 0,5 (secundária) | GReaT | C | real (~2,5%) | MLP | gerador.max_length | 700 (11) |
| Limiar 0,5 (secundária) | GReaT | C | real (~2,5%) | MLP | gerador.temperatura | 1.0 (11) |
| Limiar 0,5 (secundária) | GReaT | C | real (~2,5%) | MLP | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | GReaT | C | 50% | Regressão logística | classificador.C | 0.001 (4); 1 (3); 0.01 (2); 0.1 (1); 100 (1) |
| Limiar 0,5 (secundária) | GReaT | C | 50% | Regressão logística | gerador.amostrador | virgula (11) |
| Limiar 0,5 (secundária) | GReaT | C | 50% | Regressão logística | gerador.float_precision | 2 (11) |
| Limiar 0,5 (secundária) | GReaT | C | 50% | Regressão logística | gerador.max_length | 700 (11) |
| Limiar 0,5 (secundária) | GReaT | C | 50% | Regressão logística | gerador.temperatura | 1.0 (11) |
| Limiar 0,5 (secundária) | GReaT | C | 50% | Regressão logística | limiar | 0.5 (11) |
| Limiar 0,5 (secundária) | GReaT | C | 50% | MLP | classificador.alpha | 0.01 (5); 0.0001 (3); 0.001 (3) |
| Limiar 0,5 (secundária) | GReaT | C | 50% | MLP | classificador.hidden_layer_sizes | [64, 32] (6); [32] (3); [64] (2) |
| Limiar 0,5 (secundária) | GReaT | C | 50% | MLP | gerador.amostrador | virgula (11) |
| Limiar 0,5 (secundária) | GReaT | C | 50% | MLP | gerador.float_precision | 2 (11) |
| Limiar 0,5 (secundária) | GReaT | C | 50% | MLP | gerador.max_length | 700 (11) |
| Limiar 0,5 (secundária) | GReaT | C | 50% | MLP | gerador.temperatura | 1.0 (11) |
| Limiar 0,5 (secundária) | GReaT | C | 50% | MLP | limiar | 0.5 (11) |


## (d1) KS e JS agregados, com piso de ruído

_Referência = treino real da classe. JS = distância (base 2). Piso: classe 0 = metades do treino; classe 1 = bootstrap do treino (otimista); escala não diretamente comparável aos pools. Pool de 21 linhas (prevalência real da classe 1) é RUIDOSO. Pools com 'pós-processado' = os usados nos classificadores; ADASYN 'bruto' = versão executada (exceção ao pós-processamento)._

| Classe | Pool | Método | Config (da coluna config) | Versão | n partições | Linhas sintéticas (média) | KS (média das 11 contínuas) | JS dist. (100 colunas) | JS dist. contínuas | JS dist. categóricas |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 50% | Cópula | distribuicao=norm | pós-processado | 11 | 829.0 | 0.127 ± 0.005 | 0.098 ± 0.002 | 0.209 ± 0.010 | 0.084 ± 0.001 |
| 0 | 50% | Cópula | distribuicao=truncnorm | pós-processado | 11 | 829.0 | 0.117 ± 0.004 | 0.114 ± 0.002 | 0.190 ± 0.012 | 0.104 ± 0.002 |
| 0 | 50% | VAE | embedding_dim=128 | pós-processado | 11 | 829.0 | 0.363 ± 0.033 | 0.208 ± 0.006 | 0.458 ± 0.033 | 0.177 ± 0.004 |
| 0 | 50% | VAE | embedding_dim=64 | pós-processado | 11 | 829.0 | 0.350 ± 0.045 | 0.204 ± 0.008 | 0.445 ± 0.043 | 0.174 ± 0.004 |
| 0 | 50% | GAN | discriminator_steps=1 | pós-processado | 11 | 829.0 | 0.278 ± 0.039 | 0.105 ± 0.005 | 0.304 ± 0.030 | 0.080 ± 0.004 |
| 0 | 50% | GAN | discriminator_steps=5 | pós-processado | 11 | 829.0 | 0.181 ± 0.017 | 0.059 ± 0.002 | 0.238 ± 0.018 | 0.036 ± 0.002 |
| 0 | 50% | PrivBayes | epsilon=1, k=1 | pós-processado | 11 | 829.0 | 0.440 ± 0.024 | 0.313 ± 0.025 | 0.499 ± 0.026 | 0.290 ± 0.028 |
| 0 | 50% | PrivBayes | epsilon=10, k=1 | pós-processado | 11 | 829.0 | 0.205 ± 0.028 | 0.117 ± 0.019 | 0.262 ± 0.026 | 0.099 ± 0.019 |
| 0 | 50% | PrivBayes | epsilon=inf, k=1 | pós-processado | 11 | 829.0 | 0.103 ± 0.005 | 0.029 ± 0.002 | 0.160 ± 0.011 | 0.013 ± 0.001 |
| 0 | 50% | GReaT | amostrador=virgula, float_precision=2, max_length=700, temperatura=1.0 | bruto | 11 | 829.0 | 0.319 ± 0.011 | 0.078 ± 0.002 | 0.351 ± 0.012 | 0.045 ± 0.002 |
| 0 | 50% | GReaT | amostrador=virgula, float_precision=2, max_length=700, temperatura=1.0 | pós-processado | 11 | 829.0 | 0.319 ± 0.011 | 0.072 ± 0.002 | 0.351 ± 0.012 | 0.037 ± 0.002 |
| 0 | 50% | PISO DE RUÍDO (treino real x treino real) | n_real≈829, k=10 | - | 11 | - | 0.055 ± 0.001 | 0.034 ± 0.001 | 0.083 ± 0.001 | 0.028 ± 0.001 |
| 1 | 50% | Cópula | distribuicao=norm | pós-processado | 11 | 829.0 | 0.182 ± 0.013 | 0.077 ± 0.005 | 0.158 ± 0.017 | 0.067 ± 0.006 |
| 1 | 50% | Cópula | distribuicao=truncnorm | pós-processado | 11 | 829.0 | 0.179 ± 0.014 | 0.091 ± 0.005 | 0.151 ± 0.020 | 0.084 ± 0.006 |
| 1 | 50% | VAE | embedding_dim=128 | pós-processado | 11 | 829.0 | 0.181 ± 0.013 | 0.167 ± 0.009 | 0.169 ± 0.019 | 0.167 ± 0.009 |
| 1 | 50% | VAE | embedding_dim=64 | pós-processado | 11 | 829.0 | 0.187 ± 0.015 | 0.167 ± 0.010 | 0.170 ± 0.020 | 0.167 ± 0.010 |
| 1 | 50% | GAN | discriminator_steps=1 | pós-processado | 11 | 829.0 | 0.409 ± 0.037 | 0.135 ± 0.010 | 0.325 ± 0.035 | 0.111 ± 0.010 |
| 1 | 50% | GAN | discriminator_steps=5 | pós-processado | 11 | 829.0 | 0.323 ± 0.047 | 0.098 ± 0.006 | 0.254 ± 0.028 | 0.078 ± 0.006 |
| 1 | 50% | PrivBayes | epsilon=1, k=1 | pós-processado | 11 | 829.0 | 0.395 ± 0.039 | 0.253 ± 0.014 | 0.342 ± 0.037 | 0.243 ± 0.016 |
| 1 | 50% | PrivBayes | epsilon=10, k=1 | pós-processado | 11 | 829.0 | 0.374 ± 0.030 | 0.217 ± 0.019 | 0.324 ± 0.043 | 0.203 ± 0.023 |
| 1 | 50% | PrivBayes | epsilon=inf, k=1 | pós-processado | 11 | 829.0 | 0.150 ± 0.012 | 0.028 ± 0.004 | 0.109 ± 0.022 | 0.018 ± 0.003 |
| 1 | 50% | GReaT | amostrador=virgula, float_precision=2, max_length=700, temperatura=1.0 | bruto | 11 | 829.0 | 0.336 ± 0.018 | 0.161 ± 0.007 | 0.311 ± 0.025 | 0.142 ± 0.007 |
| 1 | 50% | GReaT | amostrador=virgula, float_precision=2, max_length=700, temperatura=1.0 | pós-processado | 11 | 829.0 | 0.336 ± 0.018 | 0.122 ± 0.005 | 0.311 ± 0.025 | 0.099 ± 0.004 |
| 1 | 50% | PISO DE RUÍDO (treino real x treino real) | n_real≈21, k=4 | - | 11 | - | 0.151 ± 0.002 | 0.056 ± 0.002 | 0.138 ± 0.001 | 0.046 ± 0.003 |
| 1 | real (21 linhas, RUIDOSA) | Cópula | distribuicao=norm | pós-processado | 11 | 21.0 | 0.248 ± 0.026 | 0.086 ± 0.007 | 0.198 ± 0.029 | 0.072 ± 0.007 |
| 1 | real (21 linhas, RUIDOSA) | Cópula | distribuicao=truncnorm | pós-processado | 11 | 21.0 | 0.245 ± 0.025 | 0.099 ± 0.008 | 0.201 ± 0.029 | 0.086 ± 0.007 |
| 1 | real (21 linhas, RUIDOSA) | VAE | embedding_dim=128 | pós-processado | 11 | 21.0 | 0.238 ± 0.014 | 0.137 ± 0.008 | 0.220 ± 0.026 | 0.126 ± 0.008 |
| 1 | real (21 linhas, RUIDOSA) | VAE | embedding_dim=64 | pós-processado | 11 | 21.0 | 0.242 ± 0.011 | 0.137 ± 0.008 | 0.221 ± 0.023 | 0.127 ± 0.008 |
| 1 | real (21 linhas, RUIDOSA) | GAN | discriminator_steps=1 | pós-processado | 11 | 21.0 | 0.430 ± 0.043 | 0.122 ± 0.009 | 0.322 ± 0.035 | 0.097 ± 0.009 |
| 1 | real (21 linhas, RUIDOSA) | GAN | discriminator_steps=5 | pós-processado | 11 | 21.0 | 0.359 ± 0.048 | 0.099 ± 0.007 | 0.273 ± 0.029 | 0.077 ± 0.009 |
| 1 | real (21 linhas, RUIDOSA) | PrivBayes | epsilon=1, k=1 | pós-processado | 11 | 21.0 | 0.429 ± 0.041 | 0.239 ± 0.015 | 0.330 ± 0.038 | 0.228 ± 0.018 |
| 1 | real (21 linhas, RUIDOSA) | PrivBayes | epsilon=10, k=1 | pós-processado | 11 | 21.0 | 0.414 ± 0.037 | 0.203 ± 0.019 | 0.316 ± 0.040 | 0.189 ± 0.023 |
| 1 | real (21 linhas, RUIDOSA) | PrivBayes | epsilon=inf, k=1 | pós-processado | 11 | 21.0 | 0.227 ± 0.022 | 0.061 ± 0.008 | 0.175 ± 0.029 | 0.047 ± 0.007 |
| 1 | real (21 linhas, RUIDOSA) | GReaT | amostrador=virgula, float_precision=2, max_length=700, temperatura=1.0 | bruto | 11 | 21.0 | 0.363 ± 0.028 | 0.117 ± 0.007 | 0.315 ± 0.027 | 0.092 ± 0.008 |
| 1 | real (21 linhas, RUIDOSA) | GReaT | amostrador=virgula, float_precision=2, max_length=700, temperatura=1.0 | pós-processado | 11 | 21.0 | 0.363 ± 0.028 | 0.113 ± 0.007 | 0.315 ± 0.027 | 0.088 ± 0.008 |
| 1 | real (21 linhas, RUIDOSA) | PISO DE RUÍDO (treino real x treino real) | n_real≈21, k=4 | - | 11 | - | 0.151 ± 0.002 | 0.056 ± 0.002 | 0.138 ± 0.001 | 0.046 ± 0.003 |
| 1 | unica (todos os sintéticos) | ADASYN | n_neighbors=5, sampling_strategy=0.5 | bruto | 11 | 392.8 | 0.149 ± 0.011 | 0.165 ± 0.014 | 0.116 ± 0.019 | 0.171 ± 0.014 |
| 1 | unica (todos os sintéticos) | ADASYN | n_neighbors=5, sampling_strategy=0.5 | pós-processado | 11 | 392.8 | 0.149 ± 0.011 | 0.046 ± 0.004 | 0.116 ± 0.019 | 0.038 ± 0.003 |
| 1 | unica (todos os sintéticos) | PISO DE RUÍDO (treino real x treino real) | n_real≈21, k=4 | - | 11 | - | 0.151 ± 0.002 | 0.056 ± 0.002 | 0.138 ± 0.001 | 0.046 ± 0.003 |


## (d2) JS separado em contínuas (discretizadas) e categóricas: distância e divergência, com piso de ruído

_Divergência = média das distâncias² por coluna (não o quadrado da média). 11 contínuas e 89 categóricas. Em ADASYN 'bruto', as categóricas não inteiras viram categorias extras: o JS categórico mede em parte o formato do dado._

| Classe | Pool | Método | Config (da coluna config) | Versão | n partições | Linhas sintéticas (média) | JS dist. contínuas | JS div. contínuas | JS dist. categóricas | JS div. categóricas |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 50% | Cópula | distribuicao=norm | pós-processado | 11 | 829.0 | 0.209 ± 0.010 | 0.050 ± 0.005 | 0.084 ± 0.001 | 0.015 ± 0.000 |
| 0 | 50% | Cópula | distribuicao=truncnorm | pós-processado | 11 | 829.0 | 0.190 ± 0.012 | 0.043 ± 0.005 | 0.104 ± 0.002 | 0.024 ± 0.001 |
| 0 | 50% | VAE | embedding_dim=128 | pós-processado | 11 | 829.0 | 0.458 ± 0.033 | 0.229 ± 0.030 | 0.177 ± 0.004 | 0.063 ± 0.003 |
| 0 | 50% | VAE | embedding_dim=64 | pós-processado | 11 | 829.0 | 0.445 ± 0.043 | 0.217 ± 0.038 | 0.174 ± 0.004 | 0.060 ± 0.004 |
| 0 | 50% | GAN | discriminator_steps=1 | pós-processado | 11 | 829.0 | 0.304 ± 0.030 | 0.104 ± 0.020 | 0.080 ± 0.004 | 0.011 ± 0.001 |
| 0 | 50% | GAN | discriminator_steps=5 | pós-processado | 11 | 829.0 | 0.238 ± 0.018 | 0.062 ± 0.009 | 0.036 ± 0.002 | 0.003 ± 0.000 |
| 0 | 50% | PrivBayes | epsilon=1, k=1 | pós-processado | 11 | 829.0 | 0.499 ± 0.026 | 0.257 ± 0.026 | 0.290 ± 0.028 | 0.123 ± 0.021 |
| 0 | 50% | PrivBayes | epsilon=10, k=1 | pós-processado | 11 | 829.0 | 0.262 ± 0.026 | 0.076 ± 0.013 | 0.099 ± 0.019 | 0.018 ± 0.007 |
| 0 | 50% | PrivBayes | epsilon=inf, k=1 | pós-processado | 11 | 829.0 | 0.160 ± 0.011 | 0.033 ± 0.004 | 0.013 ± 0.001 | 0.000 ± 0.000 |
| 0 | 50% | GReaT | amostrador=virgula, float_precision=2, max_length=700, temperatura=1.0 | bruto | 11 | 829.0 | 0.351 ± 0.012 | 0.148 ± 0.009 | 0.045 ± 0.002 | 0.003 ± 0.000 |
| 0 | 50% | GReaT | amostrador=virgula, float_precision=2, max_length=700, temperatura=1.0 | pós-processado | 11 | 829.0 | 0.351 ± 0.012 | 0.148 ± 0.009 | 0.037 ± 0.002 | 0.003 ± 0.000 |
| 0 | 50% | PISO DE RUÍDO (treino real x treino real) | n_real≈829, k=10 | - | 11 | - | 0.083 ± 0.001 | 0.007 ± 0.000 | 0.028 ± 0.001 | 0.001 ± 0.000 |
| 1 | 50% | Cópula | distribuicao=norm | pós-processado | 11 | 829.0 | 0.158 ± 0.017 | 0.031 ± 0.006 | 0.067 ± 0.006 | 0.015 ± 0.001 |
| 1 | 50% | Cópula | distribuicao=truncnorm | pós-processado | 11 | 829.0 | 0.151 ± 0.020 | 0.027 ± 0.007 | 0.084 ± 0.006 | 0.024 ± 0.002 |
| 1 | 50% | VAE | embedding_dim=128 | pós-processado | 11 | 829.0 | 0.169 ± 0.019 | 0.035 ± 0.007 | 0.167 ± 0.009 | 0.059 ± 0.004 |
| 1 | 50% | VAE | embedding_dim=64 | pós-processado | 11 | 829.0 | 0.170 ± 0.020 | 0.036 ± 0.007 | 0.167 ± 0.010 | 0.059 ± 0.005 |
| 1 | 50% | GAN | discriminator_steps=1 | pós-processado | 11 | 829.0 | 0.325 ± 0.035 | 0.121 ± 0.025 | 0.111 ± 0.010 | 0.028 ± 0.004 |
| 1 | 50% | GAN | discriminator_steps=5 | pós-processado | 11 | 829.0 | 0.254 ± 0.028 | 0.071 ± 0.014 | 0.078 ± 0.006 | 0.015 ± 0.002 |
| 1 | 50% | PrivBayes | epsilon=1, k=1 | pós-processado | 11 | 829.0 | 0.342 ± 0.037 | 0.135 ± 0.028 | 0.243 ± 0.016 | 0.138 ± 0.013 |
| 1 | 50% | PrivBayes | epsilon=10, k=1 | pós-processado | 11 | 829.0 | 0.324 ± 0.043 | 0.123 ± 0.025 | 0.203 ± 0.023 | 0.098 ± 0.019 |
| 1 | 50% | PrivBayes | epsilon=inf, k=1 | pós-processado | 11 | 829.0 | 0.109 ± 0.022 | 0.017 ± 0.007 | 0.018 ± 0.003 | 0.001 ± 0.000 |
| 1 | 50% | GReaT | amostrador=virgula, float_precision=2, max_length=700, temperatura=1.0 | bruto | 11 | 829.0 | 0.311 ± 0.025 | 0.102 ± 0.016 | 0.142 ± 0.007 | 0.027 ± 0.002 |
| 1 | 50% | GReaT | amostrador=virgula, float_precision=2, max_length=700, temperatura=1.0 | pós-processado | 11 | 829.0 | 0.311 ± 0.025 | 0.102 ± 0.016 | 0.099 ± 0.004 | 0.016 ± 0.001 |
| 1 | 50% | PISO DE RUÍDO (treino real x treino real) | n_real≈21, k=4 | - | 11 | - | 0.138 ± 0.001 | 0.023 ± 0.000 | 0.046 ± 0.003 | 0.006 ± 0.000 |
| 1 | real (21 linhas, RUIDOSA) | Cópula | distribuicao=norm | pós-processado | 11 | 21.0 | 0.198 ± 0.029 | 0.047 ± 0.012 | 0.072 ± 0.007 | 0.017 ± 0.003 |
| 1 | real (21 linhas, RUIDOSA) | Cópula | distribuicao=truncnorm | pós-processado | 11 | 21.0 | 0.201 ± 0.029 | 0.048 ± 0.014 | 0.086 ± 0.007 | 0.025 ± 0.003 |
| 1 | real (21 linhas, RUIDOSA) | VAE | embedding_dim=128 | pós-processado | 11 | 21.0 | 0.220 ± 0.026 | 0.056 ± 0.010 | 0.126 ± 0.008 | 0.038 ± 0.003 |
| 1 | real (21 linhas, RUIDOSA) | VAE | embedding_dim=64 | pós-processado | 11 | 21.0 | 0.221 ± 0.023 | 0.057 ± 0.011 | 0.127 ± 0.008 | 0.038 ± 0.004 |
| 1 | real (21 linhas, RUIDOSA) | GAN | discriminator_steps=1 | pós-processado | 11 | 21.0 | 0.322 ± 0.035 | 0.119 ± 0.026 | 0.097 ± 0.009 | 0.025 ± 0.005 |
| 1 | real (21 linhas, RUIDOSA) | GAN | discriminator_steps=5 | pós-processado | 11 | 21.0 | 0.273 ± 0.029 | 0.083 ± 0.016 | 0.077 ± 0.009 | 0.017 ± 0.004 |
| 1 | real (21 linhas, RUIDOSA) | PrivBayes | epsilon=1, k=1 | pós-processado | 11 | 21.0 | 0.330 ± 0.038 | 0.124 ± 0.028 | 0.228 ± 0.018 | 0.124 ± 0.012 |
| 1 | real (21 linhas, RUIDOSA) | PrivBayes | epsilon=10, k=1 | pós-processado | 11 | 21.0 | 0.316 ± 0.040 | 0.115 ± 0.024 | 0.189 ± 0.023 | 0.089 ± 0.018 |
| 1 | real (21 linhas, RUIDOSA) | PrivBayes | epsilon=inf, k=1 | pós-processado | 11 | 21.0 | 0.175 ± 0.029 | 0.036 ± 0.011 | 0.047 ± 0.007 | 0.006 ± 0.001 |
| 1 | real (21 linhas, RUIDOSA) | GReaT | amostrador=virgula, float_precision=2, max_length=700, temperatura=1.0 | bruto | 11 | 21.0 | 0.315 ± 0.027 | 0.107 ± 0.016 | 0.092 ± 0.008 | 0.019 ± 0.002 |
| 1 | real (21 linhas, RUIDOSA) | GReaT | amostrador=virgula, float_precision=2, max_length=700, temperatura=1.0 | pós-processado | 11 | 21.0 | 0.315 ± 0.027 | 0.107 ± 0.016 | 0.088 ± 0.008 | 0.018 ± 0.003 |
| 1 | real (21 linhas, RUIDOSA) | PISO DE RUÍDO (treino real x treino real) | n_real≈21, k=4 | - | 11 | - | 0.138 ± 0.001 | 0.023 ± 0.000 | 0.046 ± 0.003 | 0.006 ± 0.000 |
| 1 | unica (todos os sintéticos) | ADASYN | n_neighbors=5, sampling_strategy=0.5 | bruto | 11 | 392.8 | 0.116 ± 0.019 | 0.016 ± 0.005 | 0.171 ± 0.014 | 0.055 ± 0.005 |
| 1 | unica (todos os sintéticos) | ADASYN | n_neighbors=5, sampling_strategy=0.5 | pós-processado | 11 | 392.8 | 0.116 ± 0.019 | 0.016 ± 0.005 | 0.038 ± 0.003 | 0.004 ± 0.001 |
| 1 | unica (todos os sintéticos) | PISO DE RUÍDO (treino real x treino real) | n_real≈21, k=4 | - | 11 | - | 0.138 ± 0.001 | 0.023 ± 0.000 | 0.046 ± 0.003 | 0.006 ± 0.000 |


## (e) ADASYN (cenário C): versão executada x pós-processada (sensibilidade)

_Média ± desvio (ddof=1) nas 11 partições. A executada é a principal; a pós-processada arredonda as categóricas e limita ao intervalo do treino. Sem IC._

| Seleção | Modelo | Versão do ADASYN | n partições | Kappa validação | Kappa teste | Partições com kappa>0 | AUC teste | F1 teste | Sensibilidade teste | Especificidade teste | Dif. kappa val − teste |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Grade de limiar (principal) | Regressão logística | pós-processada (sensibilidade) | 11 | 0.131 ± 0.059 | 0.054 ± 0.037 | 10 | 0.654 ± 0.087 | 0.089 ± 0.038 | 0.236 ± 0.127 | 0.904 ± 0.057 | 0.077 ± 0.073 |
| Grade de limiar (principal) | Regressão logística | executada (principal, sem pós-processamento) | 11 | 0.131 ± 0.052 | 0.067 ± 0.056 | 10 | 0.671 ± 0.086 | 0.101 ± 0.055 | 0.228 ± 0.130 | 0.920 ± 0.044 | 0.064 ± 0.096 |
| Grade de limiar (principal) | MLP | pós-processada (sensibilidade) | 11 | 0.155 ± 0.065 | 0.044 ± 0.071 | 7 | 0.623 ± 0.093 | 0.075 ± 0.067 | 0.126 ± 0.120 | 0.940 ± 0.044 | 0.110 ± 0.108 |
| Grade de limiar (principal) | MLP | executada (principal, sem pós-processamento) | 11 | 0.160 ± 0.065 | 0.037 ± 0.055 | 8 | 0.647 ± 0.095 | 0.069 ± 0.053 | 0.149 ± 0.133 | 0.925 ± 0.067 | 0.123 ± 0.101 |
| Limiar 0,5 (secundária) | Regressão logística | pós-processada (sensibilidade) | 11 | 0.128 ± 0.060 | 0.046 ± 0.043 | 9 | 0.660 ± 0.086 | 0.078 ± 0.046 | 0.179 ± 0.123 | 0.931 ± 0.036 | 0.082 ± 0.073 |
| Limiar 0,5 (secundária) | Regressão logística | executada (principal, sem pós-processamento) | 11 | 0.129 ± 0.054 | 0.066 ± 0.061 | 9 | 0.670 ± 0.086 | 0.097 ± 0.062 | 0.204 ± 0.134 | 0.934 ± 0.037 | 0.063 ± 0.092 |
| Limiar 0,5 (secundária) | MLP | pós-processada (sensibilidade) | 11 | 0.149 ± 0.064 | 0.052 ± 0.081 | 7 | 0.626 ± 0.101 | 0.079 ± 0.078 | 0.107 ± 0.122 | 0.962 ± 0.020 | 0.098 ± 0.118 |
| Limiar 0,5 (secundária) | MLP | executada (principal, sem pós-processamento) | 11 | 0.151 ± 0.075 | 0.041 ± 0.071 | 7 | 0.633 ± 0.098 | 0.069 ± 0.067 | 0.080 ± 0.075 | 0.964 ± 0.013 | 0.110 ± 0.121 |


## (f1) DCR por gerador

_DCR = distância euclidiana ao registro real mais próximo (100 features). Só os geradores com cache têm DCR registrado: ADASYN não tem. Score de momentos existe apenas para o GReaT (tabela f2); para os demais geradores não foi calculado. ATENÇÃO: grupos com n ≠ 11: Cópula distribuicao=norm, pool 50%, classe 0 (10 partições); Cópula distribuicao=norm, pool 50%, classe 1 (10 partições); Cópula distribuicao=norm, pool real (~2,5%), classe 0 (10 partições); Cópula distribuicao=norm, pool real (~2,5%), classe 1 (10 partições); Cópula distribuicao=truncnorm, pool 50%, classe 0 (10 partições); Cópula distribuicao=truncnorm, pool 50%, classe 1 (10 partições); Cópula distribuicao=truncnorm, pool real (~2,5%), classe 0 (10 partições); Cópula distribuicao=truncnorm, pool real (~2,5%), classe 1 (10 partições) (no cache da partição 0 a Cópula não gravou o DCR)._

| Método | Config (da coluna params) | Pool (prevalência) | Classe | n partições | DCR mediana (média ± dp) | DCR mínima (menor entre partições) | Fração de cópias (máx.) | Referência real-real (mediana) |
|---|---|---|---|---|---|---|---|---|
| Cópula | distribuicao=norm | 50% | 0 | 10 | 4.680 ± 0.031 | 2.515 | 0.000 | 4.351 ± 0.036 |
| Cópula | distribuicao=norm | 50% | 1 | 10 | 5.564 ± 0.215 | 2.380 | 0.000 | 6.220 ± 0.226 |
| Cópula | distribuicao=norm | real (~2,5%) | 0 | 10 | 4.661 ± 0.039 | 2.881 | 0.000 | 4.351 ± 0.036 |
| Cópula | distribuicao=norm | real (~2,5%) | 1 | 10 | 5.641 ± 0.269 | 2.633 | 0.000 | 6.220 ± 0.226 |
| Cópula | distribuicao=truncnorm | 50% | 0 | 10 | 4.862 ± 0.043 | 2.882 | 0.000 | 4.351 ± 0.036 |
| Cópula | distribuicao=truncnorm | 50% | 1 | 10 | 5.913 ± 0.198 | 2.525 | 0.000 | 6.220 ± 0.226 |
| Cópula | distribuicao=truncnorm | real (~2,5%) | 0 | 10 | 4.859 ± 0.047 | 2.883 | 0.000 | 4.351 ± 0.036 |
| Cópula | distribuicao=truncnorm | real (~2,5%) | 1 | 10 | 5.849 ± 0.342 | 3.906 | 0.000 | 6.220 ± 0.226 |
| VAE | embedding_dim=128 | 50% | 0 | 11 | 3.608 ± 0.312 | 2.540 | 0.000 | 4.352 ± 0.034 |
| VAE | embedding_dim=128 | 50% | 1 | 11 | 5.059 ± 0.704 | 2.251 | 0.000 | 6.202 ± 0.223 |
| VAE | embedding_dim=128 | real (~2,5%) | 0 | 11 | 3.599 ± 0.316 | 2.486 | 0.000 | 4.352 ± 0.034 |
| VAE | embedding_dim=128 | real (~2,5%) | 1 | 11 | 5.031 ± 0.627 | 3.334 | 0.000 | 6.202 ± 0.223 |
| VAE | embedding_dim=64 | 50% | 0 | 11 | 3.606 ± 0.279 | 2.417 | 0.000 | 4.352 ± 0.034 |
| VAE | embedding_dim=64 | 50% | 1 | 11 | 5.141 ± 0.814 | 2.133 | 0.000 | 6.202 ± 0.223 |
| VAE | embedding_dim=64 | real (~2,5%) | 0 | 11 | 3.599 ± 0.270 | 2.422 | 0.000 | 4.352 ± 0.034 |
| VAE | embedding_dim=64 | real (~2,5%) | 1 | 11 | 5.117 ± 0.773 | 3.192 | 0.000 | 6.202 ± 0.223 |
| GAN | discriminator_steps=1 | 50% | 0 | 11 | 5.516 ± 0.150 | 2.433 | 0.000 | 4.352 ± 0.034 |
| GAN | discriminator_steps=1 | 50% | 1 | 11 | 7.222 ± 0.467 | 3.661 | 0.000 | 6.202 ± 0.223 |
| GAN | discriminator_steps=1 | real (~2,5%) | 0 | 11 | 5.486 ± 0.151 | 2.875 | 0.000 | 4.352 ± 0.034 |
| GAN | discriminator_steps=1 | real (~2,5%) | 1 | 11 | 7.210 ± 0.566 | 4.420 | 0.000 | 6.202 ± 0.223 |
| GAN | discriminator_steps=5 | 50% | 0 | 11 | 5.460 ± 0.052 | 3.061 | 0.000 | 4.352 ± 0.034 |
| GAN | discriminator_steps=5 | 50% | 1 | 11 | 7.034 ± 0.463 | 3.664 | 0.000 | 6.202 ± 0.223 |
| GAN | discriminator_steps=5 | real (~2,5%) | 0 | 11 | 5.458 ± 0.077 | 3.006 | 0.000 | 4.352 ± 0.034 |
| GAN | discriminator_steps=5 | real (~2,5%) | 1 | 11 | 7.010 ± 0.422 | 4.195 | 0.000 | 6.202 ± 0.223 |
| PrivBayes | epsilon=inf, k=1 | 50% | 0 | 11 | 4.506 ± 0.042 | 2.261 | 0.000 | 4.352 ± 0.034 |
| PrivBayes | epsilon=inf, k=1 | 50% | 1 | 11 | 4.328 ± 1.239 | 0.135 | 0.000 | 6.202 ± 0.223 |
| PrivBayes | epsilon=inf, k=1 | real (~2,5%) | 0 | 11 | 4.506 ± 0.042 | 2.261 | 0.000 | 4.352 ± 0.034 |
| PrivBayes | epsilon=inf, k=1 | real (~2,5%) | 1 | 11 | 4.268 ± 1.467 | 0.204 | 0.000 | 6.202 ± 0.223 |
| PrivBayes | epsilon=1, k=1 | 50% | 0 | 11 | 11.019 ± 0.724 | 5.425 | 0.000 | 4.352 ± 0.034 |
| PrivBayes | epsilon=1, k=1 | 50% | 1 | 11 | 8.738 ± 0.633 | 5.266 | 0.000 | 6.202 ± 0.223 |
| PrivBayes | epsilon=1, k=1 | real (~2,5%) | 0 | 11 | 11.019 ± 0.724 | 5.425 | 0.000 | 4.352 ± 0.034 |
| PrivBayes | epsilon=1, k=1 | real (~2,5%) | 1 | 11 | 8.838 ± 0.658 | 5.945 | 0.000 | 6.202 ± 0.223 |
| PrivBayes | epsilon=10, k=1 | 50% | 0 | 11 | 7.282 ± 0.613 | 3.040 | 0.000 | 4.352 ± 0.034 |
| PrivBayes | epsilon=10, k=1 | 50% | 1 | 11 | 8.485 ± 0.494 | 5.191 | 0.000 | 6.202 ± 0.223 |
| PrivBayes | epsilon=10, k=1 | real (~2,5%) | 0 | 11 | 7.282 ± 0.613 | 3.040 | 0.000 | 4.352 ± 0.034 |
| PrivBayes | epsilon=10, k=1 | real (~2,5%) | 1 | 11 | 8.451 ± 0.535 | 6.291 | 0.000 | 6.202 ± 0.223 |
| GReaT | amostrador=virgula, float_precision=2, max_length=700, temperatura=1.0 | 50% | 0 | 11 | 4.664 ± 0.086 | 2.246 | 0.000 | 4.352 ± 0.034 |
| GReaT | amostrador=virgula, float_precision=2, max_length=700, temperatura=1.0 | 50% | 1 | 11 | 6.741 ± 0.496 | 2.388 | 0.000 | 6.202 ± 0.223 |
| GReaT | amostrador=virgula, float_precision=2, max_length=700, temperatura=1.0 | real (~2,5%) | 0 | 11 | 4.664 ± 0.086 | 2.246 | 0.000 | 4.352 ± 0.034 |
| GReaT | amostrador=virgula, float_precision=2, max_length=700, temperatura=1.0 | real (~2,5%) | 1 | 11 | 6.845 ± 0.552 | 3.583 | 0.000 | 6.202 ± 0.223 |


## (f2) GReaT: avaliação dos pools por partição (DCR e score de momentos)

_Critérios finais (fixados em 20/10, valem só para REPORTAR nas partições 1-10): 0 cópias; DCR mediana ≥ metade da referência real-real; score pós-processado ≤ 1,0. Score de momentos usa as 11 contínuas (|Δ média| + |log dp|). Aprovação não prova boa qualidade._

| Partição | Classe | Linhas | Cópias exatas | Linhas duplicadas | DCR mediana | DCR mínima | Referência real-real | Score de momentos (bruto) | Score de momentos (pós-proc.) | Células alteradas pelo pós-proc. | Total de células | Critérios finais atendidos |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 829 | 0 | 0 | 4.676 | 2.538 | 4.365 | 0.518 | 0.453 | 242 | 82900 | sim |
| 0 | 1 | 829 | 0 | 0 | 6.416 | 3.018 | 6.023 | 0.883 | 0.792 | 1141 | 82900 | sim |
| 1 | 0 | 829 | 0 | 0 | 4.796 | 2.642 | 4.370 | 0.584 | 0.403 | 271 | 82900 | sim |
| 1 | 1 | 829 | 0 | 0 | 7.691 | 4.588 | 6.459 | 0.972 | 0.535 | 1547 | 82900 | sim |
| 2 | 0 | 829 | 0 | 0 | 4.610 | 2.777 | 4.377 | 0.481 | 0.529 | 236 | 82900 | sim |
| 2 | 1 | 829 | 0 | 0 | 6.986 | 3.865 | 6.156 | 0.818 | 0.740 | 944 | 82900 | sim |
| 3 | 0 | 829 | 0 | 0 | 4.729 | 2.645 | 4.411 | 0.542 | 0.422 | 251 | 82900 | sim |
| 3 | 1 | 829 | 0 | 0 | 6.738 | 2.431 | 6.459 | 0.645 | 0.623 | 1032 | 82900 | sim |
| 4 | 0 | 829 | 0 | 0 | 4.639 | 2.752 | 4.286 | 0.576 | 0.418 | 255 | 82900 | sim |
| 4 | 1 | 829 | 0 | 0 | 6.959 | 3.519 | 6.611 | 0.969 | 0.743 | 1055 | 82900 | sim |
| 5 | 0 | 829 | 0 | 0 | 4.728 | 2.457 | 4.379 | 0.832 | 0.417 | 254 | 82900 | sim |
| 5 | 1 | 829 | 0 | 0 | 6.245 | 2.561 | 5.850 | 0.774 | 0.747 | 1066 | 82900 | sim |
| 6 | 0 | 829 | 0 | 0 | 4.488 | 2.250 | 4.361 | 0.593 | 0.477 | 220 | 82900 | sim |
| 6 | 1 | 829 | 0 | 0 | 6.012 | 2.880 | 6.169 | 0.625 | 0.570 | 884 | 82900 | sim |
| 7 | 0 | 829 | 0 | 0 | 4.581 | 2.283 | 4.326 | 0.556 | 0.449 | 250 | 82900 | sim |
| 7 | 1 | 829 | 0 | 0 | 7.392 | 2.766 | 6.156 | 0.712 | 0.610 | 1195 | 82900 | sim |
| 8 | 0 | 829 | 0 | 0 | 4.670 | 2.620 | 4.344 | 0.540 | 0.431 | 294 | 82900 | sim |
| 8 | 1 | 829 | 0 | 0 | 6.706 | 3.428 | 6.169 | 0.654 | 0.694 | 969 | 82900 | sim |
| 9 | 0 | 829 | 0 | 0 | 4.742 | 2.246 | 4.331 | 0.623 | 0.497 | 254 | 82900 | sim |
| 9 | 1 | 829 | 0 | 0 | 6.618 | 3.671 | 6.149 | 0.749 | 0.626 | 1024 | 82900 | sim |
| 10 | 0 | 829 | 0 | 0 | 4.648 | 2.769 | 4.323 | 0.658 | 0.422 | 274 | 82900 | sim |
| 10 | 1 | 829 | 0 | 0 | 6.385 | 2.388 | 6.025 | 0.841 | 0.707 | 1139 | 82900 | sim |


## (g) Resumo de execução

_Unidades = (método, cenário, prevalência, modelo, partição). Tempo somado é a soma dos tempos por unidade (CPU/GPU, em sequência)._

| Método | Unidades gravadas | Partições | Tempo somado (h) | Falhas de gerador | Erros registrados | Hash do script (run_5025.py) |
|---|---|---|---|---|---|---|
| Baseline real (A) | 22 | 11 | 0.00 | 0 | 0 | bfedafaf3df4f522 |
| ADASYN | 22 | 11 | 0.03 | 0 | 0 | bfedafaf3df4f522 |
| Cópula | 88 | 11 | 0.05 | 0 | 0 | bfedafaf3df4f522 |
| VAE | 88 | 11 | 0.92 | 0 | 0 | bfedafaf3df4f522 |
| GAN | 88 | 11 | 1.28 | 0 | 0 | bfedafaf3df4f522 |
| PrivBayes | 88 | 11 | 6.43 | 0 | 0 | bfedafaf3df4f522 |
| GReaT | 88 | 11 | 0.02 | 0 | 0 | bfedafaf3df4f522 |
| ADASYN pós-processado (sensibilidade) | 22 | 11 | 0.04 | 0 | 0 | bfedafaf3df4f522 |
| TOTAL | 506 | 11 | 8.76 | 0 | 0 | bfedafaf3df4f522 |


## Verificações (asserts)

_Todas passaram; se alguma falhasse, a célula pararia com AssertionError antes de gravar os arquivos._

| Verificação | Resultado |
|---|---|
| (a) n = 11 partições em todos os 88 grupos método/cenário/prevalência/modelo/seleção | OK |
| (a) 88 linhas na tabela de média ± desvio (44 por seleção) | OK |
| (a) kappa, dif vk-tk, AUC e nº kappa>0 idênticos a tabela_final11_media_dp.csv (88 linhas) | OK |
| (b) n = 11 partições nas 84 comparações pareadas | OK |
| (c) n = 11 partições em todos os 935 registros de parâmetros | OK |
| (c) a frequência de cada parâmetro escolhido soma 11 em todos os 372 grupos | OK |
| (d) n = 11 partições em todas as 35 + 35 linhas de fidelidade (KS/JS e JS separado) | OK |
| (d) média ponderada do JS (11 contínuas + 89 categóricas) reproduz o JS agregado nas 35 configs (erro máx. 0.0009 ≤ 0,002) | OK |
| (d) o mesmo vale para a linha de PISO DE RUÍDO de cada classe | OK |
| (e) n = 11 partições nas 8 linhas ADASYN (executada x pós-processada) | OK |
| (f2) avaliação do GReaT presente nas 11 partições (classes 0 e 1: 22 linhas) | OK |
| (g) um único hash de script em 506 unidades da v3: bfedafaf3df4f522 | OK |
| (g) erros = 0 (nenhum arquivo em erros/ e nenhuma falha de gerador nas unidades) | OK |
| (g) todas as unidades cobrem as 11 partições em cada método | OK |
