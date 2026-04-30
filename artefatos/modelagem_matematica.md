# Modelagem Matemática

Este documento apresenta a modelagem matemática definida pelo grupo para o problema de otimização combinatória para a definição de limites pré-aprovados de cartão de crédito ótimos, levando me consideração o retorno financeiro ao banco, o risco de inadimplência possível e atual da carteira, a capacidade de pagamento do cliente e a propensão de utilização do cartão. Nesse sentido, a solução tenta encontrar os melhores limites para cada cliente que representem a melhor rentabilidade para a instituição financeira sem representar grandes riscos, mas que ainda sejam compatíveis e desejáveis ao cliente.

## Sumário

## 1. Estrutura da modelagem

### 1.1 Contexto do problema

Ao fazer um pedido de solicitação de crédito, o cliente passa por uma análise de crédito para determinar se ele é elegível ao produto e qual será o limite pré-aprovado ideal. Dados como sua capacidade de pagamento, renda, utilização de outros produtos do banco e se deixou de pagar alguma parcela são considerados para a decisão final sobre o limite a ser ofertado para ele. Esses dados podem ser intrabanco, quando dizem respeito ao relacionamento do cliente com uma instituição financeira específica, ou externos, quando estão públicos e acessíveis em bureaus de crédito, por exemplo.

Atualmente, a definição de scores, entendimento do risco de cada cliente e a definição de seu limite ofertado são tarefas estruturadas como problemas não lineares, o que aumenta a complexidade e diminui a velocidade de resposta das soluções já existentes. O principal objetivo do modelo matemático a ser apresentado é tratar das variáveis já citadas em um problema linear, dando respostas próximas à otimalidade de forma mais rápida e afim de auxiliar na tomada de decisão do banco.

### 1.2 Dados disponíveis

Foram disponibilizados 3 arquivos com dados de clientes elegíveis ou não ao produto de crédito em três meses: M1, M2 e M3. Além dos dados, também foram extraídos outros das conversas com o banco parceiro, como taxa de uso do cartão entre 70%-80% e taxa de interchange de 1,75%. Nos datasets em questão, as principais variáveis disponíveis são:

**Risco**

* `pd_produto`
* `score_interno`
* `score_credito_cross`
* `score_generico_1`
* `score_generico_2`

**Capacidade financeira**

* `capacidade_pagamento`
* `delta_capacidade_pagamento`
* `renda_estimada`

**Conversão / uso**

* `score_propensao_contrato`
* `flag_contrato`
* `flag_ativacao`

**Histórico de concessão**

* `limite_ofertado`

**Inadimplência observada**

* `over30mob3`

**Elegibilidade**

* `flag_filtros`

---

### 1.3 Análise exploratória e entendimento dos dados

#### 1.3.1 Entendimento das principais variáveis

**`pd_produto`**

Representa a probabilidade de inadimplência do cliente no produto de crédito.

A variável já está normalizada no intervalo:

$$0 \leq PD \leq 1$$

sendo:

* valores menores → menor risco
* valores maiores → maior risco

Como já representa probabilidade de default, optou-se por utilizar diretamente essa variável no modelo, sem necessidade de transformação adicional.

**`score_interno`**

Representa o score proprietário do banco para risco no cartão. Logo, é um score mais específico e detalhado do que os scores genéricos.

Portanto, o score_interno será usado como variável auxiliar de segmentação, enquanto pd_produto será a principal variável de risco.

**`score_generico_1` e `score_generico_2`**

Representam o score genérico de bureaus de crédito.

**`score_credito_cross`**

Score de risco geral do cliente no banco, considerando múltiplos produtos. Não é específico para cartão e será usado apenas como variável complementar.

**`score_propensao_contrato`**

Representa a propensão do cliente contratar o produto, ou seja, a probabilidade de conversão comercial. É um score bancário geral e não exclusivamente do cartão.

Foi validado que deve ser usado como proxy de utilização esperada na ausência de uma variável direta de uso futuro.

**`over30mob3`**

Indica atraso superior a 30 dias nas 3 primeiras parcelas. Essa variável só faz sentido para clientes que contrataram (`flag_contrato = 1`) e ativaram (`flag_ativacao = 1`).

**`flag_filtros`**

Indica se o cliente foi aprovado nos filtros de elegibilidade.

**`capacidade_pagamento`**

Indica o quanto o cliente pode pagar por mês. Já considera outros possíveis gastos com outros produtos de crédito.

**`delta_capacidade_pagamento`**

Indica a variação da capacidade de pagamento do cliente em relação ao mês anterior.

**`renda_estimada`**

Indica a renda estimada do cliente.

**`flag_contrato`**

Indica se o cliente contratou o produto.

**`flag_ativacao`**

Indica se o cliente ativou o produto.

**`limite_ofertado`**

Indica o limite ofertado ao cliente.

#### 1.3.2 Análise exploratória dos dados

A etapa de análise exploratória teve como objetivo compreender o comportamento da carteira atual, validar as variáveis disponíveis e fundamentar tecnicamente as escolhas realizadas na formulação do modelo de otimização.

Mais do que uma análise descritiva, esta etapa foi essencial para responder três perguntas centrais do problema:

* quais variáveis melhor representam risco de inadimplência;
* quais restrições precisam ser preservadas para manter a saúde da carteira;
* como estruturar limites de crédito coerentes com capacidade de pagamento e perfil de risco.

As análises foram realizadas de forma consolidada considerando as três safras disponibilizadas (M1, M2 e M3), garantindo maior robustez estatística e reduzindo efeitos pontuais de uma única janela temporal.

Além disso, para qualquer análise envolvendo inadimplência observada (`over30mob3`), foram considerados apenas clientes que efetivamente:

* contrataram o produto (`flag_contrato = 1`)
* ativaram o cartão (`flag_ativacao = 1`)

pois somente nesses casos a variável de atraso possui significado econômico.

---

**1.3.2.1 Baseline da Carteira Atual**

A primeira análise consistiu em identificar o comportamento atual da carteira aprovada pelo banco, que servirá como referência para a construção das restrições do modelo.

Foram calculadas duas métricas principais:

**Inadimplência Física**

Representa o percentual de clientes que apresentaram atraso superior a 30 dias nas três primeiras parcelas:

$$\text{Inadimplência Física} = \frac{\sum over30mob3}{N}$$

onde:

* `over30mob3 = 1` indica inadimplência
* (N) representa o total de clientes válidos

O resultado consolidado foi:

$$7,51\%$$

---

**Inadimplência Financeira**

Representa o percentual financeiro exposto ao risco, ponderado pelo limite historicamente concedido:

$$\text{Inadimplência Financeira} = \frac{\sum(over30mob3 \times limite_ofertado)}{\sum limite_ofertado}$$

resultado consolidado:

$$5,53\%$$

---

Esses dois valores são particularmente importantes porque representam a performance atual da política de crédito do banco.

Como o objetivo do projeto não é aumentar risco da carteira, mas sim melhorar a eficiência da concessão de limites, optou-se por utilizar esses percentuais como restrições obrigatórias do modelo:

* a nova carteira não poderá apresentar inadimplência física superior a 7,51%
* a nova carteira não poderá apresentar inadimplência financeira superior a 5,53%

Essa análise foi a principal base para a formulação das restrições de risco.

---

**1.3.2.2 Relação entre PD e Inadimplência Observada**

A variável `pd_produto` representa a Probability of Default (PD), ou seja, a probabilidade estimada de inadimplência no produto cartão de crédito.

Como o parceiro informou que essa variável já representa diretamente a probabilidade de default no produto, foi necessário validar empiricamente se ela possuía aderência ao comportamento real observado na base.

Para isso, os clientes foram segmentados em faixas de PD (decis), e analisou-se:

* inadimplência observada (`over30mob3`)
* limite médio historicamente concedido

Os resultados mostraram comportamento consistente:

* clientes com menor PD apresentaram menor inadimplência real
* clientes com maior PD apresentaram maior incidência de default
* clientes menos arriscados receberam limites significativamente maiores

Por exemplo:

* faixas de menor PD apresentaram inadimplência próxima de 3%
* faixas de maior PD apresentaram inadimplência superior a 10%

Além disso:

* clientes de menor risco receberam limites médios próximos de R$ 1.800
* clientes de maior risco receberam limites próximos de R$ 400

Esse comportamento confirma que `pd_produto` é uma variável robusta e aderente ao risco real e justifica sua utilização direta como principal variável de risco do modelo, sem necessidade de transformação adicional.

Essa análise também fundamenta a criação de faixas de multiplicadores por risco.

---

**1.3.2.3 Score Interno e Qualidade de Crédito**

Além da PD, a base disponibiliza o `score_interno`, que representa o score proprietário do banco para avaliação de risco no cartão de crédito.

Segundo o parceiro, esse score é superior aos scores genéricos de mercado para análise do produto e deve ser tratado como principal score auxiliar.

A análise consistiu em segmentar clientes por faixas de score interno e observar:

* inadimplência real (`over30mob3`)
* limite historicamente concedido

O comportamento encontrado foi altamente consistente:

* scores mais altos apresentaram menor inadimplência
* scores mais altos receberam limites maiores

Exemplo observado:

* faixas inferiores de score apresentaram inadimplência próxima de 9%
* faixas superiores apresentaram inadimplência próxima de 4%

Além disso:

* clientes com melhores scores receberam limites até quatro vezes maiores

Essa evidência reforça que o score maior representa melhor qualidade de crédito e confirma o uso do `score_interno` como variável complementar importante para segmentação de clientes, ainda que a variável principal de risco permaneça sendo a PD.

---

**1.3.2.4 Capacidade de Pagamento e Alavancagem**

Uma das exigências explícitas do parceiro foi que o modelo respeitasse a capacidade de pagamento do cliente, evitando superalavancagem financeira.

Para isso, analisou-se a relação entre:

* `capacidade_pagamento`
* risco (`pd_produto`)
* inadimplência observada
* limite historicamente concedido

Os clientes foram agrupados por faixas de capacidade e observou-se:

* quanto maior a capacidade de pagamento, menor a PD média
* quanto maior a capacidade, menor a inadimplência observada
* maiores capacidades estavam associadas a limites mais elevados

Por exemplo:

clientes com baixa capacidade apresentaram:

* PD média acima de 35%
* inadimplência próxima de 10%
* limite médio inferior a R$ 400

enquanto clientes com maior capacidade apresentaram:

* PD próxima de 26%
* inadimplência próxima de 6%
* limite médio superior a R$ 1.800

Esse comportamento reforça que a capacidade de pagamento é uma restrição estrutural do problema e justifica a inclusão da restrição:

$$L_i \leq M_i \times CapacidadePagamento_i$$

onde (M_i) representa o multiplicador de alavancagem permitido para cada faixa de risco.

Essa análise foi fundamental para a construção da tabela de multiplicadores.

---

**1.3.2.5 Distribuição da PD e Segmentação de Risco**

Como o banco não disponibilizou diretamente uma tabela ótima de multiplicadores por cliente, tornou-se necessário construir uma estrutura paramétrica inicial.

Para isso, foi analisada a distribuição da variável `pd_produto`.

Resumo estatístico observado:

* média: 0,321
* mediana: 0,336
* desvio padrão: 0,089

Percentis principais:

* P10 = 0,190
* P25 = 0,260
* P50 = 0,336
* P75 = 0,394
* P90 = 0,424

Esses resultados mostram uma distribuição relativamente concentrada, com cauda superior relevante para clientes de maior risco.

Essa análise permite definir faixas operacionais de risco para a política de crédito, por exemplo:

* baixo risco
* risco moderado
* risco elevado
* risco crítico

e associar a cada faixa um multiplicador máximo de alavancagem.

Exemplo conceitual:

| Faixa de PD      | Multiplicador |
| ---------------- | ------------: |
| baixa PD         |           1,7 |
| PD intermediária |           1,0 |
| alta PD          |           0,4 |

Essa abordagem evita decisões puramente arbitrárias e permite posterior calibração com o próprio modelo de otimização.

---

**1.3.2.6 Comparação entre Scores Internos e Scores Externos**

Além do `score_interno`, a base contém:

* `score_generico_1`
* `score_generico_2`
* `score_credito_cross`

Esses scores representam bureaus externos ou interno entre produtos, além do risco consolidado de relacionamento bancário.

Foi realizada uma análise comparando essas variáveis com a PD observada.

O comportamento encontrado mostrou que:

* à medida que a PD aumenta, os scores externos diminuem
* o mesmo ocorre com o score cross
* o score interno apresenta a relação mais consistente com inadimplência real

Isso reforça o entendimento fornecido pelo parceiro: o score interno e a PD devem liderar a tomada de decisão enquanto scores externos devem atuar como variáveis complementares e não como drivers principais da política de concessão.

Essa conclusão reduz ruído na modelagem e melhora a aderência ao processo real de crédito do banco.

---

A análise exploratória confirmou que:

* a PD é a melhor variável de risco do problema
* o score interno possui forte aderência ao comportamento observado
* a capacidade de pagamento precisa atuar como restrição obrigatória
* a carteira atual possui baseline de inadimplência que deve ser preservado
* a construção de multiplicadores por faixa de risco é tecnicamente justificável

Esses resultados sustentam diretamente a formulação matemática proposta e garantem que o modelo de otimização seja aderente tanto aos dados históricos quanto à lógica operacional do parceiro de negócio.

### 1.4 Objetivo da modelagem

O objetivo central do modelo de otimização é maximizar a rentabilidade esperada da carteira, respeitando as restrições operacionais e de risco definidas pelo parceiro, mantendo o índice de inadimplência em níveis compatíveis com a política atual e considerando a capacidade de pagamento de cada cliente.

---

## 2. Formulação Matemática Formal

O problema é formulado como um modelo de otimização com variável contínua, com o objetivo de definir, para cada cliente elegível, o limite pré-aprovado ideal de forma a:

* maximizar a rentabilidade esperada;
* preservar o baseline atual de inadimplência;
* respeitar a capacidade de pagamento;
* aplicar políticas de crédito por faixa de risco;
* manter a formulação operacional e linear.

### 2.1 Conjuntos e Índices

Define-se o conjunto de clientes elegíveis:

$$i \in C$$

onde:

* $C$ representa o conjunto de clientes elegíveis para análise de crédito
* $i$ é o índice do cliente

Define-se também o conjunto de faixas de risco:

$$g \in G$$

onde:

* $G$ representa o conjunto de faixas de risco definidas por clusters de PD
* $g$ é o índice da faixa de risco

Cada cliente $i$ é associado a uma faixa $g(i) \in G$, usada para aplicação dos multiplicadores de alavancagem.

### 2.2 Parâmetros do Modelo

Nesta formulação, os dados de entrada são separados das variáveis de decisão. Os parâmetros abaixo são considerados conhecidos antes da otimização.

#### Parâmetros por cliente

| Parâmetro | Descrição | Tipo |
| --- | --- | --- |
| $PD_i$ | probabilidade de inadimplência | entrada |
| $CP_i$ | capacidade de pagamento | entrada |
| $S_i$ | score de propensão de contratação bruto | entrada |
| $U_i$ | taxa esperada de uso | entrada |
| $M_{g(i)}$ | multiplicador máximo permitido para a faixa de risco | entrada |

#### Parâmetros globais

| Parâmetro | Valor | Descrição |
| --- | ---: | --- |
| $INT$ | 1,75% | taxa de interchange |
| $LGD$ | 60% | loss given default adotado |
| $L_{min}$ | R$ 200 | limite mínimo operacional |
| $L_{max}$ | R$ 25.000 | limite máximo operacional |
| $B_{fis}$ | 7,51% | baseline de inadimplência física |
| $B_{fin}$ | 5,53% | baseline de inadimplência financeira |

#### Detalhamento dos principais parâmetros

**Interchange ($INT$)**

Representa a remuneração do banco emissor sempre que o cliente utiliza o cartão em compras. Foi adotado o valor de 1,75%, conforme validado com o parceiro.

$$INT = 1,75\%$$

**Taxa de uso ($U_i$)**

Nem todo limite concedido é efetivamente utilizado. A taxa de uso representa a parcela esperada do limite que será consumida pelo cliente. A premissa validada para o projeto foi de aproximadamente 70% a 80%.

$$U_i \approx 70\% \text{ a } 80\%$$

**LGD ($LGD$)**

LGD significa Loss Given Default, isto é, o percentual efetivamente perdido quando ocorre inadimplência. Foi adotado o valor de 60% por representar uma premissa conservadora e coerente com operações de cartão de crédito sem garantia forte.

$$LGD = 60\%$$

Foi adotado LGD de 60% para o cálculo da perda esperada, considerando que o produto analisado (cartão de crédito para pessoa física) possui baixa garantia real, porém permite recuperação parcial via renegociação, cobrança e acordos posteriores.

Relatórios públicos do Banco PAN indicam que as garantias são acessórias e não o principal fator de concessão, além da utilização da metodologia IFRS 9 para cálculo de perdas esperadas, baseada em PD, EAD e LGD.

Dessa forma, foi considerada uma faixa defensável entre 50% e 70%, sendo 60% uma premissa conservadora e tecnicamente justificável para o modelo proposto.

**EAD ($EAD_i$)**

Antes da função objetivo, define-se a exposição esperada ao default como:

$$EAD_i = L_i \cdot U_i$$

onde:

* $EAD_i$ é a exposição efetiva do cliente $i$;
* $L_i$ é o limite concedido;
* $U_i$ é a taxa esperada de uso.

### 2.3 Pré-processamento e Normalização

O pré-processamento é necessário para separar variáveis que alimentam o modelo de variáveis que são usadas apenas em análise exploratória ou calibração de regras.

* $pd\_produto$ já representa uma probabilidade no intervalo $[0,1]$, portanto não requer normalização adicional.
* Os scores $score\_interno$, $score\_generico\_1$, $score\_generico\_2$ e $score\_credito\_cross$ são utilizados apenas para segmentação, validação e construção das regras de política de crédito.
* A variável $score\_propensao\_contrato$ é transformada em um proxy de priorização comercial por normalização Min-Max:

$$P_i = \frac{S_i - S_{min}}{S_{max} - S_{min}}$$

com:

$$0 \leq P_i \leq 1$$

onde:

* $P_i$ representa a propensão comercial normalizada do cliente $i$
* $S_{min}$ e $S_{max}$ são, respectivamente, o menor e o maior valor observados na base

Esse parâmetro $P_i$ é usado como peso auxiliar na priorização comercial do modelo.

### 2.4 Variáveis de Decisão

#### 2.4.1 Variável contínua de limite

$$L_i \in [0, L_{max}]$$

onde:

* $L_i$ representa o limite concedido ao cliente $i$

Para garantir consistência entre aprovação e limite, aplica-se o vínculo:

$$L_i \leq L_{max} \cdot X_i$$

$$L_i \geq L_{min} \cdot X_i$$

Esse vínculo garante que, se o cliente não for aprovado, então seu limite será nulo; e, se for aprovado, o limite respeitará o mínimo operacional.

### 2.5 Função Objetivo

A rentabilidade esperada por cliente é definida como a receita de interchange menos a perda esperada. Com a inclusão do peso de priorização comercial, a função objetivo fica:

$$\max Z = \sum_{i \in C} P_i \cdot L_i \cdot U_i \cdot INT - (LGD \cdot PD_i \cdot EAD)$$

onde:

* $P_i$ é a propensão comercial de contratação do produto, já normalizada;
* $L_i$ é o limite concedido;
* $U_i$ é a taxa esperada de uso;
* $INT$ é a taxa de interchange;
* $LGD$ é a perda dada inadimplência;
* $PD_i$ é a probabilidade de inadimplência;
* $EAD_i$ é a exposição esperada à inadimplência.


### 2.6 Restrições

#### 2.6.1 Restrições operacionais de limite

$$L_i \leq L_{max} \cdot X_i$$

$$L_i \geq L_{min} \cdot X_i$$

Essas restrições garantem coerência entre aprovação e limite concedido.

#### 2.6.2 Restrição de capacidade de pagamento

$$L_i \leq M_{g(i)} \cdot CP_i$$

onde $M_{g(i)}$ é o multiplicador da faixa de risco do cliente $i$.

#### 2.6.3 Restrição de monotonicidade de risco

Se um cliente possui PD maior, não pode receber alavancagem maior do que um cliente menos arriscado:

$$PD_a > PD_b \Rightarrow M_{g(a)} \leq M_{g(b)}$$

Essa regra formaliza a política de crédito por risco.

#### 2.6.4 Restrição de inadimplência física linearizada

A forma fracionária observada no relatório foi transformada em uma desigualdade linear equivalente:

$$\sum_{i \in C} PD_i \cdot X_i \leq B_{fis} \sum_{i \in C} X_i$$

ou, de forma expandida:

$$\sum_{i \in C} (PD_i - B_{fis}) \cdot X_i \leq 0$$

onde:

* $B_{fis} = 7,51\%$

Essa formulação evita divisão por soma de variáveis de decisão e mantém a linearidade.

#### 2.6.5 Restrição de inadimplência financeira linearizada

Como o limite já é nulo quando o cliente não é aprovado, a restrição financeira pode ser escrita de forma linear como:

$$\sum_{i \in C} PD_i \cdot L_i \leq B_{fin} \sum_{i \in C} L_i$$

ou, equivalentemente:

$$\sum_{i \in C} (PD_i - B_{fin}) \cdot L_i \leq 0$$

onde:

* $B_{fin} = 5,53\%$

### 2.7 Tabelas Paramétricas de Multiplicadores de Alavancagem

Como o banco não disponibilizou diretamente uma política ótima de concessão de limites por cliente, foi necessário propor estruturas paramétricas iniciais para controlar a relação entre risco e alavancagem financeira.

A lógica central é:

$$L_i \leq M_i \times CP_i$$

onde:

* $L_i$ = limite concedido ao cliente $i$
* $CP_i$ = capacidade de pagamento do cliente
* $M_i$ = multiplicador máximo permitido de alavancagem

O banco parceiro validou durante workshop com a turma que:

* clientes de melhor perfil podem atingir até **1,7x** da capacidade de pagamento
* clientes mais arriscados devem possuir multiplicadores progressivamente menores
* clientes de maior risco nunca podem possuir maior alavancagem que clientes menos arriscados

Como ainda não existe a solução ótima calibrada pelo modelo, foram estruturadas três propostas iniciais de tabelas paramétricas, que serão posteriormente testadas e ajustadas.

#### Opção 1 — Tabela Conservadora por Faixas Amplas de PD

Esta abordagem utiliza poucas faixas de risco e maior conservadorismo operacional. É a estrutura mais simples e de maior interpretabilidade para validação com stakeholders.

| Faixa de PD | Multiplicador ($M_i$) | Interpretação |
| --- | ---: | --- |
| $PD_i \leq 0,25$ | 1,70 | Baixo risco |
| $0,25 < PD_i \leq 0,35$ | 1,00 | Risco moderado |
| $PD_i > 0,35$ | 0,40 | Alto risco |

**Justificativa**

Essa proposta parte da distribuição observada da variável `pd_produto`, onde:

* percentil 25 ≈ 0,26
* mediana ≈ 0,34

Isso permite separar a carteira em:

* clientes premium
* clientes intermediários
* clientes sensíveis ao risco

#### Opção 2 — Tabela Gradual por Percentis de PD

Nesta abordagem, a alavancagem é distribuída de forma mais suave e progressiva, evitando saltos bruscos entre clientes com risco semelhante.

| Faixa de PD | Multiplicador ($M_i$) |
| --- | ---: |
| $PD_i \leq P10$ | 1,70 |
| $P10 < PD_i \leq P25$ | 1,50 |
| $P25 < PD_i \leq P50$ | 1,20 |
| $P50 < PD_i \leq P75$ | 0,90 |
| $P75 < PD_i \leq P90$ | 0,60 |
| $PD_i > P90$ | 0,40 |

Utilizando os percentis observados nos dados das 3 safras disponíveis:

* $P10 = 0,19$
* $P25 = 0,26$
* $P50 = 0,34$
* $P75 = 0,39$
* $P90 = 0,42$

**Justificativa**

Essa abordagem utiliza a própria distribuição estatística da carteira para calibrar os grupos.

As vantagens são:

* maior aderência aos dados históricos
* menor arbitrariedade
* melhor granularidade para otimização

#### Opção 3 — Tabela por Score Interno + PD

Esta proposta combina duas dimensões:

* risco probabilístico ($pd\_produto$)
* qualidade de crédito ($score\_interno$)

A ideia é evitar que clientes com boa PD momentânea, mas score estrutural ruim, recebam alavancagem excessiva.

| Condição | Multiplicador ($M_i$) |
| --- | ---: |
| Baixa PD + Alto Score | 1,70 |
| Baixa PD + Score Médio | 1,30 |
| Média PD + Alto Score | 1,10 |
| Média PD + Score Médio | 0,80 |
| Alta PD + Qualquer Score | 0,40 |

**Exemplo Operacional**

| PD | Score Interno | Multiplicador |
| --- | ---: | ---: |
| $\leq 0,25$ | $\geq 750$ | 1,70 |
| $\leq 0,25$ | $< 750$ | 1,30 |
| $0,25$–$0,35$ | $\geq 700$ | 1,10 |
| $0,25$–$0,35$ | $< 700$ | 0,80 |
| $> 0,35$ | qualquer | 0,40 |

**Justificativa**

A análise exploratória mostrou que:

* o score interno possui forte aderência à inadimplência observada
* scores maiores recebem limites historicamente superiores
* o parceiro validou que o score interno deve ser usado como principal score auxiliar

#### Comparação entre as três abordagens

| Critério | Opção 1 | Opção 2 | Opção 3 |
| --- | --- | --- | --- |
| Simplicidade | Alta | Média | Média |
| Robustez estatística | Média | Alta | Alta |
| Facilidade de defesa | Alta | Alta | Média |
| Aderência operacional | Média | Alta | Muito Alta |
| Complexidade de implementação | Baixa | Média | Alta |

#### Uso dos demais scores

Os scores $score\_interno$, $score\_generico\_1$, $score\_generico\_2$ e $score\_credito\_cross$ não entram diretamente na função objetivo. Eles são usados para validação da segmentação, construção das faixas de risco e calibragem das regras de crédito.

Além disso, o parâmetro $P_i$ continua atuando como fator de priorização comercial. Clientes com maior propensão normalizada têm maior peso na função objetivo, desde que respeitem as restrições de risco e capacidade.

### 2.8 Síntese da Formulação

O modelo final pode ser resumido por:

$$\max Z = \sum_{i \in C} P_i \cdot L_i \cdot U_i \cdot (INT - LGD \cdot PD_i)$$

sujeito a:

$$L_i \leq L_{max} \cdot X_i$$


$$L_i \geq L_{min} \cdot X_i$$


$$L_i \leq M_{g(i)} \cdot CP_i$$


$$\sum_{i \in C} (PD_i - B_{fis}) \cdot X_i \leq 0$$


$$\sum_{i \in C} (PD_i - B_{fin}) \cdot L_i \leq 0$$


$$X_i \in \{0,1\},\quad L_i \in [0, L_{max}]$$

## 3. Limitações da modelagem e análise dos efeitos de mudanças em parâmetros

O modelo apresenta limitações relevantes. A primeira diz respeito ao uso do score_propensao_contrato como proxy de utilização do limite: contratação e uso efetivo são comportamentos distintos, e essa aproximação introduz erro sistemático na estimativa de receita, podendo superestimar o retorno de clientes com alta propensão mas baixo engajamento real - levando o banco a ofertar limites maiores do que o comportamento histórico justificaria. A segunda limitação é a estaticidade dos parâmetros: PD, taxa de uso e interchange são tratados como fixos, ignorando que choques econômicos ou mudanças comportamentais podem alterar simultaneamente risco e receita esperada, tornando a política ótima calibrada em dados históricos inadequada para cenários futuros e potencialmente gerando decisões de concessão sistematicamente equivocadas.

Em relação à sensibilidade, variações na taxa de uso (U_i) afetam simultaneamente receita e perda esperada, criando efeitos assimétricos por perfil de risco. Para clientes de baixo risco, um aumento em U_i eleva a receita de interchange proporcionalmente mais do que a perda esperada, incentivando limites maiores. Para clientes de alto risco, o mesmo aumento amplifica a EAD e pressiona a restrição de inadimplência financeira - podendo forçar redução de limites mesmo antes de atingir o teto operacional. Do ponto de vista da tomada de decisão, isso significa que uma calibração incorreta de U_i pode levar o banco a aprovar uma carteira aparentemente rentável que, na prática, concentra risco acima do tolerado - recomendando-se análise de cenários com diferentes faixas de U_i antes de implementar a política comercialmente.

## 4. Conclusão

A modelagem matemática proposta impacta o projeto de forma direta ao transformar uma decisão de crédito baseada apenas em critérios qualitativos em uma estrutura analítica, replicável e auditável. Com isso, o projeto passa a contar com uma base formal para apoiar a definição de limites, a priorização de clientes e o controle de risco da carteira.

Do ponto de vista prático, essa formulação permite:

* padronizar a tomada de decisão entre clientes com perfis distintos;
* equilibrar rentabilidade e risco de forma mensurável;
* incorporar regras de política de crédito de forma explícita;
* reduzir a subjetividade na concessão de limites;
* facilitar a calibragem futura do modelo com novos dados;
* apoiar a validação técnica e a governança da solução.

Assim, a modelagem não apenas descreve o problema, mas estrutura uma solução operacional para o projeto, conectando negócio, dados e restrições matemáticas em uma mesma lógica de decisão.
