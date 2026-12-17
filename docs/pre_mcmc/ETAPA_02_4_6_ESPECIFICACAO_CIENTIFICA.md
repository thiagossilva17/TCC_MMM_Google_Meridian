# Referência pré-MCMC para o piloto

## Pergunta e fronteira da evidência

Quanto a hierarquia geográfica altera a atribuição de conversões e a reconstrução nacional semanal frente à agregação prévia sob regularização de mídia aproximadamente comparável? O congelamento fixa a referência para investigar essa pergunta. Toda revisão exige evidência e decisão central. Convergência, identificação, utilidade preditiva e atribuição posterior seguem abertas.

A base sintética cobre 40 mercados, 156 semanas de 2021-01-25 a 2024-01-15 e 6.240 linhas. O KPI é conversões, sem receita. Channel0 a Channel4 são pagos e Organic_channel0 é orgânico. Somam-se conversões, impressões e gastos por semana. A média ponderada por população para competitor_sales_control, sentiment_score_control e Promo é uma hipótese de agregação em escalas sintéticas de semântica incompleta. População efetiva nacional igual a 1.

A EDA descritiva examinou o calendário integral. A proteção vale para ajuste e seleção. A máscara A distribui oito mercados por semana para reconstrução interna e permanece separada. No desenho B+DEV, 110 semanas treinam, 15 são DEV e 31 são B, disjuntas e comuns aos mercados. SHA256 das datas ISO de treino unidas por barra vertical, em ordem cronológica, `98e87fd4aa76e7891e26998ac2605275a0c1f81c25d4c17376eeef288d3c0d07`. Todas as covariáveis permanecem nas 156 semanas. O pacote exclui receita e já contém sentinelas 123456 em B e 654321 em DEV. Os valores verdadeiros ficam no painel original separado. O campo reserved_truth do pacote guarda somente sentinelas agregadas ou locais. É impróprio para pontuação. Antes de construir o modelo, cada reserva recebe a média de treino da série e é excluída da verossimilhança. Esses preenchimentos também participam da escala do transformador. Usar só os 110 valores para calcular um novo DP mudaria o contrato.

## Do problema inicial à regularização

1. **Exploração histórica.** O painel observado orientou unidade e agregação (docs/eda_story.md e configs/agregacao_nacional.yaml). A revisão 2.3, §§ sobre PRIOR-0 e A1–A3, distingue esses dados da simulação. PRIOR-0 centrava beta em zero com DP 1, na escala log no GEO e natural assinada no NAT. Eta GEO HalfNormal(1) tornava a cauda extrema. Com escala a de eta, E[exp(k eta Z)] = (1−k²a²)^(-1/2) apenas para |ka| < 1. Para a=1 até a média diverge. Uma amostra finita pode esconder esse problema.
2. **Hipótese de escala.** A1 escolheu uma fração nominal modesta e comum para expressar coeficientes em unidades comparáveis. Com alpha 0,5, EC 0,8, slope 1 e heterogeneidade desligada, L é a soma da mídia transformada ponderada pela escala do KPI no treino dividida pelo total de treino. Definiu-se b=0,02/L. A âncora depende da amostra e sua incerteza não foi propagada. Não é resultado experimental, orçamento nem fração média garantida. A1 usou Normal(log b, DP 0,5) no GEO e Normal(b, DP b) no NAT, deixando cerca de 15,87% de probabilidade de beta negativo no NAT.
3. **Separação dos sintomas.** A2 reduziu eta a 0,25. O P95 da parcela de Channel2 passou de 41,6% a 6,5%, mas a negatividade por célula continuou alta. A3 reduziu de 5 para 1 as escalas ativas de nós, interceptos, controles, Promo e ruído. A revisão inicial reportou 7,79% de réplicas negativas. A verificação ampliada 2.4.1 mediu 7,015% em 2.000 draws e 5,867% de expectativas negativas. São execuções distintas. Em 73,880% dos pares draw–semana havia réplica local negativa com soma não negativa. A agregação pode ocultar implausibilidade regional. Ver evidencias/241_resumo.md.
4. **Decomposição.** Em 2.4.2, restaurações, contrações e combinações isolaram blocos. F3, F4, C1, C2 e C4 passaram a triagem conjunta. C4 concentrou a redução nos centros e dispersões de controles e Promo, mantendo flexibilidade temporal e de ruído. Frente a A3, Δ de taxa negativa da réplica −4,60 p.p. [−4,71, −4,50] e Δ de massa −2,74 p.p. do KPI [−2,83, −2,64] (evidencias/242_relatorio.md, linha C4). A escolha central privilegia essa intervenção localizada. A triagem não identificou um ótimo único. A2 conservou 13 critérios históricos de precisão em aberto.
5. **Heterogeneidade.** Em 2.4.3 V2, 2.000 draws independentes por cenário deram razões medianas P90/P10 entre mercados em Channel0 de 1,179, 1,493 e 1,982 em H1, H2 e H3. A intermediária admite variação relevante sem impor a amplitude de H3. H2 ainda teve 2,550% de réplicas negativas por célula e massa de 0,756% do KPI. H3 altera também o nível médio teórico (+5,64%) e por isso será uma sensibilidade conjunta. H1 restringe mais o contraste regional. Ver evidencias/243_resumo.md.
6. **Parametrização.** O parecer 2.4.4 examinou contribuição nativa. Fixar diretamente a participação no calendário preenchido redistribuiria o total entre mercados e mudaria a leitura da heterogeneidade. Na ausência de informação externa sobre essa parcela, conservaram-se priors de coeficientes e contribuições derivadas no treino. Positividade impõe monotonicidade e pode ocultar respostas adversas reais.

## Especificação aprovada

O contrato executável único é `configs/pre_mcmc.json`. O bloco modelo contém a configuração comum de ModelSpec, e modelos contém parâmetros por família, ordem, dimensões implícitas nas médias e DPs resolvidos, escalas, centros e mercados. A seção livres identifica famílias estocásticas configuradas. Os desvios padronizados da hierarquia são latentes internos. A dimensão efetiva no amostrador ainda deve ser auditada. Os vetores beta usam a ordem dos cinco pagos e depois o orgânico em beta_om. Os parâmetros exatos permanecem no JSON.

- Meridian 2.1.0, Git `02111531f8661373aa7b6ba31c316c67d72d1dd2`, CPU JAX float64. Adstock geométrico normalizado nos atrasos 0 a 8, com pré-história zero. Depois Hill com slope fixo 1, alpha Uniforme(0,1) e EC Normal de localização 0,8 e DP 0,8 truncada em [0,1, 10] (mínimo 0,1 e máximo 10). Sem AKS. K13 nos índices de base zero [0, 12, 25, 38, 51, 64, 77, 90, 103, 116, 129, 142, 155]. Nós Normal(0, DP 1), sigma comum HalfNormal(escala 1). Centros de controles e Promo Normal(0, DP 0,5).
- GEO-K13 C4/H2. Por canal, log do coeficiente regional igual a B + eta Z, Z normal padrão regional, B Normal(log b, DP 0,5) compartilhado, eta HalfNormal(0,25). Os 39 interceptos livres têm Normal(0, DP 1), Geo10 é referência. Dispersões xi dos dois controles e de Promo HalfNormal(0,5). H3 (0,40) é sensibilidade futura e H1 (0,10) fica arquivada.
- NAT-K13 D nos seis canais. ModelSpec recebe log_normal como no registro aprovado. ModelContext resolve normal com beta regional igual ao próprio beta positivo, cuja prior é LogNormal(mu_N,sigma_N) em beta_m e beta_om. Não exponenciar de novo. Eta e xi efetivos determinísticos zero, vetor de interceptos livres vazio. Os hiperparâmetros inativos do contêiner nacional não expressam heterogeneidade estimável. `efetivos` registra os momentos resolvidos historicamente, a confrontar com a nova construção.

## Contrafactuais e precisão

Para cada draw, retirar a execução de um canal em todo o histórico disponível e manter os demais canais, controles, Promo, parâmetros, escalas, população e calendário. Transformar antes de cortar as semanas. A contribuição esperada é a diferença factual menos retirada em conversões. O produto direto é escala original por unidade interna × coeficiente efetivo × diferença de mídias transformadas. O contrafactual transformado deve ser zero. Somar mercados e semanas dentro da mesma cadeia e draw, depois resumir a distribuição. Somar quantis marginais destruiria a dependência.

O baseline mantém tendência, interceptos, centralização e controles. Zera mídia e Promo em unidades brutas, antes da padronização. A expectativa condicional exclui ruído. Uma réplica inclui o erro observacional e retorna à escala original. Só a réplica representa uma nova observação. O contraste é condicionado ao modelo, sem identificação causal externa, sem verdade de incrementalidade e sem ROI monetário.

A subtração de duas expectativas grandes pode arredondar um incremento pequeno a zero ou inverter seu sinal. V2 exige float64, fatores positivos, suporte, finitude e preservação de cada incremento positivo. Reconcilia Analyzer.incremental_outcome e retiradas via expected_outcome com tolerância absoluta γ₆₄ M, γₙ=nu/(1−nu), u=2⁻⁵³. M soma magnitudes dos termos afins nas duas avaliações e do contraste, evitando cancelamento no próprio limite. O orçamento conservador de 64 operações após transformações comuns não é um limite universal do modelo. Falhas interrompem a verificação, sem clipping.

## Por que a alternativa D aproxima a regularização

O desenho 2.4.5 foi resolvido em 2.4.5.1. Transformar uma soma nacional não equivale a somar curvas saturadas locais. Para pesos regionais w_g já escalados pelo total de treino, escreva S=Σw_g e D₂=Σw_g². Se m₁ e m₂ são os momentos do coeficiente e m₁₁ o produto médio de dois mercados distintos, a fração GEO tem média u=m₁E[S] e segundo momento m₁₁E[S²]+(m₂−m₁₁)E[D₂]. O termo cruzado preserva a dependência por centro e eta compartilhados. H2 tem segundo momento finito e quarto divergente, o que limita a precisão de inferências sobre cauda.

No Nacional q=βL com fatores independentes a priori. Exigir Eβ=u/E[L] e CV²β=(CV²G−CV²L)/(1+CV²L). Assim σ²_N=log(1+CV²β) e μ_N=log(Eβ)−σ²_N/2. Se a transformação consumisse a variância disponível ou σ_N ficasse abaixo de 0,25, C harmonizaria só a média com DP log 0,50. D foi viável nos seis canais. O piso é operacional. Não houve nova integração.

A quadratura de Legendre em alpha e EC com mudança quadrática em EC estabilizou ao passar de 16 para 32 em todos os canais (evidencias/convergencia.csv). Na comparação com as médias de H2, máximos de |z| direto 1,736 e condicional 1,236 em unidades de erro Monte Carlo. Os erros registrados de média e CV têm módulo inferior a 2×10⁻¹⁵. A tabela resume evidencias/contribuicoes.csv. As variações relativas comparam NAT a H2 na mediana e largura central P95−P05.

| Canal | Média integrada (%) | CV | z direto | Δ mediana (%) | Δ largura (%) |
| --- | --- | --- | --- | --- | --- |
| Channel0 | 2.2030 | 0.64286 | -1.289 | -3.53 | +3.04 |
| Channel1 | 2.1996 | 0.66109 | -1.004 | -0.71 | +0.85 |
| Channel2 | 2.2247 | 0.72230 | -1.735 | -1.59 | -4.11 |
| Channel3 | 2.2099 | 0.63701 | 0.663 | -0.02 | +3.96 |
| Channel4 | 2.2027 | 0.64467 | -0.922 | -3.04 | +2.34 |
| Organic_channel0 | 2.1997 | 0.67164 | 0.101 | -0.71 | +1.62 |

O PPC nacional de 500 draws encerrou sem alertas ou inconclusivos, sem ampliação (evidencias/decisao_500.json e ppc_500.csv). Taxas empíricas semanais negativas de baseline, expectativa e réplica foram zero nessa amostra. Isso não exclui eventos raros. Não houve alerta de forma central. Igualar momentos marginais não iguala distribuições completas, caudas, covariâncias entre canais, curvas, hierarquia ou preditivas. Transporta também a incerteza sobre a adequação de H2.

## Competição com componentes não mídia

RMS dos DPs semanais em conversões agregadas, transcrição de evidencias/nao_midia.csv. A razão é descritiva.

| Componente | RMS GEO | RMS NAT | GEO/NAT |
| --- | --- | --- | --- |
| K13 | 97365324.58814284 | 21178069.65982065 | 4.597459832369227 |
| Interceptos | 19752266.82220831 | 0.0 | indefinida |
| Ruído | 20481546.11671354 | 25716483.29457916 | 0.796436506582177 |
| competitor_sales_control | 35195292.31516489 | 12578596.86714609 | 2.7980300733773507 |
| sentiment_score_control | 32046508.20264328 | 12576512.608594786 | 2.5481235697042677 |
| Promo vs zero | 47470212.61132714 | 22754367.041382864 | 2.0862022892130603 |

O mesmo DP interno produz tendências de amplitudes diferentes. No GEO os interceptos livres permitem diferenças persistentes. Controles e Promo também podem explicar variação que a mídia disputará, enquanto o ruído agregado é menor. A comparação principal combina granularidade e regularização residual. Mantêm-se K13 e as escalas aprovadas sem prever o sentido da atribuição posterior.

## Eventual refit

Regra candidata após seleção, sem execução. Para preservar a contribuição em conversões com escala positiva s, exigir s₁₂₅ β₁₂₅ = s₁₁₀ β₁₁₀. Logo beta_125 = beta_110 * s_110 / s_125. Deslocar o centro logarítmico de B no GEO ou mu_N no NAT por log(s_110/s_125), preservando DP log e dispersão de heterogeneidade. O DP na escala natural também é multiplicado pela razão. Verificar mesma exposição transformada, população, calendário, normalização, parametrização, retirada e unidade. Se for s_g = população_g × DP comum e a população ficar fixa, a razão é comum. Razões por mercado distintas impedem esse transporte por um centro único. Mudanças na centralização e nos demais componentes exigem análise separada. A regra não preserva automaticamente a fração de outro total de KPI e depende das escalas futuras e de aprovação.
