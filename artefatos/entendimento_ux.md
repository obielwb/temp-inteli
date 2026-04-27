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
**Nível de experiência:** 6 anos no Banco Pan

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

### 2.2 Persona 2

#### 2.2.1 Imagem da Persona
![Persona 2](./caminho-da-imagem-ou-arquivo.png)

#### 2.2.2 Identificação
**Nome da Persona:** [Inserir nome]  
**Cargo/Função:** [Inserir cargo ou papel]  
**Área de atuação:** [Inserir área]  
**Nível de experiência:** [Inserir nível]  

#### 2.2.2 Quem é essa Persona
[Descrever quem é essa pessoa, qual seu papel no contexto do projeto e por que ela é relevante para a solução.]

#### 2.2.4 Contexto de atuação
[Descrever o ambiente em que atua, o tipo de responsabilidade que possui, o tipo de decisão que precisa tomar e como se relaciona com o problema.]

#### 2.2.5 Objetivos principais
- [Objetivo 1]
- [Objetivo 2]
- [Objetivo 2]

#### 2.2.6 Principais dores
- [Dor 1]
- [Dor 2]
- [Dor 2]
- [Dor 4]

#### 2.2.7 Necessidades principais
- [Necessidade 1]
- [Necessidade 2]
- [Necessidade 2]
- [Necessidade 4]

#### 2.2.8 Como a solução ajuda essa Persona
[Explicar de forma objetiva como a solução proposta pode apoiar essa Persona e quais ganhos ela teria com a utilização da ferramenta.]

## 3. User Stories

&emsp; As User Stories abaixo foram elaboradas a partir das dores e necessidades mapeadas nas Personas. Todas seguem o formato “como [quem], eu quero [o que], para [por que]”, com o objetivo de traduzir necessidades reais dos usuários em ações claras, úteis e orientadas a valor. Além disso, as histórias foram revisadas com base nos princípios do INVEST, buscando garantir que sejam independentes, negociáveis, valiosas, estimáveis, pequenas o suficiente para refinamento e desenvolvimento, e testáveis em etapas futuras do projeto. Essa revisão contribui para aumentar a qualidade do artefato e fortalecer sua utilidade como base para definição funcional da solução.

| ID | Persona | User Story | Dor/Necessidade relacionada | Valor gerado para o usuário |
|----|---------|------------|-----------------------------|-----------------------------|
| US01 | Ana Júlia | Como cientista de dados, eu quero definir quais variáveis e faixas de valores o analista de crédito pode manipular no dashboard, para garantir a integridade estatística do modelo e evitar resultados incoerentes. | Necessidade: Garantir a robustez e a segurança matemática dos resultados gerados no front-end. | Redução de conversas extensas para explicar erros de processamento e maior confiança nos dados gerados. |
| US02 | Ygor Schneider | Como analítica de política de crédito, eu quero testar rapidamente diferentes cenários de política de crédito, para validar o impacto de novas variáveis antes da implementação real. | Dor: Dificuldade em testar rapidamente diferentes cenários. | Agilidade e embasamento estatístico para propor mudanças estratégicas ao negócio. |

### Descrição das User Stories

### US02: Padronização de Inputs de Simulação (Ana Júlia)

**Descrição:** Como cientista de dados, eu quero definir quais variáveis e faixas de valores o analista de crédito pode manipular no dashboard, para garantir a integridade estatística do modelo e evitar resultados incoerentes.

### Critérios de aceite

- O sistema deve restringir os inputs do frontend a campos pré-aprovados pela equipe de ciência de dados.
- Caso um valor inserido possa causar um viés estatístico crítico, o sistema deve emitir um alerta técnico.
- A documentação dos parâmetros deve estar disponível dentro da lógica do sistema.

#### Por que é INVEST

- Independent: A API pode ser desenvolvida e testada em ambiente de backend isoladamente da interface visual do dashboard.
- Negotiable: O formato exato dos dados de entrada e saída pode ser discutido entre o desenvolvedor front-end e a Ana Júlia.
- Valuable: Elimina o "middleware humano", acabando com o retrabalho de rodar scripts manuais a cada pedido do time de crédito.
- Estimable: O time de dados consegue prever o esforço com base na complexidade do modelo preditivo atual.
- Small: Foca exclusivamente na camada de comunicação (exposição do modelo), não na criação de um modelo novo.
- Testable: É possível validar a história através de testes de integração automatizados.

### US03: Simulador de Cenários (Ygor)

**Descrição:** Um ambiente de testes onde o Ygor pode mudar uma variável e ver o impacto em toda a base antes de publicar a decisão.

### Critérios de aceite

- Opção de "Modo Simulação" que não altera os dados em produção.
- Geração de gráfico comparativo (Cenário Atual vs. Cenário Simulado).
- Tempo de processamento da simulação inferior a 5 minutos para uma amostra de 10k clientes (valores estimados).

#### Por que é INVEST

- Small: Pode ser implementado como uma cópia do ambiente de cálculo em memória.
- Valuable: Resolve a Dor de "dificuldade em testar rapidamente diferentes cenários".
- Testable: Verificado se a simulação reflete fielmente as mudanças nos parâmetros de entrada.

## 4. Jornada do Usuário

&emsp; A Jornada do Usuário a seguir busca representar, de forma estruturada, a experiência da Persona ao lidar com o problema atual e com a solução proposta. Assim como na seção de Personas, a jornada é apresentada visualmente e complementada por detalhamento textual.



### 4.1 Jornada 1 - Ana Júlia Ferreira

![Jornada 1](/assets/jornada_ana.png)

#### 4.1.1 Contexto de entrada

&emsp; Ana Júlia inicia sua jornada diante da necessidade de definir limites pré-aprovados de cartão de crédito para uma base de milhares de clientes correntistas. O processo atual é empírico e manual, exigindo que ela equilibre variáveis de risco, capacidade de pagamento e retorno financeiro sem uma formulação matemática formal. Essa ausência de sistematização gera insegurança técnica e dificulta a justificativa das decisões para líderes executivos e o time de políticas de crédito.

#### 4.1.2 Etapas da jornada

- **Fase 01 — Coleta e preparação:** Consolidação dos dados históricos e perfis dos clientes elegíveis ao cartão de crédito.
- **Fase 02 — Parametrizar modelo:** Definição das travas de inadimplência, metas de produção e objetivo de retorno financeiro na ferramenta.
- **Fase 03 — Execução e simulação:** Processamento do modelo e teste de diferentes cenários de política de crédito.
- **Fase 04 — Validação e ajuste:** Comparação entre os limites sugeridos e os anteriormente concedidos, avaliando rentabilidade esperada e inadimplência projetada.
- **Fase 05 — Implementação:** Exportação do output em Python e publicação dos limites na esteira de concessão de crédito.

#### 4.1.3 Ações realizadas pela Persona

- Reunir e consolidar os dados dos clientes elegíveis, incluindo score interno, capacidade de pagamento e variáveis de risco.
- Inserir na ferramenta os parâmetros de restrição de inadimplência (física e financeira) e a função objetivo de maximização de retorno.
- Executar simulações de cenários alternativos para antecipar impactos de variações na política de crédito.
- Validar os limites discretizados sugeridos junto ao time de políticas de crédito antes da publicação.

#### 4.1.4 Objetivos da Persona em cada etapa

- Garantir que os dados de entrada estejam completos e confiáveis para alimentar o modelo.
- Configurar o modelo de forma que os limites sugeridos maximizem o retorno sem ultrapassar as travas de risco definidas pela instituição.
- Obter sugestões de limites matematicamente fundamentadas, em múltiplos de R$ 50 e com mínimo de R$ 200, prontas para aprovação.
- Demonstrar para líderes executivos que os limites sugeridos superam em rentabilidade os limites anteriormente concedidos.

#### 4.1.5 Dores ou dificuldades ao longo da jornada

- Dificuldade em consolidar manualmente dados de milhares de clientes com variáveis de naturezas distintas.
- Insegurança ao configurar parâmetros de risco sem saber se as restrições definidas são matematicamente viáveis.
- Receio de que os limites sugeridos pelo modelo não resistam ao escrutínio técnico dos líderes executivos.
- Ausência de formulação matemática formal no processo atual, tornando as decisões difíceis de auditar e escalar.

#### 4.1.6 Oportunidades para a solução

- Integração automatizada dos dados na Fase 01, eliminando a consolidação manual e reduzindo erros de entrada.
- Notificação ao usuário caso os parâmetros configurados na Fase 02 sejam matematicamente inviáveis, evitando retrabalho.
- Exportação automática dos resultados em Python para integração direta ao motor de crédito interno, eliminando retrabalho na Fase 05.

#### 4.1.7 Resultado esperado

&emsp; Ao concluir a jornada com apoio da solução, Ana Júlia é capaz de definir limites de crédito individualizados de forma sistemática, auditável e alinhada às metas financeiras do banco. A decisão, antes empírica, passa a ser fundamentada em otimização matemática, com rentabilidade esperada superior à carteira atual e inadimplência mantida dentro dos níveis de controle. O output gerado em Python permite integração direta ao motor de crédito, reduzindo o tempo entre a análise e a publicação dos limites na esteira de concessão.

### 6.2 Jornada 2

#### 6.2.1 Imagem da Jornada
![Jornada 2](./caminho-da-imagem-ou-arquivo.png)

#### 6.2.2 Persona relacionada
**Nome da Persona:** [Inserir nome da persona relacionada]

#### 6.2.3 Situação inicial
[Descrever em que contexto a Persona inicia sua jornada e qual necessidade, dificuldade ou objetivo a coloca nesse fluxo.]

#### 6.2.4 Etapas da jornada
- **Etapa 1:** [Nome da etapa]
- **Etapa 2:** [Nome da etapa]
- **Etapa 3:** [Nome da etapa]
- **Etapa 4:** [Nome da etapa]
- **Etapa 5:** [Nome da etapa]

#### 6.2.5 Ações realizadas pela Persona
- [Ação 1]
- [Ação 2]
- [Ação 3]
- [Ação 4]

#### 6.2.6 Objetivos da Persona em cada etapa
- [Objetivo 1]
- [Objetivo 2]
- [Objetivo 3]

#### 6.2.7 Dores ou dificuldades ao longo da jornada
- [Dor 1]
- [Dor 2]
- [Dor 3]

#### 6.2.8 Oportunidades para a solução
- [Oportunidade 1]
- [Oportunidade 2]
- [Oportunidade 3]

#### 6.2.9 Resultado esperado
[Explicar qual resultado positivo a Persona deveria alcançar ao final da jornada com apoio da solução.]

## 7. Considerações finais

&emsp; A construção deste artefato permitiu organizar uma visão inicial sobre os usuários mais relevantes da solução, suas dores, necessidades e expectativas em relação ao problema tratado pelo projeto. A partir das Personas, das User Stories e da Jornada do Usuário, o grupo estabelece uma base mais consistente para orientar o desenvolvimento da solução com foco em valor, aderência ao contexto real e alinhamento com os objetivos do projeto.

Esse entendimento poderá ser refinado ao longo das próximas sprints, especialmente após novas validações com o parceiro e aprofundamento do conhecimento sobre o processo atual.
