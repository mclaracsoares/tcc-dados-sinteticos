import nbformat, sys
SP, src, dst = sys.argv[1:4]
nb = nbformat.read(src, 4)
rd = lambda n: open(f"{SP}/{n}", encoding="utf8").read()
idx = [i for i, c in enumerate(nb.cells)
       if c.cell_type == "markdown" and c.source.startswith("---\n## Fechamento")][0]
md, cd = nbformat.v4.new_markdown_cell, nbformat.v4.new_code_cell
proto = ("**Protocolo (idêntico ao da seção 7).** Gerador ajustado **uma vez por fold externo e por classe**, "
         "só com o treino externo, e reaproveitado nas duas prevalências sintéticas (real ~2,5% e 50%) e nos "
         "Cenários B e C. Validação interna: treino = sintético (B) ou real + sintético (C); validação **sempre real**. "
         "Teste externo só real. Mesmos folds (`outer_cv`) e mesmas sementes (`42 + fold + classe`).")
new = [
    md("---\n## 8. Geração sintética, método 3/6: VAE (TVAE)\n\n### 8.1 Protocolo e hiperparâmetros\n\n" + proto +
       "\n\nGerador: `TVAESynthesizer` (SDV) em GPU. Hiperparâmetros: classe 0 com batch 500 e 300 épocas (definido); "
       "classe 1 (~34 linhas) com batch 20 e 500 épocas, escolhido num piloto no fold 0 usando apenas o treino externo "
       "(estabilidade da loss e média/desvio das contínuas), sem usar o fold de teste. "
       "Registro em `results/configuracao_geradores_vae_gan.csv`."),
    cd(rd("c81.py")),
    md("### 8.2 Nested CV com VAE"),
    cd(rd("c82.py")),
    md("---\n## 9. Geração sintética, método 4/6: GAN (CTGAN)\n\n### 9.1 Protocolo e hiperparâmetros\n\n" + proto +
       "\n\nGerador: `CTGANSynthesizer` (SDV) em GPU, `pac=10`. Hiperparâmetros: classe 0 com batch 500 e 300 épocas "
       "(definido); classe 1 com batch 20 e 500 épocas (piloto, mesmo critério). O SDV avisa que o CTGAN não é "
       "recomendado para estes dados, pois cada coluna numérica vira ~11 colunas internas (~1.200 no total)."),
    md("### 9.2 Nested CV com GAN"),
    cd(rd("c92.py")),
]
nb.cells[idx:idx] = new
nbformat.write(nb, dst)
print(len(nb.cells))
