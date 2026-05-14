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

<!-- Imagem do wireframe + descrição dos elementos: sidebar, filtros, lista de cards, botão de rodar algoritmo. -->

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

<!-- Função da tela no fluxo geral da aplicação. -->

#### 4.2.2 Estado antes da execução do algoritmo

<!-- Imagem + descrição: KPIs de pendência, botão CTA laranja "Rodar Algoritmo", coluna "Limite sugerido" com placeholder "Aguardando análise". -->

#### 4.2.3 Estado depois da execução do algoritmo

<!-- Imagem + descrição: KPIs de resultado, botão "Reanalisar" discreto, coluna "Limite sugerido" preenchida com badge semântico (Integral / X% do pedido / Acima / Negado). -->

#### 4.2.4 Elementos principais da tela

<!-- Sidebar, header com breadcrumb, faixa de KPIs, card de filtros, lista de cards de solicitação, ordenação. -->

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