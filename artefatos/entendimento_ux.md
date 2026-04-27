# Entendimento da Experiência do Usuário

## 1. Objetivos e contexto

&emsp; Este arquivo tem como objetivo registrar o entendimento inicial da experiência do usuário no contexto do projeto, identificando quem são os principais usuários da solução proposta, quais são suas dores e necessidades e como essas necessidades se desdobram em funcionalidades e interações esperadas. A partir desse entendimento, o grupo estrutura Personas e User Stories para orientar o desenvolvimento da solução de forma mais aderente ao problema, ao contexto de uso e aos objetivos do projeto.

&emsp; O projeto tem como objetivo desenvolver um modelo de otimização linear para a definição de limites pré-aprovados de cartão de crédito para clientes do Banco Pan. Atualmente, a concessão de limites é um desafio complexo que exige um equilíbrio entre a atratividade do produto, a capacidade de pagamento do cliente e o risco de inadimplência. A solução busca transformar a definição de limites em uma decisão científica e sistemática, utilizando técnicas de Pesquisa Operacional para maximizar o retorno esperado do banco. O modelo considera restrições de negócio, como a capacidade de pagamento do cliente e a inadimplência esperada, garantindo que a carteira de crédito se mantenha saudável e rentável. A entrega consiste em um software desenvolvido em Python, capaz de processar os dados fornecidos e sugerir limites ótimos, alinhados às metas estratégicas da instituição.

## 2. Personas

&emsp; As Personas a seguir representam os perfis de usuários mais relevantes para a solução proposta. Sua construção busca sintetizar características funcionais, dores, necessidades e objetivos relacionados ao problema do projeto.

### 2.1 Persona 1 - Ana Júlia Ferreira
![Persona 1 - Ana Júlia](/assets/anajulia.png)

#### Identificação
**Nome da Persona:** Ana Júlia Ferreira
**Cargo:** Cientista de dados pleno
**Área de atuação:** Desenvolvimento de soluções voltadas para concessão de crédito
**Nível de experiência:** 6 anos no Banco Pan

&emsp; Ana Júlia é uma especialista técnica com sólida trajetória no setor bancário, focada em otimizar a esteira de crédito. Ela é a peça-chave na tradução de dados complexos em estratégias de negócio. No contexto deste projeto, ela representa o usuário que opera diretamente as ferramentas de análise e modelagem, sendo fundamental para garantir que a solução técnica esteja alinhada às metas financeiras de rentabilidade e segurança da instituição.

&emsp; Ela atua em um ambiente de alta responsabilidade, onde lida diariamente com milhares de perfis de clientes e variáveis críticas. Sua principal missão é decidir o limite de crédito ideal para cada indivíduo, equilibrando a atratividade do produto com o risco de inadimplência. Ana Júlia transita entre a análise de dados técnica e a necessidade de comunicar decisões claras para a área de negócios, enfrentando o desafio de abandonar métodos empíricos em favor de modelos matemáticos mais precisos.

#### Objetivos principais

- Substituir práticas empíricas e manuais por decisões fundamentadas em otimização matemática.
- Maximizar o retorno financeiro da carteira de cartões através da definição estratégica de limites.
- Manter a inadimplência física e financeira dentro dos níveis de controle atuais.

#### Principais dores

- Receio de oferecer limites excessivamente baixos que possam frustrar o cliente e reduzir a competitividade do produto.
- Insegurança ao conceder limites altos para perfis que podem representar risco de crédito.
- Dificuldade operacional em equilibrar manualmente variáveis para uma base de milhares de clientes.
- Lentidão ou falta de ferramentas para testar e validar diferentes cenários de forma rápida e eficiente.

#### Necessidades principais

- Definir limites de crédito discretizados para simplificar a comunicação e a implementação comercial.
- Garantir alavancagem para clientes de melhor perfil, aumentando a fidelização e o uso do crédito.
- Implementar mecanismos que limitem perfis arriscados conforme as políticas internas de risco.
- Ferramentas que automatizem o equilíbrio de variáveis complexas em larga escala.

#### Como a solução ajuda essa Persona

&emsp; A solução proposta atua diretamente no cerne do trabalho de Ana Júlia ao oferecer um motor de otimização matemática que elimina o "tentativa e erro". Com a ferramenta, ela ganha agilidade para simular múltiplos cenários de concessão em segundos, garantindo que os limites sugeridos sejam matematicamente ideais para o lucro, sem ultrapassar as barreiras de risco. Isso reduz sua carga de trabalho manual, aumenta a confiança nas decisões tomadas e permite que ela foque em análises estratégicas de alto nível, em vez de ajustes variáveis repetitivos.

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
| US01 | Ana Júlia | Como cientista de dados, eu quero que o sistema utilize modelos de otimização matemática para sugerir limites de crédito, para substituir as práticas empíricas e maximizar o retorno financeiro da carteira. | Dor: Dificuldade em equilibrar manualmente variáveis para milhares de clientes. | Maior precisão técnica na tomada de decisão e maximização da rentabilidade da carteira. |
| US02 | Ana Júlia | Como cientista de dados, eu quero definir parâmetros de restrição de risco no modelo, para garantir que a inadimplência financeira não ultrapasse os níveis permitidos. | Necessidade: Limitar perfis arriscados conforme a política interna. | Segurança e tranquilidade ao conceder limites, evitando perdas financeiras acima do esperado. |
| US03 | Ana Júlia | Como cientista de dados, eu quero testar rapidamente diferentes cenários de política de crédito, para validar o impacto de novas variáveis antes da implementação real. | Dor: Dificuldade em testar rapidamente diferentes cenários. | Agilidade e embasamento estatístico para propor mudanças estratégicas ao negócio. |
| US04 | Ana Júlia | Como cientista de dados, eu quero que os limites sugeridos sejam agrupados em faixas (discretizados), para facilitar a comunicação com o cliente e a operação. | Necessidade: Definir limites discretizados para facilitar a comunicação. | Facilidade na implementação operacional e clareza na oferta do produto para o cliente final. |
| US05 | Ana Júlia | Como cientista de dados, eu quero que o output do modelo seja exportado em Python, em formato compatível com o motor de crédito interno, para viabilizar a integração sem retrabalho. | Necessidade: output em Python integrável ao motor interno. | Redução de tempo de implementação e eliminação de retrabalho técnico. |

### Descrição das User Stories

### US01: Otimização de Limites por Retorno Financeiro

**Descrição:** O sistema deve processar os dados históricos e perfis de clientes para sugerir limites de crédito que maximizem o lucro, saindo da lógica de "tentativa e erro" humana.

#### Critérios de aceite

- O sistema deve receber um conjunto de variáveis de entrada (score, renda, histórico).
- O motor de cálculo deve utilizar uma função objetivo de maximização de retorno financeiro.
- O output deve ser um valor de limite sugerido por CPF/ID.

#### Por que é INVEST

-Independent: Foca apenas no cálculo central da solução.
-Valuable: Ataca o objetivo principal da persona de substituir o método empírico.
-Testable: Pode ser validado comparando o lucro projetado pelo sistema vs. lucro histórico.

### US02: Parametrização de Travas de Inadimplência

**Descrição:** Permite que a Ana Júlia configure "limites de segurança" (constraints) para que o modelo não seja agressivo demais na busca por lucro e acabe aumentando o risco de calote.

### Critérios de aceite

- O sistema deve barrar sugestões caso a inadimplência física projetada supere a atual da carteira.
- O sistema deve barrar sugestões caso a inadimplência financeira projetada supere a atual da carteira.

#### Por que é INVEST

- Negotiable: Os parâmetros exatos de risco podem mudar conforme o ciclo econômico.
- Small: Foca especificamente na restrição do modelo, não no modelo todo.
- Valuable: Resolve a Dor de "medo de oferecer limites altos para perfis arriscados".

### US03: Simulador de Cenários

**Descrição:** Um ambiente de testes onde a Ana Júlia pode mudar uma variável e ver o impacto em toda a base antes de publicar a decisão.

### Critérios de aceite

- Opção de "Modo Simulação" que não altera os dados em produção.
- Geração de gráfico comparativo (Cenário Atual vs. Cenário Simulado).
- Tempo de processamento da simulação inferior a 5 minutos para uma amostra de 10k clientes (valores estimados).

#### Por que é INVEST

- Small: Pode ser implementado como uma cópia do ambiente de cálculo em memória.
- Valuable: Resolve a Dor de "dificuldade em testar rapidamente diferentes cenários".
- Testable: Verificado se a simulação reflete fielmente as mudanças nos parâmetros de entrada.

### US04: Discretização de Limites (Faixas Comerciais)

**Descrição:** Ajusta os valores brutos calculados pela matemática para valores "redondos" e amigáveis para o marketing e atendimento.

### Critérios de aceite

- O sistema deve arredondar os valores para múltiplos pré-definidos (múltiplos de 50, mínimo de 200).
- O arredondamento deve sempre respeitar a trava de segurança da US02 (nunca arredondar para cima se violar o risco).

#### Por que é INVEST

- Independent: Pode ser uma camada de "pós-processamento" após o cálculo principal.
- Valuable: Atende à Necessidade de facilitar a comunicação com o cliente.
- Estimable: É uma lógica matemática simples de implementação rápida.

### US05: Exportação do Output em Python para Integração ao Motor de Crédito

**Descrição:** O modelo deve gerar um output estruturado em Python, com os limites sugeridos por cliente, em formato diretamente consumível pelo motor de crédito interno do banco, sem necessidade de conversões ou adaptações manuais.

#### Critérios de aceite

- O sistema deve exportar os resultados como um objeto Python (ex: DataFrame ou dicionário) contendo o identificador do cliente (token) e o limite sugerido.
- O formato de saída deve seguir o padrão de campos já utilizado pelo motor interno (a confirmar com o time de TI do banco).
- A execução do modelo deve ser acionável via script Python, sem dependência de interfaces gráficas.
- O output deve incluir apenas clientes com flag_filtros compatível com concessão, respeitando os filtros de elegibilidade.

#### Por que é INVEST

- Independent: É uma camada de exportação separada do cálculo, ou seja, não interfere na lógica de otimização.
- Valuable: Sem essa entrega, o modelo não sai do ambiente acadêmico e não gera valor real para o banco.
- Estimable: Trata-se de uma etapa de formatação e serialização, de escopo técnico bem delimitado.
- Testable: Verificado se o script roda de ponta a ponta e se o output é consumido corretamente pelo motor interno em ambiente de homologação.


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
