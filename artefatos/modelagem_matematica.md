# Modelagem Matemática

Este documento apresenta a modelagem matemática definida pelo grupo para o problema de otimização combinatória para a definição de limites pré-aprovados de cartão de crédito ótimos, levando me consideração o retorno financeiro ao banco, o risco de inadimplência possível e atual da carteira, a capacidade de pagamento do cliente e a propensão de utilização do cartão. Nesse sentido, a solução tenta encontrar os melhores limites para cada cliente que representem a melhor rentabilidade para a instituição financeira sem representar grandes riscos, mas que ainda sejam compatíveis e desejáveis ao cliente.

## Sumário

## 1. Estrutura da modelagem

### 1.1 Contexto do problema

Ao fazer um pedido de solicitação de crédito, o cliente passa por uma análise de crédito para determinar se ele é elegível ao produto e qual será o limite pré-aprovado ideal. Dados como sua capacidade de pagamento, renda, utilização de outros produtos do banco e se deixou de pagar alguma parcela são considerados para a decisão final sobre o limite a ser ofertado para ele. Esses dados podem ser intrabanco, quando dizem respeito ao relacionamento do cliente com uma instituição financeira específica, ou externos, quando estão públicos e acessíveis em bureaus de crédito, por exemplo.

Atualmente, a definição de scores, entendimento do risco de cada cliente e a definição de seu limite ofertado são tarefas estruturadas como problemas não lineares, o que aumenta a complexidade e diminui a velocidade de resposta das soluções já existentes. O principal objetivo do modelo matemático a ser apresentado é tratar das variáveis já citadas em um problema linear, dando respostas próximas à otimalidade de forma mais rápida e afim de auxiliar na tomada de decisão do banco.

### 1.2 Dados disponíveis

### 1.3 Objetivo da modelagem

### 1.4 Limitações da modelagem

## 2. Definição formal do problema

## 3. Conjuntos

## 4. Parâmetros

## 5. Variáveis de decisão

## 6. Restrições



----

Artefato

a) Apresente a modelagem matemática do problema de otimização no contexto do projeto, contemplando: o contexto do problema a ser modelado; os dados disponíveis relevantes para a modelagem; a definição das variáveis de decisão; a formulação matemática da tomada de decisão da empresa; o objetivo do modelo; e pelo menos duas restrições que impactem a solução ótima. (peso 6)

---


# Relatório de Formulação do Modelo de Otimização

## Definição de Limites Pré-Aprovados de Cartão de Crédito – Banco PAN / BTG

---

# 1. Contexto do Problema

O problema consiste em definir, para cada cliente elegível ao produto de cartão de crédito, qual será o limite pré-aprovado ideal, equilibrando:

* atratividade comercial da oferta;
* rentabilidade esperada para o banco;
* controle de inadimplência da carteira;
* política de crédito;
* capacidade de pagamento do cliente.

Um limite muito baixo pode reduzir a conversão e a utilização do produto.
Um limite muito alto aumenta a exposição ao risco e pode comprometer a rentabilidade da operação.

Dessa forma, o problema pode ser tratado como um problema de otimização matemática, cujo objetivo é:

## maximizar a rentabilidade esperada da carteira

respeitando restrições operacionais e de risco definidas pelo parceiro.

---

# 2. Dados Disponíveis

A base disponibilizada contém clientes elegíveis ao cartão de crédito em três safras:

* M1
* M2
* M3

com as principais variáveis:

### Risco

* `pd_produto`
* `score_interno`
* `score_credito_cross`
* `score_generico_1`
* `score_generico_2`

### Capacidade financeira

* `capacidade_pagamento`
* `delta_capacidade_pagamento`
* `renda_estimada`

### Conversão / uso

* `score_propensao_contrato`
* `flag_contrato`
* `flag_ativacao`

### Histórico de concessão

* `limite_ofertado`

### Inadimplência observada

* `over30mob3`

### Elegibilidade

* `flag_filtros`

---

# 3. Entendimento das Variáveis de Negócio

---

# 3.1 PD (Probability of Default)

## `pd_produto`

Representa a probabilidade de inadimplência do cliente no produto cartão de crédito.

Segundo o parceiro:

> score interno diretamente relacionado ao produto de cartão de crédito.

A variável já está normalizada no intervalo:

[
0 \leq PD \leq 1
]

sendo:

* valores menores → menor risco
* valores maiores → maior risco

Como já representa probabilidade de default, optou-se por utilizar diretamente essa variável no modelo, sem necessidade de transformação adicional.

---

# 3.2 Score Interno

## `score_interno`

Representa o score proprietário do banco para risco no cartão.

Foi validado com o parceiro que:

* está diretamente relacionado ao produto
* é superior aos scores genéricos como variável principal

Portanto:

## score_interno será usado como variável auxiliar de segmentação

enquanto:

## pd_produto será a principal variável de risco

---

# 3.3 Scores Genéricos

## `score_generico_1`

## `score_generico_2`

São scores de bureaus de mercado, não específicos do produto.

Servem como:

* comparação externa
* robustez de segmentação
* análises complementares

mas não como variável principal de decisão.

---

# 3.4 Score Cross

## `score_credito_cross`

Score de risco geral do cliente no banco, considerando múltiplos produtos.

Não é específico para cartão.

Será usado apenas como variável complementar.

---

# 3.5 Propensão de Contratação

## `score_propensao_contrato`

Representa:

> propensão do cliente contratar o produto

ou seja:

probabilidade de conversão comercial.

Importante:

é um score bancário geral e não exclusivamente do cartão.

Foi validado que:

## deve ser usado como proxy de utilização esperada

na ausência de uma variável direta de uso futuro.

---

# 3.6 Inadimplência

## `over30mob3`

Indica atraso superior a 30 dias nas 3 primeiras parcelas.

Importante:

essa variável só faz sentido para clientes que:

* contrataram (`flag_contrato = 1`)
* ativaram (`flag_ativacao = 1`)

Portanto:

todas as análises de baseline e inadimplência foram feitas apenas após esse filtro.

---

# 4. Baseline da Carteira Atual

Após limpeza:

[
flag_contrato = 1
]

e

[
flag_ativacao = 1
]

obteve-se:

---

# Inadimplência Física

## percentual de clientes inadimplentes

[
\text{Baseline consolidado} =
7,51%
]

---

# Inadimplência Financeira

## percentual financeiro exposto à inadimplência

ponderado por:

[
limite_ofertado
]

resultado:

[
\text{Baseline consolidado} =
5,53%
]

---

Esses dois valores serão utilizados como:

# restrições obrigatórias do modelo

ou seja:

a nova carteira não pode apresentar inadimplência superior à atual.

---

# 5. Rentabilidade Esperada

O parceiro orientou que a função objetivo deve ser linear.

Por isso:

## não será utilizado rotativo / juros de revolver

pois isso tornaria o problema não linear.

Foi sugerido considerar apenas:

# receita de interchange

---

# 5.1 Interchange

Interchange representa a remuneração do banco emissor sempre que o cliente utiliza o cartão em compras.

Foi validado:

[
taxa\ de\ interchange = 1,75%
]

---

# 5.2 Taxa de Uso

Nem todo limite concedido será efetivamente utilizado.

Foi validado com o parceiro:

[
taxa\ de\ uso \approx 70% \text{ a } 80%
]

Essa variável representa a propensão de uso da linha concedida.

---

# 5.3 Receita Esperada

Definimos:

[
EAD_i =
L_i \times U_i
]

onde:

* (L_i) = limite concedido
* (U_i) = taxa esperada de uso

A receita esperada:

[
Receita_i =
Interchange
\times
EAD_i
]

ou:

[
Receita_i =
0,0175
\times
L_i
\times
U_i
]

---

# 6. Perda Esperada

A perda esperada segue o modelo clássico:

[
EL =
PD
\times
EAD
\times
LGD
]

---

# 6.1 LGD (Loss Given Default)

LGD representa:

## percentual efetivamente perdido após inadimplência

ou seja:

mesmo quando o cliente entra em default, parte da dívida ainda pode ser recuperada por:

* cobrança
* renegociação
* recuperação judicial
* pagamento parcial

---

# 6.2 Justificativa do LGD = 60%

Foi adotado:

[
LGD = 60%
]

com base em:

### Relatórios Banco PAN

O banco informa que:

> as garantias são acessórias e não o principal motivo para concessão 

Isso caracteriza operações de:

## crédito sem garantia forte

como cartão de crédito.

Além disso:

a metodologia IFRS 9 considera:

* recuperação parcial
* renegociação
* provisões para perdas esperadas 

O próprio banco adota:

> redução do limite inicial médio e postura conservadora 

o que reforça prudência na modelagem.

Assim:

[
LGD \in [50%,70%]
]

é uma faixa defensável.

Escolheu-se:

[
60%
]

como premissa conservadora e justificável.

---

# 6.3 Perda Esperada Final

[
Perda_i =
PD_i
\times
LGD
\times
L_i
\times
U_i
]

ou:

[
Perda_i =
PD_i
\times
0,60
\times
L_i
\times
U_i
]

---

# 7. Função Objetivo

Definimos:

# Rentabilidade

como:

[
Rentabilidade =
Receita - Perda
]

logo:

[
Z =
\sum_i
\left[
0,0175
\times
L_i
\times
U_i
---

PD_i
\times
0,60
\times
L_i
\times
U_i
\right]
]

ou:

[
\max Z
]

---

# 8. Variáveis de Decisão

---

# 8.1 Aprovação

[
X_i \in {0,1}
]

onde:

* 1 → cliente aprovado
* 0 → cliente não aprovado

---

# 8.2 Limite Concedido

[
L_i \geq 0
]

onde:

[
0 \leq L_i \leq 25.000
]

representa o limite ofertado ao cliente.

Não será utilizada discretização em múltiplos de R$50.

---

# 9. Restrições

---

# 9.1 Limite mínimo

Se aprovado:

[
L_i \geq 200
]

pois o parceiro informou:

> não considerar limites inferiores a R$200

---

# 9.2 Limite máximo

[
L_i \leq 25.000
]

valor definido operacionalmente.

---

# 9.3 Capacidade de pagamento

[
L_i
\leq
M(PD_i)
\times
CapacidadePagamento_i
]

onde:

[
M(PD_i)
]

é um multiplicador de alavancagem.

Foi validado:

[
M_{máx} = 1,7
]

Clientes menos arriscados podem receber maior alavancagem.

Clientes mais arriscados devem receber menor multiplicador.

---

# 9.4 Restrição monotônica de risco

O parceiro explicitou:

> clientes mais arriscados não podem ter maior alavancagem que clientes menos arriscados

portanto:

[
PD_a > PD_b
\Rightarrow
M(PD_a)
\leq
M(PD_b)
]

---

# 9.5 Inadimplência física

A nova carteira deve respeitar:

[
\frac{
\sum X_i \cdot PD_i
}{
\sum X_i
}
\leq
7,51%
]

---

# 9.6 Inadimplência financeira

[
\frac{
\sum X_i \cdot PD_i \cdot L_i
}{
\sum X_i \cdot L_i
}
\leq
5,53%
]

---

# 10. Tabelas Paramétricas

Como o banco não fornece diretamente a função ótima de multiplicadores,

serão utilizadas:

# tabelas calibráveis

---

# Tabela 1 — Faixas de PD

Relaciona:

* risco
* alavancagem máxima

Exemplo:

| PD    | Multiplicador |
| ----- | ------------: |
| baixo |           1,7 |
| médio |           1,0 |
| alto  |           0,4 |

---

# Tabela 2 — Faixas de Capacidade

Relaciona:

* renda
* capacidade financeira
* exposição aceitável

---

# Tabela 3 — Propensão de Contratação

Relaciona:

* probabilidade de conversão
* taxa esperada de uso

---

Essas tabelas serão inicialmente heurísticas e posteriormente calibradas com o próprio modelo.

---

# 11. Conclusão

O modelo proposto atende integralmente ao problema do parceiro:

* maximiza rentabilidade
* controla risco
* respeita política de crédito
* mantém baseline de inadimplência
* utiliza premissas justificadas
* preserva linearidade

Além disso:

as hipóteses adotadas foram fundamentadas por:

* dados históricos
* comportamento observado nas safras
* validação com o parceiro
* relatórios financeiros do Banco PAN
* literatura prática de crédito PF

O modelo final possui robustez suficiente para banca técnica e aderência ao problema real de negócio.
