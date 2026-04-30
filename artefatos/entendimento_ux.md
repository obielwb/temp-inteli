# Entendimento da Experiência do Usuário

## 1. Objetivos e contexto

&emsp; Este arquivo tem como objetivo registrar o entendimento inicial da experiência do usuário no contexto do projeto, identificando quem são os principais usuários da solução proposta, quais são suas dores e necessidades e como essas necessidades se desdobram em funcionalidades e interações esperadas. A partir desse entendimento, o grupo estrutura Personas e User Stories para orientar o desenvolvimento da solução de forma mais aderente ao problema, ao contexto de uso e aos objetivos do projeto.

&emsp; O projeto tem como objetivo desenvolver um modelo de otimização linear para a definição de limites pré-aprovados de cartão de crédito para clientes do Banco Pan. Atualmente, a concessão de limites é um desafio complexo que exige um equilíbrio entre a atratividade do produto, a capacidade de pagamento do cliente e o risco de inadimplência. A solução busca transformar a definição de limites em uma decisão científica e sistemática, utilizando técnicas de Pesquisa Operacional para maximizar o retorno esperado do banco. O modelo considera restrições de negócio, como a capacidade de pagamento do cliente e a inadimplência esperada, garantindo que a carteira de crédito se mantenha saudável e rentável. A entrega consiste em um software desenvolvido em Python, capaz de processar os dados fornecidos e sugerir limites ótimos, alinhados às metas estratégicas da instituição.

## 2. Personas

&emsp; As Personas a seguir representam os perfis de usuários mais relevantes para a solução proposta. Sua construção busca sintetizar características funcionais, dores, necessidades e objetivos relacionados ao problema do projeto.

### 2.1 Persona 1 - Ana Júlia Ferreira (persona secundária)
![Persona 1 - Ana Júlia](/assets/anajulia.png)

#### Identificação
**Nome da Persona:** Ana Júlia Ferreira
**Cargo:** Cientista de dados pleno
**Área de atuação:** Desenvolvimento de soluções voltadas para concessão de crédito

&emsp; Ana Júlia é a responsável por desenvolver e manter os algoritmos de propensão e risco que alimentam as decisões do banco. Ela possui um perfil técnico profundo, mas sente o desgaste do fluxo atual de trabalho. Como persona secundária, seu papel no projeto é garantir que o motor de cálculo (backend) seja escalável, correto conforme limites pré-estabelecidos e que a lógica de otimização integrada ao dashboard seja matematicamente válida.

&emsp; Ela atua em colaboração direta com o time de Política de Crédito, mas sofre com interrupções frequentes para realizar ajustes manuais ou "rodar o código de novo" apenas para testar variações de limites solicitadas pelo negócio. Ela busca automatizar essa entrega de valor para que possa focar em melhorias estruturais nos modelos, em vez de atuar como um "executor de scripts" para demandas pontuais de simulação.

#### Objetivos principais

- Provisionar modelos preditivos robustos via API para alimentar o dashboard de política de crédito.
- Eliminar o ciclo de retrabalho manual causado por solicitações constantes de novos cenários de limite.
- Garantir a integridade estatística e técnica dos resultados, mesmo quando os analistas de crédito alteram fatores no frontend.

#### Principais dores

- Precisa parar o desenvolvimento de novos modelos para rodar manualmente variações de políticas de crédito para terceiros.
- Explicar repetidamente por que certos limites foram gerados, devido à falta de uma interface de visualização para o usuário final.

#### Necessidades principais

- Uma arquitetura de backend que permita ao modelo rodar de forma assíncrona ou sob demanda via dashboard.
- Padronização dos inputs que o analista de crédito pode alterar, evitando que o modelo "quebre" com parâmetros inválidos.
- Documentação clara da lógica de otimização para reduzir a necessidade de suporte técnico constante.

#### Como a solução ajuda essa Persona

&emsp; Para Ana Júlia, a solução é um ganhador de produtividade. Ao fornecer um dashboard onde a persona de crédito tem autonomia, a Ana Júlia elimina a necessidade de uma troca constante de e-mails e reuniões de alinhamento técnico. Ela ganha liberdade para focar na evolução do modelo, sabendo que a aplicação das regras de negócio e a validação de coerência dos limites estão agora nas mãos de quem realmente detém o conhecimento de mercado, de forma automatizada e segura.

### 2.2 Persona 2 - Ygor Schneider

#### 2.2.1 Imagem da Persona
![Persona 2 - Ygor Schneider](/assets/ygorsch.png)

#### 2.2.2 Identificação

**Nome da Persona:** Ygor Schneider  
**Cargo/Função:** Analista de Políticas de Crédito  
**Área de atuação:** Políticas de crédito para carteira de cartões

#### 2.2.3 Quem é essa Persona

&emsp; Ygor Schneider representa o profissional do time de Políticas de Crédito responsável por apoiar a definição, revisão e validação de estratégias relacionadas aos limites pré-aprovados de cartão. Sua atuação está diretamente conectada ao equilíbrio entre crescimento da carteira, controle de risco, aderência às regras internas e sustentabilidade financeira das decisões de concessão.

&emsp; No contexto do projeto, Ygor é uma Persona central porque utiliza os resultados da solução para avaliar cenários, validar recomendações de limite e sustentar decisões de política de crédito com maior segurança analítica. Ele não atua apenas como consumidor de uma saída técnica, mas como usuário de negócio que precisa compreender, comparar e defender as recomendações geradas pela solução.

#### 2.2.4 Contexto de atuação

&emsp; Ygor trabalha em um ambiente de decisão sensível, no qual alterações nos limites ofertados podem impactar diretamente a conversão de clientes, o retorno esperado e o risco de inadimplência da carteira. Em sua rotina, precisa lidar com metas de negócio, restrições de crédito, capacidade de pagamento dos clientes e necessidade de justificar tecnicamente as decisões tomadas.

&emsp; Antes da solução proposta, parte desse processo dependia de análises manuais, trocas com o time técnico e avaliações empíricas sobre quais limites seriam mais adequados. Isso tornava o fluxo mais lento, menos autônomo e mais sujeito a retrabalho. Com a aplicação de uma solução estruturada de otimização, espera-se que sua tomada de decisão passe a ser mais objetiva, rastreável e orientada por cenários comparáveis.

#### 2.2.5 Objetivos principais

- Definir limites pré-aprovados com mais critério, consistência e apoio analítico.
- Equilibrar retorno esperado, risco de inadimplência e aderência à política de crédito.
- Ganhar eficiência, escalabilidade e segurança na tomada de decisão.

#### 2.2.6 Principais dores

- Dificuldade em equilibrar atratividade da oferta, risco de inadimplência e retorno financeiro ao mesmo tempo.
- Dependência de critérios parcialmente empíricos, o que dificulta defender tecnicamente as decisões de política de crédito.

#### 2.2.7 Necessidades principais

- Receber recomendações de limite claras e justificáveis, para apoiar decisões com segurança e consistência.
- Visualizar o impacto de cada decisão em risco e rentabilidade, para equilibrar crescimento da carteira e controle da inadimplência.

#### 2.2.8 Como a solução ajuda essa Persona

&emsp; A solução apoia Ygor ao transformar o processo de definição de limites em uma decisão mais estruturada, explicável e orientada por dados. Por meio do modelo de otimização, ele passa a ter acesso a recomendações de limite alinhadas às restrições de negócio, à capacidade de pagamento dos clientes e aos objetivos de risco e retorno da carteira.

&emsp; Com isso, Ygor consegue comparar cenários de forma mais clara, reduzir a dependência de análises manuais e tomar decisões com maior previsibilidade. A solução também fortalece sua capacidade de justificar tecnicamente as políticas propostas, tornando o processo mais eficiente, seguro e alinhado às necessidades estratégicas da área de crédito.

## 3. User Stories

&emsp; As User Stories abaixo foram elaboradas a partir das dores e necessidades mapeadas nas Personas. Todas seguem o formato "como [quem], eu quero [o que], para [por que]", com o objetivo de traduzir necessidades reais dos usuários em ações claras, úteis e orientadas a valor. Além disso, as histórias foram revisadas com base nos princípios do INVEST, buscando garantir que sejam independentes, negociáveis, valiosas, estimáveis, pequenas o suficiente para refinamento e desenvolvimento, e testáveis em etapas futuras do projeto. Essa revisão contribui para aumentar a qualidade do artefato e fortalecer sua utilidade como base para definição funcional da solução.

| ID | Persona | User Story | Dor/Necessidade relacionada | Valor gerado para o usuário |
|----|---------|------------|-----------------------------|-----------------------------|
| US01 | Ana Júlia | Como cientista de dados, eu quero definir quais variáveis e faixas de valores o analista de crédito pode manipular no dashboard, para garantir a integridade estatística do modelo e evitar resultados incoerentes. | Necessidade: Garantir a robustez e a segurança matemática dos resultados gerados no front-end. | Redução de conversas extensas para explicar erros de processamento e maior confiança nos dados gerados. |
| US02 | Ygor Schneider | Como analista de política de crédito, eu quero testar rapidamente diferentes cenários de política de crédito, para validar o impacto de novas variáveis antes da implementação real. | Dor: Dificuldade em testar rapidamente diferentes cenários. | Agilidade e embasamento estatístico para propor mudanças estratégicas ao negócio. |
| US03 | Ygor Schneider | Como analista de política de crédito, eu quero comparar o cenário atual com o cenário simulado, para avaliar diferenças em risco, retorno esperado e distribuição dos limites antes de propor uma nova política. | Necessidade: Visualizar o impacto de cada decisão em risco e rentabilidade. | Maior clareza para defender recomendações de política com base em cenários comparáveis e critérios objetivos. |
| US04 | Ygor Schneider | Como analista de política de crédito, eu quero visualizar indicadores consolidados de inadimplência física, inadimplência financeira, retorno esperado e volume de limite ofertado, para avaliar se a política simulada está aderente às metas da carteira. | Necessidade: Avaliar risco e retorno de forma integrada antes da tomada de decisão. | Decisões mais seguras, interpretáveis e alinhadas ao apetite de risco e aos objetivos estratégicos da área de crédito. |
| US05 | Ana Júlia | Como cientista de dados, eu quero que cada simulação registre os parâmetros utilizados, os resultados gerados e o responsável pela execução, para garantir rastreabilidade técnica e facilitar auditoria ou revisão posterior. | Necessidade: Manter governança, rastreabilidade e consistência no uso da solução analítica. | Maior controle sobre o uso do modelo, redução de ambiguidades em análises futuras e fortalecimento da confiabilidade do processo. |

### Descrição das User Stories

### US01: Padronização de Inputs de Simulação (Ana Júlia)

**Descrição:** Como cientista de dados, eu quero definir quais variáveis e faixas de valores o analista de crédito pode manipular no dashboard, para garantir a integridade estatística do modelo e evitar resultados incoerentes.

### Critérios de aceite

- O sistema deve restringir os inputs do frontend a campos pré-aprovados pela equipe de ciência de dados.
- Caso um valor inserido possa causar um viés estatístico crítico, o sistema deve emitir um alerta técnico.
- A documentação dos parâmetros deve estar disponível dentro da lógica do sistema.

#### Por que é INVEST

- **Independent:** A API pode ser desenvolvida e testada em ambiente de backend isoladamente da interface visual do dashboard.
- **Negotiable:** O formato exato dos dados de entrada e saída pode ser discutido entre o desenvolvedor front-end e a Ana Júlia.
- **Valuable:** Elimina o "middleware humano", acabando com o retrabalho de rodar scripts manuais a cada pedido do time de crédito.
- **Estimable:** O time de dados consegue prever o esforço com base na complexidade do modelo preditivo atual.
- **Small:** Foca exclusivamente na camada de comunicação (exposição do modelo), não na criação de um modelo novo.
- **Testable:** É possível validar a história através de testes de integração automatizados.

### US02: Simulador de Cenários de Política de Crédito (Ygor)

**Descrição:** Como analista de políticas de crédito, eu quero simular diferentes cenários de definição de limites pré-aprovados, para avaliar o impacto das alterações antes de encaminhar uma nova política para validação ou implementação.

### Critérios de aceite

- O sistema deve disponibilizar um **Modo Simulação**, permitindo testar alterações de parâmetros sem modificar dados ou políticas em produção.
- O usuário deve conseguir alterar apenas parâmetros previamente autorizados, garantindo aderência às regras de negócio e evitando simulações incoerentes.
- A aplicação deve apresentar uma comparação clara entre **Cenário Atual** e **Cenário Simulado**.
- A comparação deve incluir, no mínimo, indicadores relacionados a risco, retorno esperado e distribuição dos limites sugeridos.
- O sistema deve permitir que o usuário identifique rapidamente o impacto da simulação sobre a carteira antes de tomar uma decisão.
- A simulação deve ser processada em tempo adequado para apoiar a rotina de análise, considerando uma amostra representativa da base de clientes.

#### Por que é INVEST

- **Independent:** A funcionalidade pode ser desenvolvida e validada de forma independente, pois o simulador utiliza parâmetros de entrada e gera resultados comparativos sem depender da publicação da política em produção.
- **Negotiable:** Os parâmetros disponíveis para simulação, os indicadores exibidos e o formato das visualizações podem ser refinados junto ao time de Políticas de Crédito e Ciência de Dados.
- **Valuable:** Gera valor direto para Ygor ao permitir testes rápidos de cenários, reduzir dependência do time técnico e aumentar a segurança na escolha da política de limite.
- **Estimable:** O escopo pode ser estimado com clareza, pois envolve a criação de um modo de simulação, definição de parâmetros editáveis e exibição de resultados comparativos.
- **Small:** A história é suficientemente específica, pois se concentra apenas na simulação e comparação de cenários, sem abranger aprovação final, publicação da política ou alteração de dados produtivos.
- **Testable:** A funcionalidade pode ser validada verificando se as alterações nos parâmetros geram resultados coerentes, se o cenário simulado não altera dados em produção e se os indicadores comparativos são exibidos corretamente.

### US03: Comparação entre Cenário Atual e Cenário Simulado (Ygor)

**Descrição:** Como analista de política de crédito, eu quero comparar o cenário atual com o cenário simulado, para avaliar diferenças em risco, retorno esperado e distribuição dos limites antes de propor uma nova política.

### Critérios de aceite

- O sistema deve apresentar uma comparação entre o cenário atual e o cenário simulado.
- A comparação deve incluir indicadores de risco, retorno esperado e distribuição dos limites sugeridos.
- O usuário deve conseguir identificar de forma clara as principais diferenças entre os cenários.
- A visualização deve apoiar a análise sem alterar políticas ou dados em produção.
- O sistema deve permitir que o usuário utilize a comparação como insumo para discussão e validação interna.

#### Por que é INVEST

- **Independent:** A funcionalidade pode ser desenvolvida separadamente do fluxo de aprovação da política, pois se concentra apenas na comparação de cenários.
- **Negotiable:** Os indicadores exibidos e o formato visual da comparação podem ser refinados junto às áreas de Políticas de Crédito e Ciência de Dados.
- **Valuable:** Gera valor direto para Ygor ao permitir que ele compreenda os efeitos de uma alteração antes de propor sua aplicação.
- **Estimable:** O escopo é mensurável, pois envolve exibir dois cenários e comparar métricas previamente definidas.
- **Small:** A história é objetiva, focada na comparação entre cenário atual e cenário simulado.
- **Testable:** Pode ser validada verificando se os dados dos dois cenários são exibidos corretamente e se as diferenças entre eles são calculadas de forma consistente.

### US04: Visualização de Indicadores Consolidados da Carteira (Ygor)

**Descrição:** Como analista de política de crédito, eu quero visualizar indicadores consolidados de inadimplência física, inadimplência financeira, retorno esperado e volume de limite ofertado, para avaliar se a política simulada está aderente às metas da carteira.

### Critérios de aceite

- O sistema deve exibir indicadores consolidados da simulação realizada.
- Os indicadores devem incluir, no mínimo, inadimplência física, inadimplência financeira, retorno esperado e volume total de limite ofertado.
- A aplicação deve apresentar os indicadores de forma clara e compreensível para usuários de negócio.
- O usuário deve conseguir avaliar se o cenário simulado respeita os critérios definidos para risco e retorno.
- A visualização deve permitir análise agregada da carteira, sem exigir validação manual linha a linha.

#### Por que é INVEST

- **Independent:** A funcionalidade pode ser entregue como um painel de indicadores independente da execução do modelo.
- **Negotiable:** Os indicadores prioritários e sua forma de apresentação podem ser ajustados conforme feedback das áreas envolvidas.
- **Valuable:** Ajuda Ygor a tomar decisões mais seguras ao concentrar métricas relevantes da carteira em uma visão única.
- **Estimable:** O esforço pode ser estimado a partir da quantidade de métricas, regras de cálculo e componentes visuais necessários.
- **Small:** A história se limita à visualização consolidada dos principais indicadores da simulação.
- **Testable:** Pode ser validada conferindo se os indicadores exibidos correspondem corretamente aos resultados gerados pela simulação.

### US05: Registro e Rastreabilidade das Simulações (Ana Júlia)

**Descrição:** Como cientista de dados, eu quero que cada simulação registre os parâmetros utilizados, os resultados gerados e o responsável pela execução, para garantir rastreabilidade técnica e facilitar auditoria ou revisão posterior.

### Critérios de aceite

- O sistema deve registrar os parâmetros utilizados em cada simulação.
- O sistema deve armazenar os principais resultados gerados pela rodada simulada.
- O sistema deve identificar o usuário responsável pela execução da simulação.
- As informações registradas devem permitir revisão posterior do cenário analisado.
- O histórico deve apoiar governança técnica e entendimento das decisões tomadas, sem expor dados sensíveis de forma inadequada.

#### Por que é INVEST

- **Independent:** A funcionalidade pode ser implementada como camada de registro das simulações, sem depender diretamente da interface de comparação de cenários.
- **Negotiable:** O nível de detalhe registrado e o formato do histórico podem ser definidos em conjunto com Ciência de Dados, Políticas de Crédito e requisitos de governança.
- **Valuable:** Gera valor para Ana Júlia ao aumentar o controle sobre o uso da solução e facilitar revisões técnicas futuras.
- **Estimable:** O escopo é claro, pois envolve armazenar parâmetros, resultados e identificação da execução.
- **Small:** A história é específica, focada apenas no registro e rastreabilidade das simulações.
- **Testable:** Pode ser validada verificando se cada simulação gera um registro completo, consultável e coerente com os parâmetros utilizados.

## 4. Jornada do Usuário

&emsp; A Jornada do Usuário a seguir busca representar, de forma estruturada, a experiência da Persona ao lidar com o problema atual e, depois com a solução proposta. Assim como na seção de Personas, a jornada é apresentada visualmente e complementada por detalhamento textual.

&emsp; É importante ressaltar que as jornadas de usuários apresentadas não são a jornada do consumidor, em que há uma navegação de antes até depois da solução, mas sim a jornada de UX design, que primeiro mostra a experiência do usuário antes da solução e depois, em outra jornada, mostra a experiência dele depois da solução. Essa diferenciação entre jornadas é essencial, pois foca em mostrar, comparativamente, como a usabilidade e o cotidiano das personas mudou depois de implementada a solução.

### 4.1 Jornada 1 - Antes da solução

![Jornada 1 - Antes da solução](/assets/jornada_1.png)

#### 4.1.1 Persona relacionada

**Nome da Persona:** Ygor Schneider

#### 4.1.2 Contexto de entrada

&emsp; Ygor precisa atualizar a política de limites de crédito para uma nova campanha de cartões. Ele possui as metas de negócio e o apetite ao risco definidos pela diretoria, mas não tem autonomia técnica para manipular o modelo preditivo que gera esses valores, dependendo inteiramente do time de Ciência de Dados para visualizar qualquer alteração.

#### 4.1.3 Etapas da jornada

1. Idealização: Definição dos novos parâmetros e variáveis de risco.
2. Solicitação: Envio de briefing e pedido de simulação para o time de Dados (Ana Júlia).
3. Espera e Processamento: Período de fila e execução manual do script pelo cientista de dados.
4. Análise de Coerência: Recebimento de planilhas estáticas e verificação manual de casos amostrais.
5. Reajuste (Loop de Retrabalho): Reuniões de alinhamento para corrigir distorções e solicitar novos cálculos.

#### 4.1.4 Ações realizadas pela Persona

- Elaborar documentos de requisitos com as mudanças desejadas na política.
- Comunicar-se via e-mail ou tickets para solicitar rodadas do modelo.
- Validar manualmente centenas de linhas em planilhas para checar se o limite faz sentido para o perfil do cliente.
- Justificar para os superiores o atraso na implementação devido ao tempo de resposta técnico.

#### 4.1.5 Objetivos da Persona em cada etapa

1. Idealização: Alinhar a estratégia com as metas de rentabilidade do banco.
2. Solicitação: Garantir que a cientista de dados entendeu a lógica de negócio proposta.
3. Espera: Gerenciar o cronograma da campanha enquanto aguarda o processamento.
4. Análise: Identificar rapidamente se o modelo gerou limites "absurdos" ou inseguros.
5. Reajuste: Corrigir o modelo para que a política seja finalmente aplicável.

#### 4.1.6 Dores ou dificuldades ao longo da jornada

- Gargalo de comunicação constante entre Crédito e Dados, que consome tempo e energia.
- Falta de Autonomia: Sentimento de incapacidade por não poder testar uma hipótese simples ("e se eu mudar o peso do score?") sozinho.
- Retrabalho: Descobrir que o limite é incoerente apenas após dias de processamento, tendo que reiniciar o ciclo.
- Insegurança: Dificuldade em garantir o equilíbrio exato entre lucro e risco usando apenas amostras manuais de planilhas.

#### 4.1.7 Oportunidades para a solução

- Descentralização do Modelo: Permitir que o modelo rode no backend, mas seja acionado pelo frontend.
- Simulação em Tempo Real: Criar um ambiente onde o Ygor altere fatores e veja o resultado imediatamente.
- Visualização de Impacto: Substituir planilhas por dashboards que mostrem a distribuição da carteira de forma macro e micro.

#### 4.1.8 Resultado esperado

&emsp; Atualmente, o resultado é um processo lento (que pode levar semanas), desgastante para as equipes envolvidas e sujeito a erros de julgamento por falta de ferramentas de comparação dinâmica. A política final muitas vezes é uma "versão possível" dentro do prazo, e não a "versão otimizada" matematicamente.

### 4.2 Jornada 2 - Pós solução

![Jornada 2](/assets/jornada_2.png)

#### 4.2.1 Persona relacionada

**Nome da Persona:** Ygor Schneider

#### 4.2.2 Situação inicial

&emsp; Após a implementação da solução, Ygor passa a ter acesso a uma aplicação capaz de apoiar a definição estratégica dos limites pré-aprovados da carteira de cartões. Em vez de depender exclusivamente do time técnico para solicitar simulações, aguardar processamento e interpretar planilhas estáticas, ele consegue configurar critérios da análise, executar simulações, visualizar cenários comparativos e validar recomendações de forma mais autônoma, rápida e orientada por dados.

&emsp; Nesse novo contexto, a jornada de Ygor deixa de ser centrada em solicitações manuais e ciclos longos de retrabalho, passando a ser estruturada em um fluxo mais direto, rastreável e analítico. A aplicação permite que a área de Políticas de Crédito tome decisões com maior segurança, considerando risco, retorno, perfil do cliente e aderência às diretrizes internas de crédito.

#### 4.2.3 Etapas da jornada

1. **Definição do objetivo da política:** configuração dos critérios da análise e definição do foco da simulação.
2. **Execução da simulação:** ajuste dos parâmetros permitidos e processamento da rodada pela aplicação.
3. **Recebimento dos resultados:** visualização e interpretação dos cenários gerados pela solução.
4. **Comparação de cenários:** análise das alternativas simuladas e seleção da opção mais adequada.
5. **Encaminhamento da política:** validação final da recomendação e direcionamento para aprovação ou implementação.

#### 4.2.4 Ações realizadas pela Persona

- Definir o objetivo da análise, como priorizar rentabilidade, controle de risco ou equilíbrio entre crescimento e inadimplência.
- Configurar critérios e parâmetros permitidos pela aplicação, respeitando as regras de negócio e as diretrizes da política de crédito.
- Executar simulações diretamente na solução, sem depender de solicitações manuais para cada nova rodada de análise.
- Visualizar os resultados gerados pelo modelo, interpretando impactos em risco, retorno e comportamento esperado da carteira.
- Comparar cenários alternativos para identificar a recomendação mais coerente com os objetivos estratégicos da área.
- Validar a política final com base em evidências analíticas e encaminhá-la para as próximas etapas de aprovação ou implementação.

#### 4.2.5 Objetivos da Persona em cada etapa

1. **Definição do objetivo da política:** transformar a necessidade de negócio em critérios objetivos de análise.
2. **Execução da simulação:** testar alternativas de política com mais autonomia, velocidade e controle.
3. **Recebimento dos resultados:** compreender o comportamento esperado da carteira a partir das recomendações geradas.
4. **Comparação de cenários:** avaliar trade-offs entre risco, retorno e aderência à política de crédito.
5. **Encaminhamento da política:** aprovar ou direcionar uma recomendação tecnicamente justificável, com maior confiança no racional da decisão.

#### 4.2.6 Dores ou dificuldades ao longo da jornada

- Necessidade de garantir que os parâmetros configurados reflitam corretamente as diretrizes de negócio e o apetite ao risco da instituição.
- Dependência da clareza dos indicadores apresentados pela aplicação para interpretar corretamente os impactos de cada cenário.
- Possível dificuldade inicial de adaptação ao novo fluxo, especialmente na leitura dos resultados e comparação entre alternativas.
- Necessidade de confiar que a recomendação do modelo respeita as restrições definidas e não gera distorções nos limites sugeridos.
- Responsabilidade de transformar os resultados analíticos em uma decisão de política compreensível e defensável para os demais stakeholders.

#### 4.2.7 Oportunidades para a solução

- Aumentar a autonomia do time de Políticas de Crédito na execução de simulações e análises de sensibilidade.
- Reduzir a dependência operacional do time técnico para mudanças simples de parâmetros e novas rodadas de análise.
- Substituir planilhas estáticas por visualizações mais claras, comparáveis e orientadas à tomada de decisão.
- Permitir comparação direta entre cenários, facilitando a escolha da alternativa com melhor equilíbrio entre risco e retorno.
- Melhorar a rastreabilidade das decisões, registrando critérios utilizados, parâmetros aplicados e resultados obtidos.
- Fortalecer a explicabilidade da recomendação, permitindo que Ygor defenda a política proposta com base em evidências objetivas.

#### 4.2.8 Resultado esperado

&emsp; Com acesso à aplicação, Ygor passa a conduzir o processo de revisão de limites de forma mais rápida, autônoma e segura. A jornada deixa de depender de ciclos extensos de solicitação, espera e retrabalho, sendo substituída por um fluxo estruturado de configuração, simulação, análise comparativa e validação da política recomendada.

&emsp; O resultado esperado é uma decisão mais consistente, explicável e alinhada aos objetivos da área de crédito, permitindo que a política final seja escolhida com base em dados, cenários comparáveis e critérios previamente definidos. Dessa forma, a solução contribui para reduzir subjetividade, aumentar eficiência operacional e melhorar a qualidade das decisões relacionadas à concessão de limites pré-aprovados.

## 5. Considerações finais

&emsp; A construção deste artefato permitiu organizar uma visão inicial sobre os usuários mais relevantes da solução, suas dores, necessidades e expectativas em relação ao problema tratado pelo projeto. A partir das Personas, das User Stories e da Jornada do Usuário, o grupo estabelece uma base mais consistente para orientar o desenvolvimento da solução com foco em valor, aderência ao contexto real e alinhamento com os objetivos do projeto.

&emsp; Esse entendimento poderá ser refinado ao longo das próximas sprints, especialmente após novas validações com o parceiro e aprofundamento do conhecimento sobre o processo atual.
