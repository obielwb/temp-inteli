# Análise Exploratória e Entendimento dos Dados

Este documento contém a análise exploratória detalhada e o entendimento dos dados utilizados na modelagem matemática para a definição de limites de crédito.

## 1. Entendimento das principais variáveis

**`safra_ref_uso`**

Safra de referência de uso do produto (enumerada M1, M2, M3).

**`score_interno`**

Score de crédito interno, como output de um modelo de machine learning visando a discriminar probabilidade de inadimplência no produto.

**`pd_produto`**

Probabilidade de inadimplência no produto decorrente do score interno.

A variável já está normalizada no intervalo:

$$0 \leq PD \leq 1$$

sendo:

* valores menores → menor risco
* valores maiores → maior risco

Como já representa probabilidade de default, optou-se por utilizar diretamente essa variável no modelo, sem necessidade de transformação adicional.

**`score_generico_1` e `score_generico_2`**

Score genérico de mercado, fornecido por um bureau de crédito.

**`score_credito_cross`**

Score interno de crédito considerando um risco generalizado, multiproduto.

**`score_propensao_contrato`**

Score interno de propensão a conversão de um determinado produto.

Foi validado que deve ser usado como proxy de utilização esperada na ausência de uma variável direta de uso futuro.

**`over30mob3`**

Marcação de atraso de mais de 30 dias nas 3 primeiras parcelas, caso cliente tenha utilizado o produto (evento = 1).

**`flag_filtros`**

Indicador de perfil restrito a concessão por motivos de negócio.

**`capacidade_pagamento`**

Estimativa interna de capacidade de pagamento do cliente.

**`delta_capacidade_pagamento`**

Capacidade de pagamento deduzindo os saldos a vencer de um determinado horizonte.

**`renda_estimada`**

Estimativa interna de renda dos clientes.

**`fx_idade`**

Faixa etária do indivíduo.

**`flag_contrato`**

Indicadora de contratação do produto (evento = 1).

**`flag_ativacao`**

Indicadora de ativação do produto dada contratação (evento = 1).

**`limite_ofertado`**

Limite que foi ofertado na decisão de políticas para concessão.

**`token`**

Código interno e anonimizado para identificação de clientes em cada safra.

---

## 2. Análise exploratória dos dados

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

### 2.1 Baseline da Carteira Atual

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

### 2.2 Relação entre PD e Inadimplência Observada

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

### 2.3 Score Interno e Qualidade de Crédito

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

### 2.4 Capacidade de Pagamento e Alavancagem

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

### 2.5 Distribuição da PD e Segmentação de Risco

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

### 2.6 Comparação entre Scores Internos e Scores Externos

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

### 2.7 Conclusão da Análise Exploratória

A análise exploratória confirmou que:

* a PD é a melhor variável de risco do problema
* o score interno possui forte aderência ao comportamento observado
* a capacidade de pagamento precisa atuar como restrição obrigatória
* a carteira atual possui baseline de inadimplência que deve ser preservado
* a construção de multiplicadores por faixa de risco é tecnicamente justificável

Esses resultados sustentam diretamente a formulação matemática proposta e garantem que o modelo de otimização seja aderente tanto aos dados históricos quanto à lógica operacional do parceiro de negócio.
