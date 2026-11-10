# Checkpoint — 2026-10-15 (00:15)

Retomar daqui: **seções 8 (VAE) e 9 (GAN) do `tcc_pipeline.ipynb`**.

## 1. O que está FEITO e gravado no projeto

| Item | Estado |
|---|---|
| Backup pré-seção 7 | `tcc_pipeline_backup_pre_secao7.ipynb` (96 células) |
| Seção 7 (Gaussian Copula), 2 prevalências, B e C | gravada e executada em `tcc_pipeline.ipynb` (102 células, 0 erros) |
| CSVs do Copula | `results/resultados_gaussian_copula_jelud_tah_v2.csv`, `..._v3_balanceado.csv`, `diagnostico_copula_v2/v3_por_fold.csv` |
| Roteiro (célula 0) e "Arquivos gerados"/"Próximo passo" (Fechamento) | atualizados até a seção 7 |

Resultados do Copula (AUC, média ± desvio, 5 folds): ver `results/` e a seção 7.1. Conclusão a manter: as diferenças de AUC entre 2,5% e 50% ficam **dentro do desvio entre folds**; só sensibilidade/especificidade mudam (efeito de limiar). Não afirmar superioridade (~8 positivos por fold de teste).

## 2. O que está PENDENTE (nada de VAE/GAN foi gravado no projeto)

- Experimento completo VAE (seção 8) e GAN (seção 9): **rodando numa cópia de trabalho**, ver item 4.
- Gravar no projeto: backup `tcc_pipeline_backup_pre_secao8_9.ipynb`, copiar o notebook executado, copiar os CSVs, atualizar Roteiro/Fechamento (seções 8 e 9, "Próximo passo": PrivBayes e GReaT), conferir `ls` + contagem de células + seções.
- Escrever a leitura dos resultados nas seções 8/9 (hoje só há protocolo e hiperparâmetros).
- Depois: PrivBayes e GReaT (mesmo protocolo).

## 3. Decisões tomadas (não rediscutir sem motivo)

- Protocolo: gerador ajustado **uma vez por fold externo e por classe**, só no treino externo; reaproveitado nas duas prevalências (real ~2,5% e 50%) e nos cenários B e C; sementes `42 + fold + classe`; validação interna **sempre real**; teste externo só real; mesmos `outer_cv`/`inner_cv`.
- Duas prevalências apresentadas, **sem eleger principal**.
- Resultados antigos de VAE/GAN/PrivBayes em `results/` e `data/sinteticos/` vêm de código perdido: **não usar nem citar**.
- Hiperparâmetros: classe 0 batch 500, 300 épocas (definido pela autora). Classe 1: batch 20, 500 épocas, escolhido no piloto (fold 0, só treino externo; critério: estabilidade da loss e média/desvio das contínuas; sem usar teste).
- Geradores: SDV `TVAESynthesizer` e `CTGANSynthesizer` (`pac=10`), `cuda=True`, todas as colunas `numerical`.

### Piloto (fold 0) — `piloto/piloto_gerativos_fold0.csv`

| Método | Classe | Batch | Épocas | Tempo (s) | CV loss | Score momentos |
|---|---|---|---|---|---|---|
| VAE | 0 | 500 | 300 | 138 | 0,010 | 1,812 |
| VAE | 1 | 10 | 500 | 256 | 0,026 | 0,690 |
| VAE | 1 | 10 | 1000 | 508 | 0,024 | 0,716 |
| **VAE** | **1** | **20** | **500** | 130 | 0,014 | **0,683** |
| VAE | 1 | 20 | 1000 | 251 | 0,016 | 0,719 |
| GAN | 0 | 500 | 300 | 136 | 0,107 | 0,474 |
| GAN | 1 | 10 | 500 | 293 | 4,94 | 0,997 |
| GAN | 1 | 10 | 1000 | 595 | 74,3 | 0,885 |
| **GAN** | **1** | **20** | **500** | 97 | 1,60 | **0,868** |
| GAN | 1 | 20 | 1000 | 196 | 1,18 | 1,059 |

## 4. Execução em andamento (pode ter terminado ou sido interrompida)

- Iniciada 2026-10-14 23:48; duração estimada ~1 h (VAE ~25–30 min, depois GAN ~25–30 min).
- Pasta de trabalho: `%LOCALAPPDATA%\Temp\claude\C--Users-clara-Downloads-tcc-dados-sinteticos-main-tcc-dados-sinteticos-main\a291b443-f1a1-4b81-be44-6f4c9de15d23\scratchpad\work3\`
  - notebook executado: `executado.ipynb` (só existe se terminou); log: `run.log`; CSVs: `results\resultados_vae_*`, `resultados_gan_*`, `diagnostico_*_por_fold.csv`.
- **Como saber se terminou:** existe `work3\executado.ipynb` e `work3\results\resultados_gan_jelud_tah_v3_balanceado.csv`.
- **Se foi interrompida** (PC desligado / sessão encerrada): reexecutar do zero (item 5). O processo não tem checkpoint interno; perde-se o que não terminou.

## 5. Como reexecutar

Ambiente com GPU (RTX 5060, Blackwell sm_120): venv separado, **não** alterar o Python do sistema.

```powershell
# se o venv em scratchpad\venv_gpu sumiu, recriar:
python -m venv C:\Users\clara\venv_tcc_gpu
C:\Users\clara\venv_tcc_gpu\Scripts\python -m pip install torch --index-url https://download.pytorch.org/whl/cu128
C:\Users\clara\venv_tcc_gpu\Scripts\python -m pip install sdv ctgan numpy pandas scikit-learn imbalanced-learn matplotlib scipy ipykernel nbformat nbconvert
C:\Users\clara\venv_tcc_gpu\Scripts\python -m ipykernel install --prefix C:\Users\clara\venv_tcc_gpu --name tcc_gpu
# conferir GPU
C:\Users\clara\venv_tcc_gpu\Scripts\python -c "import torch;print(torch.cuda.is_available(), torch.cuda.get_device_name(0))"
```

Montar e executar (em pasta de trabalho com `MI.data` copiado; o notebook usa `Path.cwd()`):

```powershell
python codigo\build2.py <pasta_codigo> tcc_pipeline.ipynb <work>\tcc_pipeline.ipynb   # insere seções 8 e 9
$env:JUPYTER_PATH="C:\Users\clara\venv_tcc_gpu\share\jupyter"; $env:PYTHONIOENCODING="utf8"
cd <work>; C:\Users\clara\venv_tcc_gpu\Scripts\python -m nbconvert --to notebook --execute tcc_pipeline.ipynb --output executado.ipynb --ExecutePreprocessor.kernel_name=tcc_gpu --ExecutePreprocessor.timeout=-1
```

`codigo\build2.py` lê `c81.py`, `c82.py`, `c92.py` da pasta dada em `<pasta_codigo>` (esta pasta `codigo\`). O `tcc_pipeline.ipynb` de entrada é o do projeto (102 células, com a seção 7).

## 6. Pontos de atenção

- **VAE classe 0** (batch 500, 300 épocas): o piloto mostrou desvio das contínuas ~4× o real (Δ log-desvio 1,40), bem pior que a classe 1. Mantido como definido; se o resultado final ficar fraco, é o primeiro lugar para olhar.
- **CTGAN**: SDV avisa "não recomendado"; cada coluna numérica vira ~11 colunas internas (~1.200). Registrar como limitação.
- Classe 1 tem ~33–34 linhas para 111 colunas (posto amostral < nº de colunas): vale para Copula, VAE e GAN.
- Vazamento residual (documentado em 7.1): o gerador usa todo o treino externo, então a seleção de hiperparâmetros interna pode ser otimista; o teste externo não é afetado.
- Erro `KeyError ... joblib_memmapping_folder` no fim da execução no Windows é limpeza de pasta temporária; não afeta resultados.
- `jupyter nbconvert` não funciona no PATH; usar `python -m nbconvert`. Um kernelspec de usuário `python3` aponta para o Python do sistema (CPU) — sempre usar `--ExecutePreprocessor.kernel_name=tcc_gpu` para VAE/GAN.
- Console do Windows: usar `PYTHONIOENCODING=utf8`.

## 7. Conteúdo desta pasta

- `codigo/`: `c71b.py`, `c72.py`, `c73b.py` (seção 7), `c81.py`, `c82.py`, `c92.py` (seções 8–9), `build.py`/`build2.py` (inserem as seções no notebook), `s71.md` (texto da 7.1).
- `piloto/`: `piloto_gerativos.py`, `piloto_gerativos_fold0.csv`, `piloto.log`.

## 29-30/10: quatro classificadores oficiais (MLP, Deep MLP, SVM, C4.5); Regressão Logística descartada
- Metodologia (seção 3.7, Tabela 4): MLP, Deep MLP, SVM e Árvore C4.5. LR fora do trabalho, arquivada sem análise em results_v3/_arquivo_LR_nao_usar/.
- MLP existente NÃO refeito (hash bfedafaf3df4f522). Novos: v3/classificadores_extra.py (hash 3be2b685a34bc93e), protocolo v3/protocolo_classificadores_extra.md (hash b4cc27b7a62d47b2),
  saídas results_v3/unidades_clf_extra/ (726 unidades, 0 erros). Geradores NÃO regerados (cache); ADASYN recomputado e validado contra o kappa/probabilidades de validação do MLP (11 partições, exato).
- Desvios: C4.5 = CART com entropia; 1 semente (42) para MLP e Deep MLP; Deep MLP com Adam, batch 128, 200 épocas máx., paciência 15; limiar do SVM em logit (não calibrado); dif do Deep MLP não comparável.
- MLP: precisão por leitura (v3/mlp_metricas_leitura.py); exceção † copula__C__50pc__mlp__p10/limiar_05 (validação; probabilidades gravadas com 5 casas). Detalhes em CLAUDE.md.
- Reexecutar: ver README (comandos (d)). Tabelas: tabela_por_particao.csv (1.936 linhas), tabela_final11*, tabela_parametros_escolhidos*, tabelas_para_analise.{md,xlsx}, figuras kappa_teste_11particoes_*.png; última seção do tcc_pipeline.ipynb.
