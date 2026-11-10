# TCC — Dados sintéticos (alvo JELUD_TAH)

## Leia primeiro
- checkpoint_2026-10-15/CHECKPOINT.md: decisões tomadas, pilotos e como reexecutar.
  Não rediscutir essas decisões sem motivo.
- v3/run_5025.py: script do protocolo vigente (50/25/25). Saídas em results_v3/.
- tcc_pipeline.ipynb (102 células). Seções 6 (ADASYN) e 7 (Gaussian Copula) estão rotuladas
  "análise de robustez (nested CV)": protocolo ANTERIOR, mantido, não apagar. Backup:
  tcc_pipeline_backup_pre_rotulo_robustez.ipynb.
- VAE/GAN: código em checkpoint_2026-10-15/codigo/ (c81.py, c82.py, c92.py, build2.py), escrito
  para nested CV; serve de base, mas o protocolo vigente é o 50/25/25.

## Definições (usar sempre estes nomes)
- X = 100 features de data/base_tratada_normalizada.csv; y = JELUD_TAH
  (42 positivos em 1700). Base bruta: MI.data.
- Seis métodos da tese: ADASYN, Gaussian Copula, VAE (SDV TVAESynthesizer),
  GAN (SDV CTGANSynthesizer, pac=10), PrivBayes, GReaT.
- Cenários: A = só real | B = só sintético | C = real + sintético (ADASYN só em A e C).
- Classificadores OFICIAIS (metodologia, seção 3.7, Tabela 4): MLP (sklearn), Deep MLP (PyTorch), SVM e Árvore de Decisão C4.5 (aproximada por CART com entropia). A Regressão Logística foi DESCARTADA (ver seção "Quatro classificadores" abaixo); onde este arquivo cita "logística" em seções antigas, é histórico arquivado.
- Duas prevalências sintéticas, sem eleger principal: real (~2,5%) e 50%.

## Protocolo vigente: 50/25/25 (decisão de 18/10: SUBSTITUI a nested CV como análise principal)
- Split estratificado 50% treino / 25% validação / 25% teste, semente 42 + partição.
  Partição 0: 21 positivos no treino, 11 na validação, 10 no teste. Val e teste SEMPRE reais.
- Gerador ajustado SÓ no treino, uma vez por conjunto de parâmetros e por classe; reaproveitado
  nas duas prevalências e nos cenários B e C.
- Grid search por conjunto de parâmetros (gerador x classificador x limiar). Maior KAPPA na
  validação; desempate por AUC. Teste usado UMA vez, com a configuração escolhida.
  Modelo final treinado só no treino.
- Limiar de decisão no grid: grade FIXA de ~6 valores entre 0,05 e 0,5 (não otimização livre).
  Salvar em cada unidade as probabilidades previstas de validação e teste, para reportar também
  o limiar 0,5 fixo sem rodar de novo.
- Reportar também a diferença kappa validação − teste da configuração escolhida.
- Partição principal única (semente 42, partição 0) + 10 repetições (sementes 42 + partição)
  como SENSIBILIDADE AO SORTEIO: média e desvio, NÃO intervalo de confiança.
  PrivBayes e GReaT só na partição principal até conhecermos o custo (depois estendidos às partições 1-10).
- Normalização e MICE foram feitos na base inteira antes do split. Registrar como limitação.
- Hiperparâmetros dos geradores neurais (piloto fold 0, sem usar teste): classe 0 = batch 500,
  300 épocas; classe 1 = batch 20, 500 épocas.

### Grades aprovadas (18/10)
| Componente | Grade |
|---|---|
| Logística | C {1e-3, 1e-2, 1e-1, 1, 10, 100} |
| MLP | hidden {(32), (64), (64,32)} x alpha {1e-4, 1e-3, 1e-2} |
| ADASYN | n_neighbors {3,5,7} x sampling_strategy {0,5, auto} |
| Gaussian Copula | distribuição {truncnorm, norm} |
| VAE (TVAE) | 2 configs: embedding_dim {64, 128} |
| GAN (CTGAN, pac=10) | 2 configs: discriminator_steps {1, 5} |
| PrivBayes | epsilon {1, 10, inf}, k=1 (k=2 só se couber no tempo) |
| GReaT | 1 config |

GReaT (be-great 0.0.14, distilgpt2): com os nomes originais NÃO CABE no contexto (medido em 200
linhas: ~1.160 tokens, máx. 1.168; ~1.095 com 2 casas; contexto = 1.024). Decisão de 18/10: usar
nomes curtos c1..c100 (dicionário em results_v3/dicionario_colunas_great.csv), com portão:
máx. de tokens em 200 linhas > ~1000 => PARAR e reportar. Smoke test: 1 época, classe 1 completa
e classe 0 em subconjunto; medir VRAM, tempo e taxa de linhas válidas (100 colunas parseáveis).
Se algo falhar, NÃO tentar LLM maior (opção 2) sem avisar. DESVIO METODOLÓGICO a registrar na tese:
nomes de coluna não semânticos. Incluir DCR como diagnóstico (classe 1 com ~21 linhas).

PrivBayes: biblioteca candidata DataSynthesizer 0.1.13 (instalada no venv, ainda não avaliada).
Avaliar biblioteca existente antes de escrever do zero; registrar versão e parâmetros.

## Higiene de resultados
- NÃO usar nem citar: results/*gan*, *vae*, *privbayes*, *smote* e
  data/sinteticos/{gan,vae,privbayes} existentes (código perdido).
- Resultados da nested CV (seções 5–7 do notebook) são análise de robustez; não misturar com v3.
- Saídas novas em results_v3/; nunca sobrescrever.
- Registrar por execução: método, cenário, modelo, params, seed, fold/partição,
  kappa, AUC, F1, sensibilidade, especificidade, acurácia (val e teste), tempo, device.

## Ambiente (Windows, RTX 5060 8 GB / Blackwell sm_120)
- venv C:\Users\clara\venv_tcc_gpu (Python 3.14, torch cu128, sdv==1.38.5, rdt==1.22.0: as mesmas versões dos resultados já gerados; NÃO atualizar para sdv 2.x, que quebra o código) e kernel tcc_gpu. Recriado em
  18/10. NÃO alterar o Python do sistema. Antes de usar a GPU, conferir
  torch.cuda.is_available() e a arquitetura.
- Notebook: python -m nbconvert ... --ExecutePreprocessor.kernel_name=tcc_gpu
  --ExecutePreprocessor.timeout=-1; definir PYTHONIOENCODING=utf8.
- GPU só nos geradores neurais (VAE, GAN, GReaT). Regressão logística e MLP ficam em CPU;
  paralelismo com joblib por partição, sem n_jobs aninhado.
- O KeyError "joblib_memmapping_folder" no fim da execução é limpeza de pasta temporária
  no Windows; não afeta resultados.

## Execução longa
- Antes de lançar a execução completa: entregar estimativas reais de tempo (cronometrar uma
  unidade de cada método na GPU, limite ~15 min). Se passar de 1 semana, propor reduzir a grade.
- Rodar como script, não no notebook. Unidade = (método, cenário, prevalência, modelo, partição).
  Gravar cada unidade ao concluir (results_v3/unidades/), pular as já feitas ao reiniciar.
  Smoke test da retomada: Ctrl+C no meio, reiniciar, confirmar que não repete trabalho.
- Progresso: tqdm com ETA, log em logs/execucao.log, painel.html com recarga automática.
- Erro numa unidade: registrar e seguir para a próxima.
- Checkpoint dos geradores neurais a cada N épocas.

## Cronometragem real (18/10, partição 0, RTX 5060)
- real + ADASYN + Copula: ~45-70 s por partição (CPU).
- VAE (TVAE) 1 config, 2 classes: 184 s. GAN (CTGAN) discriminator_steps=1: 120 s (steps=5 não medido).
- PrivBayes (DataSynthesizer 0.1.13, k=1): ~380-400 s por ajuste, independente de n e de epsilon
  (a estrutura da rede com 100 atributos domina); 3 epsilons x 2 classes ~ 40 min. epsilon=0 = sem DP.
  O multiprocessing exige `if __name__ == "__main__"`.
- GReaT (distilgpt2, batch 8, nomes c1..c100): max. 600 tokens/linha (portão OK). Treino ~0,34 s por
  linha por época (200 linhas = 68 s/época); VRAM pico 5,9 GB de 8. Smoke de 1 época: 0 de 60 linhas
  válidas (modelo ainda não aprendeu o formato; não informa a taxa real). Amostragem: 199-376 s por
  60 linhas pedidas sem sucesso. Taxa de validade com treino adequado: NÃO medida.
- Resumo: ver relatório de 18/10; nada de VAE/GAN/PrivBayes/GReaT foi lançado ainda no 50/25/25.

## Riscos e limitações a registrar
- Kappa instável: ~11 positivos na validação; um acerto muda o kappa por mais de 0,1.
- Classe 1 com ~21 positivos e 100 colunas (posto amostral << nº de colunas); VAE/GAN podem
  memorizar. Diagnosticar com DCR.
- CTGAN: ~11 colunas internas por coluna numérica (~1.200); loss instável na classe 1 no piloto.
- VAE classe 0 (batch 500, 300 épocas): desvio das contínuas ~4x o real no piloto.

## Escrita acadêmica
- PT-BR formal. Citar só o que está na metodologia escrita, não o que está nos notebooks.
- Não afirmar superioridade entre métodos (~10 positivos no teste).

## Decisão de análise antecipada (18/10, antes de olhar o teste das 10 repetições)
- A seleção com GRADE DE LIMIAR é a PRINCIPAL; o limiar 0,5 fixo é a SECUNDÁRIA. Reportar sempre
  as duas (o script grava as duas seleções em cada unidade: `grid_limiar` e `limiar_05`).

## Execução das 10 repetições (autorizada em 18/10)
- Script congelado: v3/congelado/run_5025_bfedafaf3df4f522.py (hash bfedafaf3df4f522, gravado em cada JSON).
  JSONs com hash anterior arquivados em results_v3/_hash_anterior/ (não usar). Unidade com erro NÃO conta como feita.
- Ordem, nunca dois jobs pesados juntos (a memória virtual esgotou duas vezes): (a) lote GPU
  real/ADASYN/Cópula/VAE/GAN nas partições 0-10; (b) PrivBayes nas 10 repetições (máx. 4 workers);
  (c) GReaT conforme o smoke. LOKY_MAX_CPU_COUNT=2; memória livre registrada no log a cada unidade.
- Repetições = partições 1..10 (média e desvio, sem IC); a partição 0 é a principal e fica à parte.

## Para o texto da tese
- AUC < 0,5 com ~10 positivos no teste é RUÍDO, não "pior que o acaso": erro-padrão do AUC ≈ 0,09
  (Hanley-McNeil, n1≈10, n0≈415, AUC≈0,5). Não interpretar AUC isolado nem kappa de teste como ranking.
- DCR (distância euclidiana ao registro real mais próximo; partição 0, 100 features). Referência = vizinho mais
  próximo entre os próprios reais do treino (classe 0: 4,37; classe 1: 6,02). Nenhuma linha sintética é cópia
  (fração com DCR<1e-6 = 0; DCR mínima ≥ 2,5 em todos os casos):
  | Gerador | Classe 0 (mediana) | Classe 1 (mediana) |
  |---|---|---|
  | VAE emb=64 / 128 | 3,37-3,38 / 3,50-3,55 | 4,58-4,63 / 4,60-4,63 |
  | GAN steps=1 / 5 | 5,65-5,68 / 5,42-5,45 | 7,29-7,63 / 7,12-7,18 |
  VAE: sintéticos mais PERTO do treino do que os reais entre si (sinal de contração, coerente com o desvio
  das contínuas visto no piloto), mas sem memorização literal. GAN: mais LONGE que a referência (menor
  fidelidade, menos risco de memorização). Classe 1 tem só 21 linhas: medianas imprecisas. Diagnóstico
  descritivo, não prova de privacidade.
  Partições 0-10 (faixa das medianas, amostra "real"; referência real-real 4,29-4,41 na classe 0 e 5,85-6,61 na 1):
  VAE classe 0 3,29-4,20 e classe 1 4,39-6,74; GAN classe 0 5,31-5,81 e classe 1 6,22-8,16. Fração de cópias = 0
  em todas as partições; DCR mínima VAE ≥ 2,4, GAN ≥ 2,9 (classe 0) e ≥ 4,2 (classe 1).
- Tabelas consolidadas (execução de 19/10, hash bfedafaf3df4f522, 396 unidades, 0 erros): results_v3/tabela_consolidada.md,
  tabela_repeticoes_media_dp.csv (partições 1-10), tabela_particao0.csv e tabela_por_particao.csv.

## GReaT: segundo smoke (19/10, regra fixada pela orientação)
- Script v3/great_smoke2.py -> results_v3/great_smoke2.json (grava a cada etapa). Partição 0, classe 1 (21 linhas),
  distilgpt2, batch 8, nomes c1..c100, float_precision=2, max_length de amostragem 700, 60 amostras.
  Critério: >= 50% de linhas válidas (100 colunas numéricas). Etapas: 30 épocas -> 100 épocas -> 100 épocas com
  guided_sampling=True; se todas falharem, PARAR e reportar. Nenhum uso de val/teste.
- GReaT só na partição 0. NÃO lançar a classe 0 sem OK explícito; estimativas com margem de 2x (PrivBayes levou
  6 h 26 min contra ~3,3 h estimadas).
- RESULTADO (19/10): 30 épocas, amostragem padrão: 0/60 válidas (treino 283 s, amostragem 167 s). 100 épocas, amostragem
  padrão: 0/60 (treino 848 s, amostragem 141 s). 100 épocas + guided_sampling=True: 60/60 válidas (treino 654 s,
  amostragem 491 s = 8,2 s/linha). Aprovado SÓ com guided_sampling. Ressalva: em guided a validade é quase por
  construção (nome de coluna e valores numéricos forçados); NÃO mede qualidade. Qualidade/DCR ainda não avaliadas.
- Recursos no smoke: VRAM pico alocada 5,6 GB, mas RESERVADA 9,2 GB (> 8 GB físicos, "VRAM livre 0 MB" no log) e memória
  virtual livre ~3,2 GB ao fim: risco de lentidão/esgotamento; não rodar mais nada junto com o GReaT.
- Estimativa classe 0 (829 linhas), NÃO lançada: treino ~0,31 s/linha/época => ~4,3 min/época (100 épocas ~7 h);
  amostragem guided ~8,2 s/linha x (829 + 21 + 829 + 829 = 2.508 linhas nas duas prevalências) ~ 5,7 h.
  Total ~13 h; com margem de 2x ~26 h. Épocas da classe 0 NÃO definidas (30 épocas ~2,2 h de treino).

## GReaT: etapa 1 REPROVADA (19/10) — etapas 2 e 3 NÃO executadas; classe 0 NÃO lançada
- Classe 1, 100 épocas, guiada, 60 amostras salvas em results_v3/great_smoke3_classe1_amostras.csv (diagnósticos em
  great_smoke3_classe1.json). Treino 781 s, amostragem 486 s, VRAM alocada 5,6 GB / reservada 9,2 GB.
- Critérios: cópias exatas 0 (OK); DCR mediana 4,93 >= 3,0 (OK; mínima 3,33; referência real-real 6,02);
  score de momentos 1,19 > 1,0 (FALHOU; = 0,694 de |Δ média| + 0,499 de |log dp|, em 11 contínuas).
- Observações: as médias das contínuas nas amostras ficam todas em torno de -0,9 (reais da classe 1: -0,3 a +0,6), ou seja,
  desvio sistemático, não ruído; ALT_BLOOD tem dp sintético 0,18 contra 1,60 real. Fora da faixa do treino: 37 de 6.000
  células (31 de 60 linhas); 46 células categóricas não inteiras (arredondadas no pós-processamento).
- Piloto de referência (n=34): VAE classe 1 0,68-0,72; GAN classe 1 0,74-1,06.

## GReaT: teste de diagnóstico 1 (20/10): APROVADO nos 3 critérios (margem estreita); testes 2 e 3 NÃO rodados
- Padrão do be-great 0.0.14 em sample(): temperature=0.7 (conferido na assinatura). Teste 1 = mesma config (classe 1,
  100 épocas, guiada, float_precision=2, max_length 700, máx. real 531 tokens) com temperature=1.0. Modelo retreinado
  (não havia checkpoint; 621 s) e salvo em results_v3/_great_modelo_c1_p2. Amostragem 476 s. Só treino da classe 1.
  Arquivos: results_v3/great_diag_t1.json, great_diag_t1_amostras.csv, great_diag_t1_continuas.csv.
- Critérios: cópias 0 (OK); DCR mediana 5,92 (OK; mín. 3,42; ref. 6,02); score de momentos 0,963 <= 1,0 (OK, por 0,04).
  Com temperature=0,7 (smoke 3) o score era 1,19 e a DCR mediana 4,93.
- RESSALVAS (números do mesmo teste): (i) as médias das contínuas continuam deslocadas para baixo (|Δ média| 0,58;
  D_AD_KBRIG -1,26 contra -0,14); o que melhorou foi o desvio (|log dp| 0,39). (ii) ROE tem dp 10,2 contra 1,67 no treino
  (outlier(s)) e entra no score com |log dp| 1,81. (iii) fora da faixa do treino: 66 de 6.000 células (42 de 60 linhas),
  contra 37 com 0,7; 101 células categóricas não inteiras. [CORREÇÃO 20/10: a contagem de 206 valores fora de [-0,5; 1,5] NÃO indica valor inválido: 20 das 89 colunas não contínuas têm mais de 2 níveis (máx. 9). Ignorar essa métrica.]
  (iv) 19 colunas categóricas constantes na amostra contra 44 no treino. Aprovação é pelo critério fixado, não prova
  de boa qualidade. Evidência no código: o treino usa ", " entre campos e a amostragem guiada usa "; " (teste 3 previsto:
  v3/great_amostrador.py, não executado).

## GReaT: amostrador com o separador do treino ADOTADO (20/10)
- Código-fonte be-great 0.0.14 (site-packages/be_great/): great_dataset.py:64 (treino: ", ".join, formato "%s is %s", l.66);
  great.py:793 (prompt guiado), :899 (contexto guiado com "; "), :813/:819 (parada no ";"). Inconsistência confirmada.
  Amostrador alternativo v3/great_amostrador.py (só troca "; " por ", " e o token de parada). Correção, não tuning.
- Regra fixada antes do resultado: adotar se 0 cópias, DCR mediana >= 3,0 e score bruto <= 1,0. Teste t1v (temperature 1.0,
  mesmo modelo salvo, 60 linhas, 106 s contra 476 s): cópias 0; DCR mediana 6,34 (mín. 3,66); score bruto 0,923
  (|Δ média| 0,567 + |log dp| 0,356); pós-processado 0,829. => ADOTADO. Teste t1 (amostrador da biblioteca) fica registrado:
  bruto 0,963, pós-processado 0,732, DCR 5,92. Bootstrap 200x das 60 linhas, 90%: t1 [0,726; 1,263]; os dois testes são
  indistinguíveis dentro do ruído. Médias das contínuas seguem deslocadas para baixo (|Δ média| ~0,57) nos dois.
- Pós-processamento dos outros geradores (arredondar categóricas, clip ao intervalo do treino) aplicado às amostras: t1
  alterou 144 de 6.000 células (2,4%; 125 categóricas, 19 contínuas; 56 de 60 linhas); t1v alterou 75 (1,25%; 42 linhas).
- Arquivos: results_v3/great_diag_t1v.json, great_diag_t1v_amostras.csv, great_diag_t1v_continuas.csv.

## GReaT: etapas 2 e 3 (20/10) — retomada OK; smoke da classe 0 REPROVADO no score bruto; NADA lançado
- Etapa 2 (results_v3/great_retomada_teste.json): kill 30,8 s após o início (meio da 4ª época, logo após checkpoint-9).
  Reinício retomou de checkpoint-9, fez 18 passos no total (3 por época x 6) sem logs duplicados e levou 15,5 s de treino
  (~metade). Perda de trabalho <= 1 época. Checkpoints guardados com save_total_limit=2 (~1 GB cada). APROVADA.
- Etapa 3 (results_v3/great_smoke3_classe0.json; amostras great_diag_c0_amostras_guiada.csv; tabela great_diag_c0_continuas.csv):
  10 épocas, batch 4 x acumulação 2 (efetivo 8), checkpoint por época, temperature 1.0, 829 linhas. Treino 546 s (54,6 s/época),
  1.040 passos, loss por época 1,213 -> 1,026 (estabiliza; queda < 0,002/época após a 8ª). VRAM alocada 3,6 GB, RESERVADA 4,0 GB
  (contra 9,2 GB com batch 8: o problema de VRAM sumiu).
- Amostragem PADRÃO (temperature 1.0): 0/60 válidas (219 s) => usada a guiada com vírgula: 100/100 (183 s = 1,8 s/linha).
- Diagnósticos (100 linhas): cópias 0 (OK); DCR mediana 4,88 (OK; mín. 2,65; ref. real-real 4,37); score bruto 1,97 (FALHOU; faixa
  "reprovado > 1,8": |Δ média| 1,19 + |log dp| 0,78); score pós-processado 0,45 (34 células alteradas por clip: 10 contínuas e 24 categóricas; [CORRIGIDO 20/10: antes constava "todas contínuas", errado]).
- Causa do score bruto: 2 colunas com valores absurdos — AST_BLOOD máx. 945 (treino máx. 10,15; dp 94,5 contra 1,04) e L_BLOOD
  mín. -95 (treino -2,06; dp 9,6 contra 0,97). As outras 9 contínuas têm |log dp| 0,07-0,37, MAS com deslocamento sistemático da
  média de ~ -0,35 em todas (classe 1: ~ -0,9): viés que persiste e cuja causa NÃO está identificada.
- Colunas categóricas constantes na amostra: 30 de 89; 100 linhas REAIS sorteadas do treino dão mediana 26 (efeito do n=100), logo
  isso não indica colapso. Categóricas não inteiras: 0. [A métrica "valores_invalidos_binarias" é inválida; ignorar.]
- Estimativas CORRIGIDAS (a de 13 h estava errada, usava 4,3 min/época medido com batch 8 e VRAM saturada): treino classe 0
  ~55 s/época (30 épocas ~27 min); amostragem guiada vírgula ~1,8 s/linha (1.658 linhas ~50 min); classe 1 100 épocas ~10-13 min.
  Total ~1,5-2 h; com margem de 2x ~3-4 h.

## GReaT: análise dos outliers da classe 0 e critérios finais (20/10, sem GPU)
- Texto bruto NÃO foi guardado (o amostrador devolve só números já extraídos). Os dois valores absurdos são células ISOLADAS em
  linhas diferentes: AST_BLOOD = 945 (linha 22) e L_BLOOD = -95,24 (linha 42). Compatíveis com ponto decimal deslocado (9,45
  dentro do treino, máx. 10,15; -0,9524 dentro de -2,06..4,93), mas NÃO confirmado.
- Pós-processamento na classe 0 (100 linhas, 10.000 células): 34 células alteradas (0,34%) em 30 linhas (26 com 1 só célula, 4
  com 2): 10 contínuas e 24 categóricas. Todas ficam exatamente no limite após o clip (7 no inferior, 27 no superior), por
  construção. Das 10 contínuas, só 2 são absurdas; as outras são excessos moderados (ex.: AGE 7,34 contra máx. 2,68).
- DESVIO DA REGRA ORIGINAL (decidido depois de ver o resultado): a classe 0 do smoke é avaliada pelo score PÓS-PROCESSADO (0,454
  <= 1,0), e não pelo bruto (1,97 > 1,8). Justificativa: o bruto é dominado por 2 células isoladas (0,02% das células) que o
  pós-processamento dos demais geradores neutraliza, e as amostras só serão usadas após esse pós-processamento. Reportar SEMPRE
  bruto e pós-processado. O pós-processamento fixa o valor no extremo do treino, então não corrige o viés das médias (-0,35).
- CRITÉRIOS FINAIS (definidos em 20/10, sobre os POOLS COMPLETOS de cada classe, não os smokes; uma única rodada, sem novo ajuste de
  parâmetros): 0 cópias exatas; DCR mediana >= metade da referência real-real (classe 0: >= 2,18; classe 1: >= 3,01); score de
  momentos PÓS-PROCESSADO <= 1,0. Classe 0 completa NÃO lançada: aguarda OK explícito.

## GReaT: pools completos APROVADOS e unidades da partição 0 concluídas (21/10)
- Pools de 829 linhas por classe (v3/great_pools.py; results_v3/great_pools/, avaliação em great_pools_avaliacao.json, tabelas
  great_diag_pool_c{0,1}_continuas.csv). Classe 0: modelo do smoke remontado de checkpoint-1040 (10 épocas, sem retreino); classe 1:
  modelo salvo de 100 épocas. Vírgula, temperature 1.0, float_precision 2, max_length 700; amostragem 1.536 s (c0) e 1.503 s (c1);
  840 linhas pedidas por classe, 839 e 836 válidas. TEXTO BRUTO gravado em great_pools/blocos_classe*/bloco_*_texto.jsonl.
- Critérios finais (uma rodada, sem ajuste) — classe 0: cópias 0; DCR mediana 4,68 (>= 2,18; mín. 2,54; ref. 4,37); score pós-proc.
  0,453 (bruto 0,518); APROVADA. Classe 1: cópias 0; DCR mediana 6,42 (>= 3,01; mín. 3,02; ref. 6,02); score pós-proc. 0,792
  (bruto 0,883); APROVADA. Linhas duplicadas no pool: 0.
- Pós-processamento: classe 0 alterou 242 de 82.900 células (0,29%; 71 contínuas, 171 categóricas; 64 no limite inferior, 178 no
  superior; 205 linhas); classe 1 alterou 1.141 (1,38%; 293 contínuas, 848 categóricas; 434 inf., 697 sup.; 612 linhas).
  Categóricas não inteiras: 9 (c0) e 157 (c1). O pool de 829 NÃO reproduziu os valores absurdos do smoke (945, -95): bruto 0,52 vs 1,97.
- VIÉS RESIDUAL DAS MÉDIAS (a registrar na tese): as médias das contínuas ficam deslocadas para baixo, em todo o conjunto. Média do
  viés (amostra - treino) nas 11 contínuas: classe 0 = -0,333 (bruto) e -0,338 (pós-proc.); classe 1 = -0,512 e -0,513. Mediana da
  razão dp_amostra/dp_treino pós-proc.: 0,89 (c0) e 0,85 (c1) — variância levemente subestimada. O pós-processamento não corrige o
  viés. Causa NÃO identificada. As 21 primeiras linhas da classe 1 (prevalência real): DCR mediana 6,38; score bruto 1,60 e
  pós-proc. 0,93 (perto do limite de 1,0; n=21).
- Unidades do GReaT na partição 0 (8 unidades x 2 seleções; hash bfedafaf3df4f522): kappa de teste entre -0,033 e 0,052, AUC 0,45 a
  0,65, sensibilidade <= 0,2. Tabela: results_v3/tabela_particao0_great_e_baseline.csv. Com ~10 positivos no teste e partição única,
  NÃO há base para comparar o GReaT com outros métodos. GReaT só na partição 0 (sem repetições).

## GReaT: extensão às partições 1-10 (21/10) — concluída, 88 unidades, 0 erros
- v3/great_particoes.py (uma partição por vez; log logs/great_ext_stdout.txt). Por partição: classe 0 (10 épocas) e classe 1 (100 épocas),
  AMBAS com batch 4 x acumulação 2 (efetivo 8; na p0 a classe 1 usou batch 8: diferença de implementação, efeito presumivelmente nulo),
  semente de treino 42+p, 829 linhas/classe (vírgula, T 1,0, float_precision 2, max_length 700), texto bruto em results_v3/great_pools/p{p}/,
  avaliação em great_pools_avaliacao_p{p}.json (critérios só para REPORTAR, não bloqueiam), depois as 8 unidades. geradores_extra.GreatPool
  lê great_pools/ (p0) ou great_pools/p{p}/. Hash do run_5025.py inalterado (bfedafaf3df4f522). Cada partição levou 58-65 min (~64 min); total ~10,6 h.
- Resultado dos critérios (partições 1-10, TODAS aprovadas nas duas classes; 0 cópias, 0 duplicatas): classe 0 DCR mediana 4,49-4,80, score
  bruto 0,48-0,83, pós-proc. 0,40-0,53, 220-294 células alteradas, viés médio pós -0,30 a -0,38, razão dp 0,84-0,96; classe 1 DCR mediana 6,01-7,69,
  bruto 0,63-0,97, pós-proc. 0,54-0,75, 884-1.547 células alteradas, viés -0,35 a -0,55, razão dp 0,79-1,08. O viés residual das médias (para baixo)
  aparece em TODAS as partições; causa não identificada.
- Partições 1-10 (grid_limiar), nº de partições com kappa de teste > 0: B 50% logística 11/11 e MLP 11/11; B real 5/11 e 2/11; C 50% 8/11 e 8/11;
  C real 9/11 e 3/11 (11 partições, incluindo a 0). Médias±dp em tabela_repeticoes_media_dp.csv (partições 1-10) e tabela_por_particao.csv (968
  linhas-seleção, 11 partições). Sem ranking nem afirmação de superioridade (~10 positivos no teste); AUC<0,5 é ruído.

## Tabela final com 11 partições e pacote de reprodução (21/10)
- As médias do GReaT na mensagem anterior (e tabela_repeticoes_media_dp.csv) usam as partições 1-10 (n=10). A tabela FINAL usa as 11 partições
  (0-10) para TODOS os métodos, com n declarado: v3/tabela_final11.py -> results_v3/tabela_final11_media_dp.csv, tabela_final11.md,
  figures/kappa_teste_11particoes_{grid_limiar,limiar_05}.png. Inclui baseline real A ao lado e nº de partições com kappa > 0. Sem ranking.
- Tabela pareada EXPLORATÓRIA (tabela_final11_pareada_exploratoria.csv): diferença contra o baseline por partição, t corrigido de
  Nadeau-Bengio (n_teste/n_treino = 0,5), SEM correção de multiplicidade (84 comparações por seleção; partições não independentes). Não é evidência.
- ADASYN só no cenário C (prevalência "auto"). Pacote: requirements_gpu.txt, README.md, tcc_resultados_v3.zip (sem checkpoints/modelos do GReaT, ~40 GB).

- Teste do README (21/10, pasta limpa a partir do zip, com V3_OUT=results_v3_repro e o interpretador do venv existente; pip install NÃO refeito):
  real e ADASYN na partição 0 (4 unidades) reproduziram os JSONs originais (diferença só em tempo_s); tabela_final11.py regerou tabela_final11.md
  com hash idêntico. O zip inclui data/base_tratada_normalizada.csv (UCI ID 579; seções 0-4 do notebook a regeneram). Checkpoints/modelos do GReaT mantidos no disco (não apagados).

## Parâmetros escolhidos e fidelidade (21/10)
- v3/tabela_parametros.py -> results_v3/tabela_parametros_escolhidos.{csv,md}: frequência de cada valor escolhido (gerador, classificador, limiar) entre as
  11 partições, por método/cenário/prevalência/modelo e seleção. Descritivo; a escolha é instável (~11 positivos na validação), não indica melhor parâmetro.
- KS, Jensen-Shannon e ICO NÃO foram calculados na v3 (só DCR e, no GReaT, score de momentos). Só existe código de ICO/KS/Frobenius no notebook antigo
  Pratica/dados_sinteticos_MI.ipynb (protocolo anterior; não usar). A fórmula do ICO deve vir do documento da orientação (não inventar).
  Pools salvos: results_v3/cache_geradores/*.npz (copula, vae, gan, privbayes, great; 11 partições; já pós-processados), great_pools/ (brutos do GReaT);
  ADASYN NÃO está em cache (regerar em CPU).

## Fidelidade marginal KS e Jensen-Shannon (21/10, CPU) — ICO NÃO calculado (aguarda o documento)
- v3/fidelidade_ks_js.py -> results_v3/fidelidade_ks_js{.md,_media_dp.csv,_por_particao.csv,_por_coluna.csv,_piso_ruido.csv,_piso_media_dp.csv}.
  Referência = treino real da classe, por partição. KS (duas amostras) nas 11 contínuas; JS (distância, base 2; divergência = distância²) nas 100 colunas:
  contínuas por quantis do treino da classe com pontas abertas, k = min(10, floor(n_real/5)) (classe 0: 10; classe 1: 4), categóricas pelas frequências (valores a 6 casas),
  suavização aditiva 0,5 (escolha minha; o usuário pediu "com suavização" sem valor). Média sobre colunas por partição; média ± desvio entre as 11 partições.
- Pools: cache_geradores (pós-processados) para cópula, VAE, GAN, PrivBayes e GReaT; GReaT também bruto (great_pools/); classe 0 e classe 1 nos pools de 50% (829 linhas);
  classe 1 de prevalência real (21 linhas) à parte, rotulada RUIDOSA. ADASYN regerado em CPU (semente 42+p, n_neighbors=5, sampling_strategy=0,5, só classe 1, ~393 linhas
  sintéticas): bruto (como entrou nos classificadores; categóricas não inteiras) e pós-processado. O cache da cópula não guarda params: config recuperada pelo hash md5 (60a98a9c=truncnorm, 9656723d=norm).
- Piso de ruído: classe 0 = metades do treino (50 repetições): KS 0,055, JS 0,034; classe 1 = bootstrap do treino vs treino (200): KS 0,151, JS 0,056 (otimista: compartilha pontos;
  amostras menores que as dos pools, logo escala não comparável diretamente). Sem ranking.

## GReaT: desvios metodológicos a registrar na tese (confirmados em 19/10)
1. Nomes de coluna NÃO semânticos (c1..c100; dicionário em results_v3/dicionario_colunas_great.csv), porque com os
   nomes originais a linha não cabe no contexto de 1.024 tokens do distilgpt2.
2. float_precision=2 (valores arredondados a 2 casas no texto): perda de precisão; max_length=700 na amostragem.
3. Amostragem GUIADA (guided_sampling=True) em vez da padrão, quando a padrão não gerar linhas válidas (no smoke da
   classe 1, 0/60 com 30 e com 100 épocas). Em modo guiado a validade é por construção; avaliar pelos diagnósticos
   (cópias, DCR, momentos, faixa), não pela taxa de validade.
4. Treino em batch por dispositivo reduzido + acumulação de gradiente (batch efetivo 8) para a classe 0.
5. Pools: no GReaT, a classe 0 tem UM pool de 829 linhas usado nas duas prevalências e a classe 1 um pool de 829
   linhas cujas 21 primeiras formam a prevalência real (subconjuntos, por construção). Em VAE/GAN os pools das duas
   prevalências são sorteios independentes (conferido nos caches da p0: NÃO são subconjuntos); no PrivBayes só a
   classe 0 coincide. Diferença de procedimento entre métodos, de efeito presumivelmente pequeno.

## JS separado e ADASYN: exceção ao pós-processamento (26/10)
- EXCEÇÃO REGISTRADA: o ADASYN foi o ÚNICO método executado SEM o pós-processamento (arredondar categóricas e limitar ao intervalo do treino) aplicado aos
  demais; as linhas sintéticas entram nos classificadores como saem do imblearn (categóricas não inteiras). A versão executada (results_v3/unidades/) segue como
  PRINCIPAL; a versão com pós-processamento é SENSIBILIDADE. Os JSONs principais não foram alterados.
- Sensibilidade: v3/adasyn_posproc.py (importa o run_5025.py congelado, hash bfedafaf3df4f522; mesma grade, 11 partições, 2 modelos, 2 seleções; 22 unidades, 0 erros)
  -> results_v3/adasyn_posproc/{unidades/, adasyn_posproc.md, _media_dp.csv, _por_particao.csv}. Lado a lado (média±dp, 11 partições, kappa de teste): grid_limiar logística
  0,067±0,056 (principal) x 0,054±0,037 (pós); MLP 0,037±0,055 x 0,044±0,071; limiar 0,5 logística 0,066±0,061 x 0,046±0,043; MLP 0,041±0,071 x 0,052±0,081. Diferenças
  bem dentro do ruído (dp ~0,05-0,08, ~10 positivos no teste): o pós-processamento não muda a conclusão. Sem ranking.
- JS separado: v3/fidelidade_js_separado.py -> results_v3/fidelidade_js_separado{.md,_media_dp.csv,_por_particao.csv,_por_coluna.csv,_piso_ruido.csv,_piso_media_dp.csv}
  (novos; fidelidade_ks_js* ficam como estavam). Mesmos pools; contínuas (11, discretizadas) e categóricas (89) em colunas separadas; distância (js_dist_*) e divergência
  (js_div_* = média das distâncias² por coluna, não o quadrado da média). Cuidado ao ler o ADASYN bruto: as categóricas não inteiras viram categorias extras, então o JS
  categórico do bruto (0,171±0,014) vs pós-processado (0,038±0,003) mede em boa parte o desvio de formato, não de distribuição; contínuas idênticas (0,116).
- ICO: continua NÃO calculado; aguarda o documento da orientação.
- Correção de rótulo (26/10): nos CSVs/.md os configs do PrivBayes estão corretos (coluna `config`); o erro foi só no meu resumo. A ordem das médias por epsilon é
  inf, 1, 10 (ordem alfabética do JSON), NÃO 1, 10, inf. Classe 0, pool 50%, distância JS contínuas/categóricas: ε=inf 0,160/0,013; ε=1 0,499/0,290; ε=10 0,262/0,099.
  Conferência: (11·0,160 + 89·0,013)/100 = 0,029 = JS agregado de fidelidade_ks_js (ε=inf). Mesma observação para a ordem de config de qualquer método ordenado por JSON
  (ex.: cópula: "norm" vem antes de "truncnorm"): sempre ler a coluna `config`.
- Piso de ruído do JS separado (contínuas e categóricas) agora aparece como última linha de CADA tabela de results_v3/fidelidade_js_separado.md (e na seção do topo).
  Classe 0 (metades do treino, ≈414 linhas): dist. 0,083 cont./0,028 cat.; classe 1 (bootstrap, ≈21): 0,138/0,046. Escala não comparável diretamente aos pools de 829 linhas.

## Decisões em aberto
- Fórmula do ICO (aguarda o documento da orientação).


## Quatro classificadores oficiais; Regressão Logística DESCARTADA (29-30/10)
- LR NÃO consta na metodologia (seção 3.7) e está FORA do trabalho: não entra em tabela, figura, célula do notebook, xlsx/md ou texto do README como resultado.
  Arquivada SEM análise em results_v3/_arquivo_LR_nao_usar/ (v3/arquivar_lr.py): JSONs *__logistic__*, e as tabelas/figuras/zip antigos que misturavam LR e MLP
  (tabela_consolidada, tabela_repeticoes, tabela_particao0*, resultados_50_25_25_v3.csv ficam arquivados e NÃO foram regenerados; supersedidos pelas tabelas de 4 modelos).
- Modelos: MLP (já existente, NÃO refeito; run_5025.py hash bfedafaf3df4f522), SVM, C4.5, Deep MLP (v3/classificadores_extra.py; grades e regras em
  v3/protocolo_classificadores_extra.md, fixadas antes de rodar; hash do protocolo gravado em cada JSON). Saídas em results_v3/unidades_clf_extra/.
  Protocolo, partições, geradores (cache, NADA regerado), seleções e cenários iguais; 22 combinações x 4 modelos x 11 partições x 2 seleções = 1.936 linhas em tabela_por_particao.csv.
- DESVIOS DECLARADOS: (1) "C4.5" = DecisionTreeClassifier(criterion="entropy") do sklearn (CART com ganho de informação; sem razão de ganho e sem poda do C4.5; poda por ccp_alpha;
  divisões binárias). (2) MLP e Deep MLP com 1 semente (42); a monografia (3.7) prevê repetições; a variação reportada vem das 11 partições. (3) Deep MLP: Tabela 4 só diz "rede
  profunda, múltiplas camadas ocultas, BatchNorm e Dropout"; parâmetros FIXOS escolhidos por nós: Adam, batch 128, máx. 200 épocas, paciência 15. (4) SVM: limiar do grid = logit da
  grade de probabilidades do MLP {0; −0,405; −0,847; −1,386; −2,197; −2,944} sobre o decision_function; NÃO é probabilidade calibrada; limiar 0 = predict padrão (secundária).
- O dif (kappa validação − kappa teste) do Deep MLP NÃO é comparável ao dos outros modelos: a validação real serve ao early stopping (perda) E à seleção por kappa. O teste não participa.
- ADASYN recomputado (nunca esteve em cache; determinístico, semente 42+p). Validado ANTES de usar, só na validação: kappa de validação e probabilidades do MLP recalculados com a
  configuração já escolhida bateram exatamente com o gravado nas 11 partições e 2 seleções (v3/valida_adasyn_clf_extra.py).
- MLP: acurácia (já gravada) e PRECISÃO por LEITURA das probabilidades de teste gravadas (v3/mlp_metricas_leitura.py -> results_v3/mlp_metricas_leitura.csv); kappa, acurácia, F1,
  sensibilidade e especificidade recalculados batem com o gravado em 968 conferências. ÚNICA exceção: copula__C__50pc__mlp__p10, seleção limiar_05, VALIDAÇÃO — as probabilidades foram
  gravadas com 5 casas; uma probabilidade arredondou exatamente para o limiar 0,5, alterando 1 previsão em 425 (kappa recalculado 0,1276 x gravado 0,1324). Usam-se os valores GRAVADOS
  (exatos); a precisão de validação dessa unidade leva a marca † ("probabilidades gravadas com 5 casas; uma probabilidade arredondou exatamente para o limiar 0,5, alterando 1 previsão em
  425 na validação"). Os valores de TESTE dessa unidade batem com o gravado, e NENHUMA tabela final usa a precisão de validação (só métricas de teste). MLP NÃO foi retreinado.
  O AUC recalculado dessas probabilidades arredondadas difere ligeiramente do gravado (empates novos); vale o gravado.
- SVM, C4.5 e Deep MLP gravam score_val/score_teste em float64 COMPLETO. Regra de decisão: score >= limiar (C4.5, Deep MLP, como o MLP); SVM: score > limiar (limiar 0 = predict).
  Uma primeira execução do SVM/C4.5 gravou os escores com 5 casas (código anterior à decisão); foi arquivada em results_v3/_clf_extra_execucao1_scores_5casas/ e REFEITA com o código final.
