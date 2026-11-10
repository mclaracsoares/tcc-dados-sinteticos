# Parâmetros escolhidos por unidade, frequência entre as partições (n declarado)

Cada valor aparece com o nº de partições em que foi escolhido (soma = n_particoes). Escolha = maior kappa na validação (desempate AUC). Descritivo: com ~11 positivos na validação a escolha é instável; não indica melhor parâmetro.


## Seleção principal (grade de limiar)

| metodo | cenario | prevalencia | modelo | n_particoes | parametro | frequência por valor (nº de partições) |
|---|---|---|---|---|---|---|
| real | A | - | mlp | 11 | classificador.alpha | 0.001 (6); 0.0001 (4); 0.01 (1) |
| real | A | - | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (6); [32] (4); [64] (1) |
| real | A | - | mlp | 11 | limiar | 0.2 (5); 0.4 (3); 0.5 (2); 0.3 (1) |
| real | A | - | deepmlp | 11 | classificador.dropout | 0.4 (7); 0.2 (4) |
| real | A | - | deepmlp | 11 | classificador.hidden | [128, 64, 32] (6); [256, 128, 64] (5) |
| real | A | - | deepmlp | 11 | classificador.lr | 0.001 (9); 0.0001 (2) |
| real | A | - | deepmlp | 11 | classificador.weight_decay | 0.0001 (7); 0 (4) |
| real | A | - | deepmlp | 11 | limiar | 0.05 (3); 0.2 (3); 0.1 (2); 0.3 (2); 0.4 (1) |
| real | A | - | svm | 11 | classificador.C | 100 (8); 10 (2); 1 (1) |
| real | A | - | svm | 11 | classificador.gamma | 0.001 (4); n/a (kernel linear) (4); scale (2); 0.01 (1) |
| real | A | - | svm | 11 | classificador.kernel | rbf (7); linear (4) |
| real | A | - | svm | 11 | limiar | -0.8472978603872036 (3); -1.3862943611198906 (3); -0.4054651081081643 (2); 0.0 (2); -2.197224577336219 (1) |
| real | A | - | c45 | 11 | classificador.ccp_alpha | 0 (10); 0.001 (1) |
| real | A | - | c45 | 11 | classificador.criterion | entropy (11) |
| real | A | - | c45 | 11 | classificador.max_depth | 5 (5); 8 (3); 3 (2); 12 (1) |
| real | A | - | c45 | 11 | classificador.min_samples_leaf | 1 (5); 5 (4); 10 (2) |
| real | A | - | c45 | 11 | limiar | 0.2 (5); 0.1 (2); 0.5 (2); 0.05 (1); 0.3 (1) |
| adasyn | C | auto | mlp | 11 | classificador.alpha | 0.0001 (5); 0.01 (5); 0.001 (1) |
| adasyn | C | auto | mlp | 11 | classificador.hidden_layer_sizes | [32] (6); [64] (3); [64, 32] (2) |
| adasyn | C | auto | mlp | 11 | gerador.n_neighbors | 3 (6); 5 (3); 7 (2) |
| adasyn | C | auto | mlp | 11 | gerador.sampling_strategy | 0.5 (6); auto (5) |
| adasyn | C | auto | mlp | 11 | limiar | 0.5 (6); 0.3 (2); 0.4 (2); 0.05 (1) |
| adasyn | C | auto | deepmlp | 11 | classificador.dropout | 0.4 (6); 0.2 (5) |
| adasyn | C | auto | deepmlp | 11 | classificador.hidden | [256, 128, 64] (6); [128, 64, 32] (5) |
| adasyn | C | auto | deepmlp | 11 | classificador.lr | 0.001 (10); 0.0001 (1) |
| adasyn | C | auto | deepmlp | 11 | classificador.weight_decay | 0 (6); 0.0001 (5) |
| adasyn | C | auto | deepmlp | 11 | gerador.n_neighbors | 5 (5); 3 (3); 7 (3) |
| adasyn | C | auto | deepmlp | 11 | gerador.sampling_strategy | 0.5 (6); auto (5) |
| adasyn | C | auto | deepmlp | 11 | limiar | 0.5 (4); 0.05 (3); 0.4 (2); 0.1 (1); 0.2 (1) |
| adasyn | C | auto | svm | 11 | classificador.C | 10 (5); 0.1 (2); 1 (2); 100 (2) |
| adasyn | C | auto | svm | 11 | classificador.gamma | 0.001 (5); 0.01 (3); n/a (kernel linear) (2); scale (1) |
| adasyn | C | auto | svm | 11 | classificador.kernel | rbf (9); linear (2) |
| adasyn | C | auto | svm | 11 | gerador.n_neighbors | 7 (6); 5 (3); 3 (2) |
| adasyn | C | auto | svm | 11 | gerador.sampling_strategy | 0.5 (7); auto (4) |
| adasyn | C | auto | svm | 11 | limiar | 0.0 (8); -0.8472978603872036 (2); -0.4054651081081643 (1) |
| adasyn | C | auto | c45 | 11 | classificador.ccp_alpha | 0 (8); 0.01 (3) |
| adasyn | C | auto | c45 | 11 | classificador.criterion | entropy (11) |
| adasyn | C | auto | c45 | 11 | classificador.max_depth | 8 (6); 12 (3); 5 (2) |
| adasyn | C | auto | c45 | 11 | classificador.min_samples_leaf | 1 (6); 10 (3); 20 (1); 5 (1) |
| adasyn | C | auto | c45 | 11 | gerador.n_neighbors | 7 (6); 3 (4); 5 (1) |
| adasyn | C | auto | c45 | 11 | gerador.sampling_strategy | 0.5 (7); auto (4) |
| adasyn | C | auto | c45 | 11 | limiar | 0.5 (7); 0.4 (3); 0.1 (1) |
| copula | B | 50% | mlp | 11 | classificador.alpha | 0.0001 (6); 0.01 (4); 0.001 (1) |
| copula | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64] (7); [32] (4) |
| copula | B | 50% | mlp | 11 | gerador.distribuicao | norm (8); truncnorm (3) |
| copula | B | 50% | mlp | 11 | limiar | 0.5 (6); 0.2 (2); 0.4 (2); 0.1 (1) |
| copula | B | 50% | deepmlp | 11 | classificador.dropout | 0.4 (7); 0.2 (4) |
| copula | B | 50% | deepmlp | 11 | classificador.hidden | [256, 128, 64] (6); [128, 64, 32] (5) |
| copula | B | 50% | deepmlp | 11 | classificador.lr | 0.001 (11) |
| copula | B | 50% | deepmlp | 11 | classificador.weight_decay | 0.0001 (7); 0 (4) |
| copula | B | 50% | deepmlp | 11 | gerador.distribuicao | norm (7); truncnorm (4) |
| copula | B | 50% | deepmlp | 11 | limiar | 0.3 (4); 0.05 (2); 0.4 (2); 0.5 (2); 0.2 (1) |
| copula | B | 50% | svm | 11 | classificador.C | 10 (4); 100 (4); 1 (2); 0.1 (1) |
| copula | B | 50% | svm | 11 | classificador.gamma | scale (6); 0.01 (2); n/a (kernel linear) (2); 0.001 (1) |
| copula | B | 50% | svm | 11 | classificador.kernel | rbf (9); linear (2) |
| copula | B | 50% | svm | 11 | gerador.distribuicao | norm (8); truncnorm (3) |
| copula | B | 50% | svm | 11 | limiar | 0.0 (9); -0.4054651081081643 (1); -0.8472978603872036 (1) |
| copula | B | 50% | c45 | 11 | classificador.ccp_alpha | 0 (8); 0.01 (2); 0.001 (1) |
| copula | B | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| copula | B | 50% | c45 | 11 | classificador.max_depth | None (4); 12 (3); 3 (3); 5 (1) |
| copula | B | 50% | c45 | 11 | classificador.min_samples_leaf | 1 (4); 10 (3); 20 (3); 5 (1) |
| copula | B | 50% | c45 | 11 | gerador.distribuicao | norm (7); truncnorm (4) |
| copula | B | 50% | c45 | 11 | limiar | 0.5 (10); 0.3 (1) |
| copula | B | real | mlp | 11 | classificador.alpha | 0.01 (5); 0.0001 (4); 0.001 (2) |
| copula | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (6); [64, 32] (3); [64] (2) |
| copula | B | real | mlp | 11 | gerador.distribuicao | norm (8); truncnorm (3) |
| copula | B | real | mlp | 11 | limiar | 0.4 (7); 0.5 (2); 0.2 (1); 0.3 (1) |
| copula | B | real | deepmlp | 11 | classificador.dropout | 0.2 (7); 0.4 (4) |
| copula | B | real | deepmlp | 11 | classificador.hidden | [128, 64, 32] (6); [256, 128, 64] (5) |
| copula | B | real | deepmlp | 11 | classificador.lr | 0.001 (10); 0.0001 (1) |
| copula | B | real | deepmlp | 11 | classificador.weight_decay | 0 (8); 0.0001 (3) |
| copula | B | real | deepmlp | 11 | gerador.distribuicao | norm (6); truncnorm (5) |
| copula | B | real | deepmlp | 11 | limiar | 0.5 (5); 0.2 (2); 0.3 (2); 0.05 (1); 0.4 (1) |
| copula | B | real | svm | 11 | classificador.C | 100 (4); 1 (3); 10 (3); 0.1 (1) |
| copula | B | real | svm | 11 | classificador.gamma | n/a (kernel linear) (4); scale (4); 0.001 (2); 0.01 (1) |
| copula | B | real | svm | 11 | classificador.kernel | rbf (7); linear (4) |
| copula | B | real | svm | 11 | gerador.distribuicao | truncnorm (6); norm (5) |
| copula | B | real | svm | 11 | limiar | -0.8472978603872036 (4); 0.0 (4); -0.4054651081081643 (3) |
| copula | B | real | c45 | 11 | classificador.ccp_alpha | 0 (9); 0.01 (2) |
| copula | B | real | c45 | 11 | classificador.criterion | entropy (11) |
| copula | B | real | c45 | 11 | classificador.max_depth | 3 (8); 5 (3) |
| copula | B | real | c45 | 11 | classificador.min_samples_leaf | 5 (4); 1 (3); 10 (2); 20 (2) |
| copula | B | real | c45 | 11 | gerador.distribuicao | truncnorm (7); norm (4) |
| copula | B | real | c45 | 11 | limiar | 0.5 (8); 0.2 (3) |
| copula | C | 50% | mlp | 11 | classificador.alpha | 0.001 (5); 0.0001 (3); 0.01 (3) |
| copula | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64] (5); [64, 32] (4); [32] (2) |
| copula | C | 50% | mlp | 11 | gerador.distribuicao | truncnorm (6); norm (5) |
| copula | C | 50% | mlp | 11 | limiar | 0.5 (4); 0.3 (2); 0.4 (2); 0.05 (1); 0.1 (1); 0.2 (1) |
| copula | C | 50% | deepmlp | 11 | classificador.dropout | 0.2 (8); 0.4 (3) |
| copula | C | 50% | deepmlp | 11 | classificador.hidden | [256, 128, 64] (7); [128, 64, 32] (4) |
| copula | C | 50% | deepmlp | 11 | classificador.lr | 0.001 (10); 0.0001 (1) |
| copula | C | 50% | deepmlp | 11 | classificador.weight_decay | 0.0001 (7); 0 (4) |
| copula | C | 50% | deepmlp | 11 | gerador.distribuicao | norm (6); truncnorm (5) |
| copula | C | 50% | deepmlp | 11 | limiar | 0.5 (4); 0.1 (3); 0.05 (2); 0.3 (2) |
| copula | C | 50% | svm | 11 | classificador.C | 100 (5); 0.1 (2); 1 (2); 10 (2) |
| copula | C | 50% | svm | 11 | classificador.gamma | 0.001 (5); scale (3); n/a (kernel linear) (2); 0.01 (1) |
| copula | C | 50% | svm | 11 | classificador.kernel | rbf (9); linear (2) |
| copula | C | 50% | svm | 11 | gerador.distribuicao | truncnorm (6); norm (5) |
| copula | C | 50% | svm | 11 | limiar | 0.0 (5); -0.4054651081081643 (3); -0.8472978603872036 (2); -1.3862943611198906 (1) |
| copula | C | 50% | c45 | 11 | classificador.ccp_alpha | 0 (9); 0.001 (2) |
| copula | C | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| copula | C | 50% | c45 | 11 | classificador.max_depth | None (4); 8 (3); 12 (2); 5 (2) |
| copula | C | 50% | c45 | 11 | classificador.min_samples_leaf | 10 (6); 1 (2); 20 (2); 5 (1) |
| copula | C | 50% | c45 | 11 | gerador.distribuicao | norm (7); truncnorm (4) |
| copula | C | 50% | c45 | 11 | limiar | 0.5 (9); 0.3 (1); 0.4 (1) |
| copula | C | real | mlp | 11 | classificador.alpha | 0.0001 (9); 0.001 (1); 0.01 (1) |
| copula | C | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64, 32] (5); [64] (1) |
| copula | C | real | mlp | 11 | gerador.distribuicao | norm (10); truncnorm (1) |
| copula | C | real | mlp | 11 | limiar | 0.2 (4); 0.4 (3); 0.3 (2); 0.5 (2) |
| copula | C | real | deepmlp | 11 | classificador.dropout | 0.2 (6); 0.4 (5) |
| copula | C | real | deepmlp | 11 | classificador.hidden | [256, 128, 64] (8); [128, 64, 32] (3) |
| copula | C | real | deepmlp | 11 | classificador.lr | 0.001 (10); 0.0001 (1) |
| copula | C | real | deepmlp | 11 | classificador.weight_decay | 0 (7); 0.0001 (4) |
| copula | C | real | deepmlp | 11 | gerador.distribuicao | truncnorm (6); norm (5) |
| copula | C | real | deepmlp | 11 | limiar | 0.2 (3); 0.3 (3); 0.1 (2); 0.5 (2); 0.05 (1) |
| copula | C | real | svm | 11 | classificador.C | 100 (5); 1 (4); 10 (2) |
| copula | C | real | svm | 11 | classificador.gamma | 0.01 (3); n/a (kernel linear) (3); scale (3); 0.001 (2) |
| copula | C | real | svm | 11 | classificador.kernel | rbf (8); linear (3) |
| copula | C | real | svm | 11 | gerador.distribuicao | norm (6); truncnorm (5) |
| copula | C | real | svm | 11 | limiar | -0.8472978603872036 (5); -0.4054651081081643 (2); 0.0 (2); -1.3862943611198906 (1); -2.197224577336219 (1) |
| copula | C | real | c45 | 11 | classificador.ccp_alpha | 0 (10); 0.001 (1) |
| copula | C | real | c45 | 11 | classificador.criterion | entropy (11) |
| copula | C | real | c45 | 11 | classificador.max_depth | 3 (4); 5 (4); None (2); 8 (1) |
| copula | C | real | c45 | 11 | classificador.min_samples_leaf | 1 (6); 10 (3); 5 (2) |
| copula | C | real | c45 | 11 | gerador.distribuicao | norm (6); truncnorm (5) |
| copula | C | real | c45 | 11 | limiar | 0.5 (6); 0.2 (2); 0.3 (2); 0.1 (1) |
| vae | B | 50% | mlp | 11 | classificador.alpha | 0.01 (6); 0.001 (3); 0.0001 (2) |
| vae | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [32] (9); [64, 32] (1); [64] (1) |
| vae | B | 50% | mlp | 11 | gerador.embedding_dim | 64 (7); 128 (4) |
| vae | B | 50% | mlp | 11 | limiar | 0.5 (9); 0.3 (1); 0.4 (1) |
| vae | B | 50% | deepmlp | 11 | classificador.dropout | 0.4 (6); 0.2 (5) |
| vae | B | 50% | deepmlp | 11 | classificador.hidden | [128, 64, 32] (11) |
| vae | B | 50% | deepmlp | 11 | classificador.lr | 0.001 (7); 0.0001 (4) |
| vae | B | 50% | deepmlp | 11 | classificador.weight_decay | 0.0001 (6); 0 (5) |
| vae | B | 50% | deepmlp | 11 | gerador.embedding_dim | 64 (7); 128 (4) |
| vae | B | 50% | deepmlp | 11 | limiar | 0.5 (11) |
| vae | B | 50% | svm | 11 | classificador.C | 0.1 (6); 1 (3); 10 (1); 100 (1) |
| vae | B | 50% | svm | 11 | classificador.gamma | n/a (kernel linear) (5); 0.001 (4); scale (2) |
| vae | B | 50% | svm | 11 | classificador.kernel | rbf (6); linear (5) |
| vae | B | 50% | svm | 11 | gerador.embedding_dim | 64 (8); 128 (3) |
| vae | B | 50% | svm | 11 | limiar | 0.0 (10); -0.4054651081081643 (1) |
| vae | B | 50% | c45 | 11 | classificador.ccp_alpha | 0 (11) |
| vae | B | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| vae | B | 50% | c45 | 11 | classificador.max_depth | 3 (11) |
| vae | B | 50% | c45 | 11 | classificador.min_samples_leaf | 1 (11) |
| vae | B | 50% | c45 | 11 | gerador.embedding_dim | 64 (9); 128 (2) |
| vae | B | 50% | c45 | 11 | limiar | 0.5 (11) |
| vae | B | real | mlp | 11 | classificador.alpha | 0.0001 (5); 0.01 (4); 0.001 (2) |
| vae | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (8); [64, 32] (2); [64] (1) |
| vae | B | real | mlp | 11 | gerador.embedding_dim | 64 (6); 128 (5) |
| vae | B | real | mlp | 11 | limiar | 0.5 (6); 0.4 (4); 0.3 (1) |
| vae | B | real | deepmlp | 11 | classificador.dropout | 0.4 (8); 0.2 (3) |
| vae | B | real | deepmlp | 11 | classificador.hidden | [128, 64, 32] (10); [256, 128, 64] (1) |
| vae | B | real | deepmlp | 11 | classificador.lr | 0.001 (7); 0.0001 (4) |
| vae | B | real | deepmlp | 11 | classificador.weight_decay | 0.0001 (6); 0 (5) |
| vae | B | real | deepmlp | 11 | gerador.embedding_dim | 64 (7); 128 (4) |
| vae | B | real | deepmlp | 11 | limiar | 0.5 (9); 0.3 (2) |
| vae | B | real | svm | 11 | classificador.C | 0.1 (6); 1 (4); 10 (1) |
| vae | B | real | svm | 11 | classificador.gamma | scale (6); 0.01 (3); 0.001 (2) |
| vae | B | real | svm | 11 | classificador.kernel | rbf (11) |
| vae | B | real | svm | 11 | gerador.embedding_dim | 128 (6); 64 (5) |
| vae | B | real | svm | 11 | limiar | 0.0 (5); -0.8472978603872036 (4); -0.4054651081081643 (2) |
| vae | B | real | c45 | 11 | classificador.ccp_alpha | 0 (11) |
| vae | B | real | c45 | 11 | classificador.criterion | entropy (11) |
| vae | B | real | c45 | 11 | classificador.max_depth | 3 (11) |
| vae | B | real | c45 | 11 | classificador.min_samples_leaf | 1 (11) |
| vae | B | real | c45 | 11 | gerador.embedding_dim | 64 (9); 128 (2) |
| vae | B | real | c45 | 11 | limiar | 0.5 (11) |
| vae | C | 50% | mlp | 11 | classificador.alpha | 0.0001 (4); 0.01 (4); 0.001 (3) |
| vae | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (7); [32] (3); [64] (1) |
| vae | C | 50% | mlp | 11 | gerador.embedding_dim | 128 (9); 64 (2) |
| vae | C | 50% | mlp | 11 | limiar | 0.5 (5); 0.3 (3); 0.1 (2); 0.05 (1) |
| vae | C | 50% | deepmlp | 11 | classificador.dropout | 0.4 (6); 0.2 (5) |
| vae | C | 50% | deepmlp | 11 | classificador.hidden | [256, 128, 64] (8); [128, 64, 32] (3) |
| vae | C | 50% | deepmlp | 11 | classificador.lr | 0.001 (6); 0.0001 (5) |
| vae | C | 50% | deepmlp | 11 | classificador.weight_decay | 0.0001 (8); 0 (3) |
| vae | C | 50% | deepmlp | 11 | gerador.embedding_dim | 64 (6); 128 (5) |
| vae | C | 50% | deepmlp | 11 | limiar | 0.1 (4); 0.5 (3); 0.05 (2); 0.2 (2) |
| vae | C | 50% | svm | 11 | classificador.C | 100 (5); 10 (4); 1 (2) |
| vae | C | 50% | svm | 11 | classificador.gamma | n/a (kernel linear) (5); 0.001 (3); scale (2); 0.01 (1) |
| vae | C | 50% | svm | 11 | classificador.kernel | rbf (6); linear (5) |
| vae | C | 50% | svm | 11 | gerador.embedding_dim | 128 (6); 64 (5) |
| vae | C | 50% | svm | 11 | limiar | 0.0 (5); -0.4054651081081643 (3); -0.8472978603872036 (2); -1.3862943611198906 (1) |
| vae | C | 50% | c45 | 11 | classificador.ccp_alpha | 0 (7); 0.01 (3); 0.001 (1) |
| vae | C | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| vae | C | 50% | c45 | 11 | classificador.max_depth | 8 (5); 5 (3); 3 (2); 12 (1) |
| vae | C | 50% | c45 | 11 | classificador.min_samples_leaf | 1 (6); 10 (2); 20 (2); 5 (1) |
| vae | C | 50% | c45 | 11 | gerador.embedding_dim | 64 (8); 128 (3) |
| vae | C | 50% | c45 | 11 | limiar | 0.5 (3); 0.05 (2); 0.1 (2); 0.2 (2); 0.3 (1); 0.4 (1) |
| vae | C | real | mlp | 11 | classificador.alpha | 0.0001 (6); 0.001 (3); 0.01 (2) |
| vae | C | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (6); [64, 32] (3); [64] (2) |
| vae | C | real | mlp | 11 | gerador.embedding_dim | 128 (7); 64 (4) |
| vae | C | real | mlp | 11 | limiar | 0.3 (4); 0.2 (2); 0.4 (2); 0.5 (2); 0.1 (1) |
| vae | C | real | deepmlp | 11 | classificador.dropout | 0.4 (7); 0.2 (4) |
| vae | C | real | deepmlp | 11 | classificador.hidden | [256, 128, 64] (8); [128, 64, 32] (3) |
| vae | C | real | deepmlp | 11 | classificador.lr | 0.001 (9); 0.0001 (2) |
| vae | C | real | deepmlp | 11 | classificador.weight_decay | 0.0001 (7); 0 (4) |
| vae | C | real | deepmlp | 11 | gerador.embedding_dim | 64 (6); 128 (5) |
| vae | C | real | deepmlp | 11 | limiar | 0.2 (3); 0.3 (3); 0.05 (2); 0.1 (1); 0.4 (1); 0.5 (1) |
| vae | C | real | svm | 11 | classificador.C | 10 (4); 100 (4); 1 (2); 0.1 (1) |
| vae | C | real | svm | 11 | classificador.gamma | n/a (kernel linear) (5); 0.01 (4); scale (2) |
| vae | C | real | svm | 11 | classificador.kernel | rbf (6); linear (5) |
| vae | C | real | svm | 11 | gerador.embedding_dim | 128 (6); 64 (5) |
| vae | C | real | svm | 11 | limiar | 0.0 (4); -0.4054651081081643 (3); -0.8472978603872036 (2); -1.3862943611198906 (1); -2.197224577336219 (1) |
| vae | C | real | c45 | 11 | classificador.ccp_alpha | 0 (9); 0.001 (2) |
| vae | C | real | c45 | 11 | classificador.criterion | entropy (11) |
| vae | C | real | c45 | 11 | classificador.max_depth | 3 (4); 5 (4); 8 (2); 12 (1) |
| vae | C | real | c45 | 11 | classificador.min_samples_leaf | 20 (4); 5 (4); 1 (2); 10 (1) |
| vae | C | real | c45 | 11 | gerador.embedding_dim | 64 (7); 128 (4) |
| vae | C | real | c45 | 11 | limiar | 0.3 (3); 0.05 (2); 0.1 (2); 0.4 (2); 0.2 (1); 0.5 (1) |
| gan | B | 50% | mlp | 11 | classificador.alpha | 0.001 (4); 0.01 (4); 0.0001 (3) |
| gan | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (7); [64] (3); [32] (1) |
| gan | B | 50% | mlp | 11 | gerador.discriminator_steps | 5 (8); 1 (3) |
| gan | B | 50% | mlp | 11 | limiar | 0.5 (6); 0.4 (4); 0.1 (1) |
| gan | B | 50% | deepmlp | 11 | classificador.dropout | 0.2 (8); 0.4 (3) |
| gan | B | 50% | deepmlp | 11 | classificador.hidden | [256, 128, 64] (6); [128, 64, 32] (5) |
| gan | B | 50% | deepmlp | 11 | classificador.lr | 0.001 (8); 0.0001 (3) |
| gan | B | 50% | deepmlp | 11 | classificador.weight_decay | 0 (6); 0.0001 (5) |
| gan | B | 50% | deepmlp | 11 | gerador.discriminator_steps | 1 (7); 5 (4) |
| gan | B | 50% | deepmlp | 11 | limiar | 0.5 (7); 0.3 (3); 0.05 (1) |
| gan | B | 50% | svm | 11 | classificador.C | 10 (4); 100 (3); 0.1 (2); 1 (2) |
| gan | B | 50% | svm | 11 | classificador.gamma | 0.001 (4); n/a (kernel linear) (3); 0.01 (2); scale (2) |
| gan | B | 50% | svm | 11 | classificador.kernel | rbf (8); linear (3) |
| gan | B | 50% | svm | 11 | gerador.discriminator_steps | 5 (7); 1 (4) |
| gan | B | 50% | svm | 11 | limiar | 0.0 (11) |
| gan | B | 50% | c45 | 11 | classificador.ccp_alpha | 0 (8); 0.01 (2); 0.001 (1) |
| gan | B | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| gan | B | 50% | c45 | 11 | classificador.max_depth | 12 (5); 8 (3); 3 (1); 5 (1); None (1) |
| gan | B | 50% | c45 | 11 | classificador.min_samples_leaf | 5 (6); 1 (2); 20 (2); 10 (1) |
| gan | B | 50% | c45 | 11 | gerador.discriminator_steps | 5 (10); 1 (1) |
| gan | B | 50% | c45 | 11 | limiar | 0.5 (4); 0.4 (3); 0.2 (2); 0.3 (2) |
| gan | B | real | mlp | 11 | classificador.alpha | 0.0001 (6); 0.01 (4); 0.001 (1) |
| gan | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (7); [64, 32] (2); [64] (2) |
| gan | B | real | mlp | 11 | gerador.discriminator_steps | 1 (8); 5 (3) |
| gan | B | real | mlp | 11 | limiar | 0.4 (4); 0.2 (2); 0.3 (2); 0.5 (2); 0.05 (1) |
| gan | B | real | deepmlp | 11 | classificador.dropout | 0.4 (6); 0.2 (5) |
| gan | B | real | deepmlp | 11 | classificador.hidden | [256, 128, 64] (9); [128, 64, 32] (2) |
| gan | B | real | deepmlp | 11 | classificador.lr | 0.001 (7); 0.0001 (4) |
| gan | B | real | deepmlp | 11 | classificador.weight_decay | 0 (6); 0.0001 (5) |
| gan | B | real | deepmlp | 11 | gerador.discriminator_steps | 1 (7); 5 (4) |
| gan | B | real | deepmlp | 11 | limiar | 0.3 (4); 0.5 (3); 0.2 (2); 0.05 (1); 0.1 (1) |
| gan | B | real | svm | 11 | classificador.C | 1 (4); 10 (3); 0.1 (2); 100 (2) |
| gan | B | real | svm | 11 | classificador.gamma | n/a (kernel linear) (5); 0.001 (3); scale (2); 0.01 (1) |
| gan | B | real | svm | 11 | classificador.kernel | rbf (6); linear (5) |
| gan | B | real | svm | 11 | gerador.discriminator_steps | 1 (9); 5 (2) |
| gan | B | real | svm | 11 | limiar | 0.0 (6); -0.4054651081081643 (3); -0.8472978603872036 (2) |
| gan | B | real | c45 | 11 | classificador.ccp_alpha | 0 (10); 0.01 (1) |
| gan | B | real | c45 | 11 | classificador.criterion | entropy (11) |
| gan | B | real | c45 | 11 | classificador.max_depth | 5 (8); 3 (2); 8 (1) |
| gan | B | real | c45 | 11 | classificador.min_samples_leaf | 1 (8); 10 (2); 5 (1) |
| gan | B | real | c45 | 11 | gerador.discriminator_steps | 1 (6); 5 (5) |
| gan | B | real | c45 | 11 | limiar | 0.5 (8); 0.1 (1); 0.3 (1); 0.4 (1) |
| gan | C | 50% | mlp | 11 | classificador.alpha | 0.001 (5); 0.0001 (4); 0.01 (2) |
| gan | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (4); [64] (4); [32] (3) |
| gan | C | 50% | mlp | 11 | gerador.discriminator_steps | 1 (8); 5 (3) |
| gan | C | 50% | mlp | 11 | limiar | 0.5 (6); 0.2 (2); 0.4 (2); 0.3 (1) |
| gan | C | 50% | deepmlp | 11 | classificador.dropout | 0.2 (6); 0.4 (5) |
| gan | C | 50% | deepmlp | 11 | classificador.hidden | [128, 64, 32] (6); [256, 128, 64] (5) |
| gan | C | 50% | deepmlp | 11 | classificador.lr | 0.001 (8); 0.0001 (3) |
| gan | C | 50% | deepmlp | 11 | classificador.weight_decay | 0.0001 (6); 0 (5) |
| gan | C | 50% | deepmlp | 11 | gerador.discriminator_steps | 1 (9); 5 (2) |
| gan | C | 50% | deepmlp | 11 | limiar | 0.5 (5); 0.05 (3); 0.1 (2); 0.4 (1) |
| gan | C | 50% | svm | 11 | classificador.C | 1 (3); 10 (3); 100 (3); 0.1 (2) |
| gan | C | 50% | svm | 11 | classificador.gamma | 0.001 (6); 0.01 (2); scale (2); n/a (kernel linear) (1) |
| gan | C | 50% | svm | 11 | classificador.kernel | rbf (10); linear (1) |
| gan | C | 50% | svm | 11 | gerador.discriminator_steps | 1 (8); 5 (3) |
| gan | C | 50% | svm | 11 | limiar | 0.0 (9); -0.8472978603872036 (1); -2.197224577336219 (1) |
| gan | C | 50% | c45 | 11 | classificador.ccp_alpha | 0 (10); 0.001 (1) |
| gan | C | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| gan | C | 50% | c45 | 11 | classificador.max_depth | 8 (5); 12 (3); 5 (2); 3 (1) |
| gan | C | 50% | c45 | 11 | classificador.min_samples_leaf | 1 (5); 20 (3); 5 (2); 10 (1) |
| gan | C | 50% | c45 | 11 | gerador.discriminator_steps | 1 (8); 5 (3) |
| gan | C | 50% | c45 | 11 | limiar | 0.5 (4); 0.1 (2); 0.2 (2); 0.3 (2); 0.4 (1) |
| gan | C | real | mlp | 11 | classificador.alpha | 0.0001 (9); 0.001 (1); 0.01 (1) |
| gan | C | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (6); [64, 32] (3); [64] (2) |
| gan | C | real | mlp | 11 | gerador.discriminator_steps | 1 (9); 5 (2) |
| gan | C | real | mlp | 11 | limiar | 0.2 (4); 0.3 (3); 0.4 (2); 0.05 (1); 0.5 (1) |
| gan | C | real | deepmlp | 11 | classificador.dropout | 0.4 (6); 0.2 (5) |
| gan | C | real | deepmlp | 11 | classificador.hidden | [256, 128, 64] (9); [128, 64, 32] (2) |
| gan | C | real | deepmlp | 11 | classificador.lr | 0.001 (8); 0.0001 (3) |
| gan | C | real | deepmlp | 11 | classificador.weight_decay | 0.0001 (9); 0 (2) |
| gan | C | real | deepmlp | 11 | gerador.discriminator_steps | 1 (9); 5 (2) |
| gan | C | real | deepmlp | 11 | limiar | 0.4 (3); 0.05 (2); 0.1 (2); 0.2 (2); 0.3 (2) |
| gan | C | real | svm | 11 | classificador.C | 100 (6); 1 (3); 10 (2) |
| gan | C | real | svm | 11 | classificador.gamma | n/a (kernel linear) (4); scale (3); 0.001 (2); 0.01 (2) |
| gan | C | real | svm | 11 | classificador.kernel | rbf (7); linear (4) |
| gan | C | real | svm | 11 | gerador.discriminator_steps | 1 (8); 5 (3) |
| gan | C | real | svm | 11 | limiar | -0.4054651081081643 (4); -0.8472978603872036 (3); 0.0 (3); -1.3862943611198906 (1) |
| gan | C | real | c45 | 11 | classificador.ccp_alpha | 0 (10); 0.01 (1) |
| gan | C | real | c45 | 11 | classificador.criterion | entropy (11) |
| gan | C | real | c45 | 11 | classificador.max_depth | 8 (6); 5 (3); 3 (1); None (1) |
| gan | C | real | c45 | 11 | classificador.min_samples_leaf | 1 (7); 5 (3); 10 (1) |
| gan | C | real | c45 | 11 | gerador.discriminator_steps | 1 (7); 5 (4) |
| gan | C | real | c45 | 11 | limiar | 0.1 (4); 0.3 (3); 0.4 (2); 0.5 (2) |
| privbayes | B | 50% | mlp | 11 | classificador.alpha | 0.0001 (6); 0.01 (4); 0.001 (1) |
| privbayes | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64] (7); [64, 32] (3); [32] (1) |
| privbayes | B | 50% | mlp | 11 | gerador.epsilon | 10 (7); inf (4) |
| privbayes | B | 50% | mlp | 11 | gerador.k | 1 (11) |
| privbayes | B | 50% | mlp | 11 | limiar | 0.5 (5); 0.4 (3); 0.1 (1); 0.2 (1); 0.3 (1) |
| privbayes | B | 50% | deepmlp | 11 | classificador.dropout | 0.4 (7); 0.2 (4) |
| privbayes | B | 50% | deepmlp | 11 | classificador.hidden | [128, 64, 32] (8); [256, 128, 64] (3) |
| privbayes | B | 50% | deepmlp | 11 | classificador.lr | 0.0001 (6); 0.001 (5) |
| privbayes | B | 50% | deepmlp | 11 | classificador.weight_decay | 0 (6); 0.0001 (5) |
| privbayes | B | 50% | deepmlp | 11 | gerador.epsilon | inf (5); 10 (4); 1 (2) |
| privbayes | B | 50% | deepmlp | 11 | gerador.k | 1 (11) |
| privbayes | B | 50% | deepmlp | 11 | limiar | 0.2 (4); 0.5 (4); 0.1 (2); 0.4 (1) |
| privbayes | B | 50% | svm | 11 | classificador.C | 100 (5); 10 (3); 1 (2); 0.1 (1) |
| privbayes | B | 50% | svm | 11 | classificador.gamma | 0.001 (4); 0.01 (4); n/a (kernel linear) (2); scale (1) |
| privbayes | B | 50% | svm | 11 | classificador.kernel | rbf (9); linear (2) |
| privbayes | B | 50% | svm | 11 | gerador.epsilon | inf (6); 10 (4); 1 (1) |
| privbayes | B | 50% | svm | 11 | gerador.k | 1 (11) |
| privbayes | B | 50% | svm | 11 | limiar | 0.0 (6); -0.8472978603872036 (3); -0.4054651081081643 (2) |
| privbayes | B | 50% | c45 | 11 | classificador.ccp_alpha | 0 (9); 0.01 (2) |
| privbayes | B | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| privbayes | B | 50% | c45 | 11 | classificador.max_depth | 3 (4); 8 (4); None (2); 12 (1) |
| privbayes | B | 50% | c45 | 11 | classificador.min_samples_leaf | 1 (7); 20 (2); 10 (1); 5 (1) |
| privbayes | B | 50% | c45 | 11 | gerador.epsilon | inf (7); 10 (4) |
| privbayes | B | 50% | c45 | 11 | gerador.k | 1 (11) |
| privbayes | B | 50% | c45 | 11 | limiar | 0.5 (7); 0.05 (1); 0.1 (1); 0.2 (1); 0.4 (1) |
| privbayes | B | real | mlp | 11 | classificador.alpha | 0.0001 (5); 0.01 (4); 0.001 (2) |
| privbayes | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64, 32] (3); [64] (3) |
| privbayes | B | real | mlp | 11 | gerador.epsilon | inf (7); 10 (3); 1 (1) |
| privbayes | B | real | mlp | 11 | gerador.k | 1 (11) |
| privbayes | B | real | mlp | 11 | limiar | 0.5 (4); 0.2 (3); 0.1 (2); 0.4 (2) |
| privbayes | B | real | deepmlp | 11 | classificador.dropout | 0.4 (7); 0.2 (4) |
| privbayes | B | real | deepmlp | 11 | classificador.hidden | [256, 128, 64] (6); [128, 64, 32] (5) |
| privbayes | B | real | deepmlp | 11 | classificador.lr | 0.001 (9); 0.0001 (2) |
| privbayes | B | real | deepmlp | 11 | classificador.weight_decay | 0.0001 (6); 0 (5) |
| privbayes | B | real | deepmlp | 11 | gerador.epsilon | 10 (5); inf (5); 1 (1) |
| privbayes | B | real | deepmlp | 11 | gerador.k | 1 (11) |
| privbayes | B | real | deepmlp | 11 | limiar | 0.1 (3); 0.3 (3); 0.2 (2); 0.5 (2); 0.05 (1) |
| privbayes | B | real | svm | 11 | classificador.C | 100 (5); 10 (3); 0.1 (2); 1 (1) |
| privbayes | B | real | svm | 11 | classificador.gamma | 0.001 (4); n/a (kernel linear) (3); scale (3); 0.01 (1) |
| privbayes | B | real | svm | 11 | classificador.kernel | rbf (8); linear (3) |
| privbayes | B | real | svm | 11 | gerador.epsilon | inf (5); 10 (4); 1 (2) |
| privbayes | B | real | svm | 11 | gerador.k | 1 (11) |
| privbayes | B | real | svm | 11 | limiar | -0.8472978603872036 (5); -0.4054651081081643 (3); 0.0 (3) |
| privbayes | B | real | c45 | 11 | classificador.ccp_alpha | 0 (9); 0.01 (2) |
| privbayes | B | real | c45 | 11 | classificador.criterion | entropy (11) |
| privbayes | B | real | c45 | 11 | classificador.max_depth | 3 (5); 5 (3); 8 (3) |
| privbayes | B | real | c45 | 11 | classificador.min_samples_leaf | 20 (7); 1 (3); 5 (1) |
| privbayes | B | real | c45 | 11 | gerador.epsilon | inf (7); 10 (3); 1 (1) |
| privbayes | B | real | c45 | 11 | gerador.k | 1 (11) |
| privbayes | B | real | c45 | 11 | limiar | 0.1 (4); 0.5 (4); 0.3 (2); 0.4 (1) |
| privbayes | C | 50% | mlp | 11 | classificador.alpha | 0.001 (4); 0.01 (4); 0.0001 (3) |
| privbayes | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64] (4); [64, 32] (2) |
| privbayes | C | 50% | mlp | 11 | gerador.epsilon | 1 (5); 10 (4); inf (2) |
| privbayes | C | 50% | mlp | 11 | gerador.k | 1 (11) |
| privbayes | C | 50% | mlp | 11 | limiar | 0.4 (4); 0.2 (3); 0.3 (2); 0.5 (2) |
| privbayes | C | 50% | deepmlp | 11 | classificador.dropout | 0.4 (6); 0.2 (5) |
| privbayes | C | 50% | deepmlp | 11 | classificador.hidden | [256, 128, 64] (8); [128, 64, 32] (3) |
| privbayes | C | 50% | deepmlp | 11 | classificador.lr | 0.001 (6); 0.0001 (5) |
| privbayes | C | 50% | deepmlp | 11 | classificador.weight_decay | 0.0001 (6); 0 (5) |
| privbayes | C | 50% | deepmlp | 11 | gerador.epsilon | 10 (4); inf (4); 1 (3) |
| privbayes | C | 50% | deepmlp | 11 | gerador.k | 1 (11) |
| privbayes | C | 50% | deepmlp | 11 | limiar | 0.05 (4); 0.1 (3); 0.2 (2); 0.3 (1); 0.5 (1) |
| privbayes | C | 50% | svm | 11 | classificador.C | 0.1 (4); 1 (3); 100 (3); 10 (1) |
| privbayes | C | 50% | svm | 11 | classificador.gamma | n/a (kernel linear) (4); 0.001 (3); 0.01 (3); scale (1) |
| privbayes | C | 50% | svm | 11 | classificador.kernel | rbf (7); linear (4) |
| privbayes | C | 50% | svm | 11 | gerador.epsilon | 1 (4); 10 (4); inf (3) |
| privbayes | C | 50% | svm | 11 | gerador.k | 1 (11) |
| privbayes | C | 50% | svm | 11 | limiar | -0.8472978603872036 (6); 0.0 (5) |
| privbayes | C | 50% | c45 | 11 | classificador.ccp_alpha | 0 (8); 0.001 (3) |
| privbayes | C | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| privbayes | C | 50% | c45 | 11 | classificador.max_depth | 12 (3); 8 (3); 3 (2); 5 (2); None (1) |
| privbayes | C | 50% | c45 | 11 | classificador.min_samples_leaf | 5 (5); 20 (3); 10 (2); 1 (1) |
| privbayes | C | 50% | c45 | 11 | gerador.epsilon | 10 (6); 1 (3); inf (2) |
| privbayes | C | 50% | c45 | 11 | gerador.k | 1 (11) |
| privbayes | C | 50% | c45 | 11 | limiar | 0.5 (4); 0.2 (3); 0.1 (2); 0.4 (2) |
| privbayes | C | real | mlp | 11 | classificador.alpha | 0.0001 (5); 0.01 (5); 0.001 (1) |
| privbayes | C | real | mlp | 11 | classificador.hidden_layer_sizes | [64] (5); [32] (4); [64, 32] (2) |
| privbayes | C | real | mlp | 11 | gerador.epsilon | 1 (5); 10 (4); inf (2) |
| privbayes | C | real | mlp | 11 | gerador.k | 1 (11) |
| privbayes | C | real | mlp | 11 | limiar | 0.2 (4); 0.1 (3); 0.5 (2); 0.3 (1); 0.4 (1) |
| privbayes | C | real | deepmlp | 11 | classificador.dropout | 0.2 (6); 0.4 (5) |
| privbayes | C | real | deepmlp | 11 | classificador.hidden | [128, 64, 32] (6); [256, 128, 64] (5) |
| privbayes | C | real | deepmlp | 11 | classificador.lr | 0.001 (6); 0.0001 (5) |
| privbayes | C | real | deepmlp | 11 | classificador.weight_decay | 0 (7); 0.0001 (4) |
| privbayes | C | real | deepmlp | 11 | gerador.epsilon | inf (5); 10 (4); 1 (2) |
| privbayes | C | real | deepmlp | 11 | gerador.k | 1 (11) |
| privbayes | C | real | deepmlp | 11 | limiar | 0.05 (3); 0.1 (3); 0.2 (2); 0.3 (2); 0.4 (1) |
| privbayes | C | real | svm | 11 | classificador.C | 100 (5); 1 (3); 10 (3) |
| privbayes | C | real | svm | 11 | classificador.gamma | n/a (kernel linear) (4); scale (4); 0.01 (2); 0.001 (1) |
| privbayes | C | real | svm | 11 | classificador.kernel | rbf (7); linear (4) |
| privbayes | C | real | svm | 11 | gerador.epsilon | 10 (5); 1 (3); inf (3) |
| privbayes | C | real | svm | 11 | gerador.k | 1 (11) |
| privbayes | C | real | svm | 11 | limiar | 0.0 (4); -0.4054651081081643 (3); -0.8472978603872036 (3); -1.3862943611198906 (1) |
| privbayes | C | real | c45 | 11 | classificador.ccp_alpha | 0 (11) |
| privbayes | C | real | c45 | 11 | classificador.criterion | entropy (11) |
| privbayes | C | real | c45 | 11 | classificador.max_depth | 8 (4); 12 (3); 3 (2); 5 (2) |
| privbayes | C | real | c45 | 11 | classificador.min_samples_leaf | 1 (7); 20 (2); 10 (1); 5 (1) |
| privbayes | C | real | c45 | 11 | gerador.epsilon | 1 (4); inf (4); 10 (3) |
| privbayes | C | real | c45 | 11 | gerador.k | 1 (11) |
| privbayes | C | real | c45 | 11 | limiar | 0.5 (5); 0.1 (3); 0.2 (2); 0.4 (1) |
| great | B | 50% | mlp | 11 | classificador.alpha | 0.0001 (6); 0.001 (3); 0.01 (2) |
| great | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [32] (4); [64] (4); [64, 32] (3) |
| great | B | 50% | mlp | 11 | gerador.amostrador | virgula (11) |
| great | B | 50% | mlp | 11 | gerador.float_precision | 2 (11) |
| great | B | 50% | mlp | 11 | gerador.max_length | 700 (11) |
| great | B | 50% | mlp | 11 | gerador.temperatura | 1.0 (11) |
| great | B | 50% | mlp | 11 | limiar | 0.5 (7); 0.2 (2); 0.3 (2) |
| great | B | 50% | deepmlp | 11 | classificador.dropout | 0.2 (6); 0.4 (5) |
| great | B | 50% | deepmlp | 11 | classificador.hidden | [128, 64, 32] (7); [256, 128, 64] (4) |
| great | B | 50% | deepmlp | 11 | classificador.lr | 0.001 (6); 0.0001 (5) |
| great | B | 50% | deepmlp | 11 | classificador.weight_decay | 0.0001 (6); 0 (5) |
| great | B | 50% | deepmlp | 11 | gerador.amostrador | virgula (11) |
| great | B | 50% | deepmlp | 11 | gerador.float_precision | 2 (11) |
| great | B | 50% | deepmlp | 11 | gerador.max_length | 700 (11) |
| great | B | 50% | deepmlp | 11 | gerador.temperatura | 1.0 (11) |
| great | B | 50% | deepmlp | 11 | limiar | 0.1 (3); 0.4 (3); 0.2 (2); 0.5 (2); 0.3 (1) |
| great | B | 50% | svm | 11 | classificador.C | 100 (4); 0.1 (3); 10 (3); 1 (1) |
| great | B | 50% | svm | 11 | classificador.gamma | 0.001 (5); n/a (kernel linear) (4); scale (2) |
| great | B | 50% | svm | 11 | classificador.kernel | rbf (7); linear (4) |
| great | B | 50% | svm | 11 | gerador.amostrador | virgula (11) |
| great | B | 50% | svm | 11 | gerador.float_precision | 2 (11) |
| great | B | 50% | svm | 11 | gerador.max_length | 700 (11) |
| great | B | 50% | svm | 11 | gerador.temperatura | 1.0 (11) |
| great | B | 50% | svm | 11 | limiar | 0.0 (5); -0.4054651081081643 (4); -0.8472978603872036 (2) |
| great | B | 50% | c45 | 11 | classificador.ccp_alpha | 0 (8); 0.01 (2); 0.001 (1) |
| great | B | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| great | B | 50% | c45 | 11 | classificador.max_depth | 12 (4); 5 (4); 8 (2); 3 (1) |
| great | B | 50% | c45 | 11 | classificador.min_samples_leaf | 20 (4); 1 (3); 10 (2); 5 (2) |
| great | B | 50% | c45 | 11 | gerador.amostrador | virgula (11) |
| great | B | 50% | c45 | 11 | gerador.float_precision | 2 (11) |
| great | B | 50% | c45 | 11 | gerador.max_length | 700 (11) |
| great | B | 50% | c45 | 11 | gerador.temperatura | 1.0 (11) |
| great | B | 50% | c45 | 11 | limiar | 0.4 (4); 0.5 (4); 0.2 (2); 0.05 (1) |
| great | B | real | mlp | 11 | classificador.alpha | 0.0001 (5); 0.001 (3); 0.01 (3) |
| great | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64, 32] (4); [64] (2) |
| great | B | real | mlp | 11 | gerador.amostrador | virgula (11) |
| great | B | real | mlp | 11 | gerador.float_precision | 2 (11) |
| great | B | real | mlp | 11 | gerador.max_length | 700 (11) |
| great | B | real | mlp | 11 | gerador.temperatura | 1.0 (11) |
| great | B | real | mlp | 11 | limiar | 0.4 (5); 0.3 (2); 0.5 (2); 0.1 (1); 0.2 (1) |
| great | B | real | deepmlp | 11 | classificador.dropout | 0.4 (8); 0.2 (3) |
| great | B | real | deepmlp | 11 | classificador.hidden | [256, 128, 64] (6); [128, 64, 32] (5) |
| great | B | real | deepmlp | 11 | classificador.lr | 0.001 (9); 0.0001 (2) |
| great | B | real | deepmlp | 11 | classificador.weight_decay | 0 (6); 0.0001 (5) |
| great | B | real | deepmlp | 11 | gerador.amostrador | virgula (11) |
| great | B | real | deepmlp | 11 | gerador.float_precision | 2 (11) |
| great | B | real | deepmlp | 11 | gerador.max_length | 700 (11) |
| great | B | real | deepmlp | 11 | gerador.temperatura | 1.0 (11) |
| great | B | real | deepmlp | 11 | limiar | 0.2 (6); 0.1 (3); 0.05 (1); 0.4 (1) |
| great | B | real | svm | 11 | classificador.C | 10 (5); 1 (4); 0.1 (1); 100 (1) |
| great | B | real | svm | 11 | classificador.gamma | n/a (kernel linear) (9); 0.001 (2) |
| great | B | real | svm | 11 | classificador.kernel | linear (9); rbf (2) |
| great | B | real | svm | 11 | gerador.amostrador | virgula (11) |
| great | B | real | svm | 11 | gerador.float_precision | 2 (11) |
| great | B | real | svm | 11 | gerador.max_length | 700 (11) |
| great | B | real | svm | 11 | gerador.temperatura | 1.0 (11) |
| great | B | real | svm | 11 | limiar | -0.8472978603872036 (3); -2.197224577336219 (3); 0.0 (3); -1.3862943611198906 (1); -2.9444389791664403 (1) |
| great | B | real | c45 | 11 | classificador.ccp_alpha | 0 (10); 0.01 (1) |
| great | B | real | c45 | 11 | classificador.criterion | entropy (11) |
| great | B | real | c45 | 11 | classificador.max_depth | 5 (9); 3 (1); 8 (1) |
| great | B | real | c45 | 11 | classificador.min_samples_leaf | 20 (9); 5 (2) |
| great | B | real | c45 | 11 | gerador.amostrador | virgula (11) |
| great | B | real | c45 | 11 | gerador.float_precision | 2 (11) |
| great | B | real | c45 | 11 | gerador.max_length | 700 (11) |
| great | B | real | c45 | 11 | gerador.temperatura | 1.0 (11) |
| great | B | real | c45 | 11 | limiar | 0.05 (4); 0.1 (3); 0.3 (2); 0.2 (1); 0.5 (1) |
| great | C | 50% | mlp | 11 | classificador.alpha | 0.0001 (4); 0.01 (4); 0.001 (3) |
| great | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (5); [32] (4); [64] (2) |
| great | C | 50% | mlp | 11 | gerador.amostrador | virgula (11) |
| great | C | 50% | mlp | 11 | gerador.float_precision | 2 (11) |
| great | C | 50% | mlp | 11 | gerador.max_length | 700 (11) |
| great | C | 50% | mlp | 11 | gerador.temperatura | 1.0 (11) |
| great | C | 50% | mlp | 11 | limiar | 0.3 (3); 0.5 (3); 0.4 (2); 0.05 (1); 0.1 (1); 0.2 (1) |
| great | C | 50% | deepmlp | 11 | classificador.dropout | 0.4 (6); 0.2 (5) |
| great | C | 50% | deepmlp | 11 | classificador.hidden | [128, 64, 32] (7); [256, 128, 64] (4) |
| great | C | 50% | deepmlp | 11 | classificador.lr | 0.0001 (6); 0.001 (5) |
| great | C | 50% | deepmlp | 11 | classificador.weight_decay | 0 (6); 0.0001 (5) |
| great | C | 50% | deepmlp | 11 | gerador.amostrador | virgula (11) |
| great | C | 50% | deepmlp | 11 | gerador.float_precision | 2 (11) |
| great | C | 50% | deepmlp | 11 | gerador.max_length | 700 (11) |
| great | C | 50% | deepmlp | 11 | gerador.temperatura | 1.0 (11) |
| great | C | 50% | deepmlp | 11 | limiar | 0.1 (4); 0.5 (3); 0.4 (2); 0.05 (1); 0.3 (1) |
| great | C | 50% | svm | 11 | classificador.C | 0.1 (3); 1 (3); 100 (3); 10 (2) |
| great | C | 50% | svm | 11 | classificador.gamma | n/a (kernel linear) (6); 0.001 (3); 0.01 (1); scale (1) |
| great | C | 50% | svm | 11 | classificador.kernel | linear (6); rbf (5) |
| great | C | 50% | svm | 11 | gerador.amostrador | virgula (11) |
| great | C | 50% | svm | 11 | gerador.float_precision | 2 (11) |
| great | C | 50% | svm | 11 | gerador.max_length | 700 (11) |
| great | C | 50% | svm | 11 | gerador.temperatura | 1.0 (11) |
| great | C | 50% | svm | 11 | limiar | 0.0 (6); -0.4054651081081643 (2); -1.3862943611198906 (2); -0.8472978603872036 (1) |
| great | C | 50% | c45 | 11 | classificador.ccp_alpha | 0 (7); 0.001 (2); 0.01 (2) |
| great | C | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| great | C | 50% | c45 | 11 | classificador.max_depth | 12 (4); 5 (2); 8 (2); None (2); 3 (1) |
| great | C | 50% | c45 | 11 | classificador.min_samples_leaf | 1 (5); 10 (3); 20 (2); 5 (1) |
| great | C | 50% | c45 | 11 | gerador.amostrador | virgula (11) |
| great | C | 50% | c45 | 11 | gerador.float_precision | 2 (11) |
| great | C | 50% | c45 | 11 | gerador.max_length | 700 (11) |
| great | C | 50% | c45 | 11 | gerador.temperatura | 1.0 (11) |
| great | C | 50% | c45 | 11 | limiar | 0.5 (7); 0.05 (2); 0.4 (2) |
| great | C | real | mlp | 11 | classificador.alpha | 0.0001 (5); 0.001 (5); 0.01 (1) |
| great | C | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (6); [64, 32] (3); [64] (2) |
| great | C | real | mlp | 11 | gerador.amostrador | virgula (11) |
| great | C | real | mlp | 11 | gerador.float_precision | 2 (11) |
| great | C | real | mlp | 11 | gerador.max_length | 700 (11) |
| great | C | real | mlp | 11 | gerador.temperatura | 1.0 (11) |
| great | C | real | mlp | 11 | limiar | 0.4 (5); 0.2 (4); 0.1 (2) |
| great | C | real | deepmlp | 11 | classificador.dropout | 0.4 (7); 0.2 (4) |
| great | C | real | deepmlp | 11 | classificador.hidden | [256, 128, 64] (8); [128, 64, 32] (3) |
| great | C | real | deepmlp | 11 | classificador.lr | 0.001 (10); 0.0001 (1) |
| great | C | real | deepmlp | 11 | classificador.weight_decay | 0 (6); 0.0001 (5) |
| great | C | real | deepmlp | 11 | gerador.amostrador | virgula (11) |
| great | C | real | deepmlp | 11 | gerador.float_precision | 2 (11) |
| great | C | real | deepmlp | 11 | gerador.max_length | 700 (11) |
| great | C | real | deepmlp | 11 | gerador.temperatura | 1.0 (11) |
| great | C | real | deepmlp | 11 | limiar | 0.1 (5); 0.2 (3); 0.3 (2); 0.05 (1) |
| great | C | real | svm | 11 | classificador.C | 10 (5); 100 (4); 0.1 (1); 1 (1) |
| great | C | real | svm | 11 | classificador.gamma | n/a (kernel linear) (8); scale (2); 0.01 (1) |
| great | C | real | svm | 11 | classificador.kernel | linear (8); rbf (3) |
| great | C | real | svm | 11 | gerador.amostrador | virgula (11) |
| great | C | real | svm | 11 | gerador.float_precision | 2 (11) |
| great | C | real | svm | 11 | gerador.max_length | 700 (11) |
| great | C | real | svm | 11 | gerador.temperatura | 1.0 (11) |
| great | C | real | svm | 11 | limiar | -0.4054651081081643 (4); -0.8472978603872036 (3); 0.0 (3); -2.197224577336219 (1) |
| great | C | real | c45 | 11 | classificador.ccp_alpha | 0 (9); 0.001 (1); 0.01 (1) |
| great | C | real | c45 | 11 | classificador.criterion | entropy (11) |
| great | C | real | c45 | 11 | classificador.max_depth | 3 (4); 5 (3); 8 (3); 12 (1) |
| great | C | real | c45 | 11 | classificador.min_samples_leaf | 1 (7); 10 (2); 20 (1); 5 (1) |
| great | C | real | c45 | 11 | gerador.amostrador | virgula (11) |
| great | C | real | c45 | 11 | gerador.float_precision | 2 (11) |
| great | C | real | c45 | 11 | gerador.max_length | 700 (11) |
| great | C | real | c45 | 11 | gerador.temperatura | 1.0 (11) |
| great | C | real | c45 | 11 | limiar | 0.5 (6); 0.2 (3); 0.05 (1); 0.1 (1) |

## Seleção secundária (limiar 0,5)

| metodo | cenario | prevalencia | modelo | n_particoes | parametro | frequência por valor (nº de partições) |
|---|---|---|---|---|---|---|
| real | A | - | mlp | 11 | classificador.alpha | 0.0001 (5); 0.001 (3); 0.01 (3) |
| real | A | - | mlp | 11 | classificador.hidden_layer_sizes | [64] (6); [64, 32] (3); [32] (2) |
| real | A | - | mlp | 11 | limiar | 0.5 (11) |
| real | A | - | deepmlp | 11 | classificador.dropout | 0.4 (8); 0.2 (3) |
| real | A | - | deepmlp | 11 | classificador.hidden | [256, 128, 64] (9); [128, 64, 32] (2) |
| real | A | - | deepmlp | 11 | classificador.lr | 0.001 (7); 0.0001 (4) |
| real | A | - | deepmlp | 11 | classificador.weight_decay | 0 (6); 0.0001 (5) |
| real | A | - | deepmlp | 11 | limiar | 0.5 (11) |
| real | A | - | svm | 11 | classificador.C | 10 (5); 100 (4); 0.1 (2) |
| real | A | - | svm | 11 | classificador.gamma | n/a (kernel linear) (7); scale (3); 0.001 (1) |
| real | A | - | svm | 11 | classificador.kernel | linear (7); rbf (4) |
| real | A | - | svm | 11 | limiar | 0.0 (11) |
| real | A | - | c45 | 11 | classificador.ccp_alpha | 0 (9); 0.01 (2) |
| real | A | - | c45 | 11 | classificador.criterion | entropy (11) |
| real | A | - | c45 | 11 | classificador.max_depth | 5 (5); 8 (4); 3 (2) |
| real | A | - | c45 | 11 | classificador.min_samples_leaf | 1 (5); 5 (3); 20 (2); 10 (1) |
| real | A | - | c45 | 11 | limiar | 0.5 (11) |
| adasyn | C | auto | mlp | 11 | classificador.alpha | 0.01 (8); 0.0001 (2); 0.001 (1) |
| adasyn | C | auto | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64, 32] (4); [64] (2) |
| adasyn | C | auto | mlp | 11 | gerador.n_neighbors | 3 (5); 7 (5); 5 (1) |
| adasyn | C | auto | mlp | 11 | gerador.sampling_strategy | 0.5 (7); auto (4) |
| adasyn | C | auto | mlp | 11 | limiar | 0.5 (11) |
| adasyn | C | auto | deepmlp | 11 | classificador.dropout | 0.4 (6); 0.2 (5) |
| adasyn | C | auto | deepmlp | 11 | classificador.hidden | [128, 64, 32] (7); [256, 128, 64] (4) |
| adasyn | C | auto | deepmlp | 11 | classificador.lr | 0.001 (9); 0.0001 (2) |
| adasyn | C | auto | deepmlp | 11 | classificador.weight_decay | 0.0001 (6); 0 (5) |
| adasyn | C | auto | deepmlp | 11 | gerador.n_neighbors | 7 (7); 5 (3); 3 (1) |
| adasyn | C | auto | deepmlp | 11 | gerador.sampling_strategy | auto (7); 0.5 (4) |
| adasyn | C | auto | deepmlp | 11 | limiar | 0.5 (11) |
| adasyn | C | auto | svm | 11 | classificador.C | 10 (5); 1 (3); 0.1 (2); 100 (1) |
| adasyn | C | auto | svm | 11 | classificador.gamma | 0.01 (4); 0.001 (3); n/a (kernel linear) (2); scale (2) |
| adasyn | C | auto | svm | 11 | classificador.kernel | rbf (9); linear (2) |
| adasyn | C | auto | svm | 11 | gerador.n_neighbors | 7 (5); 3 (3); 5 (3) |
| adasyn | C | auto | svm | 11 | gerador.sampling_strategy | 0.5 (7); auto (4) |
| adasyn | C | auto | svm | 11 | limiar | 0.0 (11) |
| adasyn | C | auto | c45 | 11 | classificador.ccp_alpha | 0 (7); 0.01 (4) |
| adasyn | C | auto | c45 | 11 | classificador.criterion | entropy (11) |
| adasyn | C | auto | c45 | 11 | classificador.max_depth | 8 (6); 12 (3); 5 (2) |
| adasyn | C | auto | c45 | 11 | classificador.min_samples_leaf | 1 (6); 10 (4); 20 (1) |
| adasyn | C | auto | c45 | 11 | gerador.n_neighbors | 7 (7); 3 (3); 5 (1) |
| adasyn | C | auto | c45 | 11 | gerador.sampling_strategy | 0.5 (6); auto (5) |
| adasyn | C | auto | c45 | 11 | limiar | 0.5 (11) |
| copula | B | 50% | mlp | 11 | classificador.alpha | 0.001 (4); 0.01 (4); 0.0001 (3) |
| copula | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64] (5); [32] (4); [64, 32] (2) |
| copula | B | 50% | mlp | 11 | gerador.distribuicao | norm (8); truncnorm (3) |
| copula | B | 50% | mlp | 11 | limiar | 0.5 (11) |
| copula | B | 50% | deepmlp | 11 | classificador.dropout | 0.2 (6); 0.4 (5) |
| copula | B | 50% | deepmlp | 11 | classificador.hidden | [256, 128, 64] (8); [128, 64, 32] (3) |
| copula | B | 50% | deepmlp | 11 | classificador.lr | 0.001 (8); 0.0001 (3) |
| copula | B | 50% | deepmlp | 11 | classificador.weight_decay | 0.0001 (7); 0 (4) |
| copula | B | 50% | deepmlp | 11 | gerador.distribuicao | norm (9); truncnorm (2) |
| copula | B | 50% | deepmlp | 11 | limiar | 0.5 (11) |
| copula | B | 50% | svm | 11 | classificador.C | 100 (4); 10 (3); 0.1 (2); 1 (2) |
| copula | B | 50% | svm | 11 | classificador.gamma | scale (6); 0.01 (2); n/a (kernel linear) (2); 0.001 (1) |
| copula | B | 50% | svm | 11 | classificador.kernel | rbf (9); linear (2) |
| copula | B | 50% | svm | 11 | gerador.distribuicao | norm (9); truncnorm (2) |
| copula | B | 50% | svm | 11 | limiar | 0.0 (11) |
| copula | B | 50% | c45 | 11 | classificador.ccp_alpha | 0 (8); 0.01 (2); 0.001 (1) |
| copula | B | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| copula | B | 50% | c45 | 11 | classificador.max_depth | None (4); 12 (3); 3 (3); 5 (1) |
| copula | B | 50% | c45 | 11 | classificador.min_samples_leaf | 1 (4); 10 (4); 20 (3) |
| copula | B | 50% | c45 | 11 | gerador.distribuicao | norm (7); truncnorm (4) |
| copula | B | 50% | c45 | 11 | limiar | 0.5 (11) |
| copula | B | real | mlp | 11 | classificador.alpha | 0.01 (5); 0.0001 (4); 0.001 (2) |
| copula | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (7); [64, 32] (3); [64] (1) |
| copula | B | real | mlp | 11 | gerador.distribuicao | norm (8); truncnorm (3) |
| copula | B | real | mlp | 11 | limiar | 0.5 (11) |
| copula | B | real | deepmlp | 11 | classificador.dropout | 0.2 (7); 0.4 (4) |
| copula | B | real | deepmlp | 11 | classificador.hidden | [128, 64, 32] (6); [256, 128, 64] (5) |
| copula | B | real | deepmlp | 11 | classificador.lr | 0.001 (10); 0.0001 (1) |
| copula | B | real | deepmlp | 11 | classificador.weight_decay | 0 (8); 0.0001 (3) |
| copula | B | real | deepmlp | 11 | gerador.distribuicao | truncnorm (6); norm (5) |
| copula | B | real | deepmlp | 11 | limiar | 0.5 (11) |
| copula | B | real | svm | 11 | classificador.C | 10 (6); 1 (3); 100 (2) |
| copula | B | real | svm | 11 | classificador.gamma | n/a (kernel linear) (7); 0.001 (2); scale (2) |
| copula | B | real | svm | 11 | classificador.kernel | linear (7); rbf (4) |
| copula | B | real | svm | 11 | gerador.distribuicao | norm (6); truncnorm (5) |
| copula | B | real | svm | 11 | limiar | 0.0 (11) |
| copula | B | real | c45 | 11 | classificador.ccp_alpha | 0 (10); 0.01 (1) |
| copula | B | real | c45 | 11 | classificador.criterion | entropy (11) |
| copula | B | real | c45 | 11 | classificador.max_depth | 3 (8); 8 (3) |
| copula | B | real | c45 | 11 | classificador.min_samples_leaf | 1 (5); 5 (4); 10 (2) |
| copula | B | real | c45 | 11 | gerador.distribuicao | truncnorm (7); norm (4) |
| copula | B | real | c45 | 11 | limiar | 0.5 (11) |
| copula | C | 50% | mlp | 11 | classificador.alpha | 0.01 (6); 0.001 (3); 0.0001 (2) |
| copula | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (5); [32] (3); [64] (3) |
| copula | C | 50% | mlp | 11 | gerador.distribuicao | truncnorm (6); norm (5) |
| copula | C | 50% | mlp | 11 | limiar | 0.5 (11) |
| copula | C | 50% | deepmlp | 11 | classificador.dropout | 0.2 (7); 0.4 (4) |
| copula | C | 50% | deepmlp | 11 | classificador.hidden | [256, 128, 64] (7); [128, 64, 32] (4) |
| copula | C | 50% | deepmlp | 11 | classificador.lr | 0.001 (8); 0.0001 (3) |
| copula | C | 50% | deepmlp | 11 | classificador.weight_decay | 0.0001 (7); 0 (4) |
| copula | C | 50% | deepmlp | 11 | gerador.distribuicao | truncnorm (6); norm (5) |
| copula | C | 50% | deepmlp | 11 | limiar | 0.5 (11) |
| copula | C | 50% | svm | 11 | classificador.C | 100 (4); 10 (3); 0.1 (2); 1 (2) |
| copula | C | 50% | svm | 11 | classificador.gamma | 0.001 (4); scale (4); n/a (kernel linear) (3) |
| copula | C | 50% | svm | 11 | classificador.kernel | rbf (8); linear (3) |
| copula | C | 50% | svm | 11 | gerador.distribuicao | truncnorm (6); norm (5) |
| copula | C | 50% | svm | 11 | limiar | 0.0 (11) |
| copula | C | 50% | c45 | 11 | classificador.ccp_alpha | 0 (8); 0.001 (3) |
| copula | C | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| copula | C | 50% | c45 | 11 | classificador.max_depth | None (5); 12 (2); 5 (2); 3 (1); 8 (1) |
| copula | C | 50% | c45 | 11 | classificador.min_samples_leaf | 10 (6); 20 (2); 5 (2); 1 (1) |
| copula | C | 50% | c45 | 11 | gerador.distribuicao | norm (6); truncnorm (5) |
| copula | C | 50% | c45 | 11 | limiar | 0.5 (11) |
| copula | C | real | mlp | 11 | classificador.alpha | 0.0001 (8); 0.001 (3) |
| copula | C | real | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (4); [64] (4); [32] (3) |
| copula | C | real | mlp | 11 | gerador.distribuicao | norm (6); truncnorm (5) |
| copula | C | real | mlp | 11 | limiar | 0.5 (11) |
| copula | C | real | deepmlp | 11 | classificador.dropout | 0.4 (10); 0.2 (1) |
| copula | C | real | deepmlp | 11 | classificador.hidden | [128, 64, 32] (6); [256, 128, 64] (5) |
| copula | C | real | deepmlp | 11 | classificador.lr | 0.001 (11) |
| copula | C | real | deepmlp | 11 | classificador.weight_decay | 0.0001 (7); 0 (4) |
| copula | C | real | deepmlp | 11 | gerador.distribuicao | truncnorm (6); norm (5) |
| copula | C | real | deepmlp | 11 | limiar | 0.5 (11) |
| copula | C | real | svm | 11 | classificador.C | 100 (6); 1 (3); 10 (2) |
| copula | C | real | svm | 11 | classificador.gamma | n/a (kernel linear) (5); scale (3); 0.01 (2); 0.001 (1) |
| copula | C | real | svm | 11 | classificador.kernel | rbf (6); linear (5) |
| copula | C | real | svm | 11 | gerador.distribuicao | truncnorm (6); norm (5) |
| copula | C | real | svm | 11 | limiar | 0.0 (11) |
| copula | C | real | c45 | 11 | classificador.ccp_alpha | 0 (10); 0.001 (1) |
| copula | C | real | c45 | 11 | classificador.criterion | entropy (11) |
| copula | C | real | c45 | 11 | classificador.max_depth | 12 (4); 5 (4); None (2); 3 (1) |
| copula | C | real | c45 | 11 | classificador.min_samples_leaf | 1 (6); 5 (3); 10 (2) |
| copula | C | real | c45 | 11 | gerador.distribuicao | norm (7); truncnorm (4) |
| copula | C | real | c45 | 11 | limiar | 0.5 (11) |
| vae | B | 50% | mlp | 11 | classificador.alpha | 0.01 (6); 0.001 (3); 0.0001 (2) |
| vae | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [32] (8); [64, 32] (2); [64] (1) |
| vae | B | 50% | mlp | 11 | gerador.embedding_dim | 64 (8); 128 (3) |
| vae | B | 50% | mlp | 11 | limiar | 0.5 (11) |
| vae | B | 50% | deepmlp | 11 | classificador.dropout | 0.4 (6); 0.2 (5) |
| vae | B | 50% | deepmlp | 11 | classificador.hidden | [128, 64, 32] (11) |
| vae | B | 50% | deepmlp | 11 | classificador.lr | 0.001 (7); 0.0001 (4) |
| vae | B | 50% | deepmlp | 11 | classificador.weight_decay | 0.0001 (6); 0 (5) |
| vae | B | 50% | deepmlp | 11 | gerador.embedding_dim | 64 (7); 128 (4) |
| vae | B | 50% | deepmlp | 11 | limiar | 0.5 (11) |
| vae | B | 50% | svm | 11 | classificador.C | 0.1 (6); 1 (4); 100 (1) |
| vae | B | 50% | svm | 11 | classificador.gamma | n/a (kernel linear) (5); 0.001 (4); scale (2) |
| vae | B | 50% | svm | 11 | classificador.kernel | rbf (6); linear (5) |
| vae | B | 50% | svm | 11 | gerador.embedding_dim | 64 (9); 128 (2) |
| vae | B | 50% | svm | 11 | limiar | 0.0 (11) |
| vae | B | 50% | c45 | 11 | classificador.ccp_alpha | 0 (11) |
| vae | B | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| vae | B | 50% | c45 | 11 | classificador.max_depth | 3 (11) |
| vae | B | 50% | c45 | 11 | classificador.min_samples_leaf | 1 (11) |
| vae | B | 50% | c45 | 11 | gerador.embedding_dim | 64 (9); 128 (2) |
| vae | B | 50% | c45 | 11 | limiar | 0.5 (11) |
| vae | B | real | mlp | 11 | classificador.alpha | 0.01 (5); 0.0001 (3); 0.001 (3) |
| vae | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (7); [64, 32] (2); [64] (2) |
| vae | B | real | mlp | 11 | gerador.embedding_dim | 64 (8); 128 (3) |
| vae | B | real | mlp | 11 | limiar | 0.5 (11) |
| vae | B | real | deepmlp | 11 | classificador.dropout | 0.4 (7); 0.2 (4) |
| vae | B | real | deepmlp | 11 | classificador.hidden | [128, 64, 32] (8); [256, 128, 64] (3) |
| vae | B | real | deepmlp | 11 | classificador.lr | 0.001 (8); 0.0001 (3) |
| vae | B | real | deepmlp | 11 | classificador.weight_decay | 0 (6); 0.0001 (5) |
| vae | B | real | deepmlp | 11 | gerador.embedding_dim | 64 (7); 128 (4) |
| vae | B | real | deepmlp | 11 | limiar | 0.5 (11) |
| vae | B | real | svm | 11 | classificador.C | 1 (5); 10 (5); 0.1 (1) |
| vae | B | real | svm | 11 | classificador.gamma | scale (5); 0.001 (4); 0.01 (2) |
| vae | B | real | svm | 11 | classificador.kernel | rbf (11) |
| vae | B | real | svm | 11 | gerador.embedding_dim | 64 (6); 128 (5) |
| vae | B | real | svm | 11 | limiar | 0.0 (11) |
| vae | B | real | c45 | 11 | classificador.ccp_alpha | 0 (11) |
| vae | B | real | c45 | 11 | classificador.criterion | entropy (11) |
| vae | B | real | c45 | 11 | classificador.max_depth | 3 (11) |
| vae | B | real | c45 | 11 | classificador.min_samples_leaf | 1 (11) |
| vae | B | real | c45 | 11 | gerador.embedding_dim | 64 (9); 128 (2) |
| vae | B | real | c45 | 11 | limiar | 0.5 (11) |
| vae | C | 50% | mlp | 11 | classificador.alpha | 0.01 (7); 0.001 (3); 0.0001 (1) |
| vae | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (7); [32] (2); [64] (2) |
| vae | C | 50% | mlp | 11 | gerador.embedding_dim | 128 (9); 64 (2) |
| vae | C | 50% | mlp | 11 | limiar | 0.5 (11) |
| vae | C | 50% | deepmlp | 11 | classificador.dropout | 0.2 (6); 0.4 (5) |
| vae | C | 50% | deepmlp | 11 | classificador.hidden | [256, 128, 64] (7); [128, 64, 32] (4) |
| vae | C | 50% | deepmlp | 11 | classificador.lr | 0.001 (8); 0.0001 (3) |
| vae | C | 50% | deepmlp | 11 | classificador.weight_decay | 0.0001 (7); 0 (4) |
| vae | C | 50% | deepmlp | 11 | gerador.embedding_dim | 64 (6); 128 (5) |
| vae | C | 50% | deepmlp | 11 | limiar | 0.5 (11) |
| vae | C | 50% | svm | 11 | classificador.C | 100 (5); 1 (3); 10 (3) |
| vae | C | 50% | svm | 11 | classificador.gamma | n/a (kernel linear) (5); 0.001 (3); scale (2); 0.01 (1) |
| vae | C | 50% | svm | 11 | classificador.kernel | rbf (6); linear (5) |
| vae | C | 50% | svm | 11 | gerador.embedding_dim | 128 (7); 64 (4) |
| vae | C | 50% | svm | 11 | limiar | 0.0 (11) |
| vae | C | 50% | c45 | 11 | classificador.ccp_alpha | 0 (6); 0.01 (4); 0.001 (1) |
| vae | C | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| vae | C | 50% | c45 | 11 | classificador.max_depth | 3 (3); 5 (3); 8 (3); 12 (2) |
| vae | C | 50% | c45 | 11 | classificador.min_samples_leaf | 1 (10); 5 (1) |
| vae | C | 50% | c45 | 11 | gerador.embedding_dim | 64 (8); 128 (3) |
| vae | C | 50% | c45 | 11 | limiar | 0.5 (11) |
| vae | C | real | mlp | 11 | classificador.alpha | 0.0001 (9); 0.001 (2) |
| vae | C | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64, 32] (5); [64] (1) |
| vae | C | real | mlp | 11 | gerador.embedding_dim | 128 (6); 64 (5) |
| vae | C | real | mlp | 11 | limiar | 0.5 (11) |
| vae | C | real | deepmlp | 11 | classificador.dropout | 0.4 (7); 0.2 (4) |
| vae | C | real | deepmlp | 11 | classificador.hidden | [256, 128, 64] (6); [128, 64, 32] (5) |
| vae | C | real | deepmlp | 11 | classificador.lr | 0.001 (6); 0.0001 (5) |
| vae | C | real | deepmlp | 11 | classificador.weight_decay | 0.0001 (7); 0 (4) |
| vae | C | real | deepmlp | 11 | gerador.embedding_dim | 64 (7); 128 (4) |
| vae | C | real | deepmlp | 11 | limiar | 0.5 (11) |
| vae | C | real | svm | 11 | classificador.C | 100 (6); 10 (3); 1 (2) |
| vae | C | real | svm | 11 | classificador.gamma | n/a (kernel linear) (6); 0.01 (2); scale (2); 0.001 (1) |
| vae | C | real | svm | 11 | classificador.kernel | linear (6); rbf (5) |
| vae | C | real | svm | 11 | gerador.embedding_dim | 64 (8); 128 (3) |
| vae | C | real | svm | 11 | limiar | 0.0 (11) |
| vae | C | real | c45 | 11 | classificador.ccp_alpha | 0 (9); 0.001 (1); 0.01 (1) |
| vae | C | real | c45 | 11 | classificador.criterion | entropy (11) |
| vae | C | real | c45 | 11 | classificador.max_depth | 5 (4); 8 (4); 3 (3) |
| vae | C | real | c45 | 11 | classificador.min_samples_leaf | 1 (6); 5 (3); 10 (2) |
| vae | C | real | c45 | 11 | gerador.embedding_dim | 64 (6); 128 (5) |
| vae | C | real | c45 | 11 | limiar | 0.5 (11) |
| gan | B | 50% | mlp | 11 | classificador.alpha | 0.0001 (6); 0.01 (3); 0.001 (2) |
| gan | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (7); [64] (3); [32] (1) |
| gan | B | 50% | mlp | 11 | gerador.discriminator_steps | 5 (7); 1 (4) |
| gan | B | 50% | mlp | 11 | limiar | 0.5 (11) |
| gan | B | 50% | deepmlp | 11 | classificador.dropout | 0.2 (9); 0.4 (2) |
| gan | B | 50% | deepmlp | 11 | classificador.hidden | [128, 64, 32] (6); [256, 128, 64] (5) |
| gan | B | 50% | deepmlp | 11 | classificador.lr | 0.001 (7); 0.0001 (4) |
| gan | B | 50% | deepmlp | 11 | classificador.weight_decay | 0.0001 (6); 0 (5) |
| gan | B | 50% | deepmlp | 11 | gerador.discriminator_steps | 1 (8); 5 (3) |
| gan | B | 50% | deepmlp | 11 | limiar | 0.5 (11) |
| gan | B | 50% | svm | 11 | classificador.C | 10 (4); 100 (3); 0.1 (2); 1 (2) |
| gan | B | 50% | svm | 11 | classificador.gamma | 0.001 (4); n/a (kernel linear) (3); 0.01 (2); scale (2) |
| gan | B | 50% | svm | 11 | classificador.kernel | rbf (8); linear (3) |
| gan | B | 50% | svm | 11 | gerador.discriminator_steps | 5 (7); 1 (4) |
| gan | B | 50% | svm | 11 | limiar | 0.0 (11) |
| gan | B | 50% | c45 | 11 | classificador.ccp_alpha | 0 (7); 0.01 (3); 0.001 (1) |
| gan | B | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| gan | B | 50% | c45 | 11 | classificador.max_depth | 5 (4); 3 (3); 8 (2); 12 (1); None (1) |
| gan | B | 50% | c45 | 11 | classificador.min_samples_leaf | 1 (5); 5 (3); 20 (2); 10 (1) |
| gan | B | 50% | c45 | 11 | gerador.discriminator_steps | 5 (7); 1 (4) |
| gan | B | 50% | c45 | 11 | limiar | 0.5 (11) |
| gan | B | real | mlp | 11 | classificador.alpha | 0.01 (5); 0.0001 (3); 0.001 (3) |
| gan | B | real | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (5); [64] (4); [32] (2) |
| gan | B | real | mlp | 11 | gerador.discriminator_steps | 1 (7); 5 (4) |
| gan | B | real | mlp | 11 | limiar | 0.5 (11) |
| gan | B | real | deepmlp | 11 | classificador.dropout | 0.4 (6); 0.2 (5) |
| gan | B | real | deepmlp | 11 | classificador.hidden | [128, 64, 32] (6); [256, 128, 64] (5) |
| gan | B | real | deepmlp | 11 | classificador.lr | 0.0001 (6); 0.001 (5) |
| gan | B | real | deepmlp | 11 | classificador.weight_decay | 0.0001 (6); 0 (5) |
| gan | B | real | deepmlp | 11 | gerador.discriminator_steps | 1 (9); 5 (2) |
| gan | B | real | deepmlp | 11 | limiar | 0.5 (11) |
| gan | B | real | svm | 11 | classificador.C | 10 (4); 100 (4); 0.1 (2); 1 (1) |
| gan | B | real | svm | 11 | classificador.gamma | 0.001 (5); n/a (kernel linear) (3); 0.01 (2); scale (1) |
| gan | B | real | svm | 11 | classificador.kernel | rbf (8); linear (3) |
| gan | B | real | svm | 11 | gerador.discriminator_steps | 1 (10); 5 (1) |
| gan | B | real | svm | 11 | limiar | 0.0 (11) |
| gan | B | real | c45 | 11 | classificador.ccp_alpha | 0 (10); 0.01 (1) |
| gan | B | real | c45 | 11 | classificador.criterion | entropy (11) |
| gan | B | real | c45 | 11 | classificador.max_depth | 5 (9); 3 (1); 8 (1) |
| gan | B | real | c45 | 11 | classificador.min_samples_leaf | 1 (7); 10 (3); 5 (1) |
| gan | B | real | c45 | 11 | gerador.discriminator_steps | 1 (6); 5 (5) |
| gan | B | real | c45 | 11 | limiar | 0.5 (11) |
| gan | C | 50% | mlp | 11 | classificador.alpha | 0.01 (5); 0.0001 (3); 0.001 (3) |
| gan | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64, 32] (4); [64] (2) |
| gan | C | 50% | mlp | 11 | gerador.discriminator_steps | 1 (7); 5 (4) |
| gan | C | 50% | mlp | 11 | limiar | 0.5 (11) |
| gan | C | 50% | deepmlp | 11 | classificador.dropout | 0.4 (7); 0.2 (4) |
| gan | C | 50% | deepmlp | 11 | classificador.hidden | [128, 64, 32] (6); [256, 128, 64] (5) |
| gan | C | 50% | deepmlp | 11 | classificador.lr | 0.001 (8); 0.0001 (3) |
| gan | C | 50% | deepmlp | 11 | classificador.weight_decay | 0.0001 (8); 0 (3) |
| gan | C | 50% | deepmlp | 11 | gerador.discriminator_steps | 1 (8); 5 (3) |
| gan | C | 50% | deepmlp | 11 | limiar | 0.5 (11) |
| gan | C | 50% | svm | 11 | classificador.C | 100 (4); 1 (3); 0.1 (2); 10 (2) |
| gan | C | 50% | svm | 11 | classificador.gamma | 0.001 (5); 0.01 (2); n/a (kernel linear) (2); scale (2) |
| gan | C | 50% | svm | 11 | classificador.kernel | rbf (9); linear (2) |
| gan | C | 50% | svm | 11 | gerador.discriminator_steps | 1 (8); 5 (3) |
| gan | C | 50% | svm | 11 | limiar | 0.0 (11) |
| gan | C | 50% | c45 | 11 | classificador.ccp_alpha | 0 (8); 0.001 (2); 0.01 (1) |
| gan | C | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| gan | C | 50% | c45 | 11 | classificador.max_depth | 8 (6); 12 (3); 5 (2) |
| gan | C | 50% | c45 | 11 | classificador.min_samples_leaf | 20 (5); 1 (3); 5 (2); 10 (1) |
| gan | C | 50% | c45 | 11 | gerador.discriminator_steps | 1 (6); 5 (5) |
| gan | C | 50% | c45 | 11 | limiar | 0.5 (11) |
| gan | C | real | mlp | 11 | classificador.alpha | 0.0001 (7); 0.001 (2); 0.01 (2) |
| gan | C | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (7); [64, 32] (4) |
| gan | C | real | mlp | 11 | gerador.discriminator_steps | 1 (6); 5 (5) |
| gan | C | real | mlp | 11 | limiar | 0.5 (11) |
| gan | C | real | deepmlp | 11 | classificador.dropout | 0.4 (6); 0.2 (5) |
| gan | C | real | deepmlp | 11 | classificador.hidden | [256, 128, 64] (6); [128, 64, 32] (5) |
| gan | C | real | deepmlp | 11 | classificador.lr | 0.001 (7); 0.0001 (4) |
| gan | C | real | deepmlp | 11 | classificador.weight_decay | 0 (6); 0.0001 (5) |
| gan | C | real | deepmlp | 11 | gerador.discriminator_steps | 1 (7); 5 (4) |
| gan | C | real | deepmlp | 11 | limiar | 0.5 (11) |
| gan | C | real | svm | 11 | classificador.C | 100 (6); 1 (5) |
| gan | C | real | svm | 11 | classificador.gamma | n/a (kernel linear) (4); scale (3); 0.001 (2); 0.01 (2) |
| gan | C | real | svm | 11 | classificador.kernel | rbf (7); linear (4) |
| gan | C | real | svm | 11 | gerador.discriminator_steps | 1 (6); 5 (5) |
| gan | C | real | svm | 11 | limiar | 0.0 (11) |
| gan | C | real | c45 | 11 | classificador.ccp_alpha | 0 (11) |
| gan | C | real | c45 | 11 | classificador.criterion | entropy (11) |
| gan | C | real | c45 | 11 | classificador.max_depth | 8 (4); 5 (3); 12 (2); 3 (1); None (1) |
| gan | C | real | c45 | 11 | classificador.min_samples_leaf | 1 (5); 5 (5); 10 (1) |
| gan | C | real | c45 | 11 | gerador.discriminator_steps | 1 (7); 5 (4) |
| gan | C | real | c45 | 11 | limiar | 0.5 (11) |
| privbayes | B | 50% | mlp | 11 | classificador.alpha | 0.0001 (6); 0.01 (4); 0.001 (1) |
| privbayes | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64] (8); [64, 32] (3) |
| privbayes | B | 50% | mlp | 11 | gerador.epsilon | 10 (6); inf (5) |
| privbayes | B | 50% | mlp | 11 | gerador.k | 1 (11) |
| privbayes | B | 50% | mlp | 11 | limiar | 0.5 (11) |
| privbayes | B | 50% | deepmlp | 11 | classificador.dropout | 0.2 (7); 0.4 (4) |
| privbayes | B | 50% | deepmlp | 11 | classificador.hidden | [256, 128, 64] (7); [128, 64, 32] (4) |
| privbayes | B | 50% | deepmlp | 11 | classificador.lr | 0.0001 (7); 0.001 (4) |
| privbayes | B | 50% | deepmlp | 11 | classificador.weight_decay | 0.0001 (7); 0 (4) |
| privbayes | B | 50% | deepmlp | 11 | gerador.epsilon | inf (8); 1 (2); 10 (1) |
| privbayes | B | 50% | deepmlp | 11 | gerador.k | 1 (11) |
| privbayes | B | 50% | deepmlp | 11 | limiar | 0.5 (11) |
| privbayes | B | 50% | svm | 11 | classificador.C | 10 (4); 0.1 (3); 1 (2); 100 (2) |
| privbayes | B | 50% | svm | 11 | classificador.gamma | 0.001 (6); 0.01 (3); n/a (kernel linear) (2) |
| privbayes | B | 50% | svm | 11 | classificador.kernel | rbf (9); linear (2) |
| privbayes | B | 50% | svm | 11 | gerador.epsilon | inf (5); 1 (3); 10 (3) |
| privbayes | B | 50% | svm | 11 | gerador.k | 1 (11) |
| privbayes | B | 50% | svm | 11 | limiar | 0.0 (11) |
| privbayes | B | 50% | c45 | 11 | classificador.ccp_alpha | 0 (8); 0.01 (3) |
| privbayes | B | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| privbayes | B | 50% | c45 | 11 | classificador.max_depth | 8 (3); 12 (2); 3 (2); 5 (2); None (2) |
| privbayes | B | 50% | c45 | 11 | classificador.min_samples_leaf | 1 (7); 5 (2); 10 (1); 20 (1) |
| privbayes | B | 50% | c45 | 11 | gerador.epsilon | inf (8); 10 (3) |
| privbayes | B | 50% | c45 | 11 | gerador.k | 1 (11) |
| privbayes | B | 50% | c45 | 11 | limiar | 0.5 (11) |
| privbayes | B | real | mlp | 11 | classificador.alpha | 0.0001 (5); 0.01 (5); 0.001 (1) |
| privbayes | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64] (4); [64, 32] (2) |
| privbayes | B | real | mlp | 11 | gerador.epsilon | 10 (5); inf (5); 1 (1) |
| privbayes | B | real | mlp | 11 | gerador.k | 1 (11) |
| privbayes | B | real | mlp | 11 | limiar | 0.5 (11) |
| privbayes | B | real | deepmlp | 11 | classificador.dropout | 0.4 (6); 0.2 (5) |
| privbayes | B | real | deepmlp | 11 | classificador.hidden | [256, 128, 64] (6); [128, 64, 32] (5) |
| privbayes | B | real | deepmlp | 11 | classificador.lr | 0.001 (6); 0.0001 (5) |
| privbayes | B | real | deepmlp | 11 | classificador.weight_decay | 0.0001 (6); 0 (5) |
| privbayes | B | real | deepmlp | 11 | gerador.epsilon | 1 (8); inf (3) |
| privbayes | B | real | deepmlp | 11 | gerador.k | 1 (11) |
| privbayes | B | real | deepmlp | 11 | limiar | 0.5 (11) |
| privbayes | B | real | svm | 11 | classificador.C | 100 (6); 10 (3); 0.1 (1); 1 (1) |
| privbayes | B | real | svm | 11 | classificador.gamma | 0.001 (5); n/a (kernel linear) (4); scale (2) |
| privbayes | B | real | svm | 11 | classificador.kernel | rbf (7); linear (4) |
| privbayes | B | real | svm | 11 | gerador.epsilon | inf (7); 1 (3); 10 (1) |
| privbayes | B | real | svm | 11 | gerador.k | 1 (11) |
| privbayes | B | real | svm | 11 | limiar | 0.0 (11) |
| privbayes | B | real | c45 | 11 | classificador.ccp_alpha | 0 (11) |
| privbayes | B | real | c45 | 11 | classificador.criterion | entropy (11) |
| privbayes | B | real | c45 | 11 | classificador.max_depth | 5 (5); 3 (4); 8 (2) |
| privbayes | B | real | c45 | 11 | classificador.min_samples_leaf | 1 (6); 20 (3); 5 (2) |
| privbayes | B | real | c45 | 11 | gerador.epsilon | inf (6); 10 (3); 1 (2) |
| privbayes | B | real | c45 | 11 | gerador.k | 1 (11) |
| privbayes | B | real | c45 | 11 | limiar | 0.5 (11) |
| privbayes | C | 50% | mlp | 11 | classificador.alpha | 0.0001 (4); 0.001 (4); 0.01 (3) |
| privbayes | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [32] (6); [64] (5) |
| privbayes | C | 50% | mlp | 11 | gerador.epsilon | 10 (4); inf (4); 1 (3) |
| privbayes | C | 50% | mlp | 11 | gerador.k | 1 (11) |
| privbayes | C | 50% | mlp | 11 | limiar | 0.5 (11) |
| privbayes | C | 50% | deepmlp | 11 | classificador.dropout | 0.4 (7); 0.2 (4) |
| privbayes | C | 50% | deepmlp | 11 | classificador.hidden | [256, 128, 64] (6); [128, 64, 32] (5) |
| privbayes | C | 50% | deepmlp | 11 | classificador.lr | 0.001 (8); 0.0001 (3) |
| privbayes | C | 50% | deepmlp | 11 | classificador.weight_decay | 0.0001 (7); 0 (4) |
| privbayes | C | 50% | deepmlp | 11 | gerador.epsilon | inf (6); 1 (4); 10 (1) |
| privbayes | C | 50% | deepmlp | 11 | gerador.k | 1 (11) |
| privbayes | C | 50% | deepmlp | 11 | limiar | 0.5 (11) |
| privbayes | C | 50% | svm | 11 | classificador.C | 0.1 (3); 10 (3); 100 (3); 1 (2) |
| privbayes | C | 50% | svm | 11 | classificador.gamma | n/a (kernel linear) (5); scale (3); 0.01 (2); 0.001 (1) |
| privbayes | C | 50% | svm | 11 | classificador.kernel | rbf (6); linear (5) |
| privbayes | C | 50% | svm | 11 | gerador.epsilon | inf (6); 10 (4); 1 (1) |
| privbayes | C | 50% | svm | 11 | gerador.k | 1 (11) |
| privbayes | C | 50% | svm | 11 | limiar | 0.0 (11) |
| privbayes | C | 50% | c45 | 11 | classificador.ccp_alpha | 0 (8); 0.001 (3) |
| privbayes | C | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| privbayes | C | 50% | c45 | 11 | classificador.max_depth | 12 (4); 8 (3); 3 (2); 5 (1); None (1) |
| privbayes | C | 50% | c45 | 11 | classificador.min_samples_leaf | 10 (4); 5 (4); 1 (2); 20 (1) |
| privbayes | C | 50% | c45 | 11 | gerador.epsilon | 10 (5); 1 (3); inf (3) |
| privbayes | C | 50% | c45 | 11 | gerador.k | 1 (11) |
| privbayes | C | 50% | c45 | 11 | limiar | 0.5 (11) |
| privbayes | C | real | mlp | 11 | classificador.alpha | 0.0001 (6); 0.01 (3); 0.001 (2) |
| privbayes | C | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (4); [64, 32] (4); [64] (3) |
| privbayes | C | real | mlp | 11 | gerador.epsilon | 1 (5); 10 (4); inf (2) |
| privbayes | C | real | mlp | 11 | gerador.k | 1 (11) |
| privbayes | C | real | mlp | 11 | limiar | 0.5 (11) |
| privbayes | C | real | deepmlp | 11 | classificador.dropout | 0.4 (6); 0.2 (5) |
| privbayes | C | real | deepmlp | 11 | classificador.hidden | [256, 128, 64] (8); [128, 64, 32] (3) |
| privbayes | C | real | deepmlp | 11 | classificador.lr | 0.001 (10); 0.0001 (1) |
| privbayes | C | real | deepmlp | 11 | classificador.weight_decay | 0.0001 (6); 0 (5) |
| privbayes | C | real | deepmlp | 11 | gerador.epsilon | 10 (6); 1 (3); inf (2) |
| privbayes | C | real | deepmlp | 11 | gerador.k | 1 (11) |
| privbayes | C | real | deepmlp | 11 | limiar | 0.5 (11) |
| privbayes | C | real | svm | 11 | classificador.C | 100 (7); 1 (2); 10 (2) |
| privbayes | C | real | svm | 11 | classificador.gamma | n/a (kernel linear) (6); 0.01 (3); 0.001 (1); scale (1) |
| privbayes | C | real | svm | 11 | classificador.kernel | linear (6); rbf (5) |
| privbayes | C | real | svm | 11 | gerador.epsilon | 10 (7); 1 (2); inf (2) |
| privbayes | C | real | svm | 11 | gerador.k | 1 (11) |
| privbayes | C | real | svm | 11 | limiar | 0.0 (11) |
| privbayes | C | real | c45 | 11 | classificador.ccp_alpha | 0 (11) |
| privbayes | C | real | c45 | 11 | classificador.criterion | entropy (11) |
| privbayes | C | real | c45 | 11 | classificador.max_depth | 12 (4); 8 (3); 5 (2); 3 (1); None (1) |
| privbayes | C | real | c45 | 11 | classificador.min_samples_leaf | 1 (9); 10 (1); 5 (1) |
| privbayes | C | real | c45 | 11 | gerador.epsilon | 1 (6); inf (3); 10 (2) |
| privbayes | C | real | c45 | 11 | gerador.k | 1 (11) |
| privbayes | C | real | c45 | 11 | limiar | 0.5 (11) |
| great | B | 50% | mlp | 11 | classificador.alpha | 0.001 (4); 0.01 (4); 0.0001 (3) |
| great | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64] (5); [32] (3); [64, 32] (3) |
| great | B | 50% | mlp | 11 | gerador.amostrador | virgula (11) |
| great | B | 50% | mlp | 11 | gerador.float_precision | 2 (11) |
| great | B | 50% | mlp | 11 | gerador.max_length | 700 (11) |
| great | B | 50% | mlp | 11 | gerador.temperatura | 1.0 (11) |
| great | B | 50% | mlp | 11 | limiar | 0.5 (11) |
| great | B | 50% | deepmlp | 11 | classificador.dropout | 0.4 (7); 0.2 (4) |
| great | B | 50% | deepmlp | 11 | classificador.hidden | [128, 64, 32] (6); [256, 128, 64] (5) |
| great | B | 50% | deepmlp | 11 | classificador.lr | 0.001 (9); 0.0001 (2) |
| great | B | 50% | deepmlp | 11 | classificador.weight_decay | 0 (8); 0.0001 (3) |
| great | B | 50% | deepmlp | 11 | gerador.amostrador | virgula (11) |
| great | B | 50% | deepmlp | 11 | gerador.float_precision | 2 (11) |
| great | B | 50% | deepmlp | 11 | gerador.max_length | 700 (11) |
| great | B | 50% | deepmlp | 11 | gerador.temperatura | 1.0 (11) |
| great | B | 50% | deepmlp | 11 | limiar | 0.5 (11) |
| great | B | 50% | svm | 11 | classificador.C | 100 (5); 10 (4); 1 (2) |
| great | B | 50% | svm | 11 | classificador.gamma | 0.001 (7); n/a (kernel linear) (2); scale (2) |
| great | B | 50% | svm | 11 | classificador.kernel | rbf (9); linear (2) |
| great | B | 50% | svm | 11 | gerador.amostrador | virgula (11) |
| great | B | 50% | svm | 11 | gerador.float_precision | 2 (11) |
| great | B | 50% | svm | 11 | gerador.max_length | 700 (11) |
| great | B | 50% | svm | 11 | gerador.temperatura | 1.0 (11) |
| great | B | 50% | svm | 11 | limiar | 0.0 (11) |
| great | B | 50% | c45 | 11 | classificador.ccp_alpha | 0 (9); 0.01 (2) |
| great | B | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| great | B | 50% | c45 | 11 | classificador.max_depth | 8 (5); 12 (2); 3 (2); 5 (2) |
| great | B | 50% | c45 | 11 | classificador.min_samples_leaf | 1 (5); 20 (3); 5 (2); 10 (1) |
| great | B | 50% | c45 | 11 | gerador.amostrador | virgula (11) |
| great | B | 50% | c45 | 11 | gerador.float_precision | 2 (11) |
| great | B | 50% | c45 | 11 | gerador.max_length | 700 (11) |
| great | B | 50% | c45 | 11 | gerador.temperatura | 1.0 (11) |
| great | B | 50% | c45 | 11 | limiar | 0.5 (11) |
| great | B | real | mlp | 11 | classificador.alpha | 0.001 (4); 0.01 (4); 0.0001 (3) |
| great | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64, 32] (4); [64] (2) |
| great | B | real | mlp | 11 | gerador.amostrador | virgula (11) |
| great | B | real | mlp | 11 | gerador.float_precision | 2 (11) |
| great | B | real | mlp | 11 | gerador.max_length | 700 (11) |
| great | B | real | mlp | 11 | gerador.temperatura | 1.0 (11) |
| great | B | real | mlp | 11 | limiar | 0.5 (11) |
| great | B | real | deepmlp | 11 | classificador.dropout | 0.4 (10); 0.2 (1) |
| great | B | real | deepmlp | 11 | classificador.hidden | [128, 64, 32] (7); [256, 128, 64] (4) |
| great | B | real | deepmlp | 11 | classificador.lr | 0.001 (9); 0.0001 (2) |
| great | B | real | deepmlp | 11 | classificador.weight_decay | 0 (6); 0.0001 (5) |
| great | B | real | deepmlp | 11 | gerador.amostrador | virgula (11) |
| great | B | real | deepmlp | 11 | gerador.float_precision | 2 (11) |
| great | B | real | deepmlp | 11 | gerador.max_length | 700 (11) |
| great | B | real | deepmlp | 11 | gerador.temperatura | 1.0 (11) |
| great | B | real | deepmlp | 11 | limiar | 0.5 (11) |
| great | B | real | svm | 11 | classificador.C | 10 (5); 0.1 (3); 1 (3) |
| great | B | real | svm | 11 | classificador.gamma | n/a (kernel linear) (7); scale (3); 0.001 (1) |
| great | B | real | svm | 11 | classificador.kernel | linear (7); rbf (4) |
| great | B | real | svm | 11 | gerador.amostrador | virgula (11) |
| great | B | real | svm | 11 | gerador.float_precision | 2 (11) |
| great | B | real | svm | 11 | gerador.max_length | 700 (11) |
| great | B | real | svm | 11 | gerador.temperatura | 1.0 (11) |
| great | B | real | svm | 11 | limiar | 0.0 (11) |
| great | B | real | c45 | 11 | classificador.ccp_alpha | 0 (7); 0.01 (4) |
| great | B | real | c45 | 11 | classificador.criterion | entropy (11) |
| great | B | real | c45 | 11 | classificador.max_depth | 3 (6); 5 (4); 8 (1) |
| great | B | real | c45 | 11 | classificador.min_samples_leaf | 20 (4); 5 (3); 1 (2); 10 (2) |
| great | B | real | c45 | 11 | gerador.amostrador | virgula (11) |
| great | B | real | c45 | 11 | gerador.float_precision | 2 (11) |
| great | B | real | c45 | 11 | gerador.max_length | 700 (11) |
| great | B | real | c45 | 11 | gerador.temperatura | 1.0 (11) |
| great | B | real | c45 | 11 | limiar | 0.5 (11) |
| great | C | 50% | mlp | 11 | classificador.alpha | 0.01 (5); 0.0001 (3); 0.001 (3) |
| great | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (6); [32] (3); [64] (2) |
| great | C | 50% | mlp | 11 | gerador.amostrador | virgula (11) |
| great | C | 50% | mlp | 11 | gerador.float_precision | 2 (11) |
| great | C | 50% | mlp | 11 | gerador.max_length | 700 (11) |
| great | C | 50% | mlp | 11 | gerador.temperatura | 1.0 (11) |
| great | C | 50% | mlp | 11 | limiar | 0.5 (11) |
| great | C | 50% | deepmlp | 11 | classificador.dropout | 0.2 (7); 0.4 (4) |
| great | C | 50% | deepmlp | 11 | classificador.hidden | [256, 128, 64] (6); [128, 64, 32] (5) |
| great | C | 50% | deepmlp | 11 | classificador.lr | 0.001 (6); 0.0001 (5) |
| great | C | 50% | deepmlp | 11 | classificador.weight_decay | 0 (6); 0.0001 (5) |
| great | C | 50% | deepmlp | 11 | gerador.amostrador | virgula (11) |
| great | C | 50% | deepmlp | 11 | gerador.float_precision | 2 (11) |
| great | C | 50% | deepmlp | 11 | gerador.max_length | 700 (11) |
| great | C | 50% | deepmlp | 11 | gerador.temperatura | 1.0 (11) |
| great | C | 50% | deepmlp | 11 | limiar | 0.5 (11) |
| great | C | 50% | svm | 11 | classificador.C | 1 (4); 10 (3); 0.1 (2); 100 (2) |
| great | C | 50% | svm | 11 | classificador.gamma | n/a (kernel linear) (4); 0.001 (3); 0.01 (2); scale (2) |
| great | C | 50% | svm | 11 | classificador.kernel | rbf (7); linear (4) |
| great | C | 50% | svm | 11 | gerador.amostrador | virgula (11) |
| great | C | 50% | svm | 11 | gerador.float_precision | 2 (11) |
| great | C | 50% | svm | 11 | gerador.max_length | 700 (11) |
| great | C | 50% | svm | 11 | gerador.temperatura | 1.0 (11) |
| great | C | 50% | svm | 11 | limiar | 0.0 (11) |
| great | C | 50% | c45 | 11 | classificador.ccp_alpha | 0 (9); 0.001 (1); 0.01 (1) |
| great | C | 50% | c45 | 11 | classificador.criterion | entropy (11) |
| great | C | 50% | c45 | 11 | classificador.max_depth | 12 (4); 5 (2); 8 (2); None (2); 3 (1) |
| great | C | 50% | c45 | 11 | classificador.min_samples_leaf | 1 (4); 10 (4); 20 (2); 5 (1) |
| great | C | 50% | c45 | 11 | gerador.amostrador | virgula (11) |
| great | C | 50% | c45 | 11 | gerador.float_precision | 2 (11) |
| great | C | 50% | c45 | 11 | gerador.max_length | 700 (11) |
| great | C | 50% | c45 | 11 | gerador.temperatura | 1.0 (11) |
| great | C | 50% | c45 | 11 | limiar | 0.5 (11) |
| great | C | real | mlp | 11 | classificador.alpha | 0.0001 (6); 0.001 (4); 0.01 (1) |
| great | C | real | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (7); [32] (2); [64] (2) |
| great | C | real | mlp | 11 | gerador.amostrador | virgula (11) |
| great | C | real | mlp | 11 | gerador.float_precision | 2 (11) |
| great | C | real | mlp | 11 | gerador.max_length | 700 (11) |
| great | C | real | mlp | 11 | gerador.temperatura | 1.0 (11) |
| great | C | real | mlp | 11 | limiar | 0.5 (11) |
| great | C | real | deepmlp | 11 | classificador.dropout | 0.4 (7); 0.2 (4) |
| great | C | real | deepmlp | 11 | classificador.hidden | [256, 128, 64] (6); [128, 64, 32] (5) |
| great | C | real | deepmlp | 11 | classificador.lr | 0.001 (9); 0.0001 (2) |
| great | C | real | deepmlp | 11 | classificador.weight_decay | 0.0001 (7); 0 (4) |
| great | C | real | deepmlp | 11 | gerador.amostrador | virgula (11) |
| great | C | real | deepmlp | 11 | gerador.float_precision | 2 (11) |
| great | C | real | deepmlp | 11 | gerador.max_length | 700 (11) |
| great | C | real | deepmlp | 11 | gerador.temperatura | 1.0 (11) |
| great | C | real | deepmlp | 11 | limiar | 0.5 (11) |
| great | C | real | svm | 11 | classificador.C | 10 (5); 100 (4); 1 (2) |
| great | C | real | svm | 11 | classificador.gamma | n/a (kernel linear) (8); scale (2); 0.001 (1) |
| great | C | real | svm | 11 | classificador.kernel | linear (8); rbf (3) |
| great | C | real | svm | 11 | gerador.amostrador | virgula (11) |
| great | C | real | svm | 11 | gerador.float_precision | 2 (11) |
| great | C | real | svm | 11 | gerador.max_length | 700 (11) |
| great | C | real | svm | 11 | gerador.temperatura | 1.0 (11) |
| great | C | real | svm | 11 | limiar | 0.0 (11) |
| great | C | real | c45 | 11 | classificador.ccp_alpha | 0 (11) |
| great | C | real | c45 | 11 | classificador.criterion | entropy (11) |
| great | C | real | c45 | 11 | classificador.max_depth | 5 (4); 8 (3); 12 (2); 3 (2) |
| great | C | real | c45 | 11 | classificador.min_samples_leaf | 1 (6); 10 (3); 20 (1); 5 (1) |
| great | C | real | c45 | 11 | gerador.amostrador | virgula (11) |
| great | C | real | c45 | 11 | gerador.float_precision | 2 (11) |
| great | C | real | c45 | 11 | gerador.max_length | 700 (11) |
| great | C | real | c45 | 11 | gerador.temperatura | 1.0 (11) |
| great | C | real | c45 | 11 | limiar | 0.5 (11) |