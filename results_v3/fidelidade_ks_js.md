# Fidelidade marginal (KS e Jensen-Shannon) dos pools sintéticos da v3 — 11 partições

Referência: treino real da classe, por partição. KS (estatística de duas amostras) nas 11 contínuas; JS = distância de Jensen-Shannon (base 2, em [0,1]; divergência = distância²) em todas as 100 colunas (contínuas por quantis do treino da classe, pontas abertas, k = min(10, ⌊n_real/5⌋); categóricas pelas frequências; suavização aditiva 0.5). Valores = média sobre colunas por partição; depois média ± desvio (ddof=1) entre as partições. Sem ranking.

Pools: pós-processados (arredondamento das categóricas e corte ao intervalo do treino) = os usados nos classificadores; GReaT também BRUTO; ADASYN regerado em CPU (n_neighbors=5, sampling_strategy=0,5, só classe 1, todas as linhas sintéticas) em versão bruta (como entra nos classificadores) e pós-processada. `config` = parâmetros do gerador. Pool de prevalência real da classe 1 = 21 linhas: RUIDOSO (KS/JS de 21 pontos). Classe 1 tem n_real ≈ 21 (k = 4): a própria referência é ruidosa.


## Piso de ruído (treino real contra ele mesmo)

Classe 0: duas metades aleatórias do treino da classe (50 repetições por partição, mesmas caixas do treino inteiro). Classe 1: reamostragem bootstrap (200) do treino contra o treino (as amostras compartilham pontos, então o piso é otimista). Os pisos usam amostras menores/iguais às comparadas aos pools (metades de ≈414 linhas; 21 linhas), então NÃO são diretamente comparáveis em escala com os pools de 829 linhas.

| classe | n_real_medio | k | KS_medio_colunas | JS_medio_colunas | JS_continuas | JS_categoricas |
|---|---|---|---|---|---|---|
| 0 | 829.0 | 10 | 0.055 ± 0.001 | 0.034 ± 0.001 | 0.083 ± 0.001 | 0.028 ± 0.001 |
| 1 | 21.0 | 4 | 0.151 ± 0.002 | 0.056 ± 0.002 | 0.138 ± 0.001 | 0.046 ± 0.003 |

## Classe 0, pool 50%

| metodo | config | versao | n_particoes | n_sint_medio | KS_medio_colunas | JS_medio_colunas | JS_continuas | JS_categoricas |
|---|---|---|---|---|---|---|---|---|
| copula | {"distribuicao": "norm"} | pos | 11 | 829.0 | 0.127 ± 0.005 | 0.098 ± 0.002 | 0.209 ± 0.010 | 0.084 ± 0.001 |
| copula | {"distribuicao": "truncnorm"} | pos | 11 | 829.0 | 0.117 ± 0.004 | 0.114 ± 0.002 | 0.190 ± 0.012 | 0.104 ± 0.002 |
| vae | {"embedding_dim": 128} | pos | 11 | 829.0 | 0.363 ± 0.033 | 0.208 ± 0.006 | 0.458 ± 0.033 | 0.177 ± 0.004 |
| vae | {"embedding_dim": 64} | pos | 11 | 829.0 | 0.350 ± 0.045 | 0.204 ± 0.008 | 0.445 ± 0.043 | 0.174 ± 0.004 |
| gan | {"discriminator_steps": 1} | pos | 11 | 829.0 | 0.278 ± 0.039 | 0.105 ± 0.005 | 0.304 ± 0.030 | 0.080 ± 0.004 |
| gan | {"discriminator_steps": 5} | pos | 11 | 829.0 | 0.181 ± 0.017 | 0.059 ± 0.002 | 0.238 ± 0.018 | 0.036 ± 0.002 |
| privbayes | {"epsilon": "inf", "k": 1} | pos | 11 | 829.0 | 0.103 ± 0.005 | 0.029 ± 0.002 | 0.160 ± 0.011 | 0.013 ± 0.001 |
| privbayes | {"epsilon": 1, "k": 1} | pos | 11 | 829.0 | 0.440 ± 0.024 | 0.313 ± 0.025 | 0.499 ± 0.026 | 0.290 ± 0.028 |
| privbayes | {"epsilon": 10, "k": 1} | pos | 11 | 829.0 | 0.205 ± 0.028 | 0.117 ± 0.019 | 0.262 ± 0.026 | 0.099 ± 0.019 |
| great | {"amostrador": "virgula", "float_precision": 2, "max_length": 700, "temperatura": 1.0} | bruto | 11 | 829.0 | 0.319 ± 0.011 | 0.078 ± 0.002 | 0.351 ± 0.012 | 0.045 ± 0.002 |
| great | {"amostrador": "virgula", "float_precision": 2, "max_length": 700, "temperatura": 1.0} | pos | 11 | 829.0 | 0.319 ± 0.011 | 0.072 ± 0.002 | 0.351 ± 0.012 | 0.037 ± 0.002 |

## Classe 1, pool 50%

| metodo | config | versao | n_particoes | n_sint_medio | KS_medio_colunas | JS_medio_colunas | JS_continuas | JS_categoricas |
|---|---|---|---|---|---|---|---|---|
| copula | {"distribuicao": "norm"} | pos | 11 | 829.0 | 0.182 ± 0.013 | 0.077 ± 0.005 | 0.158 ± 0.017 | 0.067 ± 0.006 |
| copula | {"distribuicao": "truncnorm"} | pos | 11 | 829.0 | 0.179 ± 0.014 | 0.091 ± 0.005 | 0.151 ± 0.020 | 0.084 ± 0.006 |
| vae | {"embedding_dim": 128} | pos | 11 | 829.0 | 0.181 ± 0.013 | 0.167 ± 0.009 | 0.169 ± 0.019 | 0.167 ± 0.009 |
| vae | {"embedding_dim": 64} | pos | 11 | 829.0 | 0.187 ± 0.015 | 0.167 ± 0.010 | 0.170 ± 0.020 | 0.167 ± 0.010 |
| gan | {"discriminator_steps": 1} | pos | 11 | 829.0 | 0.409 ± 0.037 | 0.135 ± 0.010 | 0.325 ± 0.035 | 0.111 ± 0.010 |
| gan | {"discriminator_steps": 5} | pos | 11 | 829.0 | 0.323 ± 0.047 | 0.098 ± 0.006 | 0.254 ± 0.028 | 0.078 ± 0.006 |
| privbayes | {"epsilon": "inf", "k": 1} | pos | 11 | 829.0 | 0.150 ± 0.012 | 0.028 ± 0.004 | 0.109 ± 0.022 | 0.018 ± 0.003 |
| privbayes | {"epsilon": 1, "k": 1} | pos | 11 | 829.0 | 0.395 ± 0.039 | 0.253 ± 0.014 | 0.342 ± 0.037 | 0.243 ± 0.016 |
| privbayes | {"epsilon": 10, "k": 1} | pos | 11 | 829.0 | 0.374 ± 0.030 | 0.217 ± 0.019 | 0.324 ± 0.043 | 0.203 ± 0.023 |
| great | {"amostrador": "virgula", "float_precision": 2, "max_length": 700, "temperatura": 1.0} | bruto | 11 | 829.0 | 0.336 ± 0.018 | 0.161 ± 0.007 | 0.311 ± 0.025 | 0.142 ± 0.007 |
| great | {"amostrador": "virgula", "float_precision": 2, "max_length": 700, "temperatura": 1.0} | pos | 11 | 829.0 | 0.336 ± 0.018 | 0.122 ± 0.005 | 0.311 ± 0.025 | 0.099 ± 0.004 |

## Classe 1, pool real (21 linhas, RUIDOSA)

| metodo | config | versao | n_particoes | n_sint_medio | KS_medio_colunas | JS_medio_colunas | JS_continuas | JS_categoricas |
|---|---|---|---|---|---|---|---|---|
| copula | {"distribuicao": "norm"} | pos | 11 | 21.0 | 0.248 ± 0.026 | 0.086 ± 0.007 | 0.198 ± 0.029 | 0.072 ± 0.007 |
| copula | {"distribuicao": "truncnorm"} | pos | 11 | 21.0 | 0.245 ± 0.025 | 0.099 ± 0.008 | 0.201 ± 0.029 | 0.086 ± 0.007 |
| vae | {"embedding_dim": 128} | pos | 11 | 21.0 | 0.238 ± 0.014 | 0.137 ± 0.008 | 0.220 ± 0.026 | 0.126 ± 0.008 |
| vae | {"embedding_dim": 64} | pos | 11 | 21.0 | 0.242 ± 0.011 | 0.137 ± 0.008 | 0.221 ± 0.023 | 0.127 ± 0.008 |
| gan | {"discriminator_steps": 1} | pos | 11 | 21.0 | 0.430 ± 0.043 | 0.122 ± 0.009 | 0.322 ± 0.035 | 0.097 ± 0.009 |
| gan | {"discriminator_steps": 5} | pos | 11 | 21.0 | 0.359 ± 0.048 | 0.099 ± 0.007 | 0.273 ± 0.029 | 0.077 ± 0.009 |
| privbayes | {"epsilon": "inf", "k": 1} | pos | 11 | 21.0 | 0.227 ± 0.022 | 0.061 ± 0.008 | 0.175 ± 0.029 | 0.047 ± 0.007 |
| privbayes | {"epsilon": 1, "k": 1} | pos | 11 | 21.0 | 0.429 ± 0.041 | 0.239 ± 0.015 | 0.330 ± 0.038 | 0.228 ± 0.018 |
| privbayes | {"epsilon": 10, "k": 1} | pos | 11 | 21.0 | 0.414 ± 0.037 | 0.203 ± 0.019 | 0.316 ± 0.040 | 0.189 ± 0.023 |
| great | {"amostrador": "virgula", "float_precision": 2, "max_length": 700, "temperatura": 1.0} | bruto | 11 | 21.0 | 0.363 ± 0.028 | 0.117 ± 0.007 | 0.315 ± 0.027 | 0.092 ± 0.008 |
| great | {"amostrador": "virgula", "float_precision": 2, "max_length": 700, "temperatura": 1.0} | pos | 11 | 21.0 | 0.363 ± 0.028 | 0.113 ± 0.007 | 0.315 ± 0.027 | 0.088 ± 0.008 |

## Classe 1, pool unica (todos os sintéticos)

| metodo | config | versao | n_particoes | n_sint_medio | KS_medio_colunas | JS_medio_colunas | JS_continuas | JS_categoricas |
|---|---|---|---|---|---|---|---|---|
| adasyn | {"n_neighbors": 5, "sampling_strategy": 0.5} | bruto | 11 | 392.8 | 0.149 ± 0.011 | 0.165 ± 0.014 | 0.116 ± 0.019 | 0.171 ± 0.014 |
| adasyn | {"n_neighbors": 5, "sampling_strategy": 0.5} | pos | 11 | 392.8 | 0.149 ± 0.011 | 0.046 ± 0.004 | 0.116 ± 0.019 | 0.038 ± 0.003 |