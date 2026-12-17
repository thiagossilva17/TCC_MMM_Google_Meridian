# Etapa 2.4.7 · Consolidação narrativa e pedagógica pré-MCMC

**Situação da entrega** · Para avaliação da conversa central. A Etapa 2 continua aguardando deliberação. Nenhuma estimação posterior foi iniciada.

## O que se procurou preservar

O objetivo foi reconstruir como se chegou a GEO-K13 C4/H2 e NAT-K13 D nos seis canais. O caderno combina retrospectiva científica, leitura de resultados congelados e interpretação para Marketing Science. A pergunta orientadora é quanto a hierarquia regional poderá alterar a atribuição e a reconstrução semanal nacional quando as priors de mídia tiverem regularização aproximadamente comparável.

A exposição abre com a campanha coincidente com uma promoção. Os capítulos 00–02 levam da EDA às unidades, às máscaras e aos estimandos. Os capítulos 03–05 separam o problema do centro do problema dos momentos. Os capítulos 06–08 passam do sinal local aos componentes e à heterogeneidade. Nos capítulos 09–11, denominador, dependência entre mercados e viabilidade dão sentido à harmonização. O capítulo 12 identifica o contrato e a validação efetiva. O capítulo 13 retoma a pergunta original, separando o aprendido das questões futuras.

## Insumos, precedência e integridade

O inventário registra os nomes relativos, tamanhos, hashes e as variantes locais. O perfil pedagógico fornecido na conversa orientou a edição e foi excluído dos artefatos. Na EDA, as cópias externa e do repositório têm 122 e 136 células. Os dois guias didáticos também diferem em bytes mesmo após normalização em memória das quebras de linha. A ponte científica usa os resultados preservados no repositório, com o notebook externo e o guia como referências editoriais. Não se refez a EDA.

Foram distinguidos os notebooks 02 a 07 com saídas dos arquivos de preparação. Nos pares 02 e 03, as células de código correspondem nas duas cópias. Nos pares 04 e 06 há diferenças. O 05 sem sufixo na pasta externa tem saídas e células de diagnóstico e correção. A cópia V2 na subpasta é o roteiro corrigido sem saídas. As 8 figuras da versão executada são idênticas às do resultado final. As duas variantes 07 têm o mesmo código e diferem nas saídas. Para a validação vale o arquivo Colab posterior. No conjunto 02–06 foram localizados 20 PNGs embutidos idênticos aos respectivos resultados. O inventário preserva as correspondências e os totais por notebook.

A auditoria verificou o CRC dos sete ZIPs de resultados, entrega e validação. Os seis manifestos disponíveis cobrem exatamente 1.345 entradas com SHA256 coincidente. O ZIP da 2.2 não traz manifesto global. Sua revisão 02.2.1 está em `proveniencia.json`, a célula de índice 17 do notebook 02 coincide com a V2 e o SHA256 do texto do programa científico embutido coincide com o recibo. Foram registrados hashes locais dos 19 membros. A nota de correção de API descreve uma versão anterior com falha, superada pela execução V2. O teste local `tests/test_meridian_pre_mcmc.py` permanece na versão original do índice, diferente da cópia corrigida usada no Colab da 2.2. O relatório 2.4.6 já distingue isso. A validação final usa os testes do pacote protegido próprio.

C4 de 2.4.2 coincide com a referência nas dependências V2 de 2.4.3. H2 de 2.4.3 é idêntico a `GEO_H2.json` de 2.4.5.1. O módulo de produto direto coincide em V2, 2.4.5.1 e no repositório. O hash do programa original em `atualizacao` de 2.4.3 identifica o estado anterior à correção. Usou-se a implementação V2 para o método corrigido. Os arquivos preliminares, parciais, de diagnóstico e checkpoints ficaram fora da seleção de resultados.

As duas cópias do ZIP de entrega 2.4.6 coincidem. Seus 32 membros declarados são idênticos aos locais. O hash de entrada da validação corresponde ao ZIP de dependências protegido e os 14 hashes de `insumos.json` correspondem a seus membros. O painel protegido desse pacote é distinto do painel original. Não se deve apontar o construtor para a raiz com respostas verdadeiras. A validação confrontou a cópia protegida, que conserva as covariáveis e já traz sentinelas. Nesta consolidação, painéis foram tratados apenas como bytes para integridade. Não se leram respostas para análise ou pontuação.

O relatório de entrega 2.4.6 descrevia a validação Colab como pendente. O recibo posterior registra sete estados positivos e conclusão técnica, sem inferência. A condição provisória de H2 e da candidata nacional nos relatórios intermediários foi superada pelo contrato aprovado. O inventário registra integridade local, sem afirmar autenticidade por assinatura externa.

## Evidências e auditoria científica

| Investigação | Evidência que sustenta o passo seguinte | Limite de interpretação |
|---|---|---|
| EDA e 2.1.3 | O R² GEO das impressões de Channel3 cai de 0,390 para 0,005 por habitante. A mediana semanal GEO de PRIOR-0 corresponde a 3,13 vezes a observada no treino. | A EDA abrangeu o calendário integral. A não é o suporte do par K13. |
| 2.2 e 2.3 | A1 preserva a divergência da média com a escala regional 1. A2 reduz o P95 de Channel2 de 41,56% para 6,50%. A3 altera o bloco não mídia. | A âncora depende do treino. A1 e A2 nacionais compartilham a execução. |
| 2.4.1 | Em A3, 7,015% de réplicas negativas locais e 73,880% de pares draw–semana com negativo local e soma não negativa. | A frase “caiu da faixa” é ambígua. 7,788% fica dentro de 6,267% a 7,810% para repetições curtas, como registra 2.4.2. A faixa difere do IC da execução ampliada. |
| 2.4.2 | C4 reduz a taxa em 4,60 p.p. e a massa em 2,74 p.p. do KPI no contraste pareado próprio. | F3, F4, C1, C2 e C4 passaram a triagem. C3 coincide com F3. As estimativas de A3 de outros fluxos não são o denominador desse contraste. |
| 2.4.3 | V2 preserva incrementos pequenos. P90/P10 mediano de Channel0 é 1,493 em H2. | H1 é referência histórica e H3, sensibilidade futura que altera também a média. |
| 2.4.4 e 2.4.5 | A contribuição nativa envolve as 156 semanas preenchidas. O produto de fatores independentes exige CV regional alvo maior que o do peso nacional para solução não degenerada. | Pareceres de desenho. O piso de DP log é operacional. |
| 2.4.5.1 | D em todos os canais, estabilidade 16 → 32, PPC nacional encerrado em 500, razão de amplitude K13 de 4,597. | A equivalência dos dois momentos não elimina diferenças de forma ou de componentes não mídia. |
| 2.4.6 | `oficial.json` e `configs/pre_mcmc.json` coincidem byte a byte. As localizações e escalas NAT coincidem nos seis canais com `parametros.csv`. A verificação recuperada de exclusão tem máximo reservado zero. | Um ponto da conjunta e um draw técnico de prior por modelo não testam convergência ou validade causal. |

Os testes documentais incluíram os nomes e a ordem dos canais, parâmetros resolvidos de mídia, 13 nós, assinatura cronológica de 110 datas, máscaras DEV e B disjuntas com 15 e 31 datas, integridade do contrato incorporado e leitura da decisão de 500 draws. Equações e unidades foram revistas contra os pareceres e o código histórico. Os números das tabelas derivam de seleção e formatação dos registros. As intervenções metodológicas permanecem aquelas já aprovadas. A leitura bibliográfica se limita às referências registradas no parecer 2.4.4.

## Edição e auditoria pedagógica

A matriz separada emprega os identificadores a seguir.

| Nº | Mecanismo | Nº | Mecanismo |
|---|---|---|---|
| 1 | Problema antes da técnica | 8 | Contexto de negócio |
| 2 | Intuição antes da formalização | 9 | Conexão com conhecimento anterior |
| 3 | Analogia estrutural | 10 | Encadeamento discursivo |
| 4 | Exemplo numérico | 11 | Progressão de descobertas |
| 5 | Contraste | 12 | Evidência próxima da explicação |
| 6 | Representação visual | 13 | Limites de interpretação |
| 7 | Interpretação de evidência real | 14 | Consolidação e verificação |

A matriz tem uma linha para cada um dos 14 capítulos. Registra os mecanismos aplicados, quatro campos com evidência das camadas de compreensão, limites e aprimoramentos. A revisão acrescentou exemplos calculáveis de escala, separou o eixo regional do eixo de sorteios, recuperou o valor encoberto pela legenda de 2.2 e ligou a concentração das parcelas à exposição. Para evitar sugerir eficácia individual, a pergunta de transferência do capítulo 08 inverte a classificação de mercados ao mudar o peso da execução. Há cinco perguntas com respostas comentadas. Não se infere aprendizagem empiricamente demonstrada.

As 31 saídas têm uma única evidência por célula, sempre seguida de Markdown interpretativo. A matriz científica traz 102 linhas, uma por identificador, inclusive para fundamentos e excertos. O inventário associa cada saída à interpretação seguinte. As 11 figuras são PNGs originais, sem redesenho, selecionadas entre as 45 figuras dos cinco ZIPs de resultados. Foram privilegiadas comparações essenciais à decisão. Outros gráficos e resultados intermediários permanecem nos arquivos históricos.

## Computação e reprodução

O notebook contém 102 células, 69 Markdown e 33 de código, com 20 saídas textuais e 11 imagens. Há dez blocos Python documentais, com recortes das rotinas para alinhamento, previsão, ancoragem, precisão, gráfico e estatística de heterogeneidade, produto direto, momentos, quadratura e construção. A indentação externa dos excertos foi removida quando necessário para leitura. As células executáveis apenas formatam valores históricos, reexibem imagens por hash, fazem ilustrações ou definem funções. A extração documental de médias foi conferida contra o ZIP 2.4.5.1 sem nova integração.

O JSON passou no esquema oficial nbformat 4.5 via JSON Schema Draft 4. Foram conferidos IDs únicos, contadores nulos, sintaxe dos 33 códigos e dos dez recortes, referências entre matrizes e células, integridade dos PNGs por SHA256 e decodificação integral por libpng. O teste sequencial em Python reproduziu o texto das saídas e interceptou a apresentação das imagens com um adaptador de teste para IPython, verificando os bytes reexibidos. Não houve execução em kernel Jupyter, renderização remota no GitHub ou validação visual em Colab. Os originais selecionados foram inspecionados visualmente. Os links bibliográficos foram conferidos no texto da referência local, sem teste de disponibilidade externa.

As saídas estáticas bastam para leitura. Para reexibir as figuras após limpar as saídas em memória, a função busca a edição salva com os PNGs no diretório de trabalho ou em `notebooks/`. Limpar e salvar por cima da única cópia removeria as imagens. O ZIP de entrega conserva a original. Reproduzir a ciência dependeria das rotinas e entradas protegidas históricas, do ambiente compatível e de autorização própria. Não se executaram notebooks históricos, prior predictive checks, harmonização, estimação, refit ou métricas de reserva.

## Lacunas e escopo local

O relatório inicial com sufixo (1) aponta para imagens não fornecidas como pacote de resultados da 2.1.3. Usaram-se os resumos numéricos e a comparação histórica de 2.2. A taxa local de PRIOR-0 no recorte comum e os incrementos por canal nesse recorte não foram inferidos de outros suportes. Em A2 restam 13 critérios históricos de precisão em aberto. Há incerteza de caudas e de eventos raros. Os resumos H2 usados na harmonização não contêm os draws conjuntos do total pago nem a amplitude por draw. O notebook não reconstrói esses objetos.

Branch `etapa-02-pre-mcmc`, HEAD `27e8f94b3bd6ef93355ee92dc7a304d1b6d3c055`. Antes da atividade havia 330 entradas ` M`, uma `AM`, uma `A ` e 30 `??`. Ignorando CR no fim da linha, o diff não preparado preexistente se restringe a `src/pre_mcmc.py`. Os 381 arquivos preexistentes inventariados na árvore de trabalho preservaram seus hashes. O índice e HEAD não mudaram. Foram acrescentados somente os cinco documentos abaixo e o ZIP ignorado pelo Git, com manifesto SHA256 interno. O inventário contém o estado Git detalhado. Não houve operações de publicação ou alteração do histórico.

- `notebooks/02_MMM_PRE_MCMC_COMPLETO.ipynb`
- `docs/pre_mcmc/ETAPA_02_4_7_RELATORIO_CONSOLIDACAO.md`
- `docs/pre_mcmc/ETAPA_02_4_7_RASTREABILIDADE_CIENTIFICA.csv`
- `docs/pre_mcmc/ETAPA_02_4_7_AUDITORIA_PEDAGOGICA.csv`
- `docs/pre_mcmc/ETAPA_02_4_7_INVENTARIO.json`
- `ETAPA_02_4_7_ENTREGA.zip` na raiz, contendo os cinco arquivos acima e `MANIFESTO_SHA256.txt`.

O manifesto cobre inclusive o inventário e evita autorreferência. O tamanho e o hash do ZIP final são informados na entrega externa ao próprio contêiner. O próximo passo é a avaliação científica, pedagógica e computacional da conversa central. Nenhuma etapa subsequente foi aberta.
