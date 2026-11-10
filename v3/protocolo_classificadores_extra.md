# Protocolo dos classificadores adicionais (SVM, C4.5, Deep MLP) — fixado em 29/10 ANTES de rodar

Classificadores oficiais da metodologia (seção 3.7, Tabela 4): MLP, Deep MLP, SVM e Árvore de Decisão C4.5.
MLP (sklearn): já executado por `v3/run_5025.py` (hash bfedafaf3df4f522), NÃO é refeito. Regressão logística: FORA do trabalho.

## Igual ao protocolo vigente
Split estratificado 50/25/25 (semente 42 + partição, partições 0-10); geradores ajustados só no treino e NÃO regerados
(cache_geradores/, great_pools/); val e teste reais; teste usado uma vez por modelo; seleção por maior KAPPA na validação,
desempate por AUC e depois pela ordem da grade; duas seleções (principal `grid_limiar`; secundária `limiar_05`, i.e. limiar padrão).
Cenários A/B/C, prevalências real e 50%, seis métodos (ADASYN só em C; A = baseline real). 22 combinações x 11 partições x 3 modelos = 726 unidades.
DESVIO DECLARADO em relação à monografia (seção 3.7), que prevê repetições: MLP e Deep MLP usam 1 semente (42); a variação reportada vem das 11 partições.
Sem pesos de classe em nenhum modelo (o MLP não usa `class_weight`). Sementes: o MLP usa UMA semente (random_state=42, fixa); o Deep MLP
também usa uma (42). Nenhuma repetição por semente; a variabilidade reportada é entre as 11 partições.

## SVM (sklearn SVC) — determinístico
Grade: kernel linear x C {0,1; 1; 10; 100} (4) + kernel rbf x C {0,1; 1; 10; 100} x gamma {scale; 0,01; 0,001} (12) = 16 configurações.
Pontuação = `decision_function` (AUC pelo `decision_function`).
Limiar: a grade de probabilidades do MLP {0,5; 0,4; 0,3; 0,2; 0,1; 0,05} é transportada pela logit, `log(p/(1-p))` =
{0; −0,405; −0,847; −1,386; −2,197; −2,944}. O valor 0 equivale a p = 0,5 e é o `predict` padrão do SVC (regra `decision_function > 0`); os demais
são, como no MLP, limiares progressivamente mais permissivos. NÃO é probabilidade calibrada. A escala da margem do SVM (vetores de suporte em ±1) não é probabilidade
calibrada: a grade é um transporte de ordem, não uma conversão. Seleção `limiar_05` = limiar 0 (padrão).

## Árvore de Decisão "C4.5" — APROXIMAÇÃO DECLARADA
sklearn só implementa CART. Usa-se `DecisionTreeClassifier(criterion="entropy", random_state=42)`: ganho de informação (entropia) sem
razão de ganho e sem a poda por erro do C4.5; poda por custo-complexidade (`ccp_alpha`). Divisões binárias (CART), não multi-ramos.
Grade: max_depth {3, 5, 8, 12, None} x min_samples_leaf {1, 5, 10, 20} x ccp_alpha {0, 0,001, 0,01} = 60 configurações.
Pontuação = `predict_proba[:,1]`; limiares = grade do MLP (0,5 … 0,05), regra `>=`.

## Deep MLP (PyTorch, GPU)
A Tabela 4 da monografia diz apenas "rede neural profunda com múltiplas camadas ocultas, Batch Normalization e Dropout" (não define otimizador,
batch nem número de camadas). Blocos Linear → BatchNorm1d → ReLU → Dropout, saída de 1 logit, BCEWithLogits sem pesos.
PARÂMETROS FIXOS (decididos antes de rodar, fora da grade): otimizador **Adam**; batch size **128**; épocas máximas **200**; paciência do early
stopping **15** épocas; sem melhora mínima exigida; restaura os pesos da melhor época. Early stopping pela PERDA (BCE) na VALIDAÇÃO real (nunca o teste).
Grade: ocultas {128-64-32, 256-128-64} x dropout {0,2; 0,4} x lr {1e-3; 1e-4} x weight_decay {0; 1e-4} = 16 configurações.
Uma semente (torch/numpy 42; embaralhamento com gerador próprio semeado em 42). Pontuação = sigmoide; limiares = grade do MLP, regra `>=`.
**dif (kappa validação − kappa teste) do Deep MLP NÃO é comparável ao dos outros modelos**: a validação serve ao early stopping e à seleção por
kappa (otimismo na validação do Deep MLP; o MLP sklearn usa 10% internos do treino). O teste não participa.

## Regra de decisão e precisão dos escores gravados
Previsão positiva = `score >= limiar` para C4.5 e Deep MLP (igual ao MLP); para o SVM `score > limiar` (no limiar 0 = `predict` padrão do SVC).
Os escores de validação e teste (`score_val`, `score_teste`) são gravados em float64 COMPLETO, sem arredondamento (o MLP gravou 5 casas, o que
alterou 1 previsão em 425 na unidade copula__C__50pc__mlp__p10, seleção limiar_05, na validação; ver CLAUDE.md).

## Métricas
Kappa, AUC, F1, sensibilidade, especificidade, acurácia e precisão (val e teste), dif = kappa validação − kappa teste, n_kappa>0.
Precisão e acurácia do MLP existente: calculadas por LEITURA, a partir das probabilidades de teste já gravadas e do limiar escolhido (nada é refeito).
Média ± desvio (ddof=1) nas 11 partições. Sem ranking, sem IC, sem afirmação de superioridade (~10 positivos no teste; AUC < 0,5 é ruído).

## Saídas
`results_v3/unidades_clf_extra/` (um JSON por unidade; reiniciar pula as feitas), `logs/execucao_clf_extra.log`, `painel_clf_extra.html`.
Cada JSON grava o hash do script (`hash_script_clf`), deste arquivo (`hash_protocolo`) e do run_5025.py (`hash_run_5025`).

## ADASYN (recomputado, autorizado em 29/10)
Não estava em cache. Recalculado com o mesmo código (`run_5025.Adasyn`, semente 42+p). Validação prévia (só validação, nunca o teste): recalcular o kappa
de VALIDAÇÃO do MLP com a configuração já escolhida e comparar com o gravado em results_v3/unidades/; se não bater, PARAR.

## Ordem de execução
ADASYN (validação acima) → SVM e C4.5 → Deep MLP (nunca dois jobs pesados juntos). Teste da retomada (Ctrl+C) no começo do Deep MLP.
