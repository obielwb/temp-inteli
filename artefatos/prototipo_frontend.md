# Protótipo do Front-End

## 1. Introdução

### 1.1 Objetivo do artefato

<!-- Explicar o propósito deste documento: apresentar o protótipo do front-end da solução, correlacionando telas e fluxos às User Stories já mapeadas. -->

### 1.2 Contexto do projeto

<!-- Resumir brevemente o projeto (otimização de limites pré-aprovados de cartão para o Banco Pan) e quem é o usuário-alvo do front-end (Ygor Schneider — analista de Políticas de Crédito; Ana Júlia Ferreira — cientista de dados). -->

### 1.3 Escopo da entrega

<!-- Listar o que está incluso nesta entrega: wireframes iniciais, protótipo interativo no Figma com 3 fluxos, e correlação com User Stories. -->

---

## 2. Wireframes iniciais

### 2.1 Visão geral

<!-- Texto curto sobre o papel dos wireframes nesta fase: estruturar a arquitetura de informação e os principais elementos de cada tela antes de aplicar a identidade visual. -->

### 2.2 Wireframe — Tela de Lista de Solicitações

![Wireframe 1 - Solicitantes](/assets/wireframe_home.png)

O wireframe da Tela de Lista de Solicitações foi construído em baixa fidelidade com o objetivo de validar a arquitetura de informação e a hierarquia visual antes da aplicação da identidade visual do Banco Pan. Nessa etapa, optou-se por representações genéricas — retângulos com X no lugar de imagens e traços no lugar de textos dinâmicos — de modo a manter o foco da discussão na estrutura da tela e no fluxo do analista, e não em decisões estéticas.

A tela foi dimensionada em **1440×1024 px**, com **sidebar de 351×1024 px** (replicando o componente já definido no wireframe de navegação), e área de conteúdo destinada à exibição da lista propriamente dita.

Os elementos estruturais previstos no wireframe foram:

- **Sidebar** com logo placeholder, item ativo "Solicitantes" em destaque e os demais itens de menu (Homepage e Configurações).
- **Header** com o título da tela ("Solicitações de Crédito") à esquerda e o botão **"Rodar Algoritmo"** à direita, posicionado para reforçar sua importância como ação principal.
- **Card de filtros** contendo campos para busca por nome/CPF, status, faixa de valor e data de envio, além de um botão "Aplicar".
- **Lista de cards de solicitação**, cada um composto por avatar circular (placeholder com X), traços representando o nome e dados do solicitante, valor solicitado, status (ainda como elemento genérico nesta fase), score e botão "Ver detalhes".

A estrutura desse wireframe serviu de base direta para o protótipo de alta fidelidade descrito na seção 4.2.

### 2.3 Wireframe — Tela de Dashboard de Indicadores

<!-- Imagem do wireframe + descrição dos elementos: KPIs principais, gráficos de comparação, indicadores consolidados da carteira. -->

### 2.4 Wireframe — Tela de Parâmetros do Algoritmo

<!-- Imagem do wireframe + descrição dos elementos: campos de configuração das variáveis permitidas, faixas de valores, botão de salvar/aplicar. -->

### 2.5 Evolução do wireframe ao protótipo

<!-- Comentar o que mudou do wireframe para o hi-fi: adição da identidade visual do Pan, refinamento de hierarquia, inclusão dos estados antes/depois do algoritmo. -->

---

## 3. Identidade visual e padrões de design

### 3.1 Paleta de cores

<!-- Cores principais usadas (azul-marinho Pan, laranja Pan, neutros) e justificativa de uso. -->

### 3.2 Tipografia

<!-- Família tipográfica, hierarquia (títulos, corpo, labels). -->

### 3.3 Componentes recorrentes

<!-- Botões (primário laranja, secundário navy, terciário neutro), badges de status, cards, inputs, sidebar. -->

### 3.4 Estados visuais

<!-- Como os elementos comunicam estados diferentes: antes/depois do algoritmo, aprovação integral/parcial/negada, hover, foco, etc. -->

---

## 4. Protótipo interativo — telas

### 4.1 Acesso ao protótipo no Figma

<!-- Link para o arquivo Figma e instruções de navegação. -->

### 4.2 Tela 1 — Lista de Solicitações de Crédito

#### 4.2.1 Descrição geral

A Tela de Lista de Solicitações de Crédito é a tela central do fluxo do analista de Políticas de Crédito. É a partir dela que o analista visualiza todas as solicitações pré-aprovadas que ainda não passaram pela análise de limite, aciona o algoritmo de otimização e acompanha os resultados da simulação. A tela foi pensada para atender principalmente à **US02** (simulação de cenários de política de crédito), funcionando como ponto de partida e de retorno da jornada.

Para refletir a natureza dinâmica do uso, a tela foi prototipada em **dois estados distintos**: antes e depois da execução do algoritmo. A diferença entre eles não é apenas o preenchimento de dados, mas também o destaque de elementos diferentes — refletindo as prioridades do analista em cada momento. Antes da execução, o foco visual está no botão de ação principal; depois, no resultado retornado pelo algoritmo.

#### 4.2.2 Estado antes da execução do algoritmo

![Tela 1 - Solicitantes](/assets/tela_home.png)

Neste estado, o analista acabou de acessar a tela e o algoritmo de otimização ainda não foi executado para o conjunto atual de solicitações. A tela comunica claramente esse contexto por meio de três decisões de design:

- **Breadcrumb e título limpos no topo** — A área superior apresenta apenas o caminho hierárquico ("Solicitantes › Solicitações de crédito") e o título "Solicitações de Crédito", sem etiquetas ou KPIs adicionais. A ausência de elementos extras nesse estado reforça que o foco deve estar na ação principal (rodar o algoritmo) e não em métricas que ainda não fazem sentido.
- **Botão "Rodar Algoritmo"** em destaque, na cor laranja vibrante da identidade do Banco Pan, com sombra colorida e ícone de play. É o elemento mais chamativo da tela, indicando ao analista qual é a próxima ação esperada.
- **Coluna "Limite sugerido"** em cada card de solicitação exibindo o placeholder **"Aguardando análise"** acompanhado de um ícone de cadeado, indicando que essa informação será preenchida após a execução do algoritmo.

Os campos de filtro, ordenação e os demais dados de cada solicitante (nome, CPF mascarado, propósito do crédito, valor solicitado e score) já estão disponíveis nesse estado, pois são informações que existem independentemente da execução do algoritmo. A ordenação padrão neste estado é por **Score (maior)**, refletindo o critério mais útil ao analista antes de ter uma sugestão de limite.

#### 4.2.3 Estado depois da execução do algoritmo

![Tela 1.1 - Solicitantes](/assets/home_algoritmo.png)

Após o analista clicar em "Rodar Algoritmo" e a simulação ser processada, a mesma tela é re-renderizada apresentando os resultados. As mudanças entre os dois estados foram cuidadosamente planejadas para que o analista perceba imediatamente que algo mudou:

- **Etiqueta "DEPOIS DO ALGORITMO"** passa a ser exibida no topo da área de conteúdo, em fundo azul-marinho com bolinha laranja, sinalizando inequivocamente que o estado da jornada mudou. Trata-se de um elemento que existe apenas neste estado, funcionando como marcador visual da transição (atende à Heurística 1 de Nielsen — Visibilidade do status do sistema).
- **Botão CTA principal é rebaixado**: deixa de ser o laranja vibrante e passa a ser um botão **"Reanalisar"** em estilo secundário (fundo branco, borda fina, texto em azul-marinho). Essa hierarquia rebaixada comunica que a ação principal já foi executada e que rodar novamente é uma ação secundária, não mais o foco da tela.
- **Faixa de 4 KPIs é introduzida**: como esse estado passa a contar com resultados consolidados, surge uma faixa horizontal de cartões logo abaixo do título exibindo Total Analisadas, Limite Total Sugerido, Taxa de Aprovação e Score Médio. Esses indicadores dão ao analista uma visão consolidada do que o algoritmo decidiu para toda a carteira simulada.
- **Coluna "Limite sugerido"** é preenchida com o valor recomendado pelo algoritmo, seguido de um **badge semântico** que classifica visualmente a decisão:
  - **Integral** (verde) — algoritmo aprovou exatamente o valor solicitado.
  - **Acima do solicitado** (verde) — algoritmo aprovou valor maior que o pedido.
  - **X% do pedido** (amarelo) — aprovação parcial, com o percentual calculado dinamicamente.
- **Ordenação padrão muda para "Limite sugerido"**, refletindo a nova prioridade analítica.

A consistência da estrutura geral (sidebar, header, filtros, cards) é mantida entre os dois estados — apenas os elementos diretamente afetados pelo algoritmo mudam. Isso reduz a carga cognitiva do analista e facilita a comparação mental entre os dois momentos.

#### 4.2.4 Modal "Ver detalhes" — estado antes da execução do algoritmo

![Modal 1 - Solicitantes](/assets/modal_ver_detalhes_1.png)

Ao clicar em **"Ver detalhes"** em qualquer card de solicitação, abre-se um modal centralizado sobre a tela, com overlay escuro azul-marinho atrás. O modal apresenta uma visão consultiva e organizada das variáveis de risco do solicitante e dos parâmetros que serão aplicados pelo algoritmo, antes da execução da otimização. A escolha por um modal informativo (sem ações decisórias no rodapé) é deliberada: decisões sensíveis como aprovação ou reprovação de crédito não devem ser tomadas dentro de um popup, mas sim em um fluxo dedicado, o que reduz o risco de cliques acidentais e reforça a separação entre "consultar" e "agir". Além disso, todas as informações exibidas correspondem estritamente às variáveis que o algoritmo utiliza como entrada, evitando poluição visual com dados que não influenciam a decisão.

O modal apresenta as seguintes seções, organizadas verticalmente e separadas por divisores sutis:

- **Cabeçalho** — Avatar circular com as iniciais do solicitante, nome completo em destaque, e abaixo o CPF mascarado. À direita, um botão de fechar discreto (ícone X em fundo cinza claro).
- **Variáveis do modelo** — Apresenta as três variáveis individuais do solicitante que o algoritmo utiliza como entrada, dispostas em três pílulas azuis lado a lado: **PD (Inadimplência)** com a probabilidade de inadimplência calculada para o cliente (38%), **Taxa de uso** indicando o quanto do limite o cliente deve utilizar caso contrate o produto (52%), e **Multiplicador** de alavancagem aplicável ao perfil (1,4×). Logo abaixo, uma faixa verde confirma de forma direta que o cliente não possui restrições por regras de negócio — informação binária que também alimenta o algoritmo.
- **Parâmetros aplicáveis da simulação** — Card cinza apresentando os parâmetros globais vigentes da simulação atual, que serão aplicados a todos os clientes durante a execução: **Loss Given Default (LGD)** em 70%, **Limite mínimo configurado** em BRL 500,00 e **Limite máximo configurado** em BRL 100.000,00. Esses parâmetros vêm da tela de Configurações e contextualizam as restrições dentro das quais o algoritmo opera.
- **Decisão do algoritmo (estado vazio)** — Card com borda tracejada cinza, ícone de cadeado em círculo, título **"Recomendação ainda não gerada"** e uma descrição orientando o analista a voltar à lista e clicar em "Rodar Algoritmo" para gerar a recomendação. Essa apresentação respeita a heurística de visibilidade do status do sistema, deixando claro o que ainda falta para o analista ter a recomendação completa.
- **Rodapé** — Contém apenas o botão **"Fechar"**, em azul-marinho, alinhado à direita.

#### 4.2.5 Modal "Ver detalhes" — estado depois da execução do algoritmo

![Modal 2 - Solicitantes](/assets/modal_ver_detalhes_2.png)

No estado pós-algoritmo, o mesmo modal é exibido com a mesma estrutura visual e os mesmos dados de entrada do algoritmo (cabeçalho, variáveis do modelo e parâmetros aplicáveis da simulação). A diferença está concentrada na seção **"Decisão do algoritmo"**, que agora aparece preenchida com a recomendação completa e com o cálculo que justifica o valor sugerido. Além disso, no topo da tela de fundo, a etiqueta "DEPOIS DO ALGORITMO" indica que o estado da jornada mudou.

A seção "Decisão do algoritmo" é apresentada como um card verde de destaque, contendo:

- **Limite sugerido em destaque** — Valor numérico grande (BRL 50.000,00), em fonte bold e cor verde, acompanhado do label "LIMITE SUGERIDO" acima.
- **Badge semântico** — Pílula colorida no canto superior direito do card, classificando rapidamente a decisão. Os possíveis estados são: **Integral** (verde, quando o valor sugerido é igual ao solicitado), **Acima do solicitado** (verde, quando o algoritmo aprova um valor maior do que o pedido) e **X% do pedido** (amarelo, para aprovações parciais com o percentual calculado dinamicamente).
- **Cálculo aplicado** — Lista de quatro linhas que reconstrói a decisão do algoritmo de forma transparente, utilizando as mesmas variáveis exibidas no topo do modal: **Valor solicitado pelo cliente** (BRL 45.000,00), **× Multiplicador de alavancagem (1,4×)** (BRL 63.000,00), **− Ajuste por risco (PD 38% · LGD 70%)** (− BRL 12.985,00). Essa transparência atende diretamente à necessidade do analista de **justificar tecnicamente** a política de crédito, conforme expresso na User Story US03, e reforça que o modelo não é uma caixa-preta.

O rodapé permanece simples, com apenas o botão **"Fechar"** alinhado à direita, mantendo a coerência com o estado anterior. Eventuais ações de aprovação, ajuste manual ou reprovação ficam reservadas a um fluxo dedicado fora deste modal, garantindo que decisões de impacto exijam intencionalidade do analista e não sejam tomadas em meio à consulta.

#### 4.2.6 Modal de carregamento — execução do algoritmo

![Modal 3 - Solicitantes](/assets/modal_carregamento_algoritmo.png)

Entre o clique no botão "Rodar Algoritmo" e a re-renderização da tela com os resultados, um modal de carregamento centralizado é exibido sobre a interface, bloqueando temporariamente a interação com a tela de fundo por meio do mesmo overlay escuro já utilizado nos modais de "Ver detalhes". Essa tela intermediária foi pensada para resolver um problema clássico de UX em ações que envolvem processamento: a ausência de feedback durante a espera. Em vez de exibir apenas um spinner indefinido, o modal de carregamento comunica de forma transparente o que o algoritmo está fazendo a cada momento, reduzindo a ansiedade do analista e reforçando a confiabilidade do sistema.

O modal é composto pelos seguintes elementos, dispostos verticalmente e centralizados:

- **Animação visual** — Três círculos concêntricos em laranja-Pan, com opacidades crescentes (8%, 16% e sólido), e um ícone de "sparkle" branco no centro. A animação remete a um pulso de processamento e funciona como ponto focal da tela, comunicando atividade mesmo antes do usuário ler qualquer texto.
- **Título** — "Otimizando limites de crédito", em fonte bold de 22px, indicando com clareza qual operação está em curso. A escolha por uma frase descritiva (e não um genérico "Carregando...") reforça a percepção de que o sistema está executando uma tarefa específica e inteligente.
- **Subtítulo dinâmico** — Texto contextual indicando a quantidade de solicitações que estão sendo analisadas no momento (por exemplo, "Analisando 248 solicitações com base nos parâmetros configurados"). Esse número é o mesmo exibido na faixa de KPIs da tela anterior, mantendo continuidade contextual.
- **Barra de progresso com porcentagem** — Apresenta o avanço quantificado da execução. O track cinza com fill laranja-Pan e a porcentagem em destaque (no exemplo, 62%) comunicam ao analista que a operação tem fim previsível, o que é fundamental para reduzir a sensação de espera indefinida.
- **Lista de etapas do processamento** — Cinco passos do algoritmo são apresentados sequencialmente, cada um com seu estado visual distinto:
  - **Carregando dados das solicitações** — Concluído (marcador verde com check, label "Concluído").
  - **Aplicando parâmetros configurados** — Concluído.
  - **Calculando matriz de otimização** — Em andamento (marcador laranja com ponto interno, label "Em andamento..." em negrito).
  - **Gerando recomendações de limite** — Pendente (marcador apenas com borda cinza, sem label de status).
  - **Validando restrições de negócio** — Pendente.

  A representação das etapas atende a duas funções: deixar visível o que ainda falta para a conclusão e demonstrar que o algoritmo segue um processo estruturado, o que reforça a explicabilidade da solução necessidade central da User Story do analista de crédito.
- **Mensagem contextual** — Pequena caixa em fundo cinza claro, com ícone de informação e o texto "Não é necessário fechar a tela. Você será notificado ao final." A mensagem reduz a ansiedade ao deixar explícito que o analista não precisa permanecer interagindo com o modal.
- **Botão "Cancelar"** — Posicionado no rodapé, em estilo discreto (fundo branco, borda fina, texto em cinza). A presença do botão garante controle e liberdade ao usuário (Heurística 3 de Nielsen), permitindo que o analista interrompa o processamento caso perceba algum erro ou queira ajustar parâmetros antes de continuar.

O modal atende, em um único componente, a três das dez Heurísticas de Nielsen: **visibilidade do status do sistema** (etapas e porcentagem), **controle e liberdade do usuário** (botão cancelar) e **ajuda e documentação** (mensagem contextual). Além disso, comunica visualmente que o produto não é uma caixa-preta, o analista enxerga as etapas que o algoritmo de otimização linear executa, o que reforça a confiança no resultado final.

#### 4.2.7 Elementos principais da tela

Os elementos visuais e funcionais que compõem a Tela de Lista de Solicitações de Crédito, considerando tanto a tela principal quanto os modais sobrepostos descritos nas seções anteriores, são:

- **Sidebar (351×1024 px)** — Navegação fixa à esquerda, com logo "PAN" e o ponto laranja característico da marca, seguida pelo subtítulo "Crédito Inteligente". Apresenta o menu principal (Homepage, Solicitantes, Configurações), destacando o item ativo com fundo mais claro e barra lateral laranja. No rodapé, exibe um card com identificação do usuário logado (nome, cargo e avatar com iniciais), reforçando a visibilidade do contexto.
- **Header com breadcrumb e título** — Mostra o caminho hierárquico ("Solicitantes › Solicitações de crédito") acima do título da tela. O breadcrumb ajuda o analista a localizar-se dentro do sistema (Heurística 6 — Reconhecimento em vez de memorização).
- **Etiqueta de estado (exclusiva do estado depois)** — Pequena pílula em fundo azul-marinho com bolinha laranja exibida no topo da área de conteúdo após a execução do algoritmo. Não está presente no estado antes, funcionando como marcador visível da transição entre os dois momentos.
- **Faixa de 4 KPIs (exclusiva do estado depois)** — Após a execução do algoritmo, surge uma faixa horizontal com quatro cartões (cada um com ícone, label e valor numérico) exibindo Total Analisadas, Limite Total Sugerido, Taxa de Aprovação e Score Médio. No estado anterior, essa faixa não existe, pois ainda não há resultados consolidados a exibir.
- **Card de filtros** — Permite ao analista refinar a lista por busca textual (nome ou CPF), faixa de score, faixa de valor e período. O botão "Aplicar", em azul-marinho, é secundário em relação ao CTA principal da tela.
- **Header da lista** — Linha com a contagem total de solicitações encontradas à esquerda e o controle de ordenação à direita.
- **Cards de solicitação** — Cada linha da lista é um card horizontal com: avatar com iniciais, nome do solicitante, CPF mascarado, propósito do crédito (capital de giro, consignado INSS, etc.), valor solicitado, score numérico com label qualitativo (Excelente, Bom, Regular), coluna de limite sugerido (variável conforme o estado) e botão "Ver detalhes" com seta indicando navegação.
- **Camada de modais sobrepostos** — Acima da tela principal podem ser invocadas três sobreposições distintas, cada uma descrita em detalhes nas seções anteriores: o **modal "Ver detalhes" no estado pré-algoritmo** (seção 4.2.4), o **modal "Ver detalhes" no estado pós-algoritmo** (seção 4.2.5) e o **modal de carregamento** exibido durante a execução do algoritmo (seção 4.2.6). Todos compartilham o mesmo padrão visual, overlay azul-marinho semitransparente, modal centralizado com cantos arredondados e sombra suave, garantindo consistência de design e reforçando para o analista que se trata sempre de uma camada temporária sobre o conteúdo principal.

### 4.3 Tela 2 — Dashboard de Indicadores

#### 4.3.1 Descrição geral

<!-- Função da tela: apresentar visão consolidada da carteira simulada para apoiar decisão. -->

#### 4.3.2 Elementos principais da tela

<!-- Gráficos de inadimplência física e financeira, retorno esperado, volume de limite ofertado, distribuição dos limites sugeridos. -->

#### 4.3.3 Comparativo cenário atual vs. cenário simulado

<!-- Como a tela apresenta as duas visões lado a lado ou em camadas. -->

### 4.4 Tela 3 — Parâmetros de Análise do Algoritmo

#### 4.4.1 Descrição geral

<!-- Função da tela: permitir ao analista configurar os parâmetros permitidos antes de rodar uma nova simulação. -->

#### 4.4.2 Elementos principais da tela

<!-- Campos de configuração, faixas mínimas e máximas, validações, alertas de inputs fora do permitido. -->

#### 4.4.3 Restrições aplicadas (alinhamento com US01)

<!-- Como a tela respeita as restrições impostas pela cientista de dados sobre o que o analista pode editar. -->

---

## 5. Fluxos de usabilidade

### 5.1 Visão geral dos fluxos

<!-- Lista dos 3 fluxos selecionados e o que cada um demonstra. -->

### 5.2 Fluxo 1 — Execução de uma simulação completa

#### 5.2.1 User Story relacionada

<!-- Indicar US02 (Simulador de Cenários) como principal, com tangenciamento de US01 e US05. -->

#### 5.2.2 Persona envolvida

<!-- Ygor Schneider. -->

#### 5.2.3 Passo a passo do fluxo

<!-- 1. Acessa Parâmetros → 2. Ajusta variáveis → 3. Vai para Solicitações → 4. Clica "Rodar Algoritmo" → 5. Vê os resultados na lista. -->

#### 5.2.4 Telas envolvidas

<!-- Parâmetros + Lista (antes) + Lista (depois). -->

#### 5.2.5 Resultado esperado para o usuário

<!-- O que o Ygor consegue depois de concluir o fluxo. -->

### 5.3 Fluxo 2 — Comparação de cenário atual vs. simulado

#### 5.3.1 User Story relacionada

<!-- US03 (Comparação entre Cenário Atual e Cenário Simulado) + US04 (Indicadores Consolidados). -->

#### 5.3.2 Persona envolvida

<!-- Ygor Schneider. -->

#### 5.3.3 Passo a passo do fluxo

<!-- 1. Roda uma simulação → 2. Acessa o Dashboard → 3. Visualiza o comparativo → 4. Analisa indicadores consolidados. -->

#### 5.3.4 Telas envolvidas

<!-- Lista (depois) + Dashboard. -->

#### 5.3.5 Resultado esperado para o usuário

<!-- Decisão fundamentada sobre qual cenário propor. -->

### 5.4 Fluxo 3 — Configuração de parâmetros e governança

#### 5.4.1 User Story relacionada

<!-- US01 (Padronização de Inputs) + US05 (Registro e Rastreabilidade). -->

#### 5.4.2 Persona envolvida

<!-- Ana Júlia Ferreira (definição das restrições) e Ygor Schneider (consumo dentro dos limites). -->

#### 5.4.3 Passo a passo do fluxo

<!-- 1. Acessa Parâmetros → 2. Configura faixas permitidas → 3. Sistema valida inputs → 4. Registro da simulação fica rastreável. -->

#### 5.4.4 Telas envolvidas

<!-- Parâmetros + Lista (estado de execução). -->

#### 5.4.5 Resultado esperado para o usuário

<!-- Integridade técnica garantida e histórico auditável. -->

---

## 6. Correlação entre User Stories e Protótipo

### 6.1 Tabela de rastreabilidade

<!-- Tabela com colunas: ID da US | User Story (resumo) | Persona | Tela(s) que atendem | Fluxo(s) relacionado(s). -->

### 6.2 Cobertura das User Stories

<!-- Análise de quais US estão integralmente representadas no protótipo e quais ficam para próximas iterações. -->

---

## 7. Boas práticas de UX e Heurísticas de Nielsen

### 7.1 Heurística 1 — Visibilidade do status do sistema

<!-- Como o protótipo deixa claro o estado atual (antes/depois do algoritmo, qual filtro está ativo, etc.). -->

### 7.2 Heurística 2 — Correspondência com o mundo real

<!-- Linguagem usada (R$, "Aguardando análise", "Limite sugerido") condizente com o vocabulário do analista de crédito. -->

### 7.3 Heurística 3 — Controle e liberdade do usuário

<!-- Botão "Reanalisar", filtros reversíveis, navegação livre entre telas. -->

### 7.4 Heurística 4 — Consistência e padrões

<!-- Uso consistente de cores semânticas, componentes reutilizados (cards, badges, botões). -->

### 7.5 Heurística 5 — Prevenção de erros

<!-- Restrição de inputs na tela de parâmetros (alinhada à US01), placeholders explicativos. -->

### 7.6 Heurística 6 — Reconhecimento em vez de memorização

<!-- Breadcrumbs, labels visíveis, KPIs sempre presentes. -->

### 7.7 Heurística 7 — Flexibilidade e eficiência

<!-- Ordenação ajustável, filtros, atalhos visuais (badges de status). -->

### 7.8 Heurística 8 — Estética e design minimalista

<!-- Hierarquia clara, espaço em branco, ausência de elementos desnecessários. -->

### 7.9 Heurística 9 — Ajudar usuários a reconhecer e recuperar erros

<!-- Como o sistema comunica falhas ou parâmetros fora da faixa. -->

### 7.10 Heurística 10 — Ajuda e documentação

<!-- Tooltips, labels descritivos, e referência à documentação técnica. -->

---

## 8. Considerações finais

### 8.1 Próximos passos do protótipo

<!-- O que será refinado nas próximas sprints (animações de transição, estados de erro detalhados, validação com usuários reais). -->

### 8.2 Limitações conhecidas

<!-- O que ainda não está coberto e por quê. -->

---

## 9. Anexos e referências

### 9.1 Link do arquivo no Figma

<!-- URL do arquivo Figma. -->

### 9.2 Documentação relacionada

<!-- Links para: Entendimento da Experiência do Usuário (Personas + User Stories + Jornada), documentação de backend, etc. -->