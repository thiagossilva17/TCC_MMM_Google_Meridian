# 5 RESULTADOS DA ESPECIFICAÇÃO E VALIDAÇÃO PRÉ-MCMC DOS MODELOS

## 5.1 Fundamentação das especificações candidatas

A análise exploratória mostrou que parte da variação das exposições se conserva entre mercados de uma mesma semana e que a agregação modifica as associações entre os preditores. A Tabela 5 também evidenciou diferenças de suporte entre canais. Enquanto `Channel2` apresentou 64,26% de exposições nulas, a execução quase contínua de `Channel3` ofereceu poucas oportunidades de observar o comportamento das conversões na ausência desse canal. Assim, a comparação entre modelos depende tanto da informação que se perde ao agregar os mercados quanto das restrições que cada especificação impõe às respostas admitidas para a mídia (Sun et al., 2017).

Para examinar essas restrições, considerou-se o que cada modelo permitiria observar antes de incorporar as conversões à verossimilhança (Gelman et al., 2013). Mantiveram-se as exposições e covariáveis do calendário completo, com avaliação nas mesmas 110 semanas de treinamento. Como as conversões desse conjunto participaram da definição das escalas e da calibração, as distribuições a priori examinadas são condicionadas a características da própria amostra. As simulações descrevem as consequências dessas escolhas, sem produzir estimativas posteriores da eficácia dos canais.

O primeiro requisito de comparabilidade foi assegurar suporte temporal nas semanas de treinamento. Com um nó por semana, o modelo GEO permitiria que a componente temporal acompanhasse movimentos comuns aos mercados, mas a retirada simultânea de todos os mercados de uma semana deixaria o respectivo parâmetro sem informação direta da resposta. Com 13 nós nas mesmas posições, a base de interpolação conservou posto 13 em ambos os modelos. Essa propriedade justificou a admissibilidade do par para a comparação. A possibilidade de que a tendência absorva variação também explicável pela mídia permanece mesmo com posto completo.

## 5.2 Calibração e avaliação das distribuições a priori

A primeira dificuldade surgiu na passagem da escala logarítmica para a escala dos coeficientes regionais. Para o canal $c$ e o mercado $g$, considere a representação

$$
\beta_{g,c}=\exp(B_c+\eta_c Z_{g,c}),\qquad
Z_{g,c}\sim\mathcal N(0,1),\qquad
\eta_c\sim\operatorname{HalfNormal}(a).
$$

O centro logarítmico $B_c$ e a dispersão $\eta_c$ são compartilhados entre mercados, enquanto $Z_{g,c}$ representa o desvio regional padronizado. Sob independência a priori desses três termos, o momento de ordem $k>0$ do coeficiente depende do fator

$$
\mathrm E\!\left[\exp(k\eta_c Z_{g,c})\right]
=\mathrm E\!\left[\exp(k^2\eta_c^2/2)\right]
=\frac{1}{\sqrt{1-k^2a^2}},\qquad ka<1.
$$

Para $ka\geq 1$, a integral diverge. Na proposta inicial, com $B_c$ Normal padrão e $a=1$, a própria média do coeficiente geográfico era infinita. A obtenção de valores finitos em uma simulação de tamanho limitado poderia ocultar essa propriedade. Deslocar apenas o centro da distribuição logarítmica reduziria a magnitude de muitos valores simulados, mas conservaria a divergência.

A calibração distinguiu, por isso, o nível de referência de cada canal da dispersão entre mercados. Denotando por $L_c^{(0)}$ a soma das exposições transformadas no treinamento, ponderadas pelas escalas de conversão e divididas pelo total de conversões de treinamento, definiu-se

$$
b_c=\frac{0{,}02}{L_c^{(0)}}.
$$

O cálculo de referência fixou o decaimento em 0,5, a meia-saturação em 0,8 e a inclinação em um, sem desvios regionais. Nessas condições, o coeficiente $b_c$ corresponde a um incremento nominal de 2% do total de treinamento. A mesma fração serviu para expressar em unidade comum hipóteses sobre canais com volumes de exposição distintos. Ao se permitir variação dos parâmetros, a média da fração pode afastar-se de 2%. A escolha dessa âncora carece de calibração experimental externa e sua incerteza não foi propagada.

Na primeira alternativa (A1), o centro geográfico passou a seguir distribuição Normal de média $\log b_c$ e desvio-padrão 0,5. Ao se reduzir também a escala de $\eta_c$ de 1 para 0,25 (A2), o percentil 95 da contribuição de `Channel2`, expressa como fração das conversões de treinamento, passou de aproximadamente 41,6% para 6,5%. Os 100 sorteios da triagem oferecem resolução limitada para esse percentil. A mudança ilustra a sensibilidade da cauda à hierarquia, coerente com a condição de existência dos momentos.

Apesar da redução, na triagem inicial de A2 cerca de 38% das réplicas geográficas por célula ainda eram negativas. Na avaliação ampliada de A2, permaneceram pendências de precisão, sobretudo nas caudas, o que limita o uso dessa referência a uma comparação descritiva. A restrição dos incrementos de mídia deixou exposta a amplitude das demais componentes da regressão. Era necessário determinar em que medida os valores incompatíveis com a escala das conversões já estavam presentes na expectativa condicional.

## 5.3 Investigação das predições negativas

Para cada realização dos parâmetros, seja $m_{g,t}$ a expectativa condicional em conversões e $Y^{\mathrm{rep}}_{g,t}$ uma nova observação simulada. Se $s_g$ denota a escala de retorno às unidades originais e $\sigma$ o desvio-padrão residual interno, então

$$
Y^{\mathrm{rep}}_{g,t}=m_{g,t}+s_g\sigma\varepsilon_{g,t},
\qquad \varepsilon_{g,t}\sim\mathcal N(0,1).
$$

Uma expectativa negativa indica que a combinação das componentes sistemáticas já ultrapassou o limite inferior da resposta. O ruído pode produzir cruzamentos de zero em ambas as direções. Para distinguir frequência e magnitude, examinaram-se a proporção de valores negativos e a soma de seus módulos dividida pelo total observado de conversões de treinamento, denominada massa negativa relativa. A segunda medida distingue pequenas violações frequentes de ocorrências capazes de comprometer parcela expressiva do volume de conversões.

Na alternativa A3, reduziram-se de cinco para um as escalas ativas dos nós temporais, interceptos, controles, promoção e ruído. Na avaliação ampliada com 2.000 sorteios, a frequência de réplicas negativas foi de **7,015%** das células de treinamento, com intervalo de confiança de Monte Carlo de 95% entre 6,842% e 7,188%. A taxa de réplicas negativas excedeu o limite histórico de aceitabilidade, fixado em cinco pontos percentuais acima da frequência de conversões negativas observada no treinamento. Esse critério operacional orientou a triagem deste estudo. Seu atendimento, por si só, não estabelece a superioridade de uma especificação nem constitui regra estatística universal. A frequência de expectativas negativas atingiu 5,867%. O ruído deslocou 1,899% das células para baixo de zero e 0,751% no sentido inverso. A persistência do problema na expectativa motivou a investigação das componentes sistemáticas. O intervalo quantifica a precisão da simulação, tendo como unidade independente a realização completa dos parâmetros.

Em **73,880% dos pares de realização e semana**, pelo menos um mercado apresentou réplica negativa enquanto a soma nacional permaneceu não negativa. A frequência elevada é compatível com uma taxa por célula muito menor, pois basta uma ocorrência entre os 40 mercados para caracterizar o evento semanal. A compensação por valores positivos de outros mercados mostra por que uma verificação restrita à escala de comparação nacional seria insuficiente para julgar a plausibilidade do modelo hierárquico.

A restauração seletiva das escalas anteriores e a contração de componentes isoladas ou combinadas permitiram localizar a instabilidade. A triagem distinguiu a precisão de Monte Carlo da relevância prática das mudanças, adotando como referências operacionais um ponto percentual para a frequência e 0,5 ponto percentual do KPI para a massa negativa. A contração isolada dos controles (F3) reduziu a frequência de réplicas negativas em 3,26 pontos percentuais e a de `Promo` (F4), em 1,26 ponto percentual. Restringir somente a tendência ou o ruído suscitou alerta de perda de flexibilidade. F3 e F4, as contrações individuais dos controles (C1 e C2) e a contração conjunta dos controles e da promoção (C4) conciliaram redução da negatividade com ausência dos alertas de deterioração, cauda excessiva e restrição excessiva definidos para a triagem. Em C4, reduziram-se para 0,5 o desvio-padrão dos centros e a escala das dispersões regionais dos controles e de `Promo`. No contraste pareado com A3, a frequência de réplicas negativas diminuiu 4,60 pontos percentuais e a massa negativa relativa caiu 2,74 pontos percentuais. Os intervalos pontuais de Monte Carlo de 95% para as diferenças foram, respectivamente, de −4,71 a −4,50 e de −2,83 a −2,64 pontos percentuais. Esses contrastes pertencem à mesma simulação pareada e devem ser interpretados separadamente da taxa de A3 obtida na avaliação ampliada.

A escolha de C4 preservou a flexibilidade temporal, a dos interceptos e a do ruído. Essa intervenção localizada tem um custo interpretativo. Embora o incremento de mídia em relação ao KPI tenha permanecido inalterado no contraste, sua participação na soma das magnitudes das componentes, excluída a centralização e contada a promoção uma única vez, aumentou 3,10 pontos percentuais. A redução do denominador explica esse aumento. No ajuste posterior, a menor liberdade dos controles poderá influenciar a atribuição de variação à mídia. A triagem admitiu mais de uma solução e seus critérios são operacionais, próprios deste estudo.

## 5.4 Heterogeneidade geográfica e regularização

Para interpretar a dispersão hierárquica na escala dos coeficientes, calculou-se, em cada sorteio, a razão entre os percentis 90 e 10 dos coeficientes de um canal nos 40 mercados. Essa razão elimina o fator comum $\exp(B_c)$ e permite descrever a amplitude regional sem confundi-la com diferenças de população ou intensidade de exposição. A Tabela 6 apresenta o contraste para `Channel0` e as medidas de negatividade do painel completo.

**Tabela 6 – Dispersão regional a priori em `Channel0` e negatividade das réplicas geográficas de treinamento**

| Cenário | Escala de $\eta_c$ | Mediana de P90/P10 | Réplicas negativas por célula (%) | Massa negativa relativa (%) |
|:--|--:|--:|--:|--:|
| H1 | 0,10 | 1,179 | 2,606 | 0,757 |
| H2 | 0,25 | 1,493 | 2,550 | 0,756 |
| H3 | 0,40 | 1,982 | 2,480 | 0,710 |

Fonte: elaboração própria, com base em 2.000 sorteios independentes por cenário.

Em H2, a razão mediana indica que o coeficiente no percentil 90 era aproximadamente uma vez e meia o do percentil 10 no mesmo sorteio. Em H1, a distribuição admitia contrastes mais estreitos e, em H3, a razão mediana aproximava-se de dois. O contraste entre coeficientes não se transfere diretamente às conversões, pois estas dependem também da exposição transformada e da escala de cada mercado.

A menor frequência de valores negativos em H3 seria um fundamento insuficiente para preferir essa especificação. Mantido o centro logarítmico, a média teórica dos coeficientes em H3 supera a de H2 em 5,64%. A ampliação da dispersão eleva também o nível médio dos incrementos positivos sob exposição fixa. Conservou-se H2 como hipótese intermediária de heterogeneidade, reservando-se H3 para avaliar conjuntamente as duas mudanças. Mesmo em H2, a condição da Seção 5.2 assegura segundo momento finito, mas o quarto momento diverge. Essa limitação recomenda cautela ao avaliar a estabilidade de estimativas simuladas da variância e de medidas de cauda.

## 5.5 Harmonização científica GEO × Nacional

O uso das mesmas distribuições para os coeficientes internos teria consequências distintas nos dois níveis de agregação. A saturação aplicada à série nacional de impressões difere, em geral, da soma das respostas saturadas de cada mercado. Além disso, na alternativa nacional A1, uma Normal com média e desvio-padrão iguais a $b_c$ atribuía cerca de 15,87% de probabilidade a coeficientes negativos, enquanto a hierarquia geográfica admitia somente valores positivos. Manter essa assimetria introduziria na comparação uma diferença quanto ao próprio sinal da resposta à mídia.

Adotou-se como unidade de harmonização a contribuição esperada de cada canal sob retirada integral, dividida pelas conversões observadas no treinamento. Fixar diretamente a participação no total do calendário preenchido faria a restrição depender também das posições reservadas e condicionaria a repartição do incremento entre mercados. Preferiu-se conservar a parametrização por coeficientes e examinar a distribuição induzida sobre a contribuição nas semanas de interesse.

Omitindo o índice do canal, seja $w_g$ a soma, nas semanas de treinamento, das diferenças de exposição transformada entre execução observada e retirada, multiplicada por $s_g$ e dividida pelo total nacional de conversões de treinamento. A fração geográfica agregada é $G=\sum_g w_g\beta_g$. Escrevendo $S=\sum_g w_g$, $D_2=\sum_g w_g^2$, $m_1=\mathrm E(\beta_g)$, $m_2=\mathrm E(\beta_g^2)$ e $m_{11}=\mathrm E(\beta_g\beta_h)$ para $g\ne h$, obtêm-se, sob independência a priori entre os coeficientes e os parâmetros de transformação,

$$
\mathrm E(G)=m_1\mathrm E(S),\qquad
\mathrm E(G^2)=m_{11}\mathrm E(S^2)+(m_2-m_{11})\mathrm E(D_2).
$$

O termo cruzado preserva a dependência entre mercados induzida pelo centro e pela dispersão compartilhados. Substituí-lo pelo produto das médias marginais ignoraria parte da incerteza agregada precisamente no modelo cuja estrutura hierárquica se pretende investigar.

No nacional, a fração correspondente é $N=\beta_N L$, em que $L$ representa o peso da exposição nacional transformada. Como $\beta_N$ e $L$ são independentes a priori, o pareamento da média e do coeficiente de variação (CV) requer

$$
\mathrm E(\beta_N)=\frac{\mathrm E(G)}{\mathrm E(L)},\qquad
\operatorname{CV}^2(\beta_N)=
\frac{\operatorname{CV}^2(G)-\operatorname{CV}^2(L)}
{1+\operatorname{CV}^2(L)}.
$$

A variabilidade da transformação nacional consome, portanto, parte da dispersão que se pretende reproduzir. Para $\log\beta_N\sim\mathcal N(\mu_N,\sigma_N^2)$, definiu-se $\sigma_N^2=\log[1+\operatorname{CV}^2(\beta_N)]$ e $\mu_N=\log[\mathrm E(\beta_N)]-\sigma_N^2/2$. Se a variabilidade de $L$ inviabilizasse a solução ou o desvio-padrão logarítmico ficasse abaixo do piso operacional de 0,25, a alternativa C preservaria somente a média, com desvio-padrão logarítmico de 0,50. A alternativa D, que preserva ambos os momentos, mostrou-se viável nos seis canais.

A integração numérica por quadratura de Gauss–Legendre sobre o decaimento e a meia-saturação apresentou estabilidade na passagem de 16 para 32 pontos de quadratura. A concordância dos momentos integrados decorre da construção de D. Por exemplo, em `Channel0`, a média integrada foi de 2,2030% do KPI, enquanto as médias simuladas foram de 2,245% no GEO e 2,257% no nacional. A Tabela 7 confronta os momentos harmonizados com duas características que permaneceram livres, a mediana e a largura do intervalo central de 90% da contribuição.

**Tabela 7 – Momentos harmonizados e diferenças de forma das distribuições a priori das contribuições de treinamento**

| Canal | Média integrada (% do KPI) | CV | Variação da mediana (%) | Variação de P95 − P05 (%) |
|:--|--:|--:|--:|--:|
| `Channel0` | 2,2030 | 0,64286 | −3,53 | +3,04 |
| `Channel1` | 2,1996 | 0,66109 | −0,71 | +0,85 |
| `Channel2` | 2,2247 | 0,72230 | −1,59 | −4,11 |
| `Channel3` | 2,2099 | 0,63701 | −0,02 | +3,96 |
| `Channel4` | 2,2027 | 0,64467 | −3,04 | +2,34 |
| `Organic_channel0` | 2,1997 | 0,67164 | −0,71 | +1,62 |

Fonte: elaboração própria. As variações relativas comparam o nacional D ao GEO H2, tomado como referência.

Em `Channel0`, a igualdade das médias coexistiu com mediana nacional 3,53% menor e largura central 3,04% maior. Em `Channel2`, a largura nacional foi 4,11% menor. As diferenças de largura em sentidos opostos ilustram o alcance marginal do pareamento. A igualdade de média e CV por canal deixa livres as caudas, a dependência entre canais e a distribuição das trajetórias semanais. A proximidade das médias de todos os canais reflete a âncora comum e a calibração, sem evidenciar retornos semelhantes da publicidade.

## 5.6 Especificações finais e validação pré-MCMC

O par congelado para a estimação piloto reúne **GEO-K13 C4/H2** e **NAT-K13 D**. Ambos preservam a base temporal comum, o *adstock* geométrico até oito semanas e a saturação posterior pela função de Hill, conforme a Seção 3.5. No GEO, a exponenciação incide sobre a soma do centro logarítmico e do desvio regional. No nacional, o coeficiente lognormal já entra em escala positiva no preditor, sem nova exponenciação. Essa distinção é necessária para que as distribuições efetivas correspondam às contribuições da Tabela 7.

A verificação preditiva nacional encerrou-se com 500 sorteios, sem alertas ou critérios inconclusivos. Nas semanas de treinamento, não se observaram totais negativos de *baseline*, expectativa condicional ou réplica nessa amostra. A triagem admitia acréscimos de 0,1 ponto percentual na frequência e de 0,01 ponto percentual na massa negativa relativa frente à referência geográfica agregada, considerando a incerteza de Monte Carlo. Essas margens orientaram a decisão de ampliar ou encerrar a simulação. A integração condicional do ruído resultou em probabilidade média estimada de réplica negativa de $8{,}51\times10^{-11}$, com erro-padrão de Monte Carlo de $4{,}36\times10^{-11}$. A incerteza é elevada em relação à estimativa, embora pequena diante da margem de decisão. A ausência de ocorrências na amostra ainda é compatível com eventos raros.

Uma distribuição excessivamente concentrada também poderia evitar valores negativos. Para investigar essa possibilidade, examinou-se, em cada sorteio, a diferença entre os percentis 95 e 5 das 110 expectativas semanais. A amplitude observada do KPI, de 107,306 milhões de conversões, superou a mediana simulada de 90,857 milhões, mas permaneceu abaixo do limite inferior de 161,341 milhões para o percentil 99 das amplitudes simuladas. O critério adotado não indicou compressão excessiva. Como a série observada contém ruído e a expectativa condicional o exclui, esse confronto informa apenas a ordem de grandeza da variação temporal admissível.

A validação da implementação confirmou o alinhamento das 110 semanas, a compatibilidade das agregações, a invariância das entradas preparadas à alteração das respostas reservadas e a contribuição nula das posições reservadas à log-verossimilhança no ponto examinado. Verificou-se ainda a diferença entre as expectativas com e sem o canal por meio do produto direto da escala, do coeficiente e da diferença de exposição transformada. Em `Channel2` geográfico, os 144 incrementos de sinal negativo obtidos por subtração correspondiam a zeros pelo produto direto, com discrepâncias dentro das tolerâncias locais de arredondamento. Esse fenômeno numérico difere da negatividade das conversões simuladas na Seção 5.3. A verificação com uma realização técnica a priori por modelo documenta a implementação do contraste e não mede desempenho em DEV ou B.

## 5.7 Limitações e implicações para a estimação

A principal assimetria remanescente aparece na variação que as componentes alheias à mídia admitem na escala nacional. Para cada componente agregada $C_t$, considerou-se a raiz da média das variâncias a priori semanais nas datas de treinamento $T$,

$$
A(C)=\left[\frac{1}{|T|}\sum_{t\in T}\operatorname{Var}(C_t)\right]^{1/2}.
$$

Para a componente temporal, essa medida atingiu aproximadamente 97,37 milhões de conversões no GEO e 21,18 milhões no nacional, razão de 4,597. Para o ruído, a razão GEO/nacional foi de 0,796. Assim, a mesma flexibilidade em número de nós e o mesmo desvio-padrão interno dos seus parâmetros admitem movimentos de magnitudes distintas em conversões. A inversão da razão no ruído mostra também que a assimetria depende da componente considerada.

Na estimação, a tendência e os controles poderão disputar com a mídia a explicação dos movimentos comuns aos mercados. Uma diferença posterior de atribuição deverá ser examinada à luz dessa competição e da regularização regional, além da mudança de granularidade. A contribuição sob retirada integral exigirá atenção especial em canais de exposição quase contínua, para os quais o cenário de ausência pode envolver extrapolação. A positividade dos coeficientes restringe respostas adversas e a manutenção dos controles no contraste pode excluir mecanismos mediados por essas variáveis.

A etapa pré-MCMC delimitou, portanto, as hipóteses sob as quais a preservação da informação geográfica será investigada. A adequação dessas hipóteses dependerá dos diagnósticos das cadeias, da sensibilidade das contribuições e da avaliação em DEV, preservado o teste B para a comparação final. Permanecem em aberto a precisão das estimativas, a capacidade de reconstruir as conversões nacionais e a identificação dos efeitos sob os pressupostos causais do estudo.
