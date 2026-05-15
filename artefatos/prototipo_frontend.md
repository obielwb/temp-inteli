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

<!-- Texto curto sobre o papel dos wireframes nesta fase: estruturar a arquitetura de informação e os principais elementos de cada tela antes de aplicar a identidade visual. -->

### 2.2 Wireframe — Tela de Lista de Solicitações

<!-- Imagem do wireframe + descrição dos elementos: sidebar, filtros, lista de cards, botão de rodar algoritmo. -->

### 2.3 Wireframe — Tela de Dashboard de Indicadores

<!-- Imagem do wireframe + descrição dos elementos: KPIs principais, gráficos de comparação, indicadores consolidados da carteira. -->

### 2.4 Wireframe — Tela de Parâmetros do Algoritmo

![Tela 1.x - Parâmetros (wireframe)](/assets/prototipo/Desktop%20-%202%20(1).svg)

![Tela 1.x - Parâmetros (wireframe)](/assets/prototipo/Desktop%20-%203%20(1).svg)

![Tela 1.x - Parâmetros (wireframe)](/assets/prototipo/Desktop%20-%204%20(1).svg)

Descrição geral: a Tela de Parâmetros organiza os controles que permitem ao analista configurar cenários de simulação. Seu foco é expor somente os parâmetros autorizados, apresentar faixas técnicas claras e oferecer feedback imediato sobre impactos e validações.

Elementos do wireframe:

- Header com breadcrumb e seleção de cenário (`Cenário Atual`, `Cenário Base`, `Novo Cenário`).
- Painel resumo do cenário (amostra, data, responsável pela simulação).
- Formulário agrupado por categorias: Econômicos, Regras de Negócio e Risco. Cada campo mostra label, unidade, valor atual, faixa mínima/máxima e tooltip explicativo.
- Indicadores de governança (badge com versão do template, nome da pessoa que aprovou as faixas, botão `Restaurar Padrões`).
- Área de validação inline com mensagens e badges de severidade (info/aviso/erro) quando uma combinação de parâmetros é potencialmente problemática.
- Ações: `Salvar como Rascunho`, `Salvar e Aplicar (Simular)` e `Salvar como Template`.

Comportamentos esperados:

- Somente parâmetros aprovados pela Ciência de Dados aparecem editáveis; parâmetros sensíveis aparecem em `readonly` com justificativa técnica.
- Alterações exibem um preview rápido (mini-cálculo amostral) que estima impacto em KPIs principais antes de submeter a simulação.
- Submissões exigem comentário curto e registram autor e timestamp para rastreabilidade.

Por que importa: este wireframe formaliza a governança de inputs (US01) e prepara a experiência para que o analista execute simulações confiáveis sem comprometer a integridade do modelo.

### 2.5 Evolução do wireframe ao protótipo

<!-- Comentar o que mudou do wireframe para o hi-fi: adição da identidade visual do Pan, refinamento de hierarquia, inclusão dos estados antes/depois do algoritmo. -->

---

## 3. Identidade visual e padrões de design

### 3.1 Paleta de cores

<!-- Cores principais usadas (azul-marinho Pan, laranja Pan, neutros) e justificativa de uso. -->

### 3.2 Tipografia

<!-- Família tipográfica, hierarquia (títulos, corpo, labels). -->

fonte: inter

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

A Tela 3 corresponde ao protótipo interativo da área de parâmetros do algoritmo. Ela representa a etapa em que o analista deixa de apenas visualizar uma estrutura de configuração e passa a interagir com campos, seleções e feedbacks que preparam a simulação.

O objetivo dessa tela é permitir que o analista configure os parâmetros autorizados para rodar cenários de forma segura, enquanto a equipe de Ciência de Dados mantém o controle sobre o que pode ou não ser editado. Nesse fluxo, a interface precisa comunicar claramente o contexto da simulação, os limites válidos e o efeito esperado das alterações antes da execução.

O protótipo da tela foi pensado principalmente para atender à US01 e à US05: a primeira define os inputs permitidos ao analista, e a segunda garante que cada execução fique registrada com os parâmetros usados e o contexto da simulação.

#### 4.4.2 Pré análise

![Configurações - pré análise](/assets/prototipo/Configura%C3%A7%C3%B5es%20-%20pr%C3%A9%20an%C3%A1lise.png)

Nesta etapa, a interface mostra o estado inicial da configuração, antes de qualquer ajuste dos parâmetros. O analista visualiza os campos disponíveis, os valores padrão e a estrutura geral da tela, de modo a compreender rapidamente quais variáveis podem ser manipuladas.

A pré-análise também serve para contextualizar a simulação: o usuário identifica o cenário em uso, entende o que está sendo configurado e consegue comparar o estado atual com as mudanças que pretende aplicar.

#### 4.4.3 Definição de limites

![Configurações - definição de limite](/assets/prototipo/Configura%C3%A7%C3%B5es%20-%20defini%C3%A7%C3%A3o%20de%20limite.png)

Na fase de definição de limites, o analista ajusta os campos autorizados dentro das faixas permitidas pela equipe técnica. A interface destaca os valores alterados e apresenta sinais visuais de validação para evitar combinações incoerentes ou fora de regra.

Esse estado é importante porque traduz a relação entre liberdade de configuração e governança: o analista pode explorar cenários, mas sempre dentro dos limites previamente definidos pela Ciência de Dados. Esses parâmetros afetam diretamente os limites do modelo em conjunto com os parâmetros definidos na pré-análise, por isso a interface precisa deixar claro como cada ajuste impacta o resultado final da simulação.

#### 4.4.4 Pós processamento

![Configurações - pós análise](/assets/prototipo/Configura%C3%A7%C3%B5es%20-%20p%C3%B3s%20an%C3%A1lise%20(1).png)

Após a execução, o protótipo mostra o resultado processado com os parâmetros aplicados. Esse estado permite verificar se a alteração foi aceita, como ela impactou a simulação e quais informações precisam ser registradas para rastreabilidade.

O pós-processamento fecha o ciclo da interação, conectando a configuração feita pelo analista à resposta gerada pela aplicação e reforçando a transparência do sistema.

#### 4.4.5 Elementos principais da tela

O conjunto de imagens mostra o estado visual do protótipo em três momentos: pré-análise, definição de limite e pós-análise. Essa sequência ajuda a demonstrar a continuidade da experiência, desde a configuração inicial até o resultado da simulação aplicada.

Os elementos principais do protótipo são:

- **Seleção de cenário** para iniciar uma nova configuração ou retomar um rascunho existente.
- **Campos editáveis por categoria**, organizados em blocos para variáveis econômicas, regras de negócio e risco.
- **Validação inline**, com indicação visual de faixa permitida, unidade e status do campo enquanto o analista altera os valores.
- **Resumo de impacto**, para antecipar o efeito esperado das mudanças antes da execução da simulação.
- **Ações do fluxo**, incluindo salvar rascunho, aplicar parâmetros e restaurar padrões.
- **Mensagens de alerta e justificativa**, usadas quando a combinação de parâmetros exige atenção extra ou revisão técnica.

Esse arranjo visual deixa o fluxo mais previsível para o analista e mais controlado para a equipe técnica, sem perder a fluidez da interação.

#### 4.4.6 Restrições aplicadas (alinhamento com US01)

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