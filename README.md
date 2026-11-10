# TCC — Dados sintéticos (alvo JELUD_TAH): reexecução do protocolo 50/25/25

Decisões, definições e registro completo de desvios: `CLAUDE.md` (ler primeiro). Script do protocolo: `v3/run_5025.py`
(congelado em `v3/congelado/run_5025_bfedafaf3df4f522.py`; o hash `bfedafaf3df4f522` está gravado em cada JSON de unidade).

## Ambiente
- Windows 11, GPU RTX 5060 8 GB (sm_120), Python 3.14, venv com `torch 2.11.0+cu128`, `sdv==1.38.5`, `rdt==1.22.0`,
  `be_great==0.0.14`, `DataSynthesizer==0.1.13` (NÃO atualizar para sdv 2.x). Versões exatas em `requirements_gpu.txt`:
  `python -m venv venv_tcc_gpu && venv_tcc_gpu\Scripts\pip install -r requirements_gpu.txt`
  (o `torch` com `+cu128` vem de `--extra-index-url https://download.pytorch.org/whl/cu128`).
- Antes de usar a GPU, conferir `torch.cuda.is_available()`. Definir `PYTHONIOENCODING=utf8` e `LOKY_MAX_CPU_COUNT=2`.
- Entrada: `data/base_tratada_normalizada.csv` (ID + 100 features + 12 desfechos; y = JELUD_TAH; 42 positivos em 1.700), INCLUÍDA no zip.
  Origem: base *Myocardial Infarction Complications* do UCI (ID 579, `archive.ics.uci.edu/dataset/579`; arquivo bruto `MI.data`, sem
  cabeçalho, `?` = faltante). Para regenerá-la a partir da bruta, execute as seções 0 a 4 do `tcc_pipeline.ipynb` com `MI.data` na
  pasta do notebook (0 configuração e leitura; 1 faltantes/outliers; 2 distância de Gower, explicativa; 3 seleção de variáveis;
  4 descartes, MICE, normalização e PCA — a seção 4.7 grava `data/base_tratada_normalizada.csv`). As seções 5-7 do notebook são a análise de
  robustez com nested CV (protocolo anterior) e NÃO são necessárias aqui. Kernel: `python -m ipykernel install --user --name tcc_gpu`.
- Nunca rodar dois jobs pesados ao mesmo tempo (a memória virtual esgotou duas vezes). GReaT: nada mais junto.

## Comandos (a partir da raiz do projeto; cada unidade é gravada em `results_v3/unidades/` e as feitas são puladas ao reiniciar)
```
# (a) baseline real, ADASYN, Gaussian Copula (CPU) e VAE, GAN (GPU), partições 0-10
python v3/run_5025.py --metodos real adasyn copula --particoes 0 1 2 3 4 5 6 7 8 9 10 --jobs 4
python v3/run_5025.py --metodos vae gan --particoes 0 1 2 3 4 5 6 7 8 9 10
# (b) PrivBayes (~20 min por partição; no máximo 4 workers)
python v3/run_5025.py --metodos privbayes --particoes 0 1 2 3 4 5 6 7 8 9 10 --jobs 4
# (c) GReaT, uma partição de cada vez (~64 min por partição)
python v3/great_particoes.py 1 2 3 4 5 6 7 8 9 10
# GReaT na partição 0: pools de results_v3/great_pools/ (v3/great_pools.py os gera a partir dos modelos treinados;
# os modelos/checkpoints NÃO estão no zip, ver abaixo) e depois
python v3/run_5025.py --metodos great --particoes 0
# (d) classificadores adicionais (SVM e C4.5 em CPU; Deep MLP em GPU, ~8 h; nunca junto com outro job pesado). NADA é regerado: usa cache_geradores/ e great_pools/;
#     só o ADASYN é recomputado (determinístico). Protocolo: v3/protocolo_classificadores_extra.md. Saídas: results_v3/unidades_clf_extra/ (retoma ao reiniciar)
python v3/classificadores_extra.py --modelos svm c45 --particoes 0 1 2 3 4 5 6 7 8 9 10
python v3/classificadores_extra.py --modelos deepmlp --particoes 0 1 2 3 4 5 6 7 8 9 10
# tabelas e figuras (4 modelos: MLP, Deep MLP, SVM, C4.5)
python v3/mlp_metricas_leitura.py        # precisão/acurácia do MLP por leitura das probabilidades gravadas (confere kappa; ver nota †)
python v3/consolidar_4modelos.py         # results_v3/tabela_por_particao.csv (1.936 linhas)
python v3/tabela_final11.py              # 11 partições + pareada exploratória + figuras
python v3/tabela_parametros.py           # parâmetros escolhidos (frequência e por partição)
python v3/tabelas_celula.py              # tabelas_para_analise.{md,xlsx} (requer openpyxl)
```
**Regressão Logística: FORA do trabalho** (não consta na metodologia, seção 3.7). Resultados antigos arquivados sem análise em `results_v3/_arquivo_LR_nao_usar/`.
Os modelos são MLP (sklearn), Deep MLP (PyTorch), SVM e Árvore de Decisão (aproximação do C4.5: `DecisionTreeClassifier(criterion="entropy")`, sem razão de ganho nem poda do C4.5).
`tabela_consolidada.py` (lê um CSV de LR+MLP) está obsoleto e não deve ser usado.
Reexecutar do zero sem tocar nos resultados originais: `unidades` já feitas são PULADAS. Defina `V3_OUT` (pasta de saída alternativa), por exemplo
`set V3_OUT=results_v3_repro` (cmd) ou `$env:V3_OUT="results_v3_repro"` (PowerShell), e rode os comandos acima; depois compare os JSONs de
`results_v3_repro/unidades/` com os de `results_v3/unidades/` (números idênticos; mudam só os tempos/memória). Para o GReaT com `V3_OUT`, copie
antes `results_v3/great_pools/` e `results_v3/dicionario_colunas_great.csv` para a pasta alternativa.

`run_5025.py` regrava `results_v3/resultados_50_25_25_v3.csv` ao final (arquivo antigo com LR está em `_arquivo_LR_nao_usar/`; não use).

## Mapa de arquivos
- `v3/run_5025.py`, `v3/geradores_extra.py` (PrivBayes, GreatPool), `v3/great_*.py` (treino/amostragem/diagnósticos do GReaT),
  `v3/tabela_consolidada.py`, `v3/tabela_final11.py`; cópias congeladas em `v3/congelado/`.
- `results_v3/unidades/*.json`: 1 JSON por unidade (método, cenário, prevalência, modelo, partição; duas seleções; probabilidades).
- `results_v3/tabela_final11_media_dp.csv` e `tabela_final11.md`: média ± desvio (11 partições, n declarado), baseline ao lado,
  nº de partições com kappa > 0, nas duas seleções. `tabela_final11_pareada_exploratoria.csv`: diferença contra o baseline por
  partição com t de Nadeau-Bengio (n_teste/n_treino = 0,5), EXPLORATÓRIA, sem correção de multiplicidade.
- `figures/kappa_teste_11particoes_{grid_limiar,limiar_05}.png`.
- GReaT: `results_v3/great_pools/` (pools de 829 linhas por classe e partição, com o texto bruto), `great_pools_avaliacao*.json`,
  `dicionario_colunas_great.csv` (c1..c100).

## Observações para quem reexecuta
- Seleção principal = `grid_limiar` (grade de limiar); secundária = `limiar_05`. Sem ranking de métodos (~10 positivos no teste).
- **GReaT — pools x retreino.** Os pools incluídos (`results_v3/great_pools/` e `great_pools/p{1..10}/`, 829 linhas por classe e partição, com o
  texto bruto) BASTAM para reproduzir as unidades do GReaT: `GreatPool` só os lê (`python v3/run_5025.py --metodos great --particoes <p>`).
  REGERAR os pools exige RETREINAR os modelos (distilgpt2: 10 épocas na classe 0 e 100 na classe 1, ~64 min por partição na RTX 5060), porque o
  zip omite checkpoints e modelos (`_great_ck_*`, `_great_modelo_*`; ~40 GB). O retreino pode dar pools diferentes dos incluídos (não verificado)
  (GPU/ordem de operações não determinísticas), então as unidades devem ser reproduzidas a partir dos pools incluídos.
- Não usar nem citar `results/*gan*`, `*vae*`, `*privbayes*`, `*smote*` antigos (código perdido).

## Classificadores adicionais — notas
- Desvios declarados: C4.5 aproximado por CART com entropia; MLP e Deep MLP com 1 semente (42), a variação vem das 11 partições (a seção 3.7 prevê repetições); Deep MLP com
  Adam, batch 128, 200 épocas máx. e paciência 15 fixados por nós (a Tabela 4 não os define); limiar do SVM em escala de logit, não calibrado. O `dif` (kappa val − teste) do Deep MLP
  NÃO é comparável ao dos outros modelos (a validação serve ao early stopping e à seleção).
- † Precisão de validação da unidade `copula__C__50pc__mlp__p10` (limiar_05): probabilidades gravadas com 5 casas; uma probabilidade arredondou exatamente para o limiar 0,5, alterando
  1 previsão em 425 na validação. Kappa e acurácia de validação usados são os gravados. Nenhuma tabela final usa a precisão de validação; valores de teste dessa unidade conferem com o gravado.
- SVM, C4.5 e Deep MLP gravam os escores em float64 completo (regra `>=`; SVM `>`). `results_v3/_clf_extra_execucao1_scores_5casas/` guarda uma primeira execução (escores com 5 casas, métricas idênticas), não usar.
