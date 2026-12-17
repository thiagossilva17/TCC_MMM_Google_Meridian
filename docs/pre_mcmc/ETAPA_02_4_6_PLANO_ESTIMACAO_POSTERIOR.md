# Plano proposto, sem autorização de execução

## Ordem de trabalho

Aguardar validação de 07, auditoria central e abertura explícita da etapa seguinte. A principal pergunta exige dois modelos comparáveis, diagnósticos de atribuição e comparação preditiva. O prazo recomenda concentrar recursos no par.

| Prioridade | IDs históricos | Motivo ou gatilho |
| --- | --- | --- |
| P0 | BASE-B | Comparação pareada central. Substituir a referência PRIOR-0 documental por H2 e D. |
| P1 | BASE-A | Reconstrução local K156 se a adequação regional permanecer em dúvida. A não seleciona o par e requer protocolo próprio sem abrir B. |
| P1 | TIME-N1 TIME-GEO26 TIME-NAT4 | Investigar competição temporal se houver autocorrelação ou tendência residual. |
| P1 | CTRL-COMP CTRL-SENT | Potencial confusão ou deslocamento entre controles e mídia. Avaliar um de cada vez. |
| P1 | LAG-4 LAG-10 | Se a memória de oito semanas afetar estabilidade, confrontar janelas curta e longa. |
| P1 | PRIOR-1 PRIOR-2 | Se a atribuição depender fortemente da regularização. Patches assinados históricos incompatíveis com D exigem revisão prévia. |
| P2 | TIME-GEO52 TIME-NAT8 TIME-AKS | Graduações extras ou seleção adaptativa mais cara. AKS exige nova prova de isolamento. |
| P2 | PRIOR-3 GEO-FAMILY GEO-POOL | Mudam suporte, família ou pooling. GEO-POOL histórico usa 0,5 só nos pagos e não implementa H3. |
| P2 | CTRL-AGG | Ponderação alternativa só com motivo substantivo sobre as unidades dos índices. |
| P2 | ADSTOCK-BIN HILL-EC HILL-SLOPE HILL-ORDER | Outras curvas e memória exigem evidência de inadequação funcional. |
| P2 | INFLUENCE-GEO INFLUENCE-TREND INFLUENCE-EDGE INFLUENCE-EXTREME | Subconjuntos alteram o estimando. Justificar influência antes de modificar suporte. |
| P2 | JOINT-TIME-CTRL JOINT-LAG-DECAY JOINT-PRIOR-POOL | Combinações caras e menos interpretáveis. Exigir sinais nos contrastes isolados. |

A tabela preserva as 29 linhas de docs/MATRIZ_EXPERIMENTAL.md e revisa a classificação anterior de nove essenciais. P0 abrange o par, integridade, diagnósticos, avaliação e estabilidade das contribuições. P1 é importante se o resultado central indicar fragilidade específica. H3 é a sensibilidade GEO já aprovada conceitualmente para esse nível, sem acrescentar linha à grade. H1 é referência de arquivo. Verificar primeiro a competição com componentes não mídia por covariâncias e decomposição de baseline. Só propor sensibilidade adicional com justificativa e aprovação. P2 requer ganho científico incremental e tempo disponível. Patches históricos permanecem inativos.

## Piloto

Proposta para avaliação central posterior à aprovação definitiva de 2.4.6. Dois pilotos técnicos separados, primeiro validar o grafo de cada um e depois medir cada execução isoladamente. O GEO tem desvios hierárquicos e 40 mercados. O Nacional tem betas positivos diretos e degenerações. O sucesso de um não qualifica o outro. Propor duas cadeias, 100 iterações de adaptação e 50 draws retidos por cadeia por modelo, sem fixar a produção. Confirmar no commit a semântica de adaptação e descarte antes de converter em argumentos. Registrar sementes independentes por modelo e cadeia a partir da referência histórica 20261104, método de derivação e estado do gerador.

1. Congelar contrato com hashes do pacote, ambiente, máscara compilada, assinatura das 110 semanas e orçamento de RAM, disco e sessão. Manter CPU/JAX float64 como referência até justificativa explícita de mudança.
2. Inspecionar o caminho efetivo do NUTS, formas e variáveis livres, exclusão de degenerados e bijetores de fato usados, em especial nos betas NAT. Testar inversão, suporte, log-Jacobiano uma única vez, log-densidade e gradiente finitos no ponto inicial e em pequenas perturbações. Documentar inicializações dispersas reproduzíveis. Os testes TFP em evidencias/API.json não verificam o caminho interno completo.
3. Somente com autorização específica, medir separadamente compilação, adaptação e retenção. Registrar RSS de pico, tempo por draw, RAM disponível, tamanho por cadeia e projeção para quatro cadeias com margem. Exportar passos, aceitação, profundidade, energia e divergências disponíveis, erros e limitações da API.
4. Preservar cadeia completa com identificador, semente, contrato e checksum. Testar releitura e dimensões. Após interrupção, reaproveitar apenas cadeias completas compatíveis. Sem estado integral de adaptação e RNG, reiniciar a cadeia perdida. Não concatenar fragmentos como continuidade.
5. Bloquear produção por falhas de suporte, gradiente, inicialização, recursos, recuperação ou divergências sem explicação. Distinguir falha computacional de inadequação científica. Relatar por modelo e submeter custos e configuração revisada à central. O piloto não certifica convergência e não seleciona modelos por resultados reservados.

## Produção e diagnósticos

Estimação principal futura com quatro cadeias de referência. Para quantidades-chave exigir R-hat split rank-normalizado até 1,01, ESS bulk e tail de pelo menos 400, objetivo zero divergências. Inspecionar traços, ranks, MCSE, profundidade e energia quando disponíveis. Cobrir betas, eta, xi, controles, Promo, alpha, EC, sigma, nós, interceptos livres, baseline e contribuições por canal, totais e contrastes regionais. Excluir constantes dos diagnósticos de mistura. Comparar estimandos por cadeia e janelas, incerteza e estabilidade dos sinais e rankings. Limiares são alertas operacionais, sem garantia de validade.

Se houver mistura estável e ESS baixo ou MCSE relevante, propor mais retenção conforme ESS por segundo. Com divergências, cadeias separadas, saturação de profundidade ou energia problemática, investigar geometria, inicialização e adaptação antes de ampliar. Persistência bloqueia interpretação. Alteração de modelo depende da central. A quantidade final de draws ficará em aberto.

Preservar DIAG-V1 de configs/diagnosticos_posteriores.yaml. Após o filtro computacional, comparar predição, estrutura temporal, resíduos regionais, baseline e PPC posterior. Usar resíduos observado menos expectativa, sem concatenar mercados. ACF por pares de datas com contagens nos lags 1, 4, 8, 13 e 26, e 52 somente com 100 pares. PACF e Ljung–Box apenas em trechos regulares conforme limites históricos. Examinar tendências locais, dependência entre mercados, população, sequências de erro e multiplicidade BY. Comparar nível, dispersão, extremos e sazonalidade das réplicas ao observado. Confrontar contribuições com baseline, correlações entre canais e diferença prior–posterior. Boa reconstrução com atribuição muito variável limita identificação. Nenhum desses diagnósticos estabelece causalidade.

## Seleção, refit e teste

Ajustar no treino protegido. Após os diagnósticos, avaliar DEV nas mesmas 15 semanas e em conversões nacionais. Somar GEO na mesma cadeia e draw antes dos quantis. Comparar a média posterior da expectativa por MAE, RMSE, wMAPE = 100 Σ|erro|/Σ|y| e R² = 1−SSE/SST. Denominador zero implica resultado indefinido. Usar réplicas, com ruído antes da agregação, para cobertura e largura média dos intervalos centrais de 90%. Reportar por semana diferenças GEO menos NAT de perda absoluta e quadrática. Respeitar distâncias no calendário e dependência temporal, sem inferência i.i.d. automática. Com poucas datas esparsas, privilegiar descrição pareada.

Escolher dentro do conjunto de desenvolvimento por adequação estrutural, erros, resíduos, incerteza de atribuição e parcimônia em empate prático. Registrar a decisão antes de B. Após autorização, verificar transporte e refazer com 125 semanas protegendo as mesmas 31 de B, repetir os diagnósticos e avaliar B uma única vez sem retornar à seleção. O alvo é interpolação condicional às covariáveis observadas no calendário completo.

Regra candidata após seleção, sem execução. Para preservar a contribuição em conversões com escala positiva s, exigir s₁₂₅ β₁₂₅ = s₁₁₀ β₁₁₀. Logo beta_125 = beta_110 * s_110 / s_125. Deslocar o centro logarítmico de B no GEO ou mu_N no NAT por log(s_110/s_125), preservando DP log e dispersão de heterogeneidade. O DP na escala natural também é multiplicado pela razão. Verificar mesma exposição transformada, população, calendário, normalização, parametrização, retirada e unidade. Se for s_g = população_g × DP comum e a população ficar fixa, a razão é comum. Razões por mercado distintas impedem esse transporte por um centro único. Mudanças na centralização e nos demais componentes exigem análise separada. A regra não preserva automaticamente a fração de outro total de KPI e depende das escalas futuras e de aprovação.
