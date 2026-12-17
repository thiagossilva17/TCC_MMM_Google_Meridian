# Investigação isolada de componentes de A3 · Etapa 2.4.2 (E2)

Entre as restaurações GEO, apresentaram deterioração material frente a A3 em expectativa ou réplica, por ordem da diferença de massa da réplica, os cenários R3, R4, R2, R5, R1.
As duas métricas de negatividade da réplica por célula diminuíram com ICs Monte Carlo abaixo de zero e precisão suficiente em F1, F2, F3, F4, F5, C1, C2, C4.
Os casos GEO que conciliam melhoria, ausência de deterioração material, ausência do alerta histórico de cauda e ausência da marca de possível restrição excessiva foram F3, F4, C1, C2, C4. O conjunto indica candidatas para avaliação posterior.
Interações com sinal material: R34. Verificação nacional selecionada: R34, R3.
As análises utilizam 110 semanas de treino. As inferências tratam da plausibilidade e da flexibilidade a priori. Identificação, ajuste posterior e previsão fora da amostra exigem evidência posterior.

## 1. Referência histórica e suporte

GEO A2 teve 4000 draws principais e 1000 draws de replicação independente. GEO A3 e NAT A3 tiveram 2000 e 2000 draws principais. A taxa negativa histórica de réplica por célula foi 37,30943750% em A2 e 7,01498864% em A3. A massa média por draw foi 47.478.599.436,68 e 1.585.307.704,06 conversões.

A referência histórica de **7,787954545%** está dentro de **6,267420455% a 7,810232955%**. Essa é uma faixa de repetição do estimador com 100 draws. O histórico permanece preservado.

A2 terminou com 13 critérios de precisão em aberto, registrados por desfecho e suporte em evidencia_historica.json. As caudas e a taxa do baseline agregado semanal exigem cautela. A2 permanece referência descritiva para a mudança conjunta.

A simulação usa 156 semanas no cálculo de nós, adstock e contrafactuais. A avaliação usa apenas as 110 semanas de treino. Os 40 mercados fornecem 4.400 células por draw GEO. As 15 semanas DEV e 31 semanas B foram excluídas com as máscaras congeladas.

## 2. Restaurações e regularização

Restaurar um grupo equivale a afrouxar um único controle em um painel de cinco. A variação mede a influência do grupo na vizinhança de A3. Frequência responde quantas células ficam abaixo de zero. Massa mostra o volume abaixo de zero. Uma réplica com −1 e outra com −100 contam uma ocorrência negativa cada, mas as respectivas massas são 1 e 100 conversões.

| GEO | Grupo | Δ taxa expectativa (p.p.) | Δ taxa réplica (p.p.) | Δ massa réplica (p.p. do KPI) | Matriz de evidências |
|---|---|---:|---:|---:|---|
| R1 | temporal | 13,95 [13,61; 14,29] | 13,28 [12,95; 13,61] | 12,84 [12,45; 13,23] | Deterioração de plausibilidade, Questão dependente de estimação posterior |
| R2 | interceptos | 17,00 [16,78; 17,23] | 16,20 [15,98; 16,42] | 18,00 [17,69; 18,32] | Deterioração de plausibilidade, Questão dependente de estimação posterior |
| R3 | controles | 21,92 [21,78; 22,07] | 21,05 [20,91; 21,19] | 52,23 [51,34; 53,12] | Deterioração de plausibilidade, Questão dependente de estimação posterior |
| R4 | Promo | 14,66 [14,35; 14,96] | 14,00 [13,70; 14,29] | 24,27 [23,61; 24,93] | Deterioração de plausibilidade, Questão dependente de estimação posterior |
| R5 | ruído | 0,00 [0,00; 0,00] | 11,07 [10,81; 11,33] | 16,86 [16,20; 17,52] | Deterioração de plausibilidade, Questão dependente de estimação posterior |
| F1 | temporal | -0,57 [-0,60; -0,54] | -0,59 [-0,62; -0,55] | -0,29 [-0,30; -0,27] | Diferença inconclusiva, Possível restrição excessiva, Questão dependente de estimação posterior |
| F2 | interceptos | -0,79 [-0,82; -0,77] | -0,83 [-0,85; -0,81] | -0,39 [-0,41; -0,38] | Diferença inconclusiva, Questão dependente de estimação posterior |
| F3 | controles | -3,33 [-3,42; -3,23] | -3,26 [-3,35; -3,17] | -2,00 [-2,08; -1,92] | Melhoria de plausibilidade, Questão dependente de estimação posterior |
| F4 | Promo | -1,27 [-1,33; -1,22] | -1,26 [-1,31; -1,21] | -0,85 [-0,89; -0,80] | Melhoria de plausibilidade, Questão dependente de estimação posterior |
| F5 | ruído | 0,00 [0,00; 0,00] | -0,88 [-0,94; -0,83] | -0,49 [-0,53; -0,46] | Diferença inconclusiva, Possível restrição excessiva, Questão dependente de estimação posterior |
| R34 | controles, Promo | 26,39 [26,24; 26,54] | 25,36 [25,21; 25,51] | 70,96 [70,01; 71,91] | Deterioração de plausibilidade, Questão dependente de estimação posterior, Evidência de interação |
| C1 | controles | -1,63 [-1,69; -1,56] | -1,58 [-1,65; -1,52] | -1,02 [-1,08; -0,97] | Melhoria de plausibilidade, Questão dependente de estimação posterior |
| C2 | controles | -1,64 [-1,70; -1,57] | -1,59 [-1,65; -1,53] | -1,03 [-1,09; -0,98] | Melhoria de plausibilidade, Questão dependente de estimação posterior |
| C4 | controles, Promo | -4,63 [-4,75; -4,52] | -4,60 [-4,71; -4,50] | -2,74 [-2,83; -2,64] | Melhoria de plausibilidade, Questão dependente de estimação posterior |

Os colchetes delimitam ICs Monte Carlo pontuais de 95%. A perspectiva nacional usa a soma semanal por draw em GEO e está em contrastes.csv. A distribuição preditiva aparece em P01–P99 e P05–P95. O erro Monte Carlo mede o quanto o resumo mudaria com outro conjunto de draws. Os contrastes de quantis usam o prefixo de 2.000 draws e a resolução da grade bootstrap.

## 3. Controles, Promo e interações

- sentiment_score_control. Associação condicional em A3 -14,02 [-14,55; -13,41] em p.p. do P99 absoluto de treino. Caso C1 executado.
- competitor_sales_control. Associação condicional em A3 -14,25 [-15,11; -13,58] em p.p. do P99 absoluto de treino. Caso C2 executado.
- Promo. Associação condicional em A3 -9,98 [-10,47; -9,44] em p.p. do P99 absoluto de treino. R4 apresentou deterioração material na expectativa segundo o gatilho. F4 atingiu o critério de melhoria.
- Controles em conjunto. R3 atingiu o critério de deterioração na expectativa. F3 atingiu o critério de melhoria. Consulte gatilhos_C.json para a formulação e a verificação de broadcasting.

A interação é a diferença entre a mudança conjunta e a soma das mudanças isoladas. Se duas alterações isoladas reduzem 2 e 3 p.p. e a conjunta reduz 6 p.p., o contraste é −1 p.p. Esse contraste descreve a não aditividade das escolhas de priors na métrica simulada. O experimento mantém fixas as exposições de marketing.

| Conjunto | Interação na taxa esperada (p.p.) | Interação na massa esperada (p.p. do KPI) |
|---|---:|---:|
| R34 | -10,19 [-10,39; -9,99] | -5,39 [-5,61; -5,16] |
| C3 | -0,06 [-0,07; -0,05] | 0,07 [0,07; 0,08] |
| C4 | -0,03 [-0,05; -0,01] | 0,15 [0,14; 0,15] |

## 4. Flexibilidade e contribuições de mídia

As reduções sinalizadas como possível restrição excessiva ocorreram em F1, F5.
- F1. Componentes marcados: temporal.
- F5. Componentes marcados: ruido.

O DP temporal mede oscilações dentro do mercado. O DP estrutural mede a variação das médias entre mercados. O RMS representa a escala típica dos demais componentes e do ruído. O treino é uma referência empírica de ordem de magnitude. O KPI observado combina todos os componentes, portanto o alcance individual serve como diagnóstico de flexibilidade.

As priors de mídia e as transformações permanecem idênticas em cada contraste isolado. A participação da mídia no total absoluto dos componentes pode aumentar quando outros termos encolhem, mesmo com a mesma contribuição de mídia em conversões. O denominador dessa participação exclui a centralização e conta Promo uma vez.

| GEO | Δ contribuição de mídia / KPI (p.p.) | Δ participação absoluta de mídia (p.p.) |
|---|---:|---:|
| F1 | 0,00 [0,00; 0,00] | 0,71 [0,70; 0,73] |
| F2 | 0,00 [0,00; 0,00] | 0,85 [0,83; 0,87] |
| F3 | 0,00 [0,00; 0,00] | 1,91 [1,88; 1,94] |
| F4 | 0,00 [0,00; 0,00] | 0,83 [0,81; 0,86] |
| F5 | 0,00 [0,00; 0,00] | 0,61 [0,59; 0,63] |
| C1 | 0,00 [0,00; 0,00] | 0,87 [0,85; 0,90] |
| C2 | 0,00 [0,00; 0,00] | 0,87 [0,85; 0,89] |
| C4 | 0,00 [0,00; 0,00] | 3,10 [3,06; 3,14] |

## 5. Verificação nacional direcionada

| Alteração | Δ massa semanal GEO (p.p. do KPI) | Δ massa semanal NAT (p.p. do KPI) | Diferença NAT − GEO (p.p. do KPI) |
|---|---:|---:|---:|
| R34 | 13,84 [13,44; 14,25] | 0,78 [0,72; 0,83] | -13,07 [-13,48; -12,66] |
| R3 | 10,02 [9,66; 10,39] | 0,38 [0,34; 0,43] | -9,64 [-10,01; -9,27] |

A tabela estima a diferença entre dois contrastes semanais. transportabilidade_semanal.csv também registra frequência, baseline e expectativa. Uma mudança nominal atua em cada modelo conforme as transformações, a agregação e os parâmetros ativos.

## 6. Precisão, decisões e questões em aberto

Os casos GEO com diferença inconclusiva ou critério de precisão em aberto foram R3, R4, R5, F1, F2, F5, R34. A matriz de evidências lista os critérios por cenário. P95, P99 e P99 absoluto imprecisos limitam inferências de cauda, mesmo quando o contraste de negatividade está bem resolvido. O teto de 4.000 draws é uma regra de interrupção.
Os casos a examinar sob os critérios conjuntos acima são F3, F4, C1, C2, C4. Os trade-offs permanecem registrados individualmente.

Um ajuste piloto posterior sob autorização poderá examinar a aprendizagem dos efeitos, competição entre mídia e baseline, identificação regional, diagnóstico das cadeias e adequação da verossimilhança gaussiana. Avaliar desempenho fora da amostra dependerá de previsão em DEV.

Para subsidiar a Etapa 2.4.3, registre onde a negatividade regional permanece, inclusive quando o total nacional semanal é positivo. O comparador usa concentração, quartis populacionais e cruzamentos de sinais em arquivos auditáveis.

- A3. Os três maiores mercados em massa negativa (Geo2, Geo10, Geo36) concentraram 13,19%. Taxas nos quatro quartis populacionais, em ordem crescente de população: 7,34% / 7,31% / 7,20% / 7,05%. Ocorreu algum negativo regional com soma nacional não negativa em 74,61% das combinações draw–semana.
- R3. Os três maiores mercados em massa negativa (Geo36, Geo10, Geo31) concentraram 12,89%. Taxas nos quatro quartis populacionais, em ordem crescente de população: 28,57% / 28,54% / 27,97% / 28,01%. Ocorreu algum negativo regional com soma nacional não negativa em 85,78% das combinações draw–semana.
- R4. Os três maiores mercados em massa negativa (Geo10, Geo2, Geo36) concentraram 14,74%. Taxas nos quatro quartis populacionais, em ordem crescente de população: 21,09% / 21,15% / 21,57% / 21,09%. Ocorreu algum negativo regional com soma nacional não negativa em 90,06% das combinações draw–semana.
- F3. Os três maiores mercados em massa negativa (Geo2, Geo10, Geo36) concentraram 13,70%. Taxas nos quatro quartis populacionais, em ordem crescente de população: 3,92% / 3,92% / 4,01% / 3,77%. Ocorreu algum negativo regional com soma nacional não negativa em 54,73% das combinações draw–semana.
- F4. Os três maiores mercados em massa negativa (Geo36, Geo2, Geo23) concentraram 12,75%. Taxas nos quatro quartis populacionais, em ordem crescente de população: 6,01% / 6,03% / 5,83% / 5,74%. Ocorreu algum negativo regional com soma nacional não negativa em 67,51% das combinações draw–semana.

Os recibos CRN guardam os testes dos sorteios e do ruído. Os intervalos após extensão e triagem permanecem pontuais. A grade de quantis e a raridade dos negativos podem limitar a leitura da magnitude condicional.
