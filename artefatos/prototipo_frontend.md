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

Neste estado, o analista acabou de acessar a tela e o algoritmo de otimização ainda não foi executado para o conjunto atual de solicitações. A tela comunica claramente esse contexto por meio de quatro decisões de design:

- **Etiqueta superior "ANTES DO ALGORITMO"** em cinza, posicionada acima do título, sinalizando inequivocamente em qual estado da jornada o usuário se encontra (atende à Heurística 1 de Nielsen — Visibilidade do status do sistema).
- **Botão "Rodar Algoritmo"** em destaque, na cor laranja vibrante da identidade do Banco Pan, com sombra colorida e ícone de play. É o elemento mais chamativo da tela, indicando ao analista qual é a próxima ação esperada.
- **Faixa de KPIs voltada para pendência**: Total de Solicitações, Aguardando Análise, Volume Solicitado e Score Médio. Os indicadores comunicam a fila de trabalho do analista, não resultados de análise.
- **Coluna "Limite sugerido"** em cada card de solicitação exibindo o placeholder **"Aguardando análise"** acompanhado de um ícone de cadeado, indicando que essa informação será preenchida após a execução do algoritmo.

Os campos de filtro, ordenação e os demais dados de cada solicitante (nome, CPF mascarado, propósito do crédito, valor solicitado e score) já estão disponíveis nesse estado, pois são informações que existem independentemente da execução do algoritmo. A ordenação padrão neste estado é por **Score (maior)**, refletindo o critério mais útil ao analista antes de ter uma sugestão de limite.

#### 4.2.3 Estado depois da execução do algoritmo

![Tela 1.1 - Solicitantes](/assets/home_algoritmo.png)

Após o analista clicar em "Rodar Algoritmo" e a simulação ser processada, a mesma tela é re-renderizada apresentando os resultados. As mudanças entre os dois estados foram cuidadosamente planejadas para que o analista perceba imediatamente que algo mudou:

- **Etiqueta superior "DEPOIS DO ALGORITMO"** muda de fundo cinza para fundo azul-marinho com bolinha laranja, oferecendo um contraste visual claro entre os dois estados.
- **Botão CTA principal é rebaixado**: deixa de ser o laranja vibrante e passa a ser um botão **"Reanalisar"** em estilo secundário (fundo branco, borda fina, texto em azul-marinho). Essa hierarquia rebaixada comunica que a ação principal já foi executada e que rodar novamente é uma ação secundária, não mais o foco da tela.
- **KPIs trocam de foco**: passam a exibir métricas de **resultado** — Total Analisadas, Limite Total Sugerido, Taxa de Aprovação e Score Médio. Essas métricas dão ao analista uma visão consolidada do que o algoritmo decidiu para toda a carteira simulada.
- **Coluna "Limite sugerido"** é preenchida com o valor recomendado pelo algoritmo, seguido de um **badge semântico** que classifica visualmente a decisão:
  - **Integral** (verde) — algoritmo aprovou exatamente o valor solicitado.
  - **Acima do solicitado** (verde) — algoritmo aprovou valor maior que o pedido.
  - **X% do pedido** (amarelo) — aprovação parcial, com o percentual calculado dinamicamente.
  - **Negado** (vermelho) — algoritmo recusou a concessão de limite.
- **Ordenação padrão muda para "Limite sugerido"**, refletindo a nova prioridade analítica.

A consistência da estrutura geral (sidebar, header, filtros, cards) é mantida entre os dois estados — apenas os elementos diretamente afetados pelo algoritmo mudam. Isso reduz a carga cognitiva do analista e facilita a comparação mental entre os dois momentos.

#### 4.2.4 Elementos principais da tela

Os elementos visuais e funcionais que compõem a tela, em ambos os estados, são:

- **Sidebar (351×1024 px)** — Navegação fixa à esquerda, com logo "PAN" e o ponto laranja característico da marca, seguida pelo subtítulo "Crédito Inteligente". Apresenta o menu principal (Homepage, Solicitantes, Configurações), destacando o item ativo com fundo mais claro e barra lateral laranja. No rodapé, exibe um card com identificação do usuário logado (nome, cargo e avatar com iniciais), reforçando a visibilidade do contexto.
- **Header com breadcrumb e título** — Mostra o caminho hierárquico ("Solicitantes › Solicitações de crédito") acima do título da tela. O breadcrumb ajuda o analista a localizar-se dentro do sistema (Heurística 6 — Reconhecimento em vez de memorização).
- **Etiqueta de estado** — Pequena pílula no topo da área de conteúdo identificando se a tela está antes ou depois da execução do algoritmo. Trata-se de um recurso de comunicação direta e visualmente discreto.
- **Faixa de 4 KPIs** — Cartões com ícone, label e valor numérico, fornecendo uma síntese rápida do estado da carteira. O conteúdo é adaptado ao estado da tela (pendência vs. resultado).
- **Card de filtros** — Permite ao analista refinar a lista por busca textual (nome ou CPF), faixa de score, faixa de valor e período. O botão "Aplicar", em azul-marinho, é secundário em relação ao CTA principal da tela.
- **Header da lista** — Linha com a contagem total de solicitações encontradas à esquerda e o controle de ordenação à direita.
- **Cards de solicitação** — Cada linha da lista é um card horizontal com: avatar com iniciais, nome do solicitante, CPF mascarado, propósito do crédito (capital de giro, consignado INSS, etc.), valor solicitado, score numérico com label qualitativo (Excelente, Bom, Regular), coluna de limite sugerido (variável conforme o estado) e botão "Ver detalhes" com seta indicando navegação.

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