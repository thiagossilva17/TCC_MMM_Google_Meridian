# Etapa 2.6.1 — Validação editorial final

**Resultado** – Cinco verificações aprovadas no diretório local e repetidas com sucesso em cópia isolada do índice Git. Base `b61561df828442ea420d80c5f5af01d3b528d5cd`, branch `etapa-02-pre-mcmc`. O arquivo `COMMIT.txt` da entrega identifica a revisão local.

## Ajustes acadêmicos

A Seção 3.5 explicita a média logarítmica e o desvio-padrão de 0,5 do centro de mídia GEO. A Seção 3.8 registra Meridian 2.1.0, revisão fixada, Python, JAX, CPU, precisão e caminho do JSON. A Seção 5.3 compara a frequência de A3 ao limite histórico de cinco pontos percentuais acima do treinamento, com a ressalva de que a regra operacional não estabelece superioridade. Não se alteraram as decisões científicas.

## Preservação

O registro adicional `docs/pre_mcmc/preservacao_academica_2_6_1.json` distingue os hashes de base, da entrega 2.6 e da revisão final. A seção 3.3 e as tabelas históricas continuam vinculadas aos registros anteriores. Os hashes de destino das tabelas 1, 6 e 7 refletem os capítulos atualizados no commit. Os demais registros permanecem intactos. As fontes das tabelas 6 e 7 foram verificadas por SHA-256 e os valores foram confrontados com os resumos históricos, respeitado o arredondamento editorial.

O commit anterior `007f487` retirou um travessão no Capítulo 1. Para conferir o inventário original, o teste exige a redação resultante e reconstitui somente essa diferença em memória. Os testes reconhecem textos com finais de linha CRLF uniformes na cópia de trabalho e conferem a versão LF do repositório. Nenhum manifesto histórico foi atualizado. A proteção do exportador interrompe a execução antes da conversão de figuras se o catálogo ou o Capítulo 5 já existir.

## Verificações

| Função em tests/test_integrity.py | Local | Índice isolado |
|:--|:--|:--|
| test_academic_preservation | Aprovada | Aprovada |
| test_editorial_figures_and_tables | Aprovada | Aprovada |
| test_navigation_and_independence | Aprovada | Aprovada |
| test_migrated_hashes | Aprovada | Aprovada |
| test_export_guard | Aprovada | Aprovada |

O Python 3.14.4 disponível executou as funções com `unittest.FunctionTestCase`. O ambiente local não dispunha de pytest, NumPy ou pandas. As leituras das tabelas editoriais passaram a usar a biblioteca padrão, com as mesmas tolerâncias de conferência da EDA. A proteção contra sobrescrita foi testada em catálogo temporário. Os dois notebooks principais foram lidos estaticamente. O ZIP inclui o executor e os registros de saída em `validacao/`.

A aprovação restringe-se às verificações listadas. Não houve execução da suíte completa, notebooks, experimentos, simulações ou MCMC. Não houve alteração de código científico, dados, priors, reservas, PDF ou capítulos 1, 2 e 4. A pendência de harmonização bibliográfica indicada na Etapa 2.6 permanece fora deste escopo. Nenhum push, merge ou início da Etapa 3.
