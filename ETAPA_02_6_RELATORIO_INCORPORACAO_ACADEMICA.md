# Etapa 2.6 — Incorporação acadêmica da fase pré-MCMC

Branch local `etapa-02-pre-mcmc`, em `b61561df828442ea420d80c5f5af01d3b528d5cd`. Versão para avaliação central, sem commit.

## 1 Estrutura do capítulo

O [Capítulo 5](tcc/05_resultados_pre_mcmc.md) mantém as sete seções propostas. A argumentação parte do suporte das exposições e da base temporal (5.1), examina a escala e os momentos das distribuições a priori (5.2), localiza a origem das predições negativas (5.3) e interpreta a dispersão regional admitida (5.4). A harmonização das contribuições (5.5) fundamenta a especificação e a validação do par (5.6). As limitações que condicionam a comparação posterior encerram o capítulo (5.7).

## 2 Seleção das evidências

A condição de existência dos momentos explica por que alterar somente o centro seria insuficiente. O contraste de cauda de `Channel2` mostra a consequência da escala hierárquica. Para a negatividade, a frequência, a massa e a compensação na soma semanal respondem a perguntas distintas. A comparação pareada de C4 com A3 foi mantida separada da simulação ampliada de A3. A escolha de H2 considera a amplitude entre mercados e a mudança da média ao aumentar a dispersão. O pareamento em D é delimitado pelas diferenças de forma e pela amplitude das componentes alheias à mídia. Incluiu-se um caso de cancelamento numérico para distinguir erros de subtração de conversões preditas abaixo de zero.

Foram omitidos inventários de execuções, séries completas de perturbações, contagens de testes como argumento científico e gráficos redundantes com os contrastes selecionados.

## 3 Alterações no Capítulo 3

O [Capítulo 3 atualizado](tcc/03_material_e_metodos.md) distingue a EDA e a validação concluídas da estimação futura (3.1 e 3.8). Registra as variáveis efetivamente incluídas, a variação regional dos coeficientes dos controles e da promoção e a ausência da modalidade de alcance e frequência (3.2 e 3.4). Conserva a proposta inicial como antecedente e especifica a base K13, as transformações e as distribuições aprovadas (3.5). Explicita agregação, retirada integral e cenário de referência (3.6), proteção da resposta, escala na grade preenchida e condições para eventual reajuste (3.7). A Seção 3.3 e a Tabela 1 foram preservadas. A derivação da calibração e os resultados das triagens ficaram no Capítulo 5.

## 4 Tabelas e figuras

| Elemento | Evidência selecionada | Fonte imediata |
|:--|:--|:--|
| Tabela 6 | Contraste H1–H3 em um canal e negatividade no painel | [Resumo V2](docs/pre_mcmc/evidencias/243_resumo.md) e escalas da [especificação](docs/pre_mcmc/ETAPA_02_4_6_ESPECIFICACAO_CIENTIFICA.md) |
| Tabela 7 | Média e CV integrados, diferenças relativas de mediana e largura nos seis canais | [Contribuições](docs/pre_mcmc/evidencias/contribuicoes.csv) e transcrição arredondada da especificação |

As duas tabelas foram incorporadas ao [catálogo](tcc/controle_de_elementos.csv) com origens e hashes. Os 12 registros anteriores foram preservados integralmente. As sete figuras existentes permanecem suficientes para a EDA. Nenhuma figura foi criada ou alterada. O README passou a apontar para o capítulo e para o total de 14 elementos.

## 5 Referências

O Capítulo 5 retoma Sun et al. (2017) para a modelagem geográfica e Gelman et al. (2013) para a avaliação preditiva a priori. O Capítulo 3 mantém também Chen et al. (2018), Jin et al. (2017) e a documentação do Google Meridian. Os números e critérios do estudo provêm das fontes internas da seção seguinte. A [bibliografia](tcc/referencias.md) foi preservada, sem inclusão de referências ou atualização presumida de datas.

## 6 Rastreabilidade científica

Prevalece o [JSON congelado](configs/pre_mcmc.json), em especial `knots`, `enable_aks`, `split`, `modelo` e `modelos` com parâmetros e efeitos efetivos. A [matriz de decisões](docs/pre_mcmc/ETAPA_02_4_6_MATRIZ_DECISOES.csv) fornece os códigos D e a [matriz científica](docs/pre_mcmc/ETAPA_02_4_7_RASTREABILIDADE_CIENTIFICA.csv) relaciona os identificadores do [notebook 02](notebooks/02_MMM_PRE_MCMC_COMPLETO.ipynb) às fontes históricas. Os arquivos abreviados abaixo encontram-se em `docs/pre_mcmc/evidencias/`.

| Trecho | Decisões | Evidências e células do notebook |
|:--|:--|:--|
| 3.4–3.7 e 5.1, desenho e posto | D01–D03, D21 | JSON, Capítulo 4, Tabela 5 e bloco 02, inclusive `c02-equacao` |
| 5.2, momentos, âncora e triagem | D04–D06 | `c04-abertura`, bloco 05, em especial `c05-centro-cauda` e `c05-restante` |
| 5.3, frequência, sinal e agregação | D06 | `241_resumo.md`, `c06-gravidade`, `c06-geografia` |
| 5.3, contrastes e escolha de C4 | D07 | `242_relatorio.md`, `242_resumo.md`, `c07-diagnostico-f`, `c07-decisao-c4` |
| 5.4, regularização e mudança de média | D08–D10 | `243_resumo.md`, `c08-percentis`, `c08-dispersao` |
| 5.5, suporte, inversão e quadratura | D12–D14 | `c09-escolha-parametro`, `c10-inversao`, `c11-erro`, `momentos.csv`, `convergencia.csv`, `contribuicoes.csv` |
| 5.6, distribuição preditiva nacional | D15 | `ppc_500.csv`, `decisao_500.json`, `c11-parada`, `c11-encerramento` |
| 3.6, 3.7 e 5.6, isolamento e retiradas | D11, D17 | `c12-colab`, `c12-reconciliar` e [validação final](docs/pre_mcmc/ETAPA_02_4_6_VALIDACAO_FINAL.md) |
| 5.7 e desdobramentos futuros | D16, D18–D21 | `nao_midia.csv`, `c11-competicao` e [plano posterior](docs/pre_mcmc/ETAPA_02_4_6_PLANO_ESTIMACAO_POSTERIOR.md) |

## 7 Limitações e pendências

- A chamada Google, [s. d.]a no Capítulo 3 coexiste com entradas de 2026 na bibliografia. O [registro auxiliar](docs/proveniencia/referencias_auxiliares_capitulos_3_4.md) usa identificadores sem data. A correspondência entre versões, datas e letras dos capítulos 3 e 4 requer revisão bibliográfica conjunta. O PDF parcial foi consultado por extração textual pontual, sem revisão visual ou alteração.
- A configuração nacional declara `log_normal` no modelo comum, mas o contexto nacional resolve `normal` com coeficiente diretamente lognormal e dispersões geográficas efetivas nulas. A distinção está documentada na especificação. Os parâmetros geográficos inativos não foram interpretados como heterogeneidade nacional.
- O resumo histórico da etapa 2.4.3 ainda chama H2 de provisória. A aprovação posterior e o JSON fixam H2 para o piloto. As verificações do Colab da fase pré-MCMC são distintas da validação da interface da EDA mencionada no README.
- O teste `test_editorial_figures_and_tables` em `tests/test_integrity.py` exige exatamente 12 registros. Essa asserção é incompatível com as duas novas tabelas. A revisão do teste e do exportador histórico que reescreve o catálogo fica pendente por estar fora do escopo de edição. O hash da Tabela 1 no catálogo mantém a convenção histórica do manifesto inicial.
- Os diagnósticos de A2 têm limitações de precisão. A calibração depende da amostra e a harmonização é marginal. O desempenho em DEV e B, a convergência, a atribuição posterior e a robustez continuam em aberto.

## 8 Preservação metodológica e conferência

Mantiveram-se GEO-K13 C4/H2 e NAT-K13 D, 110 semanas de treinamento, 15 DEV e 31 de teste B, com a máscara A separada. O eventual reajuste em 125 semanas continua condicionado à avaliação das escalas. A conferência editorial comparou as linhas da Tabela 1 com a cópia anterior, os valores das novas tabelas com os registros históricos e os hashes dos novos elementos com os arquivos correspondentes. Não houve recálculo de resultados, execução de notebooks, testes experimentais ou MCMC.

Não foram alterados os capítulos 1, 2 e 4, o PDF, as evidências originais, o código, os dados, as distribuições configuradas ou as reservas. Foram preservadas as diferenças preexistentes do Git, inclusive as terminações de linha. Nenhum commit, merge ou publicação foi realizado.
