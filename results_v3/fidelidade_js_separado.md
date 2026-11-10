# Jensen-Shannon por tipo de coluna (contínuas discretizadas x categóricas) — 11 partições

Referência: treino real da classe, por partição. Distância JS (base 2, em [0,1]) e divergência JS (= distância², exportada separadamente; é a média das divergências por coluna, não o quadrado da distância média). Contínuas (11): discretizadas por quantis do treino da classe (pontas abertas, k = min(10, ⌊n_real/5⌋)); categóricas (89): pelas frequências. Suavização aditiva 0.5. Média sobre colunas por partição; depois média ± desvio (ddof=1) entre partições. Sem ranking.

Pools idênticos aos de fidelidade_ks_js.md (pós-processados do cache; GReaT também bruto). ADASYN: versão `bruto` = a EXECUTADA (principal; exceção ao pós-processamento); `pos` = sensibilidade com o pós-processamento dos demais. Pool de prevalência real da classe 1 (21 linhas): RUIDOSO. Classe 1: n_real ≈ 21 (k = 4).


## Piso de ruído (treino real contra ele mesmo; escala não diretamente comparável aos pools)

| classe | n_real | k | js_dist_cont | js_div_cont | js_dist_cat | js_div_cat |
|---|---|---|---|---|---|---|
| 0 | 829.0 | 10 | 0.083 ± 0.001 | 0.007 ± 0.000 | 0.028 ± 0.001 | 0.001 ± 0.000 |
| 1 | 21.0 | 4 | 0.138 ± 0.001 | 0.023 ± 0.000 | 0.046 ± 0.003 | 0.006 ± 0.000 |

## Classe 0, pool 50%

| metodo | config | versao | n_particoes | n_sint_medio | js_dist_cont | js_div_cont | js_dist_cat | js_div_cat |
|---|---|---|---|---|---|---|---|---|
| copula | {"distribuicao": "norm"} | pos | 11 | 829.0 | 0.209 ± 0.010 | 0.050 ± 0.005 | 0.084 ± 0.001 | 0.015 ± 0.000 |
| copula | {"distribuicao": "truncnorm"} | pos | 11 | 829.0 | 0.190 ± 0.012 | 0.043 ± 0.005 | 0.104 ± 0.002 | 0.024 ± 0.001 |
| vae | {"embedding_dim": 128} | pos | 11 | 829.0 | 0.458 ± 0.033 | 0.229 ± 0.030 | 0.177 ± 0.004 | 0.063 ± 0.003 |
| vae | {"embedding_dim": 64} | pos | 11 | 829.0 | 0.445 ± 0.043 | 0.217 ± 0.038 | 0.174 ± 0.004 | 0.060 ± 0.004 |
| gan | {"discriminator_steps": 1} | pos | 11 | 829.0 | 0.304 ± 0.030 | 0.104 ± 0.020 | 0.080 ± 0.004 | 0.011 ± 0.001 |
| gan | {"discriminator_steps": 5} | pos | 11 | 829.0 | 0.238 ± 0.018 | 0.062 ± 0.009 | 0.036 ± 0.002 | 0.003 ± 0.000 |
| privbayes | {"epsilon": "inf", "k": 1} | pos | 11 | 829.0 | 0.160 ± 0.011 | 0.033 ± 0.004 | 0.013 ± 0.001 | 0.000 ± 0.000 |
| privbayes | {"epsilon": 1, "k": 1} | pos | 11 | 829.0 | 0.499 ± 0.026 | 0.257 ± 0.026 | 0.290 ± 0.028 | 0.123 ± 0.021 |
| privbayes | {"epsilon": 10, "k": 1} | pos | 11 | 829.0 | 0.262 ± 0.026 | 0.076 ± 0.013 | 0.099 ± 0.019 | 0.018 ± 0.007 |
| great | {"amostrador": "virgula", "float_precision": 2, "max_length": 700, "temperatura": 1.0} | bruto | 11 | 829.0 | 0.351 ± 0.012 | 0.148 ± 0.009 | 0.045 ± 0.002 | 0.003 ± 0.000 |
| great | {"amostrador": "virgula", "float_precision": 2, "max_length": 700, "temperatura": 1.0} | pos | 11 | 829.0 | 0.351 ± 0.012 | 0.148 ± 0.009 | 0.037 ± 0.002 | 0.003 ± 0.000 |
| PISO DE RUÍDO (treino real x treino real) | n_real≈829, k=10 | - | 11 | - | 0.083 ± 0.001 | 0.007 ± 0.000 | 0.028 ± 0.001 | 0.001 ± 0.000 |

## Classe 1, pool 50%

| metodo | config | versao | n_particoes | n_sint_medio | js_dist_cont | js_div_cont | js_dist_cat | js_div_cat |
|---|---|---|---|---|---|---|---|---|
| copula | {"distribuicao": "norm"} | pos | 11 | 829.0 | 0.158 ± 0.017 | 0.031 ± 0.006 | 0.067 ± 0.006 | 0.015 ± 0.001 |
| copula | {"distribuicao": "truncnorm"} | pos | 11 | 829.0 | 0.151 ± 0.020 | 0.027 ± 0.007 | 0.084 ± 0.006 | 0.024 ± 0.002 |
| vae | {"embedding_dim": 128} | pos | 11 | 829.0 | 0.169 ± 0.019 | 0.035 ± 0.007 | 0.167 ± 0.009 | 0.059 ± 0.004 |
| vae | {"embedding_dim": 64} | pos | 11 | 829.0 | 0.170 ± 0.020 | 0.036 ± 0.007 | 0.167 ± 0.010 | 0.059 ± 0.005 |
| gan | {"discriminator_steps": 1} | pos | 11 | 829.0 | 0.325 ± 0.035 | 0.121 ± 0.025 | 0.111 ± 0.010 | 0.028 ± 0.004 |
| gan | {"discriminator_steps": 5} | pos | 11 | 829.0 | 0.254 ± 0.028 | 0.071 ± 0.014 | 0.078 ± 0.006 | 0.015 ± 0.002 |
| privbayes | {"epsilon": "inf", "k": 1} | pos | 11 | 829.0 | 0.109 ± 0.022 | 0.017 ± 0.007 | 0.018 ± 0.003 | 0.001 ± 0.000 |
| privbayes | {"epsilon": 1, "k": 1} | pos | 11 | 829.0 | 0.342 ± 0.037 | 0.135 ± 0.028 | 0.243 ± 0.016 | 0.138 ± 0.013 |
| privbayes | {"epsilon": 10, "k": 1} | pos | 11 | 829.0 | 0.324 ± 0.043 | 0.123 ± 0.025 | 0.203 ± 0.023 | 0.098 ± 0.019 |
| great | {"amostrador": "virgula", "float_precision": 2, "max_length": 700, "temperatura": 1.0} | bruto | 11 | 829.0 | 0.311 ± 0.025 | 0.102 ± 0.016 | 0.142 ± 0.007 | 0.027 ± 0.002 |
| great | {"amostrador": "virgula", "float_precision": 2, "max_length": 700, "temperatura": 1.0} | pos | 11 | 829.0 | 0.311 ± 0.025 | 0.102 ± 0.016 | 0.099 ± 0.004 | 0.016 ± 0.001 |
| PISO DE RUÍDO (treino real x treino real) | n_real≈21, k=4 | - | 11 | - | 0.138 ± 0.001 | 0.023 ± 0.000 | 0.046 ± 0.003 | 0.006 ± 0.000 |

## Classe 1, pool real (21 linhas, RUIDOSA)

| metodo | config | versao | n_particoes | n_sint_medio | js_dist_cont | js_div_cont | js_dist_cat | js_div_cat |
|---|---|---|---|---|---|---|---|---|
| copula | {"distribuicao": "norm"} | pos | 11 | 21.0 | 0.198 ± 0.029 | 0.047 ± 0.012 | 0.072 ± 0.007 | 0.017 ± 0.003 |
| copula | {"distribuicao": "truncnorm"} | pos | 11 | 21.0 | 0.201 ± 0.029 | 0.048 ± 0.014 | 0.086 ± 0.007 | 0.025 ± 0.003 |
| vae | {"embedding_dim": 128} | pos | 11 | 21.0 | 0.220 ± 0.026 | 0.056 ± 0.010 | 0.126 ± 0.008 | 0.038 ± 0.003 |
| vae | {"embedding_dim": 64} | pos | 11 | 21.0 | 0.221 ± 0.023 | 0.057 ± 0.011 | 0.127 ± 0.008 | 0.038 ± 0.004 |
| gan | {"discriminator_steps": 1} | pos | 11 | 21.0 | 0.322 ± 0.035 | 0.119 ± 0.026 | 0.097 ± 0.009 | 0.025 ± 0.005 |
| gan | {"discriminator_steps": 5} | pos | 11 | 21.0 | 0.273 ± 0.029 | 0.083 ± 0.016 | 0.077 ± 0.009 | 0.017 ± 0.004 |
| privbayes | {"epsilon": "inf", "k": 1} | pos | 11 | 21.0 | 0.175 ± 0.029 | 0.036 ± 0.011 | 0.047 ± 0.007 | 0.006 ± 0.001 |
| privbayes | {"epsilon": 1, "k": 1} | pos | 11 | 21.0 | 0.330 ± 0.038 | 0.124 ± 0.028 | 0.228 ± 0.018 | 0.124 ± 0.012 |
| privbayes | {"epsilon": 10, "k": 1} | pos | 11 | 21.0 | 0.316 ± 0.040 | 0.115 ± 0.024 | 0.189 ± 0.023 | 0.089 ± 0.018 |
| great | {"amostrador": "virgula", "float_precision": 2, "max_length": 700, "temperatura": 1.0} | bruto | 11 | 21.0 | 0.315 ± 0.027 | 0.107 ± 0.016 | 0.092 ± 0.008 | 0.019 ± 0.002 |
| great | {"amostrador": "virgula", "float_precision": 2, "max_length": 700, "temperatura": 1.0} | pos | 11 | 21.0 | 0.315 ± 0.027 | 0.107 ± 0.016 | 0.088 ± 0.008 | 0.018 ± 0.003 |
| PISO DE RUÍDO (treino real x treino real) | n_real≈21, k=4 | - | 11 | - | 0.138 ± 0.001 | 0.023 ± 0.000 | 0.046 ± 0.003 | 0.006 ± 0.000 |

## Classe 1, pool unica (todos os sintéticos)

| metodo | config | versao | n_particoes | n_sint_medio | js_dist_cont | js_div_cont | js_dist_cat | js_div_cat |
|---|---|---|---|---|---|---|---|---|
| adasyn | {"n_neighbors": 5, "sampling_strategy": 0.5} | bruto | 11 | 392.8 | 0.116 ± 0.019 | 0.016 ± 0.005 | 0.171 ± 0.014 | 0.055 ± 0.005 |
| adasyn | {"n_neighbors": 5, "sampling_strategy": 0.5} | pos | 11 | 392.8 | 0.116 ± 0.019 | 0.016 ± 0.005 | 0.038 ± 0.003 | 0.004 ± 0.001 |
| PISO DE RUÍDO (treino real x treino real) | n_real≈21, k=4 | - | 11 | - | 0.138 ± 0.001 | 0.023 ± 0.000 | 0.046 ± 0.003 | 0.006 ± 0.000 |