# Análise Exploratória e Entendimento dos Dados

Este documento contém a análise exploratória detalhada e o entendimento dos dados utilizados na modelagem matemática para a definição de limites de crédito.

## Sumário

- [1. Entendimento das principais variáveis](#1-entendimento-das-principais-variáveis)
- [2. Análise exploratória dos dados](#2-análise-exploratória-dos-dados)
    - [2.1 Baseline da Carteira Atual](#21-baseline-da-carteira-atual)
    - [2.2 Relação entre PD e Inadimplência Observada](#22-relação-entre-pd-e-inadimplência-observada)
    - [2.3 Score Interno e Qualidade de Crédito](#23-score-interno-e-qualidade-de-crédito)
    - [2.4 Capacidade de Pagamento e Alavancagem](#24-capacidade-de-pagamento-e-alavancagem-historicamente-concedida)
    - [2.5 Distribuição da PD e Segmentação de Risco](#25-distribuição-da-pd-e-segmentação-de-risco)
    - [2.6 Propensão de Contratação e Conversão](#26-propensão-de-contratação-e-conversão)
    - [2.7 Filtros de Elegibilidade](#27-filtros-de-elegibilidade)
    - [2.8 Escolha de clientes](#28-escolha)
    - [2.9 Conclusão da Análise Exploratória](#29-conclusão-da-análise-exploratória)

---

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

&emsp; A etapa de análise exploratória teve como objetivo compreender o comportamento da carteira atual, validar as variáveis disponíveis e fundamentar tecnicamente as escolhas realizadas na formulação do modelo de otimização.

&emsp; Mais do que uma análise descritiva, esta etapa foi essencial para responder três perguntas centrais do problema:

* quais variáveis melhor representam risco de inadimplência;
* quais restrições precisam ser preservadas para manter a saúde da carteira;
* como estruturar limites de crédito coerentes com capacidade de pagamento e perfil de risco.

&emsp; As análises foram realizadas de forma consolidada considerando as três safras disponibilizadas (M1, M2 e M3), garantindo maior robustez estatística e reduzindo efeitos pontuais de uma única janela temporal.

&emsp; Além disso, para qualquer análise envolvendo inadimplência observada (`over30mob3`), foram considerados apenas clientes que efetivamente:

* contrataram o produto (`flag_contrato = 1`)
* ativaram o cartão (`flag_ativacao = 1`)

pois somente nesses casos a variável de atraso possui significado econômico.

---

### 2.1 Baseline da Carteira Atual

&emsp; A primeira análise consistiu em identificar o comportamento atual da carteira aprovada pelo banco, que serve como referência para as restrições do modelo. Foram considerados aproximadamente **19.693 clientes** válidos (que contrataram e ativaram o produto) nas três safras consolidadas.

| Métrica | Valor Consolidado |
| :--- | :---: |
| Inadimplência Física | **7,51%** |
| Inadimplência Financeira | **5,53%** |

&emsp; Esses valores são fundamentais, pois o modelo de otimização deve garantir que a nova política não ultrapasse esses patamares de risco histórico.

---

### 2.2 Relação entre PD e Inadimplência Observada

&emsp; A análise de decis de `pd_produto` validou que a variável é um excelente preditor de risco real. Observou-se uma progressão clara da inadimplência real (`over30mob3`) conforme o PD aumenta.

A tabela abaixo resume o comportamento nos extremos da distribuição de risco:

| Segmento de Risco | PD Médio | Inad. Real (over30mob3) | Limite Médio Concedido |
| :--- | :---: | :---: | :---: |
| **Baixo Risco (Decil 1)** | 14,8% | 3,02% | R$ 1.800 |
| **Risco Moderado** | 33,5% | 7,41% | R$ 616 |
| **Alto Risco (Decil 10)** | 43,8% | 10,4% | R$ 380 |

Isso confirma que a PD é a métrica correta para ancorar a função de perda do modelo.

<div align="center">
  <sub>Figura 1: Inadimplência Real por Faixa de PD</sub><br>
  <img src="../assets/inad_por_pd.png" alt="Inadimplência Real por Faixa de PD" style="max-width:100%; height:auto;">
  <br><sup>Fonte: Autoria própria (2026).</sup>
</div>

---

### 2.3 Score Interno e Qualidade de Crédito

&emsp; A comparação entre o `score_interno` e outros scores (genéricos e cross) demonstrou que o score proprietário do banco é o que possui a correlação mais estável e linear com a inadimplência observada. Enquanto os scores genéricos de mercado apresentam variações menos previsíveis, o `score_interno` declina de forma consistente à medida que o PD e a inadimplência aumentam.

&emsp; Essa evidência sustenta a decisão de utilizar o `score_interno` como a principal variável auxiliar para segmentação fina de clientes, caso o PD sozinho não seja suficiente para algumas decisões de política.

---

### 2.4 Capacidade de Pagamento e Alavancagem Historicamente Concedida

&emsp; Uma descoberta crucial da análise foi o fator de **alavancagem** (razão entre o limite ofertado e a capacidade de pagamento). A análise consolidada mostrou que:

| Perfil de Risco | PD Médio | Alavancagem Média (L/CP) |
| :--- | :---: | :---: |
| **Baixíssimo Risco** | < 0.18 | **0,40** |
| **Risco Médio** | 0.31 | **0,25** |
| **Alto Risco** | > 0.42 | **0,22** |

Embora o banco tenha indicado que os multiplicadores podem chegar a **1,7x**, os dados históricos mostram uma concessão muito mais conservadora na média. Isso sugere que há espaço para otimização do limite para bons pagadores sem necessariamente comprometer a saúde da carteira, desde que respeitada a restrição de inadimplência financeira total.

<div align="center">
  <sub>Figura 2: Alavancagem Média por Faixa de PD</sub><br>
  <img src="../assets/alavancagem_por_pd.png" alt="Alavancagem Média por Faixa de PD" style="max-width:100%; height:auto;">
  <br><sup>Fonte: Autoria própria (2026).</sup>
</div>

---

### 2.5 Distribuição da PD e Segmentação de Risco

&emsp; A distribuição da variável `pd_produto` apresenta os seguintes marcos estatísticos (percentis):

| Percentil | Valor de PD |
| :--- | :---: |
| P10 | 0,190 |
| P25 | 0,260 |
| **P50 (Mediana)** | **0,336** |
| P75 | 0,394 |
| P90 | 0,424 |
| P95 | 0,434 |

&emsp; A média geral situa-se em **0,321**. Essa distribuição permite fatiar a carteira em grupos de risco homogêneos para aplicação de diferentes políticas de multiplicadores.

<div align="center">
  <sub>Figura 3: Distribuição da Probabilidade de Inadimplência (PD_PRODUTO)</sub><br>
  <img src="../assets/dist_pd.png" alt="Distribuição da Probabilidade de Inadimplência" style="max-width:100%; height:auto;">
  <br><sup>Fonte: Autoria própria (2026).</sup>
</div>

---

### 2.6 Propensão de Contratação e Conversão

&emsp; A variável `score_propensao_contrato` foi analisada em relação à conversão real (`flag_contrato`). Notou-se que a taxa de conversão é extremamente baixa em toda a base (média inferior a **0,1%**). 

&emsp; No entanto, o score ainda funciona como um sinal relativo: clientes nos decís superiores de propensão têm uma chance significativamente maior de contratar do que os decís inferiores. Por essa razão, essa variável será utilizada como um **peso de priorização comercial ($P_i$)** na função objetivo, favorecendo a oferta de limites maiores para quem tem maior chance de aceitar o produto.

---

### 2.7 Filtros de Elegibilidade

&emsp; A base foi analisada em relação à variável `flag_filtros`. Observou-se que:
* **84%** dos clientes passam nos filtros de negócio.
* **16%** são barrados por restrições duras (ex: idade, restritivos externos, etc).

&emsp; O modelo de otimização integrará essa lógica como uma restrição binária de elegibilidade, garantindo que nenhum limite seja proposto para clientes com `flag_filtros = 0`.

### 2.8. Escolha de clientes

&emsp; Para utilização na planilha de análise de sensibilidade, foram escolhidos 15 clientes aleatórios do banco pan, de safras diferentes. Essa escolha se deu para que fosse possível analisar como certas variações em parâmetros que compõem a função objetivo podem afetar a rentabilidade.

&emsp; Os clientes passaram por filtros de contratação e atribuição do limite. Além disso, a propensão contratual foi normalizada, utilizando o `MinMaxScaler()`, de modo a tornar os valores entre 0 e 1 e facilitar a interpretação futura desse dado.

### 2.9 Conclusão da Análise Exploratória

&emsp; A análise exploratória fundamenta tecnicamente todos os pilares do modelo matemático:
1.  **Risco:** Confirma PD como driver principal.
2.  **Rentabilidade:** Define o uso da propensão como peso de prioridade.
3.  **Segurança:** Estabelece os limites de 7,51% (físico) e 5,53% (financeiro) como barreiras intransponíveis.
4.  **Alavancagem:** Identifica que os multiplicadores históricos são conservadores, abrindo janela para otimização baseada em dados.

&emsp; Esses resultados garantem que a solução proposta não é apenas matematicamente correta, mas sim operacionalmente viável e aderente ao apetite de risco do banco.
