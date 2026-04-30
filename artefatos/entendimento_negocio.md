# Entendimento do Negócio - Projeto de Otimização de Limites de Crédito — Banco Pan / BTG Pactual

## 1. Matriz de avaliação de valor - Oceano Azul

### 1.1. Contexto da comparação

&emsp; A matriz compara três abordagens possíveis para a definição de limites pré-aprovados de cartão de crédito no Banco PAN:

1. **Prática tradicional/empírica de crédito**: definição de limites com forte peso de histórico, regras herdadas e julgamento analítico, sem uma otimização formal da carteira.
2. **Solução simples por regras fixas**: aplicação de faixas predefinidas por score, renda, capacidade de pagamento ou filtros de política, com padronização maior, porém baixa personalização econômica.
3. **Solução proposta pelo grupo**: modelo de otimização linear que seleciona o limite pré-aprovado por cliente ou por agrupamentos de alta granularidade, maximizando retorno esperado e respeitando simultaneamente restrições de risco, capacidade de pagamento e política de crédito.

&emsp; A comparação está ancorada no desafio do projeto: transformar a definição de limites em uma decisão científica, escalável e auditável, capaz de equilibrar atratividade comercial, risco de inadimplência, retorno esperado e saúde da carteira.

### 1.2. Escala e critérios de atribuição das notas

&emsp; As notas variam de **1 a 5**, em que **1** indica baixa entrega de valor no atributo e **5** indica alta entrega de valor para o Banco PAN.

Para evitar uma avaliação apenas intuitiva, as notas foram atribuídas com base em cinco critérios:

- **Aderência ao desafio do parceiro**: o quanto a abordagem responde ao problema real de definir o limite ótimo, e não apenas aprovar ou reprovar crédito.
- **Equilíbrio entre risco e retorno**: capacidade de preservar a saúde da carteira sem sacrificar desnecessariamente a rentabilidade.
- **Aderência à capacidade de pagamento**: contribuição para reduzir desalinhamentos entre limite ofertado, renda observável e risco de endividamento.
- **Viabilidade operacional**: facilidade de escalar a solução, parametrizá-la e integrá-la ao fluxo futuro do banco.
- **Governança da decisão**: possibilidade de explicar, revisar, auditar e testar a lógica adotada.

### 1.3. Matriz de avaliação de valor

| Atributo de valor para o Banco PAN | Prática tradicional/empírica | Regras fixas | Solução proposta pelo grupo | Justificativa das notas |
|---|---:|---:|---:|---|
| 1. Precisão na definição do limite por cliente | 2 | 3 | 5 | A prática empírica tende a reaproveitar critérios históricos e o limite anteriormente concedido. Regras fixas melhoram a consistência, mas ainda tratam grupos heterogêneos de forma ampla. A solução proposta usa informações de risco, renda, capacidade de pagamento e retorno esperado para escolher o limite mais aderente a cada perfil. |
| 2. Controle simultâneo de risco e retorno | 2 | 2 | 5 | Na abordagem tradicional, risco e retorno podem ser avaliados de forma separada. Em regras fixas, o foco costuma ser mais prudencial do que econômico. No modelo do grupo, retorno esperado entra na função objetivo e o risco permanece limitado por restrições explícitas de inadimplência física e financeira. |
| 3. Aderência à capacidade de pagamento e alavancagem | 2 | 3 | 5 | Regras simples conseguem impor tetos genéricos, mas não ajustam bem a oferta quando a capacidade financeira muda entre perfis. A solução proposta trata capacidade de pagamento como restrição do problema, o que é particularmente relevante em um contexto em que o Banco Central alerta para o aumento do comprometimento de renda associado ao cartão de crédito. |
| 4. Granularidade e personalização por perfil de cliente | 2 | 2 | 5 | A prática tradicional e as regras por faixa tendem a gerar limites excessivamente padronizados. A solução do grupo busca decisão individualizada e, quando necessário, pode operar com clusterização de alta granularidade, preservando diferenciação econômica relevante entre perfis. |
| 5. Governança, transparência e auditabilidade | 2 | 3 | 4 | Regras fixas são fáceis de explicar, mas podem esconder trade-offs pouco eficientes. A solução proposta explicita função objetivo, variáveis, parâmetros e restrições, o que melhora a governança. A nota não é 5 porque instituições financeiras precisam submeter modelos relevantes a avaliação periódica, documentação e testes de estresse, o que aumenta a exigência de governança para uma solução otimizada. |
| 6. Escalabilidade e integração operacional | 2 | 3 | 4 | Regras fixas são simples de operar, porém limitadas em valor. O modelo proposto é mais robusto e escalável para bases massificadas, mas sua nota é 4 porque ainda depende de pipeline de dados confiável, validação com áreas internas e integração ao motor de crédito. |
| 7. Atratividade comercial e potencial de ativação | 2 | 2 | 4 | Limites muito baixos reduzem conversão, uso e percepção de valor; limites muito altos deterioram a carteira. O PAN reconhece publicamente o cartão como instrumento de engajamento e retenção, e afirma que clientes podem receber mais limite conforme usam o cartão adequadamente. Isso reforça que o limite não é apenas um controle de risco, mas também uma alavanca comercial. |
| 8. Flexibilidade para cenários e metas de negócio | 1 | 2 | 5 | Na abordagem tradicional, ajustar metas de produção, rentabilidade ou exposição exige retrabalho analítico. Regras fixas permitem alguns ajustes, mas com baixa finesse. A solução proposta incorpora metas e restrições como parâmetros, permitindo simular cenários de crescimento, conservadorismo ou mudança no apetite de risco sem redesenhar toda a política. |



![Gráfico da matriz de avaliação de valor](../assets/matriz_avaliacao_oceano_azul.svg)
<figcaption style="text-align: center;">
 Figura 1: Curva de valor da matriz
</figcaption>

### 1.4. Leitura estratégica da matriz

&emsp; A curva de valor da solução proposta se destaca porque ela entrega valor alto justamente nos atributos mais críticos para o problema do parceiro: precisão do limite, balanceamento risco-retorno, aderência à capacidade de pagamento e flexibilidade para metas de negócio.

&emsp; A prática tradicional preserva continuidade operacional, mas não torna explícito o racional econômico da decisão. A alternativa por regras fixas melhora a padronização, porém ainda captura pouco a heterogeneidade dos clientes e dos cenários de carteira.

### 1.5. Evidências externas que reforçam a comparação

&emsp; Alguns fatos públicos ajudam a justificar por que esses atributos foram escolhidos e por que a solução proposta tende a ter maior valor:

- **Estratégia do parceiro**: na divulgação de resultados do 4T24, o PAN afirma que cartão de crédito e empréstimo pessoal são produtos essenciais para engajar e reter clientes, e que clientes terão mais limite à medida que utilizarem o cartão adequadamente. Isso reforça a relevância dos atributos de atratividade, ativação e progressão de limite.
- **Crédito responsável e capacidade de pagamento**: o Banco Central aponta, no Relatório de Cidadania Financeira 2025, que o comprometimento médio de renda com cartão chegou a 54% em 2024, o que fortalece a necessidade de tratar capacidade de pagamento como elemento central, e não secundário, da matriz.
- **Uso de dados para melhorar a oferta**: o próprio Banco Central informa que o Open Finance já permitiu análises de crédito mais assertivas, melhor adequação dos limites e melhor comprovação de capacidade de pagamento, especialmente para públicos com menor formalização de renda.
- **Governança prudencial**: a Resolução CMN nº 4.557/2017 exige avaliação periódica de modelos relevantes e programa de testes de estresse, o que justifica tratar governança, auditabilidade e análise de cenários como atributos de valor, e não como detalhes técnicos.
- **Prevenção do superendividamento**: a Lei nº 14.181/2021 reforça o princípio do crédito responsável no Brasil, o que aumenta a importância de soluções que não maximizem apenas produção comercial, mas também adequação do limite ao orçamento do cliente.

### 1.6. Quatro ações do Oceano Azul aplicadas ao projeto

#### Eliminar

- **Concessão padronizada sem segmentação suficiente**: eliminar a lógica de tratar clientes elegíveis como blocos amplos quando há dados para diferenciá-los.
- **Critérios implícitos ou pouco documentados**: eliminar decisões cuja justificativa final dependa excessivamente de interpretação humana posterior.
- **Dependência de ajustes artesanais recorrentes**: eliminar parte do retrabalho de recalibrar manualmente políticas toda vez que a meta de negócio mudar.

#### Reduzir

- **Subjetividade na concessão de limites**: reduzir a dependência de interpretações manuais, substituindo parte da decisão por uma formulação matemática auditável.
- **Exposição desnecessária ao risco**: reduzir a concessão de limites excessivos para clientes com maior probabilidade de inadimplência ou baixa capacidade de pagamento.
- **Retrabalho analítico entre áreas**: reduzir ciclos manuais entre Data Science, estratégia e negócio ao parametrizar metas e restrições dentro do próprio modelo.
- **Desalinhamento entre limite e capacidade financeira**: reduzir situações em que o limite ofertado é comercialmente agressivo, mas prudencialmente frágil.


#### Aumentar

- **Controle simultâneo da inadimplência física e financeira**: elevar a sofisticação da política ao observar não só a chance média de default, mas também o peso financeiro da exposição concedida.
- **Adequação econômica do limite**: aumentar a chance de ofertar limites suficientemente atrativos para ativação e uso, mas compatíveis com o risco da carteira.
- **Consistência da política de crédito**: elevar a padronização da decisão em escala, sem abrir mão da personalização econômica.
- **Capacidade de simulação executiva**: aumentar a utilidade gerencial da solução, permitindo testar cenários antes da implementação.

#### Criar

- **Lógica estruturada de otimização de limites**: criar um mecanismo de decisão que substitui tabelas estáticas por uma escolha ótima condicionada a restrições reais do negócio.
- **Integração explícita entre risco, retorno e capacidade de pagamento**: criar uma decisão única que trate esses elementos como dimensões inseparáveis do problema.
- **Base para política dinâmica de limites**: criar condições para evoluir, no futuro, para revisões periódicas de limite orientadas por comportamento e uso responsável do produto.
- **Saída operacional para integração futura**: criar uma estrutura de resultados e software em Python compatíveis com a realidade de implantação posterior do parceiro.

### 1.7. Como a solução gera diferenciação

&emsp; A solução proposta cria valor para o Banco PAN/BTG porque conecta a decisão de limite ao resultado econômico esperado da carteira. Em vez de apenas aprovar ou negar clientes, ela busca responder qual limite deve ser pré-aprovado para cada cliente elegível, considerando que limites baixos podem reduzir conversão e atratividade, enquanto limites altos podem elevar inadimplência e comprometer a saúde financeira do produto.

&emsp; Essa diferenciação é especialmente relevante para o contexto do projeto porque o Banco PAN/BTG atua em crédito massificado e canais digitais, onde decisões precisam ser escaláveis, consistentes e governadas. Ao formalizar função objetivo, variáveis de decisão e restrições de risco, a solução do grupo oferece uma forma mais robusta de comparar o limite previamente concedido com o limite sugerido pelo modelo, que é justamente um dos critérios de validação indicados pelo parceiro.

## 2. Matriz de Risco e Oportunidades

&emsp; Esta seção apresenta a análise de riscos e oportunidades associados à solução proposta para o Banco Pan. O objetivo é mapear os principais eventos que podem impactar o resultado do modelo, a operação de crédito e o retorno financeiro da carteira, bem como identificar os ganhos que a solução pode gerar caso seja bem executada. Cada risco e cada oportunidade foram avaliados segundo dois critérios, probabilidade de ocorrência e magnitude do impacto no negócio, e posicionados em uma matriz conjunta que permite visualizar de forma clara quais pontos merecem maior atenção ao longo do desenvolvimento.

### 2.1 Critérios de Classificação — Riscos

&emsp; Para posicionar cada risco na matriz, o grupo utilizou dois eixos de avaliação:

**Probabilidade** mede a chance de o risco se concretizar ao longo do projeto, considerando o contexto técnico e o escopo da solução:

| Nível | Probabilidade | Descrição |
|-------|--------------|-----------|
| Muito Provável | 90% | O evento tende a ocorrer na maioria dos cenários |
| Provável | 70% | Há mais chance de ocorrer do que de não ocorrer |
| Possível | 50% | Pode ocorrer em alguns cenários, especialmente se não houver atenção ao ponto |
| Improvável | 30% | Pouco provável, mas não pode ser descartado |
| Muito Improvável | 10% | Dificilmente ocorrerá dado o contexto atual do projeto |

**Impacto** mede a gravidade das consequências para o modelo, para o resultado financeiro ou para a operação do banco caso o risco se concretize:

| Nível | Descrição |
|-------|-----------|
| Severo | Compromete diretamente o resultado financeiro do banco ou invalida a solução |
| Significante | Prejudica de forma relevante a qualidade ou a aplicabilidade da solução |
| Moderado | Reduz a confiança na solução ou sua utilidade prática, mas não a invalida |
| Pouco | Efeito limitado, contornável sem grandes esforços |
| Insignificante | Impacto negligenciável no resultado final |

&emsp; O posicionamento de cada risco foi decidido com base na análise do escopo do projeto, das restrições do TAPI e das características da base de dados fornecida pelo Banco Pan. Riscos de maior probabilidade e impacto foram tratados como prioritários na análise crítica.

---

### 2.2 Riscos Identificados

| # | Risco | Causa Provável | Impacto Esperado | Nível | Posição na Matriz |
|---|-------|----------------|-----------------|---------------|-------------------|
| R01 | Concessão de limites altos para clientes com alto risco de inadimplência | Sem a restrição de alavancagem individual, o solver pode encontrar soluções aparentemente rentáveis na agregação que alocam crédito alto demais para clientes com PD elevado | Piora da inadimplência financeira da carteira, comprometendo a saúde financeira do banco e invalidando a solução perante o parceiro | Possível | Alta criticidade — Possível x Severo |
| R02 | Concessão de limites excessivamente baixos, reduzindo a atratividade do produto | Restrições de risco mal calibradas podem fazer o solver priorizar a redução de inadimplência em detrimento do retorno esperado, tornando a oferta pouco atraente | Redução da taxa de conversão do produto e queda no retorno financeiro gerado pela carteira | Possível | Alta criticidade — Possível x Severo |
| R03 | Formulação da função objetivo sem aderência ao negócio | Traduzir a lógica de rentabilidade do produto para uma expressão linear não é trivial, com risco de omitir componentes como receita de interchange ou perda esperada, ou de ponderá-los incorretamente | O modelo passaria a otimizar algo que não reflete o retorno financeiro real, invalidando os resultados perante o parceiro | Provável | Alta criticidade — Provável x Severo |
| R04 | Uso inadequado ou mal interpretado das variáveis disponíveis | Com mais de 15 variáveis na base, é natural priorizar as mais óbvias — renda e PD — sem explorar campos como `delta_capacidade_pagamento` ou `score_credito_cross` | Enfraquecimento das restrições do modelo e comprometimento da qualidade dos limites sugeridos para perfis específicos | Provável | Alta criticidade — Provável x Severo |
| R05 | Dependência excessiva de premissas não justificadas economicamente | Para manter o problema linear, simplificações são inevitáveis, mas há risco de tratá-las como neutras sem avaliar o quanto cada uma afeta os resultados | Redução da credibilidade da solução perante o parceiro, que não consegue avaliar a validade dos resultados sem conhecer as hipóteses adotadas | Provável | Criticidade moderada — Provável x Moderado |
| R06 | Descumprimento das restrições de inadimplência física e financeira da carteira | As métricas de inadimplência física (média simples do PD) e financeira (média ponderada pelo limite) possuem lógicas distintas e podem ser confundidas ou ter uma delas omitida | Violação direta da política de crédito do banco, invalidando a solução mesmo que o modelo funcione tecnicamente | Possível | Alta criticidade — Possível x Severo |
| R07 | Dificuldade de integração da solução com o ambiente do parceiro | Desenvolver sem considerar o ambiente de produção do banco pode resultar no uso de bibliotecas ou versões de Python indisponíveis na infraestrutura interna | A solução teria valor acadêmico, mas perderia aplicabilidade prática, inviabilizando a integração ao motor de crédito do banco | Possível | Criticidade moderada — Possível x Moderado |
| R08 | Clusters insuficientemente discriminativos na abordagem clusterizada | Usar variáveis pouco relevantes ou criar grupos em quantidade insuficiente pode agrupar clientes com perfis de risco muito distintos | O limite definido para um cluster não seria adequado para nenhum cliente individualmente, diluindo o principal valor da abordagem | Improvável | Criticidade moderada — Improvável x Significante |
| R09 | Ausência de validação comparativa com os limites praticados atualmente pelo banco | O foco no desenvolvimento do modelo pode fazer com que a etapa de comparação com o campo `limite_ofertado` seja deixada para o final ou esquecida | Sem essa comparação, o parceiro não tem argumento concreto para adotar a solução em produção | Provável | Alta criticidade — Provável x Severo |
| R10 | Exposição de dados sigilosos fora do ambiente seguro | É comum versionar todos os arquivos do projeto sem configurar o `.gitignore` para excluir as bases de dados fornecidas pelo parceiro | Consequências contratuais e acadêmicas sérias para o grupo por violação do termo de confidencialidade do TAPI | Possível | Alta criticidade — Possível x Severo |

---

### 2.3 Análise dos Riscos Críticos

&emsp; O risco de maior criticidade absoluta é R06, classificado como **Muito Provável x Severo** e único nesse quadrante. Em seguida, R03 ocupa o quadrante **Provável x Severo** e R01 o quadrante **Possível x Severo**. Os três representam as principais ameaças à validade da solução perante o parceiro:

**R06 — Descumprimento das restrições de inadimplência física e financeira**

&emsp; Este é o risco de maior criticidade da matriz por combinar alta probabilidade com impacto severo. O banco exige que a carteira ofertada não piore a inadimplência física, que é a média simples da probabilidade de default de todos os clientes, nem a inadimplência financeira, que é a média ponderada dessa probabilidade pelo limite concedido. São duas restrições distintas que precisam ser satisfeitas simultaneamente, e a diferença entre elas não é imediata para quem não tem background em crédito. A chance de confundi-las ou de implementar apenas uma é alta, e o resultado seria uma solução que viola diretamente a política de crédito do banco, mesmo que o modelo funcione bem tecnicamente. A mitigação passa por esclarecer as definições com o parceiro e testar cada restrição de forma isolada antes de rodar a otimização completa.

**R03 — Formulação da função objetivo sem aderência ao negócio**

&emsp; A função objetivo é o coração do modelo e, se ela não representar corretamente a rentabilidade esperada pelo banco, todo o processo de otimização estará maximizando a métrica errada. O risco é classificado como Provável porque a formulação da FO é a parte mais aberta e interpretativa do projeto, sem resposta única, envolvendo decisões sobre quais componentes incluir, como receita de interchange e perda esperada por inadimplência, e como ponderá-los de forma linear. Uma FO mal construída invalidaria os resultados perante o parceiro independentemente de quão bem as restrições estejam formuladas. A mitigação passa por validar a formulação diretamente com o parceiro antes de implementar.

**R01 — Concessão de limites altos para clientes com alto risco de inadimplência**

&emsp; Este risco representa a falha mais direta na operação do banco, que seria o modelo sugerir limites elevados para clientes com PD alto por ausência ou má formulação da restrição de alavancagem individual. O impacto é severo porque afeta diretamente a saúde financeira da carteira, já que clientes alavancados além da sua capacidade de pagamento tendem a entrar em default, aumentando as perdas esperadas. A classificação como Possível reflete que esse erro depende de acertar múltiplas restrições ao mesmo tempo, mas é perfeitamente realizável se a restrição de alavancagem for negligenciada. A mitigação envolve testar o modelo com os casos extremos da base, especialmente clientes com PD muito alto, verificando se os limites sugeridos para esses perfis são compatíveis com sua capacidade de pagamento.

---

### 2.4 Critérios de Classificação — Oportunidades

&emsp; A matriz de oportunidades segue a mesma lógica estrutural da matriz de riscos, mas com interpretação invertida: enquanto os riscos mapeiam eventos negativos que o projeto precisa evitar ou mitigar, as oportunidades mapeiam resultados positivos que a solução pode gerar para o negócio e a operação do banco caso seja bem executada.

&emsp; Os dois eixos de avaliação são:

&emsp; **Probabilidade** mede a chance de a oportunidade se concretizar, considerando as escolhas técnicas do modelo e o contexto do parceiro. A escala é a mesma utilizada para os riscos:

| Nível | Probabilidade | Descrição no contexto de oportunidades |
|-------|--------------|----------------------------------------|
| Muito Provável | 90% | A oportunidade tende a se realizar na maioria dos cenários de execução |
| Provável | 70% | Há mais chance de se concretizar do que de não ocorrer, dado o escopo da solução |
| Possível | 50% | Pode se realizar se o modelo for bem formulado e validado com o parceiro |
| Improvável | 30% | Pouco provável dentro do escopo atual, mas realizável com esforço adicional |
| Muito Improvável | 10% | Dificilmente se concretizará no horizonte do projeto |

&emsp; **Impacto** mede o ganho gerado para o negócio ou para a operação do banco caso a oportunidade se concretize. A escala espelha a de riscos, mas com sinal positivo:

| Nível | Descrição no contexto de oportunidades |
|-------|----------------------------------------|
| Severo | Gera impacto positivo expressivo e direto no resultado financeiro ou na operação do banco |
| Significante | Melhora de forma relevante a qualidade da decisão de crédito ou a eficiência operacional |
| Moderado | Traz ganho real, mas de alcance mais limitado ou de realização mais longa |
| Pouco | Benefício marginal, com efeito reduzido no negócio |
| Insignificante | Ganho negligenciável para o resultado final |

&emsp; Assim como nos riscos, oportunidades de maior probabilidade e impacto foram posicionadas nos quadrantes de maior destaque da matriz e priorizadas na análise. Cada oportunidade foi avaliada de forma independente dos riscos, e a coincidência de posição entre um risco e uma oportunidade na matriz não implica relação entre eles, apenas reflete avaliações distintas sobre eventos de naturezas opostas.

---

### 2.5 Oportunidades Identificadas

| # | Oportunidade | Condição para Realização | Benefício Esperado | Nível | Posição na Matriz |
|---|--------------|--------------------------|-------------------|---------------|-------------------|
| O01 | Aumento da rentabilidade esperada da carteira de crédito | O modelo identificar clientes que hoje recebem limites subótimos em relação ao seu perfil de risco e capacidade de pagamento, ajustando-os para valores mais adequados | Geração de mais receita de interchange sem aumento proporcional da inadimplência, melhorando o resultado financeiro do produto | Provável | Alto potencial — Provável x Severo |
| O02 | Redução da inadimplência financeira da carteira | A correta formulação das restrições de alavancagem redirecionar crédito de clientes com PD alto para perfis mais saudáveis, reduzindo a exposição financeira ao risco de default | Melhora da qualidade da carteira e redução das perdas esperadas pelo banco no produto de cartão | Possível | Alto potencial — Possível x Severo |
| O03 | Transformação da concessão de crédito em processo sistemático e replicável | O modelo ser entregue em Python com formulação teórica documentada, permitindo integração ao motor de crédito e ajustes rápidos frente a mudanças de cenário | Substituição de uma decisão empírica por um processo auditável, escalável e passível de melhoria contínua | Provável | Potencial relevante — Provável x Significante |
| O04 | Redução do risco de superendividamento dos clientes | As restrições de capacidade de pagamento individual impedirem concessões incompatíveis com o perfil financeiro de cada cliente | Melhora da qualidade da carteira no longo prazo e redução da exposição a inadimplência tardia, além de alinhamento com práticas responsáveis de crédito | Possível | Potencial moderado — Possível x Moderado |
| O05 | Apoio à estratégia de inclusão financeira responsável do banco | O modelo ampliar o acesso ao crédito para perfis subatendidos que hoje recebem limites excessivamente conservadores, sem comprometer os indicadores de risco da carteira | Expansão da base de clientes ativos com cartão, alinhada à agenda de inclusão financeira do Banco Pan e ao seu posicionamento de mercado | Possível | Potencial relevante — Possível x Significante |
| O06 | Geração de base estruturada para evolução futura do modelo | A formulação em otimização linear criar uma estrutura extensível, à qual novas variáveis podem ser incorporadas sem reformulação completa do problema | Aceleração de ciclos futuros de melhoria do modelo, reduzindo o esforço necessário para incorporar novas evidências de negócio | Provável | Potencial moderado — Provável x Moderado |

---

### 2.6 Análise das Oportunidades Prioritárias

&emsp; As oportunidades de maior potencial são O01 (**Provável x Severo**) e O02 (**Possível x Severo**), seguidas de O03 e O05 nos quadrantes de impacto Significante. As três a seguir merecem destaque pela relevância direta ao negócio do parceiro:

**O01 — Aumento da rentabilidade esperada da carteira**

&emsp; Esta é a oportunidade de maior impacto potencial e a que mais diretamente justifica o projeto para o Banco Pan. A premissa é que a política atual de concessão de limites, por ser empírica, tende a subestimar o limite adequado para clientes de bom perfil, deixando receita de interchange na mesa. Um modelo de otimização bem calibrado pode identificar sistematicamente esses clientes e sugerir limites melhor ajustados ao risco individual, gerando mais retorno sem aumentar proporcionalmente a inadimplência. A realização dessa oportunidade depende diretamente da qualidade da formulação da função objetivo e da correta incorporação das variáveis disponíveis na base.

**O02 — Redução da inadimplência financeira da carteira**

&emsp; Ao incorporar explicitamente as restrições de alavancagem por perfil de risco, o modelo pode redirecionar crédito de clientes com alta probabilidade de default para perfis mais saudáveis. O resultado seria uma carteira com melhor qualidade de risco, tanto no percentual de inadimplência física quanto na inadimplência financeira, que pondera o risco pelo volume de crédito exposto. Essa oportunidade é classificada como Possível porque depende de calibragem cuidadosa das restrições, mas o impacto seria severo caso se concretize, afetando diretamente as perdas esperadas do banco.

**O03 — Transformação da concessão em processo sistemático e replicável**

&emsp; Independentemente dos ganhos financeiros imediatos, a entrega de um modelo documentado, formulado teoricamente e implementado em Python representa um avanço estrutural para o banco. Hoje a decisão de limite é difícil de auditar, ajustar e escalar, e com a solução proposta o banco passa a ter um processo que pode ser revisado, atualizado com novos dados e integrado ao motor de crédito existente. Essa oportunidade tende a se concretizar como consequência natural de uma boa execução do projeto, tornando-a a de maior probabilidade entre as identificadas.

---

### 2.7 Visualização da Matriz

&emsp; A matriz abaixo apresenta os riscos (lado esquerdo — Ameaças) e as oportunidades (lado direito — Oportunidades) posicionados de forma independente, cada qual avaliado por seus próprios critérios de probabilidade e impacto. O espelhamento da escala de impacto reflete a simetria da análise: quanto mais à esquerda na ameaça, menor o impacto negativo; quanto mais à direita na oportunidade, menor o ganho potencial. 

&emsp; A imagem a seguir deve ser considerada em conjunto com as tabelas apresentadas anteriormente, aprensentando a localização de cada Risco e Oportunidade, que antes foi mostrada nas tabelas das seções 2.5 e 2.2:

<figure align="center">
  <img src="..\assets\MatrizDeRisco.png" alt="Matriz de Riscos e Oportunidades" width="600">
  <figcaption>Matriz de Riscos e Oportunidades - Autoria própria</figcaption>
</figure>

---

## 3. Canvas da Proposta de Valor

### 3.1 Contexto e nível de análise

&emsp; O Canvas da Proposta de Valor foi construído a partir do **cliente direto da solução**: os times internos do Banco PAN/BTG responsáveis por planejar, solicitar, avaliar e aprovar mudanças de política de limite para a carteira.

&emsp; Essa escolha é coerente com o TAPI porque o uso da solução ocorre de maneira conjunta entre Data Science e estratégia de crédito, com integração futura ao motor de crédito. O Canvas também reconhece o **cliente final impactado**: os correntistas elegíveis ao cartão de crédito, que recebem limites mais ou menos adequados conforme a qualidade da política definida.

### 3.2 Segmento de cliente

#### Cliente direto

- **Área de atuação:** time de políticas e estratégia de crédito do Banco PAN/BTG.
- **Papel no processo:** planejar ajustes de política de limite, solicitar simulações, validar resultados e aprovar alterações.
- **Objetivo:** definir limites pré-aprovados com critério, consistência e apoio analítico, equilibrando retorno, risco e capacidade de pagamento.
- **Expectativa:** ajustar limites com agilidade e segurança de que a recomendação do modelo é coerente com o perfil do cliente.

#### Stakeholders relacionados

- **Data Science de crédito:** Executa e valida tecnicamente o modelo de otimização.
- **Cliente final impactado:** correntistas elegíveis que recebem ofertas de limite mais compatíveis com seu perfil de risco e capacidade de pagamento.


<img src="../assets/value-proposition-canvas.png">
<figcaption style="text-align: center;">
 Figura 2: Canvas da Proposta de Valor
</figcaption>


### 3.3 Perfil do cliente

#### Tarefas do cliente *(Customer Jobs)*

- **Planejar e ajustar políticas de limite de crédito**, considerando apetite de risco, metas de produção e capacidade de pagamento dos clientes.
- **Solicitar e avaliar simulações de cenários**, comparando alternativas de limite antes de aprovar mudanças de política.
- **Validar tecnicamente as recomendações de limite**, garantindo coerência com o perfil de cada segmento de cliente.
- **Aprovar decisões com agilidade e segurança técnica**, dentro das restrições operacionais e de governança do banco.
- **Acompanhar o impacto das políticas de limite** sobre inadimplência, rentabilidade e ativação da carteira.

#### Dores *(Pains)*

- **Dificuldade em equilibrar atratividade, risco e retorno simultaneamente**: limites baixos reduzem conversão; limites altos elevam exposição e perdas.
- **Dependência de critérios empíricos e heurísticos**, sem formulação estruturada que permita comparar alternativas de forma objetiva.
- **Retrabalho recorrente entre negócio e Data Science**: pequenas mudanças de parâmetro exigem nova solicitação, execução e validação.
- **Baixa explicabilidade da recomendação final**, tornando a defesa da política mais vulnerável a questionamentos internos.
- **Risco de desalinhamento entre limite ofertado e capacidade de pagamento** do cliente, especialmente em perfis de maior risco.

#### Ganhos *(Gains)*

- **Recomendações de limite claras e justificáveis**, com racional técnico que sustenta a defesa da política internamente.
- **Visibilidade simultânea de risco e rentabilidade**, facilitando o balanceamento entre crescimento da carteira e controle de inadimplência.
- **Agilidade para ajustar limites** frente a mudanças de mercado, metas ou apetite de risco, sem retrabalho manual extenso.
- **Maior precisão e personalização da concessão**, evitando limites genéricos para perfis economicamente distintos.
- **Governança mais robusta**, com função objetivo, restrições e premissas documentadas para auditoria e validação.

### 3.4 Mapa de valor da solução

#### Produtos e Serviços

- **Modelo de otimização linear** para definição ótima de limites pré-aprovados de cartão de crédito.
- **Formulação matemática documentada**, contendo função objetivo, variáveis de decisão, parâmetros, premissas e restrições utilizadas.
- **Recomendação de limite por cliente ou por cluster de alta granularidade**, com preferência por decisão individualizada e possibilidade de solução clusterizada com no mínimo 100 clusters.
- **Função objetivo orientada à maximização do retorno esperado**, considerando simplificações lineares aderentes ao escopo do projeto, como receitas de interchange e perda esperada.
- **Restrições de risco da carteira**, contemplando inadimplência física e inadimplência financeira.
- **Restrições de capacidade de pagamento e alavancagem**, evitando maior alavancagem para clientes de pior perfil de risco.

#### Aliviadores de Dor *(Pain Relievers)*

- **Substitui critérios empíricos por uma formulação matemática auditável**, reduzindo dependência de heurísticas e julgamento manual.
- **Integra risco, retorno e capacidade de pagamento em uma única formulação**, eliminando a necessidade de equilibrar esses objetivos de forma manual. 
- **Parametriza metas e restrições dentro do modelo**, reduzindo o retrabalho entre negócio e Data Science a cada mudança de política.
- **Aumenta a explicabilidade da recomendação**, pois cada limite sugerido decorre de função objetivo e restrições previamente documentadas.
- **Impõe restrições de risco e capacidade de pagamento**, evitando tanto limites excessivos para clientes arriscados quanto restrições desnecessárias para bons perfis.

#### Criadores de Ganho *(Gain Creators)*

- **Gera recomendações de limite mais aderentes ao perfil do cliente**, combinando renda, capacidade de pagamento, scores e risco esperado.
- **Maximiza o retorno esperado da carteira**, direcionando maior exposição para clientes com melhor relação risco-retorno.
- **Permite avaliar trade-offs de forma objetiva**, como volume ofertado versus inadimplência financeira ou rentabilidade versus aprovação.
- **Apoia respostas ágeis a mudanças de estratégia**, pois metas e restrições são ajustáveis por parâmetro sem redesenhar o modelo.
- **Cria base para evolução contínua da política de crédito**, incluindo revisões periódicas de limite e novas restrições de negócio.

### 3.5 Encaixe entre dores, ganhos e solução

| Elemento do perfil do cliente | Situação atual | Resposta da solução proposta |
|---|---|---|
| Definir limites com segurança | Políticas aprovadas sem critério estruturado podem ser apenas a opção "menos pior" disponível | O modelo compara cenários e recomenda limites com base em objetivo econômico e restrições explícitas |
| Equilibrar risco e retorno | A decisão precisa considerar inadimplência, rentabilidade, capacidade de pagamento e atratividade de forma simultânea | A função objetivo maximiza retorno esperado enquanto restrições limitam risco físico, financeiro e alavancagem |
| Reduzir retrabalho operacional | Pequenas alterações de parâmetro exigem nova solicitação ao time técnico, nova execução e nova validação | A solução em Python parametriza entradas e saídas, tornando simulações futuras mais ágeis e estruturadas |
| Interpretar e defender resultados | Recomendações sem racional explícito ficam vulneráveis a questionamentos de liderança e governança | A documentação técnica apresenta função objetivo, premissas, restrições e interpretação econômica dos resultados |
| Garantir governança e auditabilidade | Decisões de crédito precisam ser defensáveis, auditáveis e integráveis ao ambiente governado | O modelo explicita regras, variáveis, restrições e limites operacionais, criando rastreabilidade decisória |


### 3.6 Síntese da proposta de valor

&emsp; A solução proposta entrega valor ao Banco PAN/BTG ao permitir que o time de políticas de crédito defina limites pré-aprovados de forma mais científica, ágil e governada, substituindo um processo dependente de simulações pontuais e validações manuais por uma lógica estruturada de otimização, capaz de mostrar como cada decisão afeta risco, retorno e aderência à capacidade de pagamento.

&emsp; Do ponto de vista do banco, a proposta reduz o risco de conceder limites inadequados, melhora a alocação de exposição da carteira e cria uma base mais robusta para tomada de decisão em crédito massificado. Do ponto de vista do correntista elegível, o impacto esperado é receber uma oferta de limite mais compatível com seu perfil financeiro, favorecendo a atratividade do produto sem estimular endividamento incompatível com sua capacidade de pagamento.

## 4. Análise Financeira do Projeto

> **Nota metodológica:** O TAPI não apresenta orçamento fechado para esta implementação. Os valores a seguir combinam **dados extraídos diretamente das bases fornecidas pelo parceiro** (safras M1, M2 e M3) com premissas de mercado explicitamente declaradas para os itens sem referência nos dados. Toda estimativa assumida está identificada como tal.

---

### 4.1 Premissas Gerais da Análise

&emsp; As premissas abaixo combinam dados extraídos diretamente das bases fornecidas pelo parceiro (safras M1, M2 e M3) com estimativas de mercado para os itens sem referência nos dados. Cada premissa está identificada pela sua origem.

| Código | Premissa | Valor | Origem |
|--------|----------|-------|--------|
| P1 | Clientes elegíveis por safra | ~2.260.000 | **Base de dados** (M1: 1.836.085 / M2: 1.805.274 / M3: 3.137.258 — média) |
| P2 | Limite médio ofertado | R$ 1.178 | **Base de dados** (M1: R$ 1.178 / M2: R$ 1.247 / M3: R$ 1.109 — média) |
| P3 | Taxa de inadimplência atual (over30mob3) | 7,51% | **Base de dados** (M1: 7,59% / M2: 7,50% / M3: 7,45% — média) |
| P4 | Taxa de ativação entre contratantes | 86,1% | **Base de dados** (M1: 87,7% / M2: 84,4% — média) |
| P5 | Gasto mensal médio do cliente ativo | R$ 353 (30% do limite) | Estimativa — benchmark setor de cartões no Brasil |
| P6 | Taxa de interchange | 1,2% por transação | Estimativa — média de mercado (Abecs/BCB) |
| P7 | Melhora esperada na inadimplência | 0,2 p.p. (de 7,51% para 7,31%) | Estimativa conservadora — ganho incremental sobre processo já existente |
| P8 | Taxa de recuperação sobre saldo inadimplente | 30% | Estimativa — benchmark mercado de crédito não consignado |
| P9 | Cobertura do modelo no ano 1 | 10% da carteira elegível = 226.000 clientes | Estimativa — ano 1 inclui desenvolvimento, testes e entrada em produção apenas no 2º semestre |
| P10 | Custo-hora profissional técnico sênior | R$ 180/hora | Estimativa — mercado brasileiro de Data Science bancário (CLT + encargos) |
| P11 | Crescimento no volume transacionado da base ativa coberta pelo modelo | 3% | Estimativa conservadora — efeito esperado da melhor adequação de limites ao perfil de risco |

> **Nota sobre P9:** Diferentemente de um sistema já em produção, o primeiro ano contempla os meses de desenvolvimento, validação e homologação. A solução entra efetivamente em operação apenas na segunda metade do ano, justificando uma cobertura inicial conservadora de 10% da base elegível (~226.000 clientes).

---

### 4.2 Investimento Inicial

Valor que o Banco Pan precisaria desembolsar para colocar a solução em produção.

| Item | Detalhamento | Valor (R$) |
|------|-------------|-----------|
| Desenvolvimento do modelo e testes | 7 profissionais × 120h × R$ 180/h (P10) | R$ 151.200 |
| Integração com sistemas internos | Esforço de TI para conexão ao motor de crédito e APIs internas | R$ 150.000 |
| Governança e segurança de dados | Compliance LGPD, controles internos, horas jurídicas | R$ 20.000 |
| Documentação e transferência de conhecimento | 1 profissional × 40h × R$ 180/h | R$ 7.200 |
| **Total Investimento Inicial** | | **R$ 328.400** |

---

### 4.3 Custos Operacionais Anuais

Custos para manter a solução funcionando ao longo do primeiro ano.

| Item | Detalhamento | Valor anual (R$) |
|------|-------------|-----------------|
| Monitoramento do modelo | 0,5 FTE × R$ 120.000/ano (analista DS pleno) | R$ 60.000 |
| Infraestrutura computacional | Cloud computing para processar lotes de 250k clientes | R$ 40.000 |
| Ajustes periódicos de parâmetros | 40h/trimestre × R$ 180/h × 4 trimestres (P10) | R$ 28.800 |
| **Total Custo Operacional Anual** | | **R$ 128.800** |

---

### 4.4 Receita Incremental Gerada pelo Projeto (1 ano)

&emsp; Seguindo a orientação de usar apenas o **aumento causado pela solução**, os benefícios são calculados sobre os 250.000 clientes cobertos no ano 1 (P9) e apresentados com o comparativo "antes vs. depois".

#### Benefício 1 — Redução de perdas por inadimplência *(economia — custo evitado)*

&emsp; O modelo otimiza a alocação de limites ao perfil de risco individual, reduzindo marginalmente a inadimplência da carteira coberta em **0,2 p.p.** (P7).

```
Perda líquida por inadimplente: R$ 1.178 × 70% = R$ 824,60  (P2 × (1 – P8))

Situação ATUAL (sem modelo):
  226.000 × 7,51% = 16.973 inadimplentes
  Perda total:  16.973 × R$ 824,60 = R$ 13.993.058

Situação COM modelo:
  226.000 × 7,31% = 16.521 inadimplentes
  Perda total:  16.521 × R$ 824,60 = R$ 13.620.217

Economia (redução de perda): R$ 13.993.058 – R$ 13.620.217 = R$ 372.841
```

#### Benefício 2 — Aumento de receita via interchange *(receita incremental)*

&emsp; Com limites mais adequados ao perfil de cada cliente, espera-se que clientes bem calibrados transacionem mais. Adota-se **crescimento de 3%** no volume transacionado da base ativa coberta(P11).

```
Clientes ativos: 226.000 × 86,1% (P4) = 194.586 clientes
Gasto mensal médio: R$ 353/cliente (P5)

Receita de interchange ATUAL (sem modelo):
  Volume mensal: 194.586 × R$ 353 = R$ 68.688.858
  Receita mensal: R$ 68.688.858 × 1,2% (P6) = R$ 824.266
  Receita anual atual: R$ 824.266 × 12 = R$ 9.891.192

Receita de interchange COM modelo (crescimento de 3%):
  Receita anual com modelo: R$ 9.891.192 × 1,03 = R$ 10.187.928

Receita incremental anual: R$ 10.187.928 – R$ 9.891.192 = R$ 296.736
```

#### Resumo dos benefícios

| Fonte | Tipo | Situação Atual | Com Modelo | Ganho Incremental |
|-------|------|---------------|------------|-------------------|
| Perdas por inadimplência | Economia | R$ 13.993.058 | R$ 13.620.217 | **R$ 372.841** |
| Receita de interchange | Receita incremental | R$ 9.891.192 | R$ 10.187.928 | **R$ 296.736** |
| **Total Benefícios Incrementais** | | | | **R$ 669.577** |

---

### 4.5 Benefício Líquido

```
Receita incremental total:    R$ 669.577
Custos operacionais anuais: – R$ 128.800
                            ————————————
Benefício Líquido:            R$ 540.777
```

---

### 4.6 Cálculo do ROI

```
ROI = (Benefício Líquido / Investimento Inicial) × 100
    = (R$ 540.777 / R$ 328.400) × 100
    ≈ 164,7%

Payback = Investimento Inicial / (Benefício Líquido / 12 meses)
        = R$ 328.400 / (R$ 540.777 / 12)
        ≈ 7,3 meses
```

---

### 4.7 Interpretação do Resultado

&emsp; O ROI de **~165%** indica que o projeto é financeiramente viável: o ganho gerado no primeiro ano supera o investimento inicial em mais de uma vez e meia, com **payback em torno de 7 meses**. Esse resultado é obtido com cobertura conservadora de apenas 10% da carteira elegível (~226.000 clientes).

&emsp; O **benefício dominante é a redução de perdas por inadimplência** (~56% do total incremental), calculado com base na taxa de default real das três safras M1, M2 e M3 (média de 7,51%). O segundo benefício, receita de interchange (~44%), reflete o efeito da melhor adequação dos limites sobre o volume transacionado pelos clientes ativos.

&emsp; Vale destacar que o **potencial da solução cresce substancialmente nos anos seguintes**: com o investimento inicial já amortizado e a cobertura expandida para 100% da base elegível (~2,26M clientes), os benefícios incrementais escalam proporcionalmente enquanto o custo anual permanece fixo em ~R$ 128.800, tornando o projeto ainda mais atrativo a partir do segundo ano.

**Sensibilidades relevantes:**
- Se a cobertura do ano 1 atingir 15% da carteira (339.000 clientes), o ROI sobe para ~210%.
- Se a melhora de inadimplência for de apenas 0,1 p.p., o ROI cai para ~103%, ainda positivo e com payback dentro do ano.
- Se o crescimento de interchange for de 1% em vez de 3%, o ROI cai para ~107%, mantendo a viabilidade do projeto.
=======
*Documento elaborado no contexto do projeto acadêmico do Inteli — Sprint 1.*
*Informações restritas conforme termos do TAPI. Não publicar fora do ambiente acadêmico.*


### 5. Referências

[1] BLUE OCEAN STRATEGY. **Four Actions Framework**. Disponível em: <https://www.blueoceanstrategy.com/tools/four-actions-framework/>. Acesso em: 30 abr. 2026.

[2] BANCO PAN. **Divulgação de Resultados 4T24**. São Paulo, 2025. Disponível em: <https://ri.bancopan.com.br/Download.aspx?Arquivo=jCdr5WHt4IpHc4mmXIkKKQ%3D%3D&linguagem=pt>. Acesso em: 30 abr. 2026.

[3] BANCO CENTRAL DO BRASIL. **Relatório de Cidadania Financeira 2025**. Brasília, DF: Banco Central do Brasil, 2025. Disponível em: <https://www.bcb.gov.br/content/cidadaniafinanceira/documentos_cidadania/RIF/Relatorio_de_Cidadania_Financeira_2025.pdf>. Acesso em: 30 abr. 2026.

[4] BANCO CENTRAL DO BRASIL. **Resolução CMN nº 4.557, de 23 de fevereiro de 2017**. Dispõe sobre a estrutura de gerenciamento de riscos e a estrutura de gerenciamento de capital. Brasília, DF: Banco Central do Brasil, 2017. Disponível em: <https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50344/Res_4557_v12_P.pdf>. Acesso em: 30 abr. 2026.

[5] BRASIL. **Lei nº 14.181, de 1º de julho de 2021**. Altera a Lei nº 8.078, de 11 de setembro de 1990 (Código de Defesa do Consumidor), e a Lei nº 10.741, de 1º de outubro de 2003 (Estatuto do Idoso), para aperfeiçoar a disciplina do crédito ao consumidor e dispor sobre a prevenção e o tratamento do superendividamento. Brasília, DF: Presidência da República, 2021. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/L14181.htm>. Acesso em: 30 abr. 2026.
