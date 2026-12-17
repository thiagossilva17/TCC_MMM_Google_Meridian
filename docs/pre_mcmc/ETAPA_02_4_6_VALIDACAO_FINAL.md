# Validação final da fase pré-MCMC

Em 17 de dezembro de 2026, a Etapa 2.5 registra a aprovação das etapas 2.4.6 e 2.4.7 comunicada pela conversa central. A publicação e o início da Etapa 3 dependem de decisões posteriores.

## Alcance da aprovação

**Científico.** A referência é GEO-K13 C4/H2 e NAT-K13 D nos seis canais. O [contrato integral](../../configs/pre_mcmc.json) prevalece sobre as configurações experimentais históricas. A [especificação](ETAPA_02_4_6_ESPECIFICACAO_CIENTIFICA.md) documenta as hipóteses, os estimandos e as assimetrias remanescentes. Permanecem 110 semanas de treino, 15 DEV e 31 B. A máscara A é separada.

**Computacional.** Os sete recibos do Colab indicam sucesso. O JSON oficial coincide com o contrato local. A validação examinou construção, alinhamento, agregação, isolamento de respostas e reconciliação numérica. Um draw técnico por modelo não demonstra convergência, identificação ou desempenho posterior.

**Pedagógico.** Os cinco artefatos da entrega 2.4.7 coincidem com o manifesto. O [notebook 02](../../notebooks/02_MMM_PRE_MCMC_COMPLETO.ipynb) preserva 102 identificadores rastreáveis e 31 saídas, incluindo 11 PNGs históricos. Cada saída é seguida de interpretação. A aprovação avalia o material, sem medir aprendizagem individual.

## Localização e reprodução

Os arquivos compactados permanecem fora do Git. As localizações abaixo são relativas à raiz do projeto ou à pasta que contém o repositório, indicada como pasta superior.

| Local | Material | Finalidade |
|---|---|---|
| Raiz | `ETAPA_02_4_6_DEPENDENCIAS.zip` | Entrada protegida do [notebook 07](../../notebooks/07_MMM_ESPECIFICACAO_CONSOLIDADA.ipynb) |
| Raiz | `ETAPA_02_4_6_ENTREGA.zip` e `ETAPA_02_4_7_ENTREGA.zip` | Fotografias originais, inclusive a versão anterior desta transferência |
| Pasta superior | `ETAPA_02_4_6_VALIDACAO_COLAB.zip` | Manifesto, sete estados e resultados técnicos |
| Pasta superior | Notebooks históricos 02 consolidado e 03–07 com saídas | Registro das execuções |
| Pasta superior | `ETAPA_02_1_3_COLAB/`, `ETAPA_02_2_PRIORS/` e pastas `ETAPA_02_4_1/` até `ETAPA_02_4_5_1/` | Relatórios, pareceres, resultados e dependências experimentais |

O [inventário de consolidação](ETAPA_02_4_7_INVENTARIO.json) discrimina versões e hashes. Para a triagem histórica vale a correção de API 2.2.1 V2. Para heterogeneidade valem o notebook 05 e as dependências V2 na subpasta 2.4.3. As pendências de Colab e avaliação nos documentos anteriores descrevem o momento de cada entrega.

O ambiente aprovado usa Meridian 2.1.0 no commit `02111531f8661373aa7b6ba31c316c67d72d1dd2`, CPU, JAX e float64. Ver [restrições de versões](../../configs/constraints-pre-mcmc.txt). A raiz de reprodução operacional é a extração isolada das dependências protegidas, com sentinelas em DEV e B. O checkout isolado do Git não contém esse pacote. A leitura estática dos notebooks principais dispensa esses arquivos.

| Arquivo | SHA256 |
|---|---|
| `ETAPA_02_4_6_DEPENDENCIAS.zip` | `391ef63a8937ff4b78d8b530e9bd2178a6ecd143feb880b4ddca0c5f495fc3b8` |
| `ETAPA_02_4_6_ENTREGA.zip` | `b12702ec2075d74529ea97d79fd23a102387cff10b00da7770bfab33c4c0652a` |
| `ETAPA_02_4_6_VALIDACAO_COLAB.zip` | `1a416ca1a5a53a4990dc2698ffc63692e04cfbb32667982fc36749df52556060` |
| `ETAPA_02_4_7_ENTREGA.zip` | `78ac90be1a737e8826cdcb90707d0600f5c11f2524bc614dd8214b7cd84aa873` |
| `pre_mcmc.json` | `585a03550689788a7df2ed0849a2aeb18aa5b9ccd89822e5f80fb7716d5faa9e` |
