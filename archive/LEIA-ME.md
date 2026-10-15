# Archive

## scripts_originais/

Scripts `.py` que deram origem ao `tcc_pipeline.ipynb`, preservados como estavam.
Vieram de `~/Documents/TCC/` (foram movidos para cá, não copiados).

| Arquivo | Virou a seção | Observação |
|---|---|---|
| `04_tratamento_final_normalizacao.py` | 4 | o notebook acrescentou o bloco de PCA, que não existia aqui |
| `09_jelud_tah_nested_cv.py` | 5 | não rodava: lia `base_pca_componentes.csv`, que nenhum script gerava |
| `10_adasyn_jelud_tah.py` | 6 | estava salvo como `10.py` |

## Scripts NÃO encontrados

Estes foram procurados em todo o diretório do usuário, no Lixo e no Lixo do iCloud,
e **não existem em disco** — provavelmente só existiram no sandbox do chat:

- `01_tratamento_basico.py` — seção 1 do notebook foi **reconstruída**
- `02_estimativa_por_vizinhos.py` — seção 2 **reconstruída**
- `03_selecao_variaveis_pca_mi.py` — seção 3 **reconstruída**
- `05_pca_etapa4.py` — bloco de PCA da seção 4 **reconstruído**
- `06_avaliacao_pca.py`, `07_let_is_lr_mlp.py`, `08_jelud_tah_lr_mlp.py` — superados, não reconstruídos

Se algum deles for recuperado do histórico do chat, vale comparar com a reconstrução:
os trechos reconstruídos estão marcados com 🔁 no notebook.

## resultados_antigos/

`grafico_adasyn_jelud_tah.png` gerado pelo script `10` antigo. Mesmo conteúdo do que o
notebook regera, mas com bytes diferentes (metadados do matplotlib), então foi preservado
em vez de apagado.

Os outros dois arquivos soltos — `base_tratada_normalizada.csv` e
`resultados_adasyn_jelud_tah.csv` — eram **duplicatas exatas** (mesmo SHA-1) do que o
notebook regerou e foram apagados.
