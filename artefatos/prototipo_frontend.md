# Protótipo do Front-End

## 1. Introdução

### 1.1 Objetivo do artefato

O objetivo deste artefato é apresentar o protótipo de front‑end da solução de definição de limites pré‑aprovados para cartões do Banco Pan, correlacionando telas, componentes e fluxos às User Stories mapeadas no processo de entendimento de UX. Este documento serve para:

- Fornecer uma especificação visual e de interação que oriente o desenvolvimento do frontend e a integração com o backend de otimização.
- Apoiar validações com stakeholders (analistas de Crédito e Cientistas de Dados) por meio de wireframes e protótipo interativo.
- Definir critérios de aceitação básicos para cada tela/fluxo, facilitando testes de usabilidade e alinhamento entre design e desenvolvimento.

As telas e os fluxos descritos aqui visam facilitar a comunicação entre as áreas de Política de Crédito (persona: Ygor Schneider) e Ciência de Dados (persona: Ana Júlia Ferreira), reduzindo retrabalhos e garantindo que as funcionalidades essenciais (simulação, comparação de cenários, configuração de parâmetros e rastreabilidade) estejam contempladas.

### 1.2 Contexto do projeto

Este projeto propõe uma solução baseada em modelagem de otimização linear para recomendar limites pré‑aprovados de cartão de crédito, equilibrando retorno esperado e controle de risco. O backend de cálculo e as rotinas de ingestão e avaliação estão organizados no repositório (ex.: `apps/algoritmo_simples`), que executa o pipeline de simulação e gera os insumos que o frontend consome.

O frontend destina‑se principalmente a dois perfis de usuário:

- Analista de Políticas de Crédito — Ygor Schneider: usa a interface para configurar cenários, rodar simulações, comparar cenário atual vs. cenário simulado e tomar decisões apoiadas por indicadores consolidados.
- Cientista de Dados — Ana Júlia Ferreira: define e valida as restrições de entrada, assegura a integridade dos parâmetros editáveis no frontend e consome o histórico de simulações para auditoria e investigação técnica.

No escopo de UX, o protótipo foca em proporcionar autonomia ao time de crédito para testar políticas sem modificar dados de produção, ao mesmo tempo em que preserva mecanismos de governança técnicos definidos pelo time de dados (validações, faixas permitidas e registro de parâmetros).

### 1.3 Escopo da entrega

Esta entrega contempla os artefatos mínimos para validar a solução do ponto de vista de experiência do usuário e orientar a implementação frontend-backend:

- Wireframes iniciais das telas principais (Lista de Solicitações, Dashboard de Indicadores, Parâmetros de Análise).
- Protótipo interativo no Figma com três fluxos prioritários: execução de simulação, comparação de cenário atual vs. simulado e configuração de parâmetros (governança).
- Anotações e regras de interação que explicitam comportamentos esperados (estados antes/depois do algoritmo, validações de input, mensagens de erro/alerta).
- Correlação direta entre telas/fluxos e as User Stories definidas em `artefatos/entendimento_ux.md`, incluindo critérios de aceitação básicos para cada fluxo.
- Recursos visuais e tokens de design (paleta de cores, tipografia e componentes recorrentes) para orientar a implementação visual.

Fora do escopo desta entrega estão a implementação de autenticação/autorizações detalhadas, integrações completas de produção com pipelines de dados, e testes de usabilidade em larga escala — itens que ficam para próximas iterações após validação do protótipo e refinamento com usuários reais, além da própria implementação do front-end e integração com o back-end e o modelo matemático.

---

## 2. Wireframes iniciais

### 2.1 Visão geral

Os wireframes apresentados nesta seção têm por objetivo estruturar a arquitetura de informação e a hierarquia visual das telas antes da aplicação da identidade visual do Banco Pan. Nessa etapa priorizamos a disposição dos componentes, fluxos principais e estados críticos (antes/depois do algoritmo), garantindo que a navegação e as ações primárias estejam bem definidas antes de avançar para o protótipo de alta fidelidade.

### 2.2 Wireframe — Tela de Lista de Solicitações

<figure style="text-align: center;">
   <img src="../assets/wireframe_home.png" alt="Wireframe 1 - Solicitantes" style="max-width: 100%;">
   <figcaption>Wireframe 1 - Solicitantes</figcaption>
</figure>

O wireframe da Tela de Lista de Solicitações foi construído em baixa fidelidade com o objetivo de validar a arquitetura de informação e a hierarquia visual antes da aplicação da identidade visual do Banco Pan. Nessa etapa, optou-se por representações genéricas — retângulos com X no lugar de imagens e traços no lugar de textos dinâmicos — de modo a manter o foco da discussão na estrutura da tela e no fluxo do analista, e não em decisões estéticas.

A tela foi dimensionada em **1440×1024 px**, com **sidebar de 351×1024 px** (replicando o componente já definido no wireframe de navegação), e área de conteúdo destinada à exibição da lista propriamente dita.

Os elementos estruturais previstos no wireframe foram:

- **Sidebar** com logo placeholder, item ativo "Solicitantes" em destaque e os demais itens de menu (Homepage e Configurações).
- **Header** com o título da tela ("Solicitações de Crédito") à esquerda e o botão **"Rodar Algoritmo"** à direita, posicionado para reforçar sua importância como ação principal.
- **Card de filtros** contendo campos para busca por nome/CPF, status, faixa de valor e data de envio, além de um botão "Aplicar".
- **Lista de cards de solicitação**, cada um composto por avatar circular (placeholder com X), traços representando o nome e dados do solicitante, valor solicitado, status (ainda como elemento genérico nesta fase), score e botão "Ver detalhes".

A estrutura desse wireframe serviu de base direta para o protótipo de alta fidelidade descrito na seção 3.2.

### 2.3 Wireframe — Tela de Dashboard de Indicadores
<figure style="text-align: center;">
   <img src="../assets/prototipo/Wireframe%20-%20Estatisticas.svg" alt="Configurações - pré análise" style="max-width: 100%;">
   <figcaption>Wireframe 2 -Indicadores</figcaption>
</figure>

Descrição geral: o Dashboard de Indicadores consolida métricas e visualizações destinadas a apoiar a comparação entre o cenário atual e cenários simulados. Seu propósito é oferecer uma visão de alto nível (panorama) para que o analista identifique rapidamente impactos relevantes antes de aprovar ou propor ajustes de política.

Elementos principais:

- Faixa superior de KPIs resumidos: inadimplência prevista, retorno esperado (R$), volume total ofertado e variação percentual frente ao cenário base. Cada KPI é clicável e abre um drilldown no painel central.
- Linha de tempo / seletor de período (últimos 7/30/90 dias) para filtrar séries temporais dos gráficos.
- Gráfico de séries (linha) para inadimplência física e financeira com capacidade de sobrepor cenários (Atual vs Simulado).
- Histograma/distribuição de limites sugeridos por cohort (por faixa de score ou segmento) que permite selecionar faixas para aplicar filtros na lista de solicitações.
- Cartões de destaque com indicadores de risco (ex.: "% operações acima do limite"), com badge de severidade (verde/amarelo/vermelho).
- Painel lateral de filtros (segmento, score, carta de produto, carteira) e botão CTA para exportar relatórios ou iniciar comparação detalhada.
- Área central de comparação rápida: tabela resumida de KPIs por cenário, com botão para visualizar detalhes (abrir modal de comparação com gráficos e tabela de diferenças).

Comportamentos e interações:

- Ao selecionar um KPI, o gráfico central atualiza com o drilldown; múltiplos KPIs podem ser sobrepostos para análise de correlação.
- Filtros aplicados (e.g., segmento, período) atualizam todos os gráficos e a lista de solicitações vinculada ao dashboard.
- Exportação permite CSV e PNG dos gráficos visíveis; as exportações carregam metadados do cenário (nome, autor, timestamp).
- Indicadores com desempenho ruim exibem recomendações rápidas (texto curto) e link para a Tela de Parâmetros para ajuste.

Critérios de aceite mínimos:

- O dashboard mostra, no mínimo, 4 KPIs na faixa superior e pelo menos 2 gráficos (série temporal e distribuição).
- Filtros ativam/filtram todos os componentes da página de forma síncrona.
- A função de comparação exibe diferenças absolutas e percentuais entre dois cenários selecionados.

### 2.4 Wireframe — Tela de Parâmetros do Algoritmo

<figure style="text-align: center;">
   <img src="../assets/prototipo/Desktop%20-%202%20(1).svg" alt="Tela 1.x - Parâmetros (wireframe)" style="max-width: 100%;">
   <figcaption>Wireframe 3 - Pré análiae</figcaption>
</figure>

<figure style="text-align: center;">
   <img src="../assets/prototipo/Desktop%20-%203%20(1).svg" alt="Tela 1.x - Parâmetros (wireframe)" style="max-width: 100%;">
   <figcaption>Wireframe 4 - Definição de limites</figcaption>
</figure>

<figure style="text-align: center;">
   <img src="../assets/prototipo/Desktop%20-%204%20(1).svg" alt="Tela 1.x - Parâmetros (wireframe)" style="max-width: 100%;">
   <figcaption>Wireframe 5 - Pós processamento</figcaption>
</figure>

Descrição geral: a Tela de Parâmetros é a interface de governança onde o analista configura cenários. O objetivo é expor de forma segura apenas os parâmetros autorizados, apresentar faixas técnicas e fornecer feedback imediato (pré‑impacto) antes da execução da simulação.

Estrutura e elementos principais:

- Header: seleção de cenário (`Pré análise`, `Definição de limites`, `Pós processamento`) e botão de ajuda/contexto.
- Áreas de parâmetros agrupadas por categoria: Econômicos, Regras de Negócio, Risco. Cada grupo colapsável contém campos com:
	- Label, unidade (R$, %, dias), valor atual, input editável (onde permitido), faixa mínima/máxima visível e tooltip explicativo.
- Botão `Restaurar Padrões` para retornar aos padrões definidos pelo time de Ciência de Dados.

Comportamentos esperados e regras UX:

- Edição: apenas parâmetros liberados pela Ciência de Dados são editáveis; parâmetros sensíveis aparecem como `readonly` com tooltip justificando a restrição.
- Validação imediata: mudanças fora da faixa técnica exibem aviso inline e bloqueiam a submissão até correção.
- Submissão: ao acionar `Salvar Avançar`, o sistema salva as novas configurações e vai para o próximo cenários.

Exemplos de campos e restrições:

- `Multiplicador de Alavancagem`: somente leitura para perfis não autorizados; quem altera vê modal explicativo.
- `Limite Máximo por Cliente (R$)`: editável com faixa absoluta definida pelo template.

Critérios de aceite mínimos:

- Parâmetros sensíveis exibidos em `readonly` quando não autorizados.

### 2.5 Evolução do wireframe ao protótipo

Entre a versão em baixa fidelidade (wireframe) e o protótipo de alta fidelidade houve três frentes principais de evolução:

- Aplicação da identidade visual do Banco Pan (paleta, tipografia e iconografia). 
- Refinamento da hierarquia de informação e espaçamentos para melhorar a escaneabilidade dos KPIs e listas. 
- Inclusão de estados transicionais (antes/depois da execução do algoritmo) e modais de carregamento que comunicam processo e rastreabilidade.

Essas mudanças visam manter o foco no fluxo do usuário, reduzir ambiguidades na passagem para desenvolvimento e garantir que os comportamentos críticos sejam testáveis no protótipo interativo.

---

## 3. Protótipo interativo — telas

### 3.1 Acesso ao protótipo no Figma

O protótipo interativo está disponível no [Figma](https://figma.com/design/hnw5PseQQ5zA5JEBljrufS/Simplex-Squad?node-id=170-758&t=BneAv5tcSq8S8e4K-0)

### 3.2 Tela 1 — Lista de Solicitações de Crédito

#### 3.2.1 Descrição geral

A Tela de Lista de Solicitações de Crédito é a tela central do fluxo do analista de Políticas de Crédito. É a partir dela que o analista visualiza todas as solicitações pré-aprovadas que ainda não passaram pela análise de limite, aciona o algoritmo de otimização e acompanha os resultados da simulação. A tela foi pensada para atender principalmente à **US02** (simulação de cenários de política de crédito), funcionando como ponto de partida e de retorno da jornada.

Para refletir a natureza dinâmica do uso, a tela foi prototipada em **dois estados distintos**: antes e depois da execução do algoritmo. A diferença entre eles não é apenas o preenchimento de dados, mas também o destaque de elementos diferentes — refletindo as prioridades do analista em cada momento. Antes da execução, o foco visual está no botão de ação principal; depois, no resultado retornado pelo algoritmo.

#### 3.2.2 Estado antes da execução do algoritmo

<figure style="text-align: center;">
   <img src="../assets/tela_home.png" alt="Tela 1 - Solicitantes" style="max-width: 100%;">
   <figcaption>Tela 1 - Solicitantes</figcaption>
</figure>

Neste estado, o analista acabou de acessar a tela e o algoritmo de otimização ainda não foi executado para o conjunto atual de solicitações. A tela comunica claramente esse contexto por meio de três decisões de design:

- **Breadcrumb e título limpos no topo** — A área superior apresenta apenas o caminho hierárquico ("Solicitantes › Solicitações de crédito") e o título "Solicitações de Crédito", sem etiquetas ou KPIs adicionais. A ausência de elementos extras nesse estado reforça que o foco deve estar na ação principal (rodar o algoritmo) e não em métricas que ainda não fazem sentido.
- **Botão "Rodar Algoritmo"** em destaque, na cor laranja vibrante da identidade do Banco Pan, com sombra colorida e ícone de play. É o elemento mais chamativo da tela, indicando ao analista qual é a próxima ação esperada.
- **Coluna "Limite sugerido"** em cada card de solicitação exibindo o placeholder **"Aguardando análise"** acompanhado de um ícone de cadeado, indicando que essa informação será preenchida após a execução do algoritmo.

Os campos de filtro, ordenação e os demais dados de cada solicitante (nome, CPF mascarado, propósito do crédito, valor solicitado e score) já estão disponíveis nesse estado, pois são informações que existem independentemente da execução do algoritmo. A ordenação padrão neste estado é por **Score (maior)**, refletindo o critério mais útil ao analista antes de ter uma sugestão de limite.

#### 3.2.3 Estado depois da execução do algoritmo

<figure style="text-align: center;">
   <img src="../assets/home_algoritmo.png" alt="Tela 1.1 - Solicitantes" style="max-width: 100%;">
   <figcaption>Tela 2 - Solicitantes</figcaption>
</figure>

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

#### 3.2.4 Modal "Ver detalhes" — estado antes da execução do algoritmo

<figure style="text-align: center;">
   <img src="../assets/modal_ver_detalhes_1.png" alt="Modal 1 - Solicitantes" style="max-width: 100%;">
   <figcaption>Modal 1 - Solicitantes</figcaption>
</figure>

Ao clicar em **"Ver detalhes"** em qualquer card de solicitação, abre-se um modal centralizado sobre a tela, com overlay escuro azul-marinho atrás. O modal apresenta uma visão consultiva e organizada das variáveis de risco do solicitante e dos parâmetros que serão aplicados pelo algoritmo, antes da execução da otimização. A escolha por um modal informativo (sem ações decisórias no rodapé) é deliberada: decisões sensíveis como aprovação ou reprovação de crédito não devem ser tomadas dentro de um popup, mas sim em um fluxo dedicado, o que reduz o risco de cliques acidentais e reforça a separação entre "consultar" e "agir". Além disso, todas as informações exibidas correspondem estritamente às variáveis que o algoritmo utiliza como entrada, evitando poluição visual com dados que não influenciam a decisão.

O modal apresenta as seguintes seções, organizadas verticalmente e separadas por divisores sutis:

- **Cabeçalho** — Avatar circular com as iniciais do solicitante, nome completo em destaque, e abaixo o CPF mascarado. À direita, um botão de fechar discreto (ícone X em fundo cinza claro).
- **Variáveis do modelo** — Apresenta as três variáveis individuais do solicitante que o algoritmo utiliza como entrada, dispostas em três pílulas azuis lado a lado: **PD (Inadimplência)** com a probabilidade de inadimplência calculada para o cliente (38%), **Taxa de uso** indicando o quanto do limite o cliente deve utilizar caso contrate o produto (52%), e **Multiplicador** de alavancagem aplicável ao perfil (1,4×). Logo abaixo, uma faixa verde confirma de forma direta que o cliente não possui restrições por regras de negócio — informação binária que também alimenta o algoritmo.
- **Parâmetros aplicáveis da simulação** — Card cinza apresentando os parâmetros globais vigentes da simulação atual, que serão aplicados a todos os clientes durante a execução: **Loss Given Default (LGD)** em 70%, **Limite mínimo configurado** em BRL 500,00 e **Limite máximo configurado** em BRL 100.000,00. Esses parâmetros vêm da tela de Configurações e contextualizam as restrições dentro das quais o algoritmo opera.
- **Decisão do algoritmo (estado vazio)** — Card com borda tracejada cinza, ícone de cadeado em círculo, título **"Recomendação ainda não gerada"** e uma descrição orientando o analista a voltar à lista e clicar em "Rodar Algoritmo" para gerar a recomendação. Essa apresentação respeita a heurística de visibilidade do status do sistema, deixando claro o que ainda falta para o analista ter a recomendação completa.
- **Rodapé** — Contém apenas o botão **"Fechar"**, em azul-marinho, alinhado à direita.

#### 3.2.5 Modal "Ver detalhes" — estado depois da execução do algoritmo

<figure style="text-align: center;">
   <img src="../assets/modal_ver_detalhes_2.png" alt="Modal 2 - Solicitantes" style="max-width: 100%;">
   <figcaption>Modal 2 - Solicitantes</figcaption>
</figure>

No estado pós-algoritmo, o mesmo modal é exibido com a mesma estrutura visual e os mesmos dados de entrada do algoritmo (cabeçalho, variáveis do modelo e parâmetros aplicáveis da simulação). A diferença está concentrada na seção **"Decisão do algoritmo"**, que agora aparece preenchida com a recomendação completa e com o cálculo que justifica o valor sugerido. Além disso, no topo da tela de fundo, a etiqueta "DEPOIS DO ALGORITMO" indica que o estado da jornada mudou.

A seção "Decisão do algoritmo" é apresentada como um card verde de destaque, contendo:

- **Limite sugerido em destaque** — Valor numérico grande (BRL 50.000,00), em fonte bold e cor verde, acompanhado do label "LIMITE SUGERIDO" acima.
- **Badge semântico** — Pílula colorida no canto superior direito do card, classificando rapidamente a decisão. Os possíveis estados são: **Integral** (verde, quando o valor sugerido é igual ao solicitado), **Acima do solicitado** (verde, quando o algoritmo aprova um valor maior do que o pedido) e **X% do pedido** (amarelo, para aprovações parciais com o percentual calculado dinamicamente).
- **Cálculo aplicado** — Lista de quatro linhas que reconstrói a decisão do algoritmo de forma transparente, utilizando as mesmas variáveis exibidas no topo do modal: **Valor solicitado pelo cliente** (BRL 45.000,00), **× Multiplicador de alavancagem (1,4×)** (BRL 63.000,00), **− Ajuste por risco (PD 38% · LGD 70%)** (− BRL 12.985,00). Essa transparência atende diretamente à necessidade do analista de **justificar tecnicamente** a política de crédito, conforme expresso na User Story US03, e reforça que o modelo não é uma caixa-preta.

O rodapé permanece simples, com apenas o botão **"Fechar"** alinhado à direita, mantendo a coerência com o estado anterior. Eventuais ações de aprovação, ajuste manual ou reprovação ficam reservadas a um fluxo dedicado fora deste modal, garantindo que decisões de impacto exijam intencionalidade do analista e não sejam tomadas em meio à consulta.

#### 3.2.6 Modal de carregamento — execução do algoritmo

<figure style="text-align: center;">
   <img src="../assets/modal_carregamento_algoritmo.png" alt="Modal 3 - Solicitantes" style="max-width: 100%;">
   <figcaption>Modal 3 - Solicitantes</figcaption>
</figure>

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

#### 3.2.7 Elementos principais da tela

Os elementos visuais e funcionais que compõem a Tela de Lista de Solicitações de Crédito, considerando tanto a tela principal quanto os modais sobrepostos descritos nas seções anteriores, são:

- **Sidebar (351×1024 px)** — Navegação fixa à esquerda, com logo "PAN" e o ponto laranja característico da marca, seguida pelo subtítulo "Crédito Inteligente". Apresenta o menu principal (Homepage, Solicitantes, Configurações), destacando o item ativo com fundo mais claro e barra lateral laranja. No rodapé, exibe um card com identificação do usuário logado (nome, cargo e avatar com iniciais), reforçando a visibilidade do contexto.
- **Header com breadcrumb e título** — Mostra o caminho hierárquico ("Solicitantes › Solicitações de crédito") acima do título da tela. O breadcrumb ajuda o analista a localizar-se dentro do sistema (Heurística 6 — Reconhecimento em vez de memorização).
- **Etiqueta de estado (exclusiva do estado depois)** — Pequena pílula em fundo azul-marinho com bolinha laranja exibida no topo da área de conteúdo após a execução do algoritmo. Não está presente no estado antes, funcionando como marcador visível da transição entre os dois momentos.
- **Faixa de 4 KPIs (exclusiva do estado depois)** — Após a execução do algoritmo, surge uma faixa horizontal com quatro cartões (cada um com ícone, label e valor numérico) exibindo Total Analisadas, Limite Total Sugerido, Taxa de Aprovação e Score Médio. No estado anterior, essa faixa não existe, pois ainda não há resultados consolidados a exibir.
- **Card de filtros** — Permite ao analista refinar a lista por busca textual (nome ou CPF), faixa de score, faixa de valor e período. O botão "Aplicar", em azul-marinho, é secundário em relação ao CTA principal da tela.
- **Header da lista** — Linha com a contagem total de solicitações encontradas à esquerda e o controle de ordenação à direita.
- **Cards de solicitação** — Cada linha da lista é um card horizontal com: avatar com iniciais, nome do solicitante, CPF mascarado, propósito do crédito (capital de giro, consignado INSS, etc.), valor solicitado, score numérico com label qualitativo (Excelente, Bom, Regular), coluna de limite sugerido (variável conforme o estado) e botão "Ver detalhes" com seta indicando navegação.
- **Camada de modais sobrepostos** — Acima da tela principal podem ser invocadas três sobreposições distintas, cada uma descrita em detalhes nas seções anteriores: o **modal "Ver detalhes" no estado pré-algoritmo** (seção 3.2.4), o **modal "Ver detalhes" no estado pós-algoritmo** (seção 3.2.5) e o **modal de carregamento** exibido durante a execução do algoritmo (seção 3.2.6). Todos compartilham o mesmo padrão visual, overlay azul-marinho semitransparente, modal centralizado com cantos arredondados e sombra suave, garantindo consistência de design e reforçando para o analista que se trata sempre de uma camada temporária sobre o conteúdo principal.

### 3.3 Tela 2 — Dashboard de Indicadores

#### 3.3.1 Descrição geral

<figure style="text-align: center;">
   <img src="../assets/prototipo/Tela%20de%20Estátisiticas.png" alt="Configurações - pré análise" style="max-width: 100%;">
   <figcaption>Tela 3 - pré análise</figcaption>
</figure>

Descrição geral: o Dashboard de Indicadores exibido no protótipo interativo é a superfície analítica principal para avaliar e comparar resultados de simulações. Ele organiza KPIs de alto nível, séries temporais e distribuições, permitindo ao analista identificar rapidamente desvios entre o cenário atual e cenários simulados.

Escopo desta seção: detalhar os widgets, estados (antes/depois da simulação), interações esperadas, casos de uso principais (drilldown, comparação e exportação) e critérios de aceite.

#### 3.3.2 Elementos principais da tela

Elementos e descrição:

- Faixa de KPIs (topo): cartões clicáveis com resumo rápido — `Inadimplência (prevista)`, `Retorno Esperado (R$)`, `Volume de Limites Ofertados`, `% de Aprovação`. Cada cartão exibe valor atual, delta em relação ao cenário base e pequeno sparkline.
- Controle de seleção de cenário: dropdown para escolher os cenários a comparar (p.ex. `Cenário Atual` x `Novo Cenário`) e buttons para alternar vista `Comparar / Somente Simulado`.
- Gráfico de séries temporais: mostra evolução (linha) de inadimplência e retorno; suporta hover para tooltip com valores por dia e seleção de intervalo (zoom por seleção de área).
- Gráfico de distribuição (histograma): apresenta a distribuição dos limites sugeridos por cohort (score, produto). Permite seleção de barras para filtrar a lista de solicitações vinculada.
- Painel de KPIs por segmento: tabela resumida com indicadores por faixa de score/segmento (Variação Absoluta, % Delta, Volume), com possibilidade de ordenar e exportar.
- Indicadores de alerta: badges que sinalizam quando um KPI ultrapassa thresholds configuráveis (ex.: inadimplência acima de 2% → badge amarela/vermelha).
- Lista de top‑issues: cartões com itens que demandam atenção (ex.: concentração de propostas em faixa de risco alto), com link direto para `Parâmetros` para ajuste.
- Ações utilitárias: `Exportar` (CSV/PDF), `Salvar Relatório` e `Gerar Snapshot` (captura do estado atual com metadados do cenário).

Estados e interações principais:

- Estado inicial (antes da simulação): KPIs mostram valores baselines; botões de comparação aparecem desabilitados até selecionar um cenário simulado.
- Estado pós‑simulação: KPIs atualizam com valores simulados; tabela e gráficos destacam deltas e permitem alternância rápida entre vistas (absoluto/percentual).
- Drilldown: clicar em um KPI abre painel lateral com: série histórica detalhada, top drivers (variáveis que mais impactaram a métrica) e tabela com amostra de registros.
- Filtragem cruzada: selecionar um bin no histograma aplica filtro a todos os componentes (KPIs, séries e lista), mantendo o contexto do cenário escolhido.

Critérios de aceite mínimos:

- Comparação entre dois cenários apresenta diferenças absolutas e percentuais de forma legível.
- Drilldown em pelo menos 2 KPIs principais (Inadimplência e Retorno) com dados tabulares e série histórica.
- Exportação inclui metadados do cenário (nome, autor, timestamp) junto com os valores.

Comportamentos de governança e rastreabilidade:

- Todas as visualizações exibem o nome e versão do cenário atualmente aplicado; snapshots são persistidos com metadados para auditoria.
- Ação de exportar ou gerar snapshot requer registro do usuário (autor) e carimbo temporal.

Observações de usabilidade e acessibilidade:

- Fornecer textos alternativos nos gráficos e permitir navegação por teclado nos painéis interativos.
- Garantir contraste suficiente em badges semânticos e tooltips explicativos para qualquer indicador com status de alerta.


### 3.4 Tela 3 — Parâmetros de Análise do Algoritmo

#### 3.4.1 Descrição geral

A Tela 3 corresponde ao protótipo interativo da área de parâmetros do algoritmo. Ela representa a etapa em que o analista deixa de apenas visualizar uma estrutura de configuração e passa a interagir com campos, seleções e feedbacks que preparam a simulação.

O objetivo dessa tela é permitir que o analista configure os parâmetros autorizados para rodar cenários de forma segura, enquanto a equipe de Ciência de Dados mantém o controle sobre o que pode ou não ser editado. Nesse fluxo, a interface precisa comunicar claramente o contexto da simulação, os limites válidos e o efeito esperado das alterações antes da execução.

O protótipo da tela foi pensado principalmente para atender à US01 e à US05: a primeira define os inputs permitidos ao analista, e a segunda garante que cada execução fique registrada com os parâmetros usados e o contexto da simulação.

#### 3.4.2 Pré análise

<figure style="text-align: center;">
   <img src="../assets/prototipo/Configura%C3%A7%C3%B5es%20-%20pr%C3%A9%20an%C3%A1lise.png" alt="Configurações - pré análise" style="max-width: 100%;">
   <figcaption>Tela 5 - pré análise</figcaption>
</figure>

Nesta etapa, a interface mostra o estado inicial da configuração, antes de qualquer ajuste dos parâmetros. O analista visualiza os campos disponíveis, os valores padrão e a estrutura geral da tela, de modo a compreender rapidamente quais variáveis podem ser manipuladas.

A pré-análise também serve para contextualizar a simulação: o usuário identifica o cenário em uso, entende o que está sendo configurado e consegue comparar o estado atual com as mudanças que pretende aplicar.

#### 3.4.3 Definição de limites

<figure style="text-align: center;">
   <img src="../assets/prototipo/Configura%C3%A7%C3%B5es%20-%20defini%C3%A7%C3%A3o%20de%20limite.png" alt="Configurações - definição de limite" style="max-width: 100%;">
   <figcaption>Tela 6 - definição de limite</figcaption>
</figure>

Na fase de definição de limites, o analista ajusta os campos autorizados dentro das faixas permitidas pela equipe técnica. A interface destaca os valores alterados e apresenta sinais visuais de validação para evitar combinações incoerentes ou fora de regra.

Esse estado é importante porque traduz a relação entre liberdade de configuração e governança: o analista pode explorar cenários, mas sempre dentro dos limites previamente definidos pela Ciência de Dados. Esses parâmetros afetam diretamente os limites do modelo em conjunto com os parâmetros definidos na pré-análise, por isso a interface precisa deixar claro como cada ajuste impacta o resultado final da simulação.

#### 3.4.4 Pós processamento

<figure style="text-align: center;">
   <img src="../assets/prototipo/Configura%C3%A7%C3%B5es%20-%20p%C3%B3s%20an%C3%A1lise%20(1).png" alt="Configurações - pós análise" style="max-width: 100%;">
   <figcaption>Tela 7 - pós análise</figcaption>
</figure>

Após a execução, o protótipo mostra o resultado processado com os parâmetros aplicados. Esse estado permite verificar se a alteração foi aceita, como ela impactou a simulação e quais informações precisam ser registradas para rastreabilidade.

O pós-processamento fecha o ciclo da interação, conectando a configuração feita pelo analista à resposta gerada pela aplicação e reforçando a transparência do sistema.

#### 3.4.5 Elementos principais da tela

O conjunto de imagens mostra o estado visual do protótipo em três momentos: pré-análise, definição de limite e pós-análise. Essa sequência ajuda a demonstrar a continuidade da experiência, desde a configuração inicial até o resultado da simulação aplicada.

Os elementos principais do protótipo são:

- **Seleção de cenário** para iniciar uma nova configuração ou retomar um rascunho existente.
- **Campos editáveis por categoria**, organizados em blocos para variáveis econômicas, regras de negócio e risco.
- **Validação inline**, com indicação visual de faixa permitida, unidade e status do campo enquanto o analista altera os valores.
- **Resumo de impacto**, para antecipar o efeito esperado das mudanças antes da execução da simulação.
- **Ações do fluxo**, incluindo salvar rascunho, aplicar parâmetros e restaurar padrões.
- **Mensagens de alerta e justificativa**, usadas quando a combinação de parâmetros exige atenção extra ou revisão técnica.

Esse arranjo visual deixa o fluxo mais previsível para o analista e mais controlado para a equipe técnica, sem perder a fluidez da interação.

#### 3.4.6 Restrições aplicadas (alinhamento com US01)

As restrições aplicadas ao protótipo seguem o princípio de governança definido no entendimento de UX e no fluxo técnico do projeto:

- **Somente parâmetros autorizados** ficam editáveis. Campos sensíveis aparecem bloqueados ou apenas como leitura, com explicação técnica do motivo.
- **Faixas mínimas e máximas** são visíveis para o analista e validadas antes do envio, evitando valores inconsistentes com as regras definidas pela equipe de dados.
- **Combinações de alto risco** disparam alertas contextuais, permitindo que o analista revise a configuração antes de prosseguir.
- **Cada simulação precisa ser rastreável**, registrando parâmetros utilizados, autor da execução, data e justificativa informada no momento da submissão.

Critérios de aceite mínimos para essa tela:

- O sistema só exibe como editáveis os parâmetros previamente liberados pela equipe de Ciência de Dados.
- O sistema impede a submissão de valores fora da faixa técnica definida.
- O sistema exibe mensagens claras quando a combinação de parâmetros for considerada arriscada.
- Cada execução gera um registro consultável com os dados da configuração aplicada.

Essa organização reforça a segurança do processo e reduz a dependência de correções manuais, mantendo o fluxo de simulação mais confiável para o analista e mais controlado para o time técnico.


---

## 4. Fluxos de Usabilidade

### 4.1 Visão Geral dos Fluxos

O protótipo contempla três fluxos principais, cada um associado a uma ou mais User Stories e a uma persona específica:

**Fluxo 1 — Execução de uma simulação completa (US01)**
Demonstra o ciclo de configuração de parâmetros pela cientista de dados e a execução do algoritmo de crédito pelo analista de política de crédito, desde a definição das restrições até a geração dos limites sugeridos na lista de solicitações.

**Fluxo 2 — Visualização dos resultados e recomendações (US03)**
Mostra como o analista navega da lista de solicitações processadas para a visualização detalhada dos resultados do algoritmo, identificando os melhores clientes em potencial e os limites recomendados para cada um.

**Fluxo 3 — Análise de indicadores consolidados da carteira (US04)**
Demonstra como o analista acessa as Estatísticas após a execução do algoritmo para avaliar indicadores como inadimplência esperada, retorno e volume de limite ofertado, verificando a aderência da política simulada às metas da carteira.

---

### 4.2 Fluxo 1 — Configuração da Simulação Completa

#### 4.2.1 User Story Relacionada

**US01 — Ana Júlia (Cientista de Dados)**
> "Como cientista de dados, eu quero definir quais variáveis e faixas de valores o analista de crédito pode manipular no dashboard, para garantir a integridade estatística do modelo e evitar resultados incoerentes."

#### 4.2.2 Persona Envolvida

**Ana Júlia** — Cientista de Dados, responsável por configurar os parâmetros que definem os limites de manipulação do modelo antes que o analista de crédito execute a simulação.

#### 4.2.3 Passo a Passo do Fluxo

1. **Acessa Configurações → Parâmetros da Análise**
   A Ana Júlia navega pelo menu lateral até "Configurações", que abre a seção "Parâmetros da análise" na aba **Pré análise**.

2. **Configura os parâmetros de pré-análise**
   Na aba Pré análise, define as faixas permitidas para: Taxa de uso esperada (30%–60%), Loss Given Default (70%) e Probabilidade de inadimplência (30%–50%). Também ativa os toggles de "Desconsiderar clientes restringidos" e revisa os Multiplicadores de alavancagem por faixa de PD.

3. **Avança para Definição de Limites**
   Clica em "Salvar e avançar" e acessa a aba **Definição de limites**, onde configura o Limite máximo (R$ 1.000,00) e o Baseline de inadimplência financeira máximo (20%).

4. **Avança para Pós Análise**
   Clica em "Salvar e avançar" novamente e acessa a aba **Pós análise**, onde define o Limite mínimo (R$ 1.000,00) e ativa a Discretização de valores de limite em múltiplos de 50.

5. **Salva as configurações**
   Clica em "Salvar e avançar" para concluir. Os parâmetros ficam disponíveis para o analista de crédito utilizar na execução do algoritmo.

6. **Analista acessa Solicitações de Crédito e roda o algoritmo**
   O Ygor acessa a Homepage → Solicitações de Crédito, onde a lista exibe 248 solicitações com status "Aguardando análise". Clica no botão **"Rodar Algoritmo"** (laranja, canto superior direito).

7. **Sistema processa e exibe os resultados**
   Após a execução, a tela é atualizada: o banner passa para "Depois do algoritmo", surgem KPIs consolidados (Total analisadas: 248; Limite total sugerido: R$ 4,8M; Taxa de aprovação: 78%; Score médio: 712) e cada solicitação passa a exibir o **Limite sugerido** com valor e classificação (Integral, Acima do solicitado, 60% do pedido).

#### 4.2.4 Telas Envolvidas

- **Configurações → Pré análise** — Definição das faixas de variáveis (taxa de uso, LGD, PD), restrições de clientes e multiplicadores de alavancagem.
- **Configurações → Definição de Limites** — Limite máximo e baseline de inadimplência.
- **Configurações → Pós análise** — Limite mínimo e discretização.
- **Solicitações de Crédito (antes do algoritmo)** — Lista com status "Aguardando análise" e botão "Rodar Algoritmo".
- **Solicitações de Crédito (depois do algoritmo)** — Lista com limites sugeridos, KPIs e botão "Reanalisar".

<figure style="text-align: center;">
  <img src="..\assets\Fluxo 1 - US01.png" alt="Fluxo 1 — Configuração da Simulação Completa" style="max-width: 100%;">
  <figcaption>Fluxo 1 — Configuração da Simulação Completa</figcaption>
</figure>

#### 4.2.5 Resultado Esperado para o Usuário

Ao concluir o fluxo, a Ana Júlia tem a garantia de que os parâmetros do modelo estão restritos às faixas estatisticamente seguras por ela definidas. O Ygor, por sua vez, consegue rodar o algoritmo dentro dessas restrições e obter uma lista de solicitações com limites de crédito sugeridos, taxa de aprovação e score médio — sem a possibilidade de inserir valores que comprometam a integridade do modelo.

---

### 4.3 Fluxo 2 — Visualização dos Resultados e Recomendações

#### 4.3.1 User Story Relacionada

**US03 — Ygor Schneider (Analista de Política de Crédito)**
> "Como analista de política de crédito, quero ver os resultados do algoritmo e as recomendações de quem são os melhores clientes em potencial e quanto eles devem receber."

#### 4.3.2 Persona Envolvida

**Ygor Schneider** — Analista de Política de Crédito, responsável por interpretar os resultados do algoritmo e tomar decisões sobre quais clientes receberão ofertas de crédito e em qual valor.

#### 4.3.3 Passo a Passo do Fluxo

1. **Acessa Solicitações de Crédito após a execução do algoritmo**
   Após apertar o botão "Rodar Algortimo", o Ygor visualiza a lista de solicitações já processadas, ordenada por Limite sugerido (maior para menor).

2. **Consulta os KPIs da execução**
   No topo da lista, lê os indicadores consolidados: 248 solicitações analisadas, R$ 4,8M de limite total sugerido, 78% de taxa de aprovação e score médio de 712.

3. **Identifica os melhores clientes em potencial**
   Percorre a lista e identifica perfis por score e limite sugerido. Exemplo: Mariana Souza Albuquerque (Score 847 – Excelente; Limite sugerido R$ 50.000 – "Acima do solicitado") é o topo da recomendação. Roberto Almeida Castro (Score 812 – Excelente; Limite R$ 15.000) aparece logo abaixo.

4. **Filtra e ordena conforme necessidade**
   Usa os filtros de Faixa de score, Faixa de valor e Período para refinar a visualização. Pode reordenar por Limite sugerido ou Score.

5. **Acessa detalhes individuais**
   Clica em "Ver detalhes →" em uma solicitação específica para analisar o perfil completo do cliente e o racional do limite recomendado.

6. **Decide sobre reanálise (se necessário)**
   Caso queira ajustar os parâmetros e reprocessar, clica em "Reanalisar" (botão no canto superior direito) para iniciar um novo ciclo.

#### 4.3.4 Telas Envolvidas

- **Solicitações de Crédito (depois do algoritmo)** — Lista com KPIs, limites sugeridos por cliente, badges de classificação (Integral, Acima do solicitado, 60% do pedido) e filtros.
- **Detalhes da Solicitação (individual)** — Tela de detalhe do cliente com score, histórico e racional do limite (referenciada pelo botão "Ver detalhes").

<figure style="text-align: center;">
  <img src="..\assets\Fluxo 2 - US03.png" alt="Fluxo 2 - Visualiação dos Resultado e Recomendações" style="max-width: 100%;">
  <figcaption>Fluxo 2 - Visualiação dos Resultado e Recomendações</figcaption>
</figure>

#### 4.3.5 Resultado Esperado para o Usuário

O Ygor consegue identificar rapidamente quais clientes representam as melhores oportunidades de crédito, quanto cada um deve receber, e por que (via score e classificação do limite). A ordenação por limite sugerido e os badges visuais (Integral, Acima do solicitado, porcentagem do pedido) permitem priorização eficiente sem necessidade de exportar dados ou cruzar planilhas manualmente.

---

### 4.4 Fluxo 3 — Análise de Indicadores Consolidados da Carteira

#### 4.4.1 User Story Relacionada

**US04 — Ygor Schneider (Analista de Política de Crédito)**
> "Como analista de política de crédito, eu quero visualizar indicadores consolidados de inadimplência física, inadimplência financeira, retorno esperado e volume de limite ofertado, para avaliar se a política simulada está aderente às metas da carteira."

#### 4.4.2 Persona Envolvida

**Ygor Schneider** — Analista de Política de Crédito, que precisa validar se os resultados agregados da simulação estão dentro das metas institucionais antes de propor a política para aprovação.

#### 4.4.3 Passo a Passo do Fluxo

1. **Parte da lista de Solicitações de Crédito (após execução)**
   Com os resultados individuais já visíveis, o Ygor quer avaliar o impacto agregado da política simulada.

2. **Navega para Estatísticas pelo menu lateral**
   Clica em "Estatísticas" no menu esquerdo. A tela exibe a data da última execução e o período selecionado (Últimos 30 dias).

3. **Analisa os KPIs consolidados da carteira**
   Lê os quatro indicadores principais no topo:
   - **Limite total sugerido:** R$ 8,2M (vs. carteira atual R$ 7,6M — crescimento)
   - **Inadimplência média esperada:** 6,8% (vs. 7,2% anterior — melhora)
   - **Clientes com limite alterado:** 5,3% (9.847 impactados)
   - **Volume total da carteira:** R$ 312M (Safras M1-M2-M3)

4. **Analisa o gráfico de Rentabilidade esperada por cliente**
   Interpreta o scatter plot de Rentabilidade (%) vs. Probabilidade de inadimplência (%), comparando cenários Conservador, Moderado e Agressivo, e identifica o perfil de risco-retorno da política simulada.

5. **Analisa a Distribuição das linhas sugeridas**
   Lê o histograma de distribuição por faixa de valor (R$), avaliando a concentração dos limites sugeridos e se a distribuição está aderente à estratégia de carteira.

6. **Revisa os Logs de execução por safra**
   Na seção inferior, analisa o desempenho por safra:
   - **M3:** 63.500 clientes | Limite médio R$ 1.234 → R$ 1.946 | +4,7% | Adimplência 8,9% | **Aprovado**
   - **M2:** 38.164 clientes | -5,5% de variação | Utilização em alerta
   - **M1:** 57.930 clientes | +1,9% | **Aprovado**

7. **Exporta o relatório (se necessário)**
   Clica em "Exportar relatório" (botão laranja, canto superior direito) para gerar o documento consolidado para compartilhamento com a gestão.

#### 4.4.4 Telas Envolvidas

- **Solicitações de Crédito (depois do algoritmo)** — Ponto de partida, com link visual para Estatísticas via menu.
- **Estatísticas** — KPIs consolidados, gráfico de rentabilidade vs. inadimplência, distribuição das linhas sugeridas, logs de execução por safra.

<figure style="text-align: center;">
  <img src="..\assets\Fluxo 3 - US04.png" alt="Fluxo 3 — Análise de Indicadores Consolidados da Carteira" style="max-width: 100%;">
  <figcaption>Fluxo 3 — Análise de Indicadores Consolidados da Carteira</figcaption>
</figure>

#### 4.4.5 Resultado Esperado para o Usuário

O Ygor consegue avaliar, em uma única tela, se a política simulada está aderente às metas da carteira: inadimplência abaixo do baseline, retorno esperado competitivo e volume de crédito dentro do apetite de risco institucional. Com o log por safra, consegue identificar quais segmentos precisam de ajuste (ex.: M2 em alerta de utilização) antes de propor a política formalmente. O botão de exportação permite levar os resultados para o processo de aprovação sem retrabalho manual.

---

## 5. Correlação entre User Stories e Protótipo

### 5.1 Tabela de Rastreabilidade

| ID da US | User Story (resumo) | Persona | Tela(s) que Atendem | Fluxo(s) Relacionado(s) |
|----------|--------------------|---------|--------------------|------------------------|
| US01 | Definir variáveis e faixas de valores manipuláveis no dashboard para garantir integridade do modelo | Ana Júlia (Cientista de Dados) | Configurações → Pré análise; Configurações → Definição de Limites; Configurações → Pós análise | Fluxo 1 |
| US03 | Ver resultados do algoritmo e recomendações dos melhores clientes em potencial e seus limites | Ygor Schneider (Analista de Política de Crédito) | Solicitações de Crédito (depois do algoritmo); Detalhes da Solicitação | Fluxo 2 |
| US04 | Visualizar indicadores consolidados de inadimplência, retorno esperado e volume de limite para avaliar aderência da política às metas da carteira | Ygor Schneider (Analista de Política de Crédito) | Estatísticas | Fluxo 3 |

### 5.2 Cobertura das User Stories

**US01 — Integralmente representada no protótipo.**
A tela de Configurações cobre todas as três etapas de parametrização (Pré análise, Definição de limites e Pós análise) com controles específicos: sliders de faixa (taxa de uso, LGD, PD), campos de limite máximo/mínimo com seleção de moeda, slider de baseline de inadimplência, toggles de restrição de clientes, tabela editável de multiplicadores de alavancagem e toggle de discretização. A separação em três abas progressivas reforça a intenção de que a configuração é sequencial e controlada.

**US03 — Integralmente representada no protótipo.**
A tela de Solicitações de Crédito (pós-algoritmo) apresenta KPIs de execução, lista de clientes com score, valor solicitado, limite sugerido e badge de classificação, além de filtros e ordenação. O fluxo "Rodar Algoritmo → ver resultados" está explicitamente representado no diagrama Fluxo 2 (US03), com o estado "antes" e "depois" da execução claramente diferenciados por banner e conteúdo da coluna de limite.

**US04 — Integralmente representada no protótipo.**
A tela de Estatísticas cobre os quatro indicadores-chave solicitados na US04: inadimplência média esperada (financeira), retorno esperado por cliente (gráfico de rentabilidade vs. PD), volume de limite ofertado (limite total sugerido e volume da carteira) e inadimplência física implícita (distribuição por faixa e logs por safra). A exportação de relatório atende à necessidade de rastreabilidade e comunicação da política.

---

## 6. Boas Práticas de UX e Heurísticas de Nielsen

### 6.1 Heurística 1 — Visibilidade do Status do Sistema

O protótipo mantém o usuário sempre informado sobre o estado atual do sistema através de múltiplos mecanismos de feedback:

**Estado do algoritmo:** O banner "Limite já ofertado" (laranja) no topo da tela de Solicitações de Crédito sinaliza inequivocamente que os limites já foram calculados. Antes da execução, esse banner não existe e o status de cada solicitação exibe "🔒 Aguardando análise", comunicando que o processamento ainda não ocorreu.

**Estado das abas de configuração:** Na tela de Parâmetros da Análise, as abas completadas exibem um ícone de check (✔) ao lado do nome (ex.: "✔ Pré análise", "✔ Definição de limites"), enquanto a aba ativa é destacada em azul escuro com sublinhado laranja. Isso permite ao usuário saber exatamente em qual etapa está e quais já foram concluídas.

**Data de execução nas Estatísticas:** A tela exibe explicitamente "Última Execução — 23 Out 2024", evitando ambiguidade sobre qual simulação está sendo visualizada.

**KPIs em tempo real pós-algoritmo:** Após a execução, quatro cards de KPI surgem no topo da lista (Total analisadas, Limite total sugerido, Taxa de aprovação, Score médio), confirmando que o processamento foi concluído e sintetizando o resultado.

---

### 6.2 Heurística 2 — Correspondência com o Mundo Real

O sistema usa linguagem e convenções diretamente alinhadas ao vocabulário do analista de crédito e da cientista de dados do domínio bancário:

**Terminologia financeira nativa:** Termos como "Limite sugerido", "Taxa de aprovação", "Score", "Inadimplência financeira", "Loss Given Default (LGD)", "Probabilidade de inadimplência (PD)" e "Discretização em múltiplos de 50" são utilizados sem simplificação excessiva, pois o público-alvo domina esses conceitos.

**Formatação monetária brasileira:** Todos os valores monetários seguem o padrão nacional (R$ 45.000,00; R$ 4,8M; R$ 312M), com separadores de milhar por ponto e decimais por vírgula, eliminando ambiguidade de interpretação.

**Status em linguagem operacional:** "Aguardando análise", "Integral", "Acima do solicitado", "60% do pedido" e "Aprovado/Utilização" são classificações que refletem o vocabulário de decisão real de uma área de crédito, não rótulos técnicos do sistema.

**Ordenação por relevância de negócio:** A ordenação padrão pós-algoritmo é por "Limite sugerido" (maior para menor), que corresponde à lógica operacional de priorizar clientes com maior potencial de volume — não por ordem alfabética ou de cadastro.

**Safras como segmentação conhecida:** Os logs de execução agrupam resultados por safra (M1, M2, M3), nomenclatura padrão da indústria bancária para segmentação de carteiras por maturidade.

---

### 6.3 Heurística 3 — Controle e Liberdade do Usuário

O protótipo oferece múltiplos mecanismos para que o usuário desfaça ou refaça ações sem consequências irreversíveis:

**Botão "Reanalisar":** Presente na tela de Solicitações de Crédito pós-algoritmo, permite ao Ygor iniciar um novo ciclo de análise sem perder os resultados já visualizados, conferindo controle total sobre o ritmo de trabalho.

**"Restaurar definições padrão":** Em todas as abas de Configurações (Pré análise, Definição de limites, Pós análise), o botão permite reverter todos os parâmetros para os valores originais do modelo, funcionando como um "desfazer global" que protege contra configurações acidentais.

**Filtros reversíveis e independentes:** Na tela de Solicitações de Crédito, os filtros de Faixa de score, Faixa de valor e Período são independentes entre si. Alterar ou limpar um filtro não afeta os demais, e o botão "Aplicar" garante que as mudanças só se efetivam quando o usuário confirma explicitamente.

**Navegação livre entre abas de parâmetros:** O usuário pode transitar entre as três abas de Configurações (Pré análise, Definição de limites, Pós análise) sem perder as configurações já salvas nas abas anteriores, permitindo revisão e ajuste não-linear.

**Ordenação ajustável:** O seletor "Ordenar por" na lista de solicitações pode ser alterado a qualquer momento (Limite sugerido, Score maior, etc.) sem reprocessar os dados, dando ao usuário controle sobre como interpreta os resultados.

---

### 6.4 Heurística 4 — Consistência e Padrões

O protótipo mantém consistência visual e comportamental em toda a interface:

**Paleta semântica consistente:** O laranja é reservado exclusivamente para ações primárias ("Rodar Algoritmo", "Reanalisar", "Exportar relatório", "Salvar e avançar") e alertas de alta atenção. O azul escuro identifica navegação ativa no menu lateral. O verde sinaliza resultados positivos (limites aprovados, crescimento de carteira). O vermelho/laranja suave indica situações de atenção (multiplicadores de risco Alto/Muito alto, variação negativa de safra).

**Componentes reutilizados:** Cards de KPI com ícone, rótulo e valor são usados tanto na tela de Solicitações de Crédito (pós-algoritmo) quanto na tela de Estatísticas, com o mesmo layout. Badges de status (Integral, Aprovado, Utilização) seguem o mesmo padrão de pill colorido em ambas as telas.

**Padrão de formulário uniforme:** Todos os campos de valor monetário nas configurações seguem o mesmo padrão: input numérico à esquerda + seletor de moeda (BRL) à direita, com borda azul quando em foco.

**Menu lateral consistente:** A navegação principal (Homepage, Estatísticas, Configurações) permanece idêntica em todas as telas, com o item ativo destacado em azul escuro e uma barra laranja à esquerda, garantindo que o usuário sempre sabe onde está no sistema.

**Sliders com o mesmo padrão de exibição:** Todos os controles deslizantes nas Configurações exibem o valor percentual selecionado abaixo do thumb, em uma pill azul, seguindo o mesmo padrão independentemente da variável configurada.

---

### 6.5 Heurística 5 — Prevenção de Erros

O sistema previne erros antes que ocorram, especialmente na tela de configuração de parâmetros (diretamente relacionada à US01):

**Faixas com dois handles (range slider):** Para variáveis como Taxa de uso esperada e Probabilidade de inadimplência, o slider possui dois pontos de controle (mínimo e máximo), impedindo que o analista insira apenas um valor extremo sem considerar o intervalo válido. O sistema fisicamente impede que o handle inferior ultrapasse o superior.

**Slider single com limite visível:** Para LGD e Baseline de inadimplência, o slider single com escala de 0% a 100% evita entrada manual de valores fora do intervalo — não existe campo de texto livre para esses parâmetros, eliminando erros de digitação.

**Seletor de moeda obrigatório:** O campo de limite máximo/mínimo exige a seleção de moeda (BRL por padrão), evitando ambiguidade de qual moeda está sendo configurada em contextos de operação multi-moeda.

**Confirmação explícita antes de avançar:** O fluxo de configuração é sequencial com botão "Salvar e avançar" — não há navegação automática entre abas, exigindo que o usuário confirme conscientemente cada etapa antes de prosseguir.

**Labels descritivos nos parâmetros:** Cada parâmetro nas Configurações inclui um subtítulo explicando o seu impacto no modelo (ex.: "O limite máximo define quanto um único cliente pode receber em sua oferta de crédito"), reduzindo a probabilidade de configuração equivocada por desconhecimento do campo.

---

### 6.6 Heurística 6 — Reconhecimento em Vez de Memorização

O protótipo minimiza a carga cognitiva, tornando informações relevantes sempre visíveis:

**Breadcrumbs em todas as telas:** "Configurações > Pré análise", "Configurações > Definição de Limites", "Solicitantes > Solicitações de crédito" — o caminho de navegação é sempre exibido acima do título da página, eliminando a necessidade de o usuário memorizar sua localização no sistema.

**Labels visíveis nos sliders:** Os valores percentuais selecionados são exibidos diretamente na tela (ex.: "30%" e "60%" abaixo dos handles do slider de Taxa de uso), sem necessidade de hover ou interação adicional para ver o valor atual.

**KPIs sempre presentes no contexto:** Na tela pós-algoritmo, os quatro KPIs (Total analisadas, Limite total sugerido, Taxa de aprovação, Score médio) ficam fixos no topo da lista, permitindo que o usuário compare qualquer resultado individual com o consolidado sem precisar alternar de tela.

**Tabela de multiplicadores de alavancagem visível:** Em vez de esconder os multiplicadores por faixa de PD em um modal, a tabela é exibida diretamente na tela de Pré análise com faixas, multiplicadores e interpretações (Mínimo, Baixo, Moderado, Alto, Muito alto) — o analista não precisa memorizar a lógica do modelo.

**Identidade visual por inicial do nome:** Os avatares circulares com iniciais dos solicitantes (MA, CP, JL, RC, FR) substituem fotos sem prejudicar o reconhecimento rápido ao longo da lista.

---

### 6.7 Heurística 7 — Flexibilidade e Eficiência

O sistema oferece atalhos e opções de personalização que aumentam a eficiência para usuários experientes:

**Ordenação multidimensional:** O seletor "Ordenar por" permite reordenar a lista de solicitações por Limite sugerido ou Score (maior/menor), adaptando a visualização ao momento da análise — priorizar volume ou qualidade do crédito.

**Filtros combinados:** Os três filtros (Faixa de score, Faixa de valor, Período) podem ser usados simultaneamente, permitindo segmentações complexas como "clientes com score Excelente, limite entre R$ 20K e R$ 50K, nos últimos 30 dias" em uma única consulta.

**Badges de status como atalho visual:** As classificações coloridas (Integral, Acima do solicitado, 60% do pedido) permitem que o analista escaneie a lista sem ler cada valor individualmente, identificando padrões em segundos.

**Exportação direta nas Estatísticas:** O botão "Exportar relatório" na tela de Estatísticas permite gerar o documento consolidado sem navegar por menus adicionais, tornando o encerramento do ciclo analítico mais ágil.

**Acesso rápido à reconfiguração:** O botão "Reanalisar" na tela pós-algoritmo permite iniciar uma nova simulação sem voltar ao menu principal, suportando ciclos iterativos de ajuste-simulação-avaliação.

**Navegação direta via menu lateral:** As três seções principais (Homepage/Solicitações, Estatísticas, Configurações) são acessíveis a qualquer momento pelo menu lateral, sem necessidade de seguir um fluxo obrigatório.

---

### 6.8 Heurística 8 — Estética e Design Minimalista

O protótipo mantém hierarquia visual clara e ausência de elementos que competiriam com as informações críticas de negócio:

**Hierarquia tipográfica bem definida:** Títulos de página em peso bold grande (ex.: "Parâmetros da análise", "Solicitações de Crédito", "Estatísticas"), subtítulos de seção em peso médio, e conteúdo em peso regular criam escaneabilidade imediata sem necessidade de ícones decorativos.

**Espaço em branco generoso:** As telas de Configurações e Estatísticas utilizam espaçamento amplo entre cards e seções, evitando densidade visual que dificultaria a leitura de parâmetros técnicos.

**Paleta reduzida e funcional:** Apenas três cores principais são usadas com intenção semântica (azul escuro para navegação/estrutura, laranja para ações primárias/alertas, verde para resultados positivos), sem gradientes ou elementos decorativos que distraiam da informação.

**Cards simples e sem sobrecarga:** Cada card de KPI exibe apenas rótulo, valor e comparativo — sem ícones redundantes, sombras excessivas ou bordas decorativas. O conteúdo é o protagonista.

**Menu lateral compacto:** A navegação lateral usa apenas ícones + rótulo de texto, sem badges numéricos desnecessários, expansores ou subitens que poluiriam a interface.

**Ausência de publicidade ou ruído:** Nenhum elemento promocional, tutorial intrusivo ou notificação não-solicitada aparece nas telas, mantendo o foco total no fluxo de trabalho analítico.

---

### 6.9 Heurística 9 — Ajudar Usuários a Reconhecer e Recuperar Erros

O protótipo implementa mecanismos para comunicar situações de atenção e permitir correção:

**Indicadores de alerta nas safras:** Na tela de Estatísticas, a safra M2 exibe o badge "Utilização" em laranja (em vez de "Aprovado" em verde), comunicando que o resultado está fora do esperado e requer atenção — sem bloquear o fluxo, mas sinalizando a necessidade de revisão.

**Variações negativas destacadas em cor:** Na comparação com o período anterior, variações negativas (ex.: "↓ 7,2%" na inadimplência do período anterior) são exibidas em vermelho/laranja, enquanto positivas usam verde com seta para cima, tornando imediata a identificação de deterioração de indicadores.

**Multiplicadores de alavancagem com codificação semântica:** Na tabela de Multiplicadores da tela de Pré análise, os valores de risco Alto (0,60) e Muito alto (0,30) são exibidos em laranja/vermelho, enquanto Mínimo (1,70) e Baixo (1,40) aparecem em azul/verde — ajudando o usuário a reconhecer quando está configurando o modelo em faixas de risco elevado.

**"Restaurar definições padrão" como saída de emergência:** Se o usuário perceber que as configurações estão incorretas após múltiplos ajustes, o botão de restauração em todas as abas oferece um caminho claro de recuperação sem necessidade de lembrar os valores originais.

**Badges de resultado individual:** Na lista de solicitações, o badge "60% do pedido" (em amarelo) sinaliza casos onde o limite sugerido é inferior ao solicitado, permitindo que o analista identifique e revise esses casos antes de comunicar a decisão ao cliente.

---

### 6.10 Heurística 10 — Ajuda e Documentação

O protótipo integra recursos de orientação contextual sem sobrecarregar a interface:

**Ícone de ajuda (?) contextual:** Na tela de Configurações (Pré análise, Definição de limites e Pós análise), um ícone de interrogação "?" aparece ao lado da descrição principal da seção, oferecendo acesso a documentação técnica complementar sem ocupar espaço permanente na interface.

**Subtítulos descritivos por parâmetro:** Cada card de configuração inclui uma linha explicativa abaixo do título (ex.: "O limite máximo define quanto um único cliente pode receber em sua oferta de crédito"; "A discretização padroniza os valores de limites para múltiplos de 50, facilitando processamentos e análises"), funcionando como documentação inline que reduz a necessidade de consultar manuais externos.

**Placeholders orientativos nos campos de busca:** O campo de busca na lista de solicitações exibe "Nome ou CPF do solicitante" como placeholder, indicando explicitamente os critérios de busca aceitos sem necessidade de instrução adicional.

**Nota de rodapé nas Estatísticas:** A tela de Estatísticas inclui uma nota explicativa ao final da tabela de safras: "* Clientes sem histórico, limite zero, abaixo da política interna ou em recuperação judicial foram excluídos da análise. Resultados baseados nos dados disponíveis na última execução do algoritmo." — documentação que previne interpretações equivocadas dos dados consolidados.

**Interpretações textuais dos multiplicadores:** A coluna "Interpretação" na tabela de Multiplicadores de alavancagem (Mínimo, Baixo, Moderado, Alto, Muito alto) traduz valores numéricos em classificações semânticas, funcionando como legenda integrada que dispensa consulta a documentos externos.

---

## 7. Conclusão Geral

Este artefato de protótipo de front-end representa uma solução integrada e bem-estruturada para o sistema de definição de limites pré-aprovados para cartões de crédito do Banco Pan. Ao longo de seu desenvolvimento, o protótipo foi concebido considerando os principais desafios de usabilidade, governança e rastreabilidade que caracterizam o domínio bancário.

### 7.1 Síntese do Protótipo

O protótipo apresentado neste documento compreende três interfaces principais — Lista de Solicitações de Crédito, Dashboard de Indicadores e Tela de Parâmetros — organizadas em torno de dois fluxos de trabalho essenciais:

1. **Fluxo de Governança (US01):** A cientista de dados (Ana Júlia) define os parâmetros editáveis e suas faixas de operação segura, garantindo a integridade estatística do modelo de otimização.

2. **Fluxo de Análise Operacional (US03, US04):** O analista de crédito (Ygor Schneider) executa simulações, consulta recomendações individualizadas e avalia indicadores consolidados da carteira para validar aderência às metas institucionais.

A separação clara de responsabilidades entre persona técnica (Ciência de Dados) e persona operacional (Análise de Crédito) reflete as melhores práticas de segurança em ambientes regulados, ao mesmo tempo em que oferece autonomia e agilidade no processo de tomada de decisão de crédito.

### 7.2 Conclusão

Este artefato consolida meses de entendimento de negócio, análise de UX e modelagem matemática em uma representação visual e interativa coesa. O protótipo serviu como ponte entre o conhecimento técnico (modelo de otimização, restrições de dados) e as necessidades operacionais (autonomia, transparência, rastreabilidade), facilitando a comunicação entre personas distintas e a validação de requisitos antes do investimento em desenvolvimento.

A implementação desta solução, seguindo este protótipo como guia, promete entregar um sistema que não apenas otimiza o processo de definição de limites de crédito, mas também reforça a governança técnica e operacional dentro da instituição, criando valor duradouro para o Banco Pan.
