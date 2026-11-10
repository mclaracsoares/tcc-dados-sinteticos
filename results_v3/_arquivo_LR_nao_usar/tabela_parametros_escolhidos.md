# Parâmetros escolhidos por unidade, frequência entre as partições (n declarado)

Cada valor aparece com o nº de partições em que foi escolhido (soma = n_particoes). Escolha = maior kappa na validação (desempate AUC). Descritivo: com ~11 positivos na validação a escolha é instável; não indica melhor parâmetro.


## Seleção principal (grade de limiar)

| metodo | cenario | prevalencia | modelo | n_particoes | parametro | frequência por valor (nº de partições) |
|---|---|---|---|---|---|---|
| real | A | - | logistic | 11 | classificador.C | 10 (4); 1 (3); 0.1 (2); 100 (2) |
| real | A | - | logistic | 11 | limiar | 0.5 (4); 0.1 (3); 0.2 (2); 0.05 (1); 0.4 (1) |
| real | A | - | mlp | 11 | classificador.alpha | 0.001 (6); 0.0001 (4); 0.01 (1) |
| real | A | - | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (6); [32] (4); [64] (1) |
| real | A | - | mlp | 11 | limiar | 0.2 (5); 0.4 (3); 0.5 (2); 0.3 (1) |
| adasyn | C | auto | logistic | 11 | classificador.C | 100 (4); 0.001 (2); 0.1 (2); 10 (2); 0.01 (1) |
| adasyn | C | auto | logistic | 11 | gerador.n_neighbors | 5 (5); 3 (3); 7 (3) |
| adasyn | C | auto | logistic | 11 | gerador.sampling_strategy | 0.5 (11) |
| adasyn | C | auto | logistic | 11 | limiar | 0.5 (8); 0.4 (2); 0.3 (1) |
| adasyn | C | auto | mlp | 11 | classificador.alpha | 0.0001 (5); 0.01 (5); 0.001 (1) |
| adasyn | C | auto | mlp | 11 | classificador.hidden_layer_sizes | [32] (6); [64] (3); [64, 32] (2) |
| adasyn | C | auto | mlp | 11 | gerador.n_neighbors | 3 (6); 5 (3); 7 (2) |
| adasyn | C | auto | mlp | 11 | gerador.sampling_strategy | 0.5 (6); auto (5) |
| adasyn | C | auto | mlp | 11 | limiar | 0.5 (6); 0.3 (2); 0.4 (2); 0.05 (1) |
| copula | B | 50% | logistic | 11 | classificador.C | 0.01 (3); 10 (3); 100 (2); 0.001 (1); 0.1 (1); 1 (1) |
| copula | B | 50% | logistic | 11 | gerador.distribuicao | norm (9); truncnorm (2) |
| copula | B | 50% | logistic | 11 | limiar | 0.5 (6); 0.4 (3); 0.2 (1); 0.3 (1) |
| copula | B | 50% | mlp | 11 | classificador.alpha | 0.0001 (6); 0.01 (4); 0.001 (1) |
| copula | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64] (7); [32] (4) |
| copula | B | 50% | mlp | 11 | gerador.distribuicao | norm (8); truncnorm (3) |
| copula | B | 50% | mlp | 11 | limiar | 0.5 (6); 0.2 (2); 0.4 (2); 0.1 (1) |
| copula | B | real | logistic | 11 | classificador.C | 1 (4); 100 (4); 0.01 (2); 0.1 (1) |
| copula | B | real | logistic | 11 | gerador.distribuicao | norm (7); truncnorm (4) |
| copula | B | real | logistic | 11 | limiar | 0.5 (6); 0.05 (2); 0.3 (2); 0.4 (1) |
| copula | B | real | mlp | 11 | classificador.alpha | 0.01 (5); 0.0001 (4); 0.001 (2) |
| copula | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (6); [64, 32] (3); [64] (2) |
| copula | B | real | mlp | 11 | gerador.distribuicao | norm (8); truncnorm (3) |
| copula | B | real | mlp | 11 | limiar | 0.4 (7); 0.5 (2); 0.2 (1); 0.3 (1) |
| copula | C | 50% | logistic | 11 | classificador.C | 0.001 (5); 1 (2); 10 (2); 100 (2) |
| copula | C | 50% | logistic | 11 | gerador.distribuicao | truncnorm (6); norm (5) |
| copula | C | 50% | logistic | 11 | limiar | 0.5 (8); 0.4 (2); 0.2 (1) |
| copula | C | 50% | mlp | 11 | classificador.alpha | 0.001 (5); 0.0001 (3); 0.01 (3) |
| copula | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64] (5); [64, 32] (4); [32] (2) |
| copula | C | 50% | mlp | 11 | gerador.distribuicao | truncnorm (6); norm (5) |
| copula | C | 50% | mlp | 11 | limiar | 0.5 (4); 0.3 (2); 0.4 (2); 0.05 (1); 0.1 (1); 0.2 (1) |
| copula | C | real | logistic | 11 | classificador.C | 0.1 (3); 1 (3); 0.01 (2); 10 (2); 100 (1) |
| copula | C | real | logistic | 11 | gerador.distribuicao | truncnorm (6); norm (5) |
| copula | C | real | logistic | 11 | limiar | 0.05 (3); 0.1 (2); 0.2 (2); 0.3 (2); 0.4 (2) |
| copula | C | real | mlp | 11 | classificador.alpha | 0.0001 (9); 0.001 (1); 0.01 (1) |
| copula | C | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64, 32] (5); [64] (1) |
| copula | C | real | mlp | 11 | gerador.distribuicao | norm (10); truncnorm (1) |
| copula | C | real | mlp | 11 | limiar | 0.2 (4); 0.4 (3); 0.3 (2); 0.5 (2) |
| vae | B | 50% | logistic | 11 | classificador.C | 100 (5); 10 (4); 0.1 (1); 1 (1) |
| vae | B | 50% | logistic | 11 | gerador.embedding_dim | 64 (7); 128 (4) |
| vae | B | 50% | logistic | 11 | limiar | 0.5 (5); 0.4 (2); 0.05 (1); 0.1 (1); 0.2 (1); 0.3 (1) |
| vae | B | 50% | mlp | 11 | classificador.alpha | 0.01 (6); 0.001 (3); 0.0001 (2) |
| vae | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [32] (9); [64, 32] (1); [64] (1) |
| vae | B | 50% | mlp | 11 | gerador.embedding_dim | 64 (7); 128 (4) |
| vae | B | 50% | mlp | 11 | limiar | 0.5 (9); 0.3 (1); 0.4 (1) |
| vae | B | real | logistic | 11 | classificador.C | 0.01 (7); 0.1 (3); 10 (1) |
| vae | B | real | logistic | 11 | gerador.embedding_dim | 128 (6); 64 (5) |
| vae | B | real | logistic | 11 | limiar | 0.5 (5); 0.1 (2); 0.2 (2); 0.3 (2) |
| vae | B | real | mlp | 11 | classificador.alpha | 0.0001 (5); 0.01 (4); 0.001 (2) |
| vae | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (8); [64, 32] (2); [64] (1) |
| vae | B | real | mlp | 11 | gerador.embedding_dim | 64 (6); 128 (5) |
| vae | B | real | mlp | 11 | limiar | 0.5 (6); 0.4 (4); 0.3 (1) |
| vae | C | 50% | logistic | 11 | classificador.C | 100 (4); 0.001 (3); 1 (3); 10 (1) |
| vae | C | 50% | logistic | 11 | gerador.embedding_dim | 128 (8); 64 (3) |
| vae | C | 50% | logistic | 11 | limiar | 0.5 (6); 0.2 (2); 0.05 (1); 0.3 (1); 0.4 (1) |
| vae | C | 50% | mlp | 11 | classificador.alpha | 0.0001 (4); 0.01 (4); 0.001 (3) |
| vae | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (7); [32] (3); [64] (1) |
| vae | C | 50% | mlp | 11 | gerador.embedding_dim | 128 (9); 64 (2) |
| vae | C | 50% | mlp | 11 | limiar | 0.5 (5); 0.3 (3); 0.1 (2); 0.05 (1) |
| vae | C | real | logistic | 11 | classificador.C | 0.1 (4); 1 (3); 100 (2); 0.01 (1); 10 (1) |
| vae | C | real | logistic | 11 | gerador.embedding_dim | 64 (6); 128 (5) |
| vae | C | real | logistic | 11 | limiar | 0.1 (3); 0.5 (3); 0.2 (2); 0.3 (2); 0.05 (1) |
| vae | C | real | mlp | 11 | classificador.alpha | 0.0001 (6); 0.001 (3); 0.01 (2) |
| vae | C | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (6); [64, 32] (3); [64] (2) |
| vae | C | real | mlp | 11 | gerador.embedding_dim | 128 (7); 64 (4) |
| vae | C | real | mlp | 11 | limiar | 0.3 (4); 0.2 (2); 0.4 (2); 0.5 (2); 0.1 (1) |
| gan | B | 50% | logistic | 11 | classificador.C | 0.01 (4); 0.1 (3); 1 (2); 10 (1); 100 (1) |
| gan | B | 50% | logistic | 11 | gerador.discriminator_steps | 5 (7); 1 (4) |
| gan | B | 50% | logistic | 11 | limiar | 0.5 (7); 0.4 (2); 0.1 (1); 0.3 (1) |
| gan | B | 50% | mlp | 11 | classificador.alpha | 0.001 (4); 0.01 (4); 0.0001 (3) |
| gan | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (7); [64] (3); [32] (1) |
| gan | B | 50% | mlp | 11 | gerador.discriminator_steps | 5 (8); 1 (3) |
| gan | B | 50% | mlp | 11 | limiar | 0.5 (6); 0.4 (4); 0.1 (1) |
| gan | B | real | logistic | 11 | classificador.C | 1 (4); 0.1 (3); 10 (2); 0.01 (1); 100 (1) |
| gan | B | real | logistic | 11 | gerador.discriminator_steps | 1 (9); 5 (2) |
| gan | B | real | logistic | 11 | limiar | 0.4 (4); 0.1 (3); 0.5 (3); 0.3 (1) |
| gan | B | real | mlp | 11 | classificador.alpha | 0.0001 (6); 0.01 (4); 0.001 (1) |
| gan | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (7); [64, 32] (2); [64] (2) |
| gan | B | real | mlp | 11 | gerador.discriminator_steps | 1 (8); 5 (3) |
| gan | B | real | mlp | 11 | limiar | 0.4 (4); 0.2 (2); 0.3 (2); 0.5 (2); 0.05 (1) |
| gan | C | 50% | logistic | 11 | classificador.C | 0.001 (3); 0.1 (3); 10 (2); 100 (2); 0.01 (1) |
| gan | C | 50% | logistic | 11 | gerador.discriminator_steps | 1 (8); 5 (3) |
| gan | C | 50% | logistic | 11 | limiar | 0.4 (5); 0.5 (4); 0.05 (1); 0.2 (1) |
| gan | C | 50% | mlp | 11 | classificador.alpha | 0.001 (5); 0.0001 (4); 0.01 (2) |
| gan | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (4); [64] (4); [32] (3) |
| gan | C | 50% | mlp | 11 | gerador.discriminator_steps | 1 (8); 5 (3) |
| gan | C | 50% | mlp | 11 | limiar | 0.5 (6); 0.2 (2); 0.4 (2); 0.3 (1) |
| gan | C | real | logistic | 11 | classificador.C | 10 (4); 100 (3); 1 (2); 0.01 (1); 0.1 (1) |
| gan | C | real | logistic | 11 | gerador.discriminator_steps | 1 (9); 5 (2) |
| gan | C | real | logistic | 11 | limiar | 0.1 (3); 0.05 (2); 0.2 (2); 0.4 (2); 0.5 (2) |
| gan | C | real | mlp | 11 | classificador.alpha | 0.0001 (9); 0.001 (1); 0.01 (1) |
| gan | C | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (6); [64, 32] (3); [64] (2) |
| gan | C | real | mlp | 11 | gerador.discriminator_steps | 1 (9); 5 (2) |
| gan | C | real | mlp | 11 | limiar | 0.2 (4); 0.3 (3); 0.4 (2); 0.05 (1); 0.5 (1) |
| privbayes | B | 50% | logistic | 11 | classificador.C | 0.1 (4); 100 (4); 10 (2); 1 (1) |
| privbayes | B | 50% | logistic | 11 | gerador.epsilon | 10 (7); inf (4) |
| privbayes | B | 50% | logistic | 11 | gerador.k | 1 (11) |
| privbayes | B | 50% | logistic | 11 | limiar | 0.5 (6); 0.2 (2); 0.3 (2); 0.1 (1) |
| privbayes | B | 50% | mlp | 11 | classificador.alpha | 0.0001 (6); 0.01 (4); 0.001 (1) |
| privbayes | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64] (7); [64, 32] (3); [32] (1) |
| privbayes | B | 50% | mlp | 11 | gerador.epsilon | 10 (7); inf (4) |
| privbayes | B | 50% | mlp | 11 | gerador.k | 1 (11) |
| privbayes | B | 50% | mlp | 11 | limiar | 0.5 (5); 0.4 (3); 0.1 (1); 0.2 (1); 0.3 (1) |
| privbayes | B | real | logistic | 11 | classificador.C | 100 (4); 0.01 (2); 0.1 (2); 10 (2); 1 (1) |
| privbayes | B | real | logistic | 11 | gerador.epsilon | 10 (5); inf (5); 1 (1) |
| privbayes | B | real | logistic | 11 | gerador.k | 1 (11) |
| privbayes | B | real | logistic | 11 | limiar | 0.1 (3); 0.05 (2); 0.3 (2); 0.4 (2); 0.2 (1); 0.5 (1) |
| privbayes | B | real | mlp | 11 | classificador.alpha | 0.0001 (5); 0.01 (4); 0.001 (2) |
| privbayes | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64, 32] (3); [64] (3) |
| privbayes | B | real | mlp | 11 | gerador.epsilon | inf (7); 10 (3); 1 (1) |
| privbayes | B | real | mlp | 11 | gerador.k | 1 (11) |
| privbayes | B | real | mlp | 11 | limiar | 0.5 (4); 0.2 (3); 0.1 (2); 0.4 (2) |
| privbayes | C | 50% | logistic | 11 | classificador.C | 0.001 (3); 1 (3); 10 (3); 0.1 (2) |
| privbayes | C | 50% | logistic | 11 | gerador.epsilon | 1 (5); 10 (4); inf (2) |
| privbayes | C | 50% | logistic | 11 | gerador.k | 1 (11) |
| privbayes | C | 50% | logistic | 11 | limiar | 0.1 (3); 0.4 (3); 0.3 (2); 0.05 (1); 0.2 (1); 0.5 (1) |
| privbayes | C | 50% | mlp | 11 | classificador.alpha | 0.001 (4); 0.01 (4); 0.0001 (3) |
| privbayes | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64] (4); [64, 32] (2) |
| privbayes | C | 50% | mlp | 11 | gerador.epsilon | 1 (5); 10 (4); inf (2) |
| privbayes | C | 50% | mlp | 11 | gerador.k | 1 (11) |
| privbayes | C | 50% | mlp | 11 | limiar | 0.4 (4); 0.2 (3); 0.3 (2); 0.5 (2) |
| privbayes | C | real | logistic | 11 | classificador.C | 1 (3); 10 (3); 0.1 (2); 100 (2); 0.01 (1) |
| privbayes | C | real | logistic | 11 | gerador.epsilon | 1 (5); 10 (3); inf (3) |
| privbayes | C | real | logistic | 11 | gerador.k | 1 (11) |
| privbayes | C | real | logistic | 11 | limiar | 0.05 (3); 0.2 (3); 0.3 (3); 0.1 (2) |
| privbayes | C | real | mlp | 11 | classificador.alpha | 0.0001 (5); 0.01 (5); 0.001 (1) |
| privbayes | C | real | mlp | 11 | classificador.hidden_layer_sizes | [64] (5); [32] (4); [64, 32] (2) |
| privbayes | C | real | mlp | 11 | gerador.epsilon | 1 (5); 10 (4); inf (2) |
| privbayes | C | real | mlp | 11 | gerador.k | 1 (11) |
| privbayes | C | real | mlp | 11 | limiar | 0.2 (4); 0.1 (3); 0.5 (2); 0.3 (1); 0.4 (1) |
| great | B | 50% | logistic | 11 | classificador.C | 0.1 (4); 1 (2); 10 (2); 100 (2); 0.01 (1) |
| great | B | 50% | logistic | 11 | gerador.amostrador | virgula (11) |
| great | B | 50% | logistic | 11 | gerador.float_precision | 2 (11) |
| great | B | 50% | logistic | 11 | gerador.max_length | 700 (11) |
| great | B | 50% | logistic | 11 | gerador.temperatura | 1.0 (11) |
| great | B | 50% | logistic | 11 | limiar | 0.5 (6); 0.4 (3); 0.2 (1); 0.3 (1) |
| great | B | 50% | mlp | 11 | classificador.alpha | 0.0001 (6); 0.001 (3); 0.01 (2) |
| great | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [32] (4); [64] (4); [64, 32] (3) |
| great | B | 50% | mlp | 11 | gerador.amostrador | virgula (11) |
| great | B | 50% | mlp | 11 | gerador.float_precision | 2 (11) |
| great | B | 50% | mlp | 11 | gerador.max_length | 700 (11) |
| great | B | 50% | mlp | 11 | gerador.temperatura | 1.0 (11) |
| great | B | 50% | mlp | 11 | limiar | 0.5 (7); 0.2 (2); 0.3 (2) |
| great | B | real | logistic | 11 | classificador.C | 0.1 (4); 10 (3); 1 (2); 100 (2) |
| great | B | real | logistic | 11 | gerador.amostrador | virgula (11) |
| great | B | real | logistic | 11 | gerador.float_precision | 2 (11) |
| great | B | real | logistic | 11 | gerador.max_length | 700 (11) |
| great | B | real | logistic | 11 | gerador.temperatura | 1.0 (11) |
| great | B | real | logistic | 11 | limiar | 0.05 (4); 0.5 (4); 0.2 (2); 0.1 (1) |
| great | B | real | mlp | 11 | classificador.alpha | 0.0001 (5); 0.001 (3); 0.01 (3) |
| great | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64, 32] (4); [64] (2) |
| great | B | real | mlp | 11 | gerador.amostrador | virgula (11) |
| great | B | real | mlp | 11 | gerador.float_precision | 2 (11) |
| great | B | real | mlp | 11 | gerador.max_length | 700 (11) |
| great | B | real | mlp | 11 | gerador.temperatura | 1.0 (11) |
| great | B | real | mlp | 11 | limiar | 0.4 (5); 0.3 (2); 0.5 (2); 0.1 (1); 0.2 (1) |
| great | C | 50% | logistic | 11 | classificador.C | 0.01 (3); 0.001 (2); 0.1 (2); 10 (2); 1 (1); 100 (1) |
| great | C | 50% | logistic | 11 | gerador.amostrador | virgula (11) |
| great | C | 50% | logistic | 11 | gerador.float_precision | 2 (11) |
| great | C | 50% | logistic | 11 | gerador.max_length | 700 (11) |
| great | C | 50% | logistic | 11 | gerador.temperatura | 1.0 (11) |
| great | C | 50% | logistic | 11 | limiar | 0.1 (3); 0.4 (3); 0.3 (2); 0.5 (2); 0.2 (1) |
| great | C | 50% | mlp | 11 | classificador.alpha | 0.0001 (4); 0.01 (4); 0.001 (3) |
| great | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (5); [32] (4); [64] (2) |
| great | C | 50% | mlp | 11 | gerador.amostrador | virgula (11) |
| great | C | 50% | mlp | 11 | gerador.float_precision | 2 (11) |
| great | C | 50% | mlp | 11 | gerador.max_length | 700 (11) |
| great | C | 50% | mlp | 11 | gerador.temperatura | 1.0 (11) |
| great | C | 50% | mlp | 11 | limiar | 0.3 (3); 0.5 (3); 0.4 (2); 0.05 (1); 0.1 (1); 0.2 (1) |
| great | C | real | logistic | 11 | classificador.C | 10 (4); 100 (4); 1 (2); 0.01 (1) |
| great | C | real | logistic | 11 | gerador.amostrador | virgula (11) |
| great | C | real | logistic | 11 | gerador.float_precision | 2 (11) |
| great | C | real | logistic | 11 | gerador.max_length | 700 (11) |
| great | C | real | logistic | 11 | gerador.temperatura | 1.0 (11) |
| great | C | real | logistic | 11 | limiar | 0.05 (4); 0.5 (3); 0.1 (1); 0.2 (1); 0.3 (1); 0.4 (1) |
| great | C | real | mlp | 11 | classificador.alpha | 0.0001 (5); 0.001 (5); 0.01 (1) |
| great | C | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (6); [64, 32] (3); [64] (2) |
| great | C | real | mlp | 11 | gerador.amostrador | virgula (11) |
| great | C | real | mlp | 11 | gerador.float_precision | 2 (11) |
| great | C | real | mlp | 11 | gerador.max_length | 700 (11) |
| great | C | real | mlp | 11 | gerador.temperatura | 1.0 (11) |
| great | C | real | mlp | 11 | limiar | 0.4 (5); 0.2 (4); 0.1 (2) |

## Seleção secundária (limiar 0,5)

| metodo | cenario | prevalencia | modelo | n_particoes | parametro | frequência por valor (nº de partições) |
|---|---|---|---|---|---|---|
| real | A | - | logistic | 11 | classificador.C | 1 (4); 10 (3); 0.1 (2); 100 (2) |
| real | A | - | logistic | 11 | limiar | 0.5 (11) |
| real | A | - | mlp | 11 | classificador.alpha | 0.0001 (5); 0.001 (3); 0.01 (3) |
| real | A | - | mlp | 11 | classificador.hidden_layer_sizes | [64] (6); [64, 32] (3); [32] (2) |
| real | A | - | mlp | 11 | limiar | 0.5 (11) |
| adasyn | C | auto | logistic | 11 | classificador.C | 100 (4); 0.001 (2); 0.1 (2); 10 (2); 0.01 (1) |
| adasyn | C | auto | logistic | 11 | gerador.n_neighbors | 5 (5); 3 (4); 7 (2) |
| adasyn | C | auto | logistic | 11 | gerador.sampling_strategy | 0.5 (9); auto (2) |
| adasyn | C | auto | logistic | 11 | limiar | 0.5 (11) |
| adasyn | C | auto | mlp | 11 | classificador.alpha | 0.01 (8); 0.0001 (2); 0.001 (1) |
| adasyn | C | auto | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64, 32] (4); [64] (2) |
| adasyn | C | auto | mlp | 11 | gerador.n_neighbors | 3 (5); 7 (5); 5 (1) |
| adasyn | C | auto | mlp | 11 | gerador.sampling_strategy | 0.5 (7); auto (4) |
| adasyn | C | auto | mlp | 11 | limiar | 0.5 (11) |
| copula | B | 50% | logistic | 11 | classificador.C | 100 (5); 0.01 (2); 1 (2); 0.001 (1); 10 (1) |
| copula | B | 50% | logistic | 11 | gerador.distribuicao | norm (9); truncnorm (2) |
| copula | B | 50% | logistic | 11 | limiar | 0.5 (11) |
| copula | B | 50% | mlp | 11 | classificador.alpha | 0.001 (4); 0.01 (4); 0.0001 (3) |
| copula | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64] (5); [32] (4); [64, 32] (2) |
| copula | B | 50% | mlp | 11 | gerador.distribuicao | norm (8); truncnorm (3) |
| copula | B | 50% | mlp | 11 | limiar | 0.5 (11) |
| copula | B | real | logistic | 11 | classificador.C | 10 (4); 100 (4); 1 (3) |
| copula | B | real | logistic | 11 | gerador.distribuicao | norm (6); truncnorm (5) |
| copula | B | real | logistic | 11 | limiar | 0.5 (11) |
| copula | B | real | mlp | 11 | classificador.alpha | 0.01 (5); 0.0001 (4); 0.001 (2) |
| copula | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (7); [64, 32] (3); [64] (1) |
| copula | B | real | mlp | 11 | gerador.distribuicao | norm (8); truncnorm (3) |
| copula | B | real | mlp | 11 | limiar | 0.5 (11) |
| copula | C | 50% | logistic | 11 | classificador.C | 0.001 (5); 100 (3); 10 (2); 1 (1) |
| copula | C | 50% | logistic | 11 | gerador.distribuicao | truncnorm (6); norm (5) |
| copula | C | 50% | logistic | 11 | limiar | 0.5 (11) |
| copula | C | 50% | mlp | 11 | classificador.alpha | 0.01 (6); 0.001 (3); 0.0001 (2) |
| copula | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (5); [32] (3); [64] (3) |
| copula | C | 50% | mlp | 11 | gerador.distribuicao | truncnorm (6); norm (5) |
| copula | C | 50% | mlp | 11 | limiar | 0.5 (11) |
| copula | C | real | logistic | 11 | classificador.C | 1 (3); 0.01 (2); 0.1 (2); 10 (2); 100 (2) |
| copula | C | real | logistic | 11 | gerador.distribuicao | truncnorm (6); norm (5) |
| copula | C | real | logistic | 11 | limiar | 0.5 (11) |
| copula | C | real | mlp | 11 | classificador.alpha | 0.0001 (8); 0.001 (3) |
| copula | C | real | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (4); [64] (4); [32] (3) |
| copula | C | real | mlp | 11 | gerador.distribuicao | norm (6); truncnorm (5) |
| copula | C | real | mlp | 11 | limiar | 0.5 (11) |
| vae | B | 50% | logistic | 11 | classificador.C | 100 (6); 1 (2); 0.001 (1); 0.1 (1); 10 (1) |
| vae | B | 50% | logistic | 11 | gerador.embedding_dim | 64 (7); 128 (4) |
| vae | B | 50% | logistic | 11 | limiar | 0.5 (11) |
| vae | B | 50% | mlp | 11 | classificador.alpha | 0.01 (6); 0.001 (3); 0.0001 (2) |
| vae | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [32] (8); [64, 32] (2); [64] (1) |
| vae | B | 50% | mlp | 11 | gerador.embedding_dim | 64 (8); 128 (3) |
| vae | B | 50% | mlp | 11 | limiar | 0.5 (11) |
| vae | B | real | logistic | 11 | classificador.C | 0.1 (8); 0.01 (2); 10 (1) |
| vae | B | real | logistic | 11 | gerador.embedding_dim | 128 (6); 64 (5) |
| vae | B | real | logistic | 11 | limiar | 0.5 (11) |
| vae | B | real | mlp | 11 | classificador.alpha | 0.01 (5); 0.0001 (3); 0.001 (3) |
| vae | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (7); [64, 32] (2); [64] (2) |
| vae | B | real | mlp | 11 | gerador.embedding_dim | 64 (8); 128 (3) |
| vae | B | real | mlp | 11 | limiar | 0.5 (11) |
| vae | C | 50% | logistic | 11 | classificador.C | 1 (5); 100 (3); 0.001 (2); 10 (1) |
| vae | C | 50% | logistic | 11 | gerador.embedding_dim | 128 (7); 64 (4) |
| vae | C | 50% | logistic | 11 | limiar | 0.5 (11) |
| vae | C | 50% | mlp | 11 | classificador.alpha | 0.01 (7); 0.001 (3); 0.0001 (1) |
| vae | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (7); [32] (2); [64] (2) |
| vae | C | 50% | mlp | 11 | gerador.embedding_dim | 128 (9); 64 (2) |
| vae | C | 50% | mlp | 11 | limiar | 0.5 (11) |
| vae | C | real | logistic | 11 | classificador.C | 1 (6); 10 (2); 100 (2); 0.1 (1) |
| vae | C | real | logistic | 11 | gerador.embedding_dim | 128 (7); 64 (4) |
| vae | C | real | logistic | 11 | limiar | 0.5 (11) |
| vae | C | real | mlp | 11 | classificador.alpha | 0.0001 (9); 0.001 (2) |
| vae | C | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64, 32] (5); [64] (1) |
| vae | C | real | mlp | 11 | gerador.embedding_dim | 128 (6); 64 (5) |
| vae | C | real | mlp | 11 | limiar | 0.5 (11) |
| gan | B | 50% | logistic | 11 | classificador.C | 0.01 (5); 0.1 (2); 1 (2); 10 (1); 100 (1) |
| gan | B | 50% | logistic | 11 | gerador.discriminator_steps | 1 (7); 5 (4) |
| gan | B | 50% | logistic | 11 | limiar | 0.5 (11) |
| gan | B | 50% | mlp | 11 | classificador.alpha | 0.0001 (6); 0.01 (3); 0.001 (2) |
| gan | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (7); [64] (3); [32] (1) |
| gan | B | 50% | mlp | 11 | gerador.discriminator_steps | 5 (7); 1 (4) |
| gan | B | 50% | mlp | 11 | limiar | 0.5 (11) |
| gan | B | real | logistic | 11 | classificador.C | 10 (4); 100 (4); 1 (2); 0.1 (1) |
| gan | B | real | logistic | 11 | gerador.discriminator_steps | 1 (8); 5 (3) |
| gan | B | real | logistic | 11 | limiar | 0.5 (11) |
| gan | B | real | mlp | 11 | classificador.alpha | 0.01 (5); 0.0001 (3); 0.001 (3) |
| gan | B | real | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (5); [64] (4); [32] (2) |
| gan | B | real | mlp | 11 | gerador.discriminator_steps | 1 (7); 5 (4) |
| gan | B | real | mlp | 11 | limiar | 0.5 (11) |
| gan | C | 50% | logistic | 11 | classificador.C | 0.1 (4); 1 (3); 100 (2); 0.001 (1); 10 (1) |
| gan | C | 50% | logistic | 11 | gerador.discriminator_steps | 1 (9); 5 (2) |
| gan | C | 50% | logistic | 11 | limiar | 0.5 (11) |
| gan | C | 50% | mlp | 11 | classificador.alpha | 0.01 (5); 0.0001 (3); 0.001 (3) |
| gan | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64, 32] (4); [64] (2) |
| gan | C | 50% | mlp | 11 | gerador.discriminator_steps | 1 (7); 5 (4) |
| gan | C | 50% | mlp | 11 | limiar | 0.5 (11) |
| gan | C | real | logistic | 11 | classificador.C | 0.1 (3); 0.01 (2); 1 (2); 10 (2); 100 (2) |
| gan | C | real | logistic | 11 | gerador.discriminator_steps | 1 (6); 5 (5) |
| gan | C | real | logistic | 11 | limiar | 0.5 (11) |
| gan | C | real | mlp | 11 | classificador.alpha | 0.0001 (7); 0.001 (2); 0.01 (2) |
| gan | C | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (7); [64, 32] (4) |
| gan | C | real | mlp | 11 | gerador.discriminator_steps | 1 (6); 5 (5) |
| gan | C | real | mlp | 11 | limiar | 0.5 (11) |
| privbayes | B | 50% | logistic | 11 | classificador.C | 100 (4); 0.01 (2); 0.1 (2); 10 (2); 0.001 (1) |
| privbayes | B | 50% | logistic | 11 | gerador.epsilon | 10 (6); inf (5) |
| privbayes | B | 50% | logistic | 11 | gerador.k | 1 (11) |
| privbayes | B | 50% | logistic | 11 | limiar | 0.5 (11) |
| privbayes | B | 50% | mlp | 11 | classificador.alpha | 0.0001 (6); 0.01 (4); 0.001 (1) |
| privbayes | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64] (8); [64, 32] (3) |
| privbayes | B | 50% | mlp | 11 | gerador.epsilon | 10 (6); inf (5) |
| privbayes | B | 50% | mlp | 11 | gerador.k | 1 (11) |
| privbayes | B | 50% | mlp | 11 | limiar | 0.5 (11) |
| privbayes | B | real | logistic | 11 | classificador.C | 100 (6); 10 (3); 0.1 (2) |
| privbayes | B | real | logistic | 11 | gerador.epsilon | inf (5); 10 (4); 1 (2) |
| privbayes | B | real | logistic | 11 | gerador.k | 1 (11) |
| privbayes | B | real | logistic | 11 | limiar | 0.5 (11) |
| privbayes | B | real | mlp | 11 | classificador.alpha | 0.0001 (5); 0.01 (5); 0.001 (1) |
| privbayes | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64] (4); [64, 32] (2) |
| privbayes | B | real | mlp | 11 | gerador.epsilon | 10 (5); inf (5); 1 (1) |
| privbayes | B | real | mlp | 11 | gerador.k | 1 (11) |
| privbayes | B | real | mlp | 11 | limiar | 0.5 (11) |
| privbayes | C | 50% | logistic | 11 | classificador.C | 1 (3); 10 (3); 0.1 (2); 0.001 (1); 0.01 (1); 100 (1) |
| privbayes | C | 50% | logistic | 11 | gerador.epsilon | 1 (6); inf (4); 10 (1) |
| privbayes | C | 50% | logistic | 11 | gerador.k | 1 (11) |
| privbayes | C | 50% | logistic | 11 | limiar | 0.5 (11) |
| privbayes | C | 50% | mlp | 11 | classificador.alpha | 0.0001 (4); 0.001 (4); 0.01 (3) |
| privbayes | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [32] (6); [64] (5) |
| privbayes | C | 50% | mlp | 11 | gerador.epsilon | 10 (4); inf (4); 1 (3) |
| privbayes | C | 50% | mlp | 11 | gerador.k | 1 (11) |
| privbayes | C | 50% | mlp | 11 | limiar | 0.5 (11) |
| privbayes | C | real | logistic | 11 | classificador.C | 0.1 (3); 10 (3); 100 (3); 0.01 (1); 1 (1) |
| privbayes | C | real | logistic | 11 | gerador.epsilon | 10 (6); 1 (4); inf (1) |
| privbayes | C | real | logistic | 11 | gerador.k | 1 (11) |
| privbayes | C | real | logistic | 11 | limiar | 0.5 (11) |
| privbayes | C | real | mlp | 11 | classificador.alpha | 0.0001 (6); 0.01 (3); 0.001 (2) |
| privbayes | C | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (4); [64, 32] (4); [64] (3) |
| privbayes | C | real | mlp | 11 | gerador.epsilon | 1 (5); 10 (4); inf (2) |
| privbayes | C | real | mlp | 11 | gerador.k | 1 (11) |
| privbayes | C | real | mlp | 11 | limiar | 0.5 (11) |
| great | B | 50% | logistic | 11 | classificador.C | 0.01 (4); 0.1 (3); 1 (2); 10 (1); 100 (1) |
| great | B | 50% | logistic | 11 | gerador.amostrador | virgula (11) |
| great | B | 50% | logistic | 11 | gerador.float_precision | 2 (11) |
| great | B | 50% | logistic | 11 | gerador.max_length | 700 (11) |
| great | B | 50% | logistic | 11 | gerador.temperatura | 1.0 (11) |
| great | B | 50% | logistic | 11 | limiar | 0.5 (11) |
| great | B | 50% | mlp | 11 | classificador.alpha | 0.001 (4); 0.01 (4); 0.0001 (3) |
| great | B | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64] (5); [32] (3); [64, 32] (3) |
| great | B | 50% | mlp | 11 | gerador.amostrador | virgula (11) |
| great | B | 50% | mlp | 11 | gerador.float_precision | 2 (11) |
| great | B | 50% | mlp | 11 | gerador.max_length | 700 (11) |
| great | B | 50% | mlp | 11 | gerador.temperatura | 1.0 (11) |
| great | B | 50% | mlp | 11 | limiar | 0.5 (11) |
| great | B | real | logistic | 11 | classificador.C | 0.1 (4); 100 (3); 10 (2); 0.01 (1); 1 (1) |
| great | B | real | logistic | 11 | gerador.amostrador | virgula (11) |
| great | B | real | logistic | 11 | gerador.float_precision | 2 (11) |
| great | B | real | logistic | 11 | gerador.max_length | 700 (11) |
| great | B | real | logistic | 11 | gerador.temperatura | 1.0 (11) |
| great | B | real | logistic | 11 | limiar | 0.5 (11) |
| great | B | real | mlp | 11 | classificador.alpha | 0.001 (4); 0.01 (4); 0.0001 (3) |
| great | B | real | mlp | 11 | classificador.hidden_layer_sizes | [32] (5); [64, 32] (4); [64] (2) |
| great | B | real | mlp | 11 | gerador.amostrador | virgula (11) |
| great | B | real | mlp | 11 | gerador.float_precision | 2 (11) |
| great | B | real | mlp | 11 | gerador.max_length | 700 (11) |
| great | B | real | mlp | 11 | gerador.temperatura | 1.0 (11) |
| great | B | real | mlp | 11 | limiar | 0.5 (11) |
| great | C | 50% | logistic | 11 | classificador.C | 0.001 (4); 1 (3); 0.01 (2); 0.1 (1); 100 (1) |
| great | C | 50% | logistic | 11 | gerador.amostrador | virgula (11) |
| great | C | 50% | logistic | 11 | gerador.float_precision | 2 (11) |
| great | C | 50% | logistic | 11 | gerador.max_length | 700 (11) |
| great | C | 50% | logistic | 11 | gerador.temperatura | 1.0 (11) |
| great | C | 50% | logistic | 11 | limiar | 0.5 (11) |
| great | C | 50% | mlp | 11 | classificador.alpha | 0.01 (5); 0.0001 (3); 0.001 (3) |
| great | C | 50% | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (6); [32] (3); [64] (2) |
| great | C | 50% | mlp | 11 | gerador.amostrador | virgula (11) |
| great | C | 50% | mlp | 11 | gerador.float_precision | 2 (11) |
| great | C | 50% | mlp | 11 | gerador.max_length | 700 (11) |
| great | C | 50% | mlp | 11 | gerador.temperatura | 1.0 (11) |
| great | C | 50% | mlp | 11 | limiar | 0.5 (11) |
| great | C | real | logistic | 11 | classificador.C | 10 (4); 100 (4); 0.01 (1); 0.1 (1); 1 (1) |
| great | C | real | logistic | 11 | gerador.amostrador | virgula (11) |
| great | C | real | logistic | 11 | gerador.float_precision | 2 (11) |
| great | C | real | logistic | 11 | gerador.max_length | 700 (11) |
| great | C | real | logistic | 11 | gerador.temperatura | 1.0 (11) |
| great | C | real | logistic | 11 | limiar | 0.5 (11) |
| great | C | real | mlp | 11 | classificador.alpha | 0.0001 (6); 0.001 (4); 0.01 (1) |
| great | C | real | mlp | 11 | classificador.hidden_layer_sizes | [64, 32] (7); [32] (2); [64] (2) |
| great | C | real | mlp | 11 | gerador.amostrador | virgula (11) |
| great | C | real | mlp | 11 | gerador.float_precision | 2 (11) |
| great | C | real | mlp | 11 | gerador.max_length | 700 (11) |
| great | C | real | mlp | 11 | gerador.temperatura | 1.0 (11) |
| great | C | real | mlp | 11 | limiar | 0.5 (11) |