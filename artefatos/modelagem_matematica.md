# Modelagem Matemática

&emsp; Este documento apresenta a modelagem matemática definida pelo grupo para o problema de otimização combinatória para a definição de limites pré-aprovados de cartão de crédito ótimos, levando me consideração o retorno financeiro ao banco, o risco de inadimplência possível e atual da carteira, a capacidade de pagamento do cliente e a propensão de utilização do cartão. Nesse sentido, a solução tenta encontrar os melhores limites para cada cliente que representem a melhor rentabilidade para a instituição financeira sem representar grandes riscos, mas que ainda sejam compatíveis e desejáveis ao cliente.

*OBS: o item b) do artefato de modelagem matemática está presente na seção 3, enquanto o item a) corresponde a todo o restante deste documento.*

## Sumário

- [1. Estrutura da modelagem](#1-estrutura-da-modelagem)
    - [1.1 Contexto do problema](#11-contexto-do-problema)
    - [1.2 Dados disponíveis](#12-dados-disponíveis)
    - [1.2.1 Análise exploratória e entendimento dos dados](#121-análise-exploratória-e-entendimento-dos-dados)
    - [1.3 Objetivo da modelagem](#13-objetivo-da-modelagem)
- [2. Formulação Matemática Formal](#2-formulação-matemática-formal)
    - [2.1 Conjuntos e Índices](#21-conjuntos-e-índices)
    - [2.2 Parâmetros do Modelo](#22-parâmetros-do-modelo)
    - [2.3 Pré-processamento e Normalização](#23-pré-processamento-e-normalização)
    - [2.4 Variáveis de Decisão](#24-variáveis-de-decisão)
    - [2.5 Função Objetivo](#25-função-objetivo)
    - [2.6 Restrições](#26-restrições)
    - [2.7 Definição dos Multiplicadores de Alavancagem](#27-definição-dos-multiplicadores-de-alavancagem)
    - [2.8 Síntese da Formulação](#28-síntese-da-formulação)
- [3. Limitações da modelagem e análise dos efeitos de variações em parâmetros](#3-limitações-da-modelagem-e-análise-dos-efeitos-de-variações-em-parâmetros)
- [4. Conclusão](#4-conclusão)
- [5. Referências](#5-referências)

## 1. Estrutura da modelagem

### 1.1 Contexto do problema

&emsp; Ao fazer um pedido de solicitação de crédito, o cliente passa por uma análise de crédito para determinar se ele é elegível ao produto e qual será o limite pré-aprovado ideal. Dados como sua capacidade de pagamento, renda, utilização de outros produtos do banco e se deixou de pagar alguma parcela são considerados para a decisão final sobre o limite a ser ofertado para ele. Esses dados podem ser intrabanco, quando dizem respeito ao relacionamento do cliente com uma instituição financeira específica, ou externos, quando estão públicos e acessíveis em bureaus de crédito, por exemplo.

&emsp; Atualmente, a definição de scores, entendimento do risco de cada cliente e a definição de seu limite ofertado são tarefas estruturadas como problemas não lineares, o que aumenta a complexidade e diminui a velocidade de resposta das soluções já existentes. O principal objetivo do modelo matemático a ser apresentado é tratar das variáveis já citadas em um problema linear, dando respostas próximas à otimalidade de forma mais rápida e afim de auxiliar na tomada de decisão do banco.

### 1.2 Dados disponíveis

&emsp; Foram disponibilizados 3 arquivos com dados de clientes elegíveis ou não ao produto de crédito em três meses: M1, M2 e M3. Além dos dados, também foram extraídos outros das conversas com o banco parceiro, como taxa de uso do cartão entre 70%-80% e taxa de interchange de 1,75%. Nos datasets em questão, as principais variáveis disponíveis são:

**Risco**

* `score_interno`: score de crédito interno, como output de um modelo de machine learning visando a discriminar probabilidade de inadimplência no produto.
* `pd_produto`: probabilidade de inadimplência no produto decorrente do score interno.
* `score_credito_cross`: score interno de crédito considerando um risco generalizado, multiproduto.
* `score_generico_1`: score genérico de mercado, fornecido por um bureau de crédito.
* `score_generico_2`: score genérico de mercado, fornecido por um bureau de crédito.

**Capacidade financeira**

* `capacidade_pagamento`: estimativa interna de capacidade de pagamento do cliente.
* `delta_capacidade_pagamento`: capacidade de pagamento deduzindo os saldos a vencer de um determinado horizonte.
* `renda_estimada`: estimativa interna de renda dos clientes.

**Conversão e Uso**

* `score_propensao_contrato`: score interno de propensão a conversão de um determinado produto.
* `flag_contrato`: indicadora de contratação do produto (evento = 1).
* `flag_ativacao`: indicadora de ativação do produto dada contratação (evento = 1).
* `safra_ref_uso`: safra de referência de uso do produto (enumerada M1, M2, M3).

**Inadimplência Observada**

* `over30mob3`: marcação de atraso de mais de 30 dias nas 3 primeiras parcelas, caso cliente tenha utilizado o produto.

**Elegibilidade e Identificação**

* `flag_filtros`: indicador de perfil restrito a concessão por motivos de negócio.
* `fx_idade`: faixa etária do indivíduo.

**Histórico de Concessão**

* `limite_ofertado`: limite que foi ofertado na decisão de políticas para concessão.

### 1.2.1 Análise exploratória e entendimento dos dados

&emsp; As informações detalhadas sobre a análise exploratória e o entendimento das variáveis estão disponíveis no documento auxiliar: [Análise Exploratória](analise_exploratoria.md).

---

### 1.3 Objetivo da modelagem

&emsp; O objetivo central do modelo de otimização é maximizar a rentabilidade esperada da carteira, respeitando as restrições operacionais e de risco definidas pelo parceiro, mantendo o índice de inadimplência em níveis compatíveis com a política atual e considerando a capacidade de pagamento de cada cliente.

---

## 2. Formulação Matemática Formal

&emsp; O problema é formulado como um modelo de otimização com variável contínua, com o objetivo de definir, para cada cliente elegível, o limite pré-aprovado ideal de forma a:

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

&emsp; Nesta formulação, os dados de entrada são separados das variáveis de decisão. Os parâmetros abaixo são considerados conhecidos antes da otimização.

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
| $LGD$ | 80% | loss given default adotado |
| $L_{min}$ | R$ 200 | limite mínimo operacional |
| $L_{max}$ | R$ 25.000 | limite máximo operacional |
| $B_{fin}$ | 5,53% | baseline de inadimplência financeira |

#### Detalhamento dos principais parâmetros

**Interchange ($INT$)**

Representa a remuneração do banco emissor sempre que o cliente utiliza o cartão em compras. Foi adotado o valor de 1,75%, conforme validado com o parceiro.

$$INT = 1,75\%$$

**Taxa de uso ($U_i$)**

Nem todo limite concedido é efetivamente utilizado. A taxa de uso representa a parcela esperada do limite que será consumida pelo cliente. A premissa validada para o projeto foi de aproximadamente 70% a 80%.

$$U_i \approx 70\% \text{ a } 80\%$$

**LGD ($LGD$)**

LGD significa Loss Given Default, isto é, o percentual efetivamente perdido quando ocorre inadimplência. Foi adotado o valor de 80% por representar uma premissa conservadora e coerente com operações de cartão de crédito sem garantia forte.

$$LGD = 80\%$$

Foi adotado LGD de 80% para o cálculo da perda esperada, considerando que o produto analisado (cartão de crédito para pessoa física) possui baixa garantia real, porém permite recuperação parcial via renegociação, cobrança e acordos posteriores.

Relatórios públicos do Banco PAN indicam que as garantias são acessórias e não o principal fator de concessão, além da utilização da metodologia IFRS 9 para cálculo de perdas esperadas, baseada em PD, EAD e LGD.

Dessa forma, foi considerada uma faixa defensável entre 70% e 90%, sendo 80% uma premissa conservadora e tecnicamente justificável para o modelo proposto.

**EAD ($EAD_i$)**

Antes da função objetivo, define-se a exposição esperada ao default como:

$$EAD_i = L_i \cdot U_i$$

onde:

* $EAD_i$ é a exposição efetiva do cliente $i$;
* $L_i$ é o limite concedido;
* $U_i$ é a taxa esperada de uso.

### 2.3 Pré-processamento e Normalização

&emsp; O pré-processamento é necessário para separar variáveis que alimentam o modelo de variáveis que são usadas apenas em análise exploratória ou calibração de regras.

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

### 2.5 Função Objetivo

O objetivo central do modelo é maximizar a rentabilidade total esperada da carteira. A rentabilidade de cada cliente é composta por dois pilares fundamentais:

**1. Renda Esperada**

Representa o ganho operacional bruto esperado da utilização do cartão por meio da taxa de interchange:

$$\text{Renda Esperada}_i = INT \times U_i \times L_i \times P_i$$

**2. Perda Esperada**

Representa o risco de crédito materializado em perda financeira:

$$\text{Perda Esperada}_i = LGD \times PD_i \times EAD_i$$

Dessa forma, a função objetivo consolidada que o modelo busca maximizar é:

$$\max Z = \sum_{i \in C} (\text{Renda Esperada}_i - \text{Perda Esperada}_i)$$

Ou, substituindo pelas variáveis formais:

$$\max Z = \sum_{i \in C} (P_i \cdot L_i \cdot U_i \cdot INT) - (LGD \cdot PD_i \cdot EAD_i \cdot P_i)$$

onde:

* $P_i$: propensão comercial de contratação do produto (já normalizada);
* $L_i$: limite concedido àquele cliente (variável de decisão);
* $U_i$: taxa esperada de uso do limite;
* $INT$: taxa de interchange;
* $LGD$: perda dada inadimplência (*Loss Given Default*);
* $PD_i$: probabilidade de inadimplência (*Probability of Default*);
* $EAD_i$: exposição esperada à inadimplência (*Exposure at Default*).


### 2.6 Restrições

#### 2.6.1 Restrição operacional de limite

Durante a otimização, o limite concedido é tratado como uma variável contínua limitada superiormente:

$$
0 \leq L_i \leq L_{max}
$$

O limite mínimo operacional de R$ 200 não é imposto diretamente como restrição ativa do modelo linear, pois a regra $L_i \in \{0\} \cup [L_{min}, L_{max}]$ tornaria o conjunto viável não convexo e exigiria uma formulação inteira mista com variável binária auxiliar.

Assim, para preservar a formulação linear contínua, valores positivos inferiores a $L_{min}$ são tratados em etapa posterior de pós-processamento. Nessa etapa, se o limite sugerido for inferior a R$ 200, a recomendação é convertida para não concessão ou ajustada conforme regra operacional definida pelo negócio.

#### 2.6.2 Restrição de capacidade de pagamento

$$L_i \leq M_{g(i)} \cdot CP_i$$

onde $M_{g(i)}$ é o multiplicador da faixa de risco do cliente $i$.

#### 2.6.3 Restrição de monotonicidade de risco

A monotonicidade de risco não é tratada como uma restrição ativa do modelo de otimização, mas como uma regra de construção da tabela de multiplicadores. Dessa forma, os valores de $M_{g(i)}$ são definidos previamente de modo que faixas de maior PD nunca recebam multiplicadores superiores aos de faixas de menor PD.

Formalmente, a tabela é construída para respeitar:

$$
PD_a > PD_b \Rightarrow M_{g(a)} \leq M_{g(b)}
$$

Como os multiplicadores são parâmetros pré-calculados antes da otimização, essa regra não adiciona complexidade ao modelo e preserva a linearidade da formulação.

#### 2.6.4 Restrição de inadimplência financeira linearizada

&emsp; Como o modelo agora foca na variável contínua de limite, o controle de risco é feito prioritariamente via inadimplência financeira (valor exposto), que é a métrica mais relevante para a rentabilidade da carteira:

$$\sum_{i \in C} PD_i \cdot L_i \leq B_{fin} \sum_{i \in C} L_i$$

ou, equivalentemente:

$$\sum_{i \in C} (PD_i - B_{fin}) \cdot L_i \leq 0$$

onde:

* $B_{fin} = 5,53\%$

### 2.7 Definição dos Multiplicadores de Alavancagem

Como o banco não disponibilizou diretamente uma política ótima de concessão de limites por cliente, foi necessário propor uma estrutura paramétrica para controlar a relação entre risco e alavancagem financeira.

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

A tabela adotada pela equipe utiliza algumas faixas de PD, priorizando facilidade e interpretabilidade para validação com stakeholders:

| Faixa de PD | Multiplicador ($M_{g(i)}$) | Interpretação |
| --- | ---: | --- |
| $PD_i \leq 0,005$ | 1,70 | Risco excepcionalmente baixo |
| $0,005 < PD_i \leq 0,010$ | 1,65 | Risco extremamente baixo |
| $0,010 < PD_i \leq 0,025$ | 1,60 | Risco muito baixo |
| $0,025 < PD_i \leq 0,050$ | 1,50 | Risco baixo superior |
| $0,050 < PD_i \leq 0,100$ | 1,40 | Risco baixo |
| $0,100 < PD_i \leq 0,150$ | 1,10 | Risco moderado-baixo |
| $0,150 < PD_i \leq 0,200$ | 0,85 | Risco moderado |
| $0,200 < PD_i \leq 0,300$ | 0,55 | Risco moderado-alto |
| $0,300 < PD_i \leq 0,400$ | 0,35 | Risco alto |
| $PD_i > 0,400$ | 0,20 | Risco muito alto |

**Justificativa**

&emsp; A nova definição dos multiplicadores foi refinada para tornar a relação entre risco de inadimplência e alavancagem mais precisa, gradual e economicamente coerente. Na formulação anterior, o multiplicador máximo de 1,70 era aplicado a uma faixa ampla de clientes com $PD_i \leq 0,10$, o que poderia permitir alavancagem elevada para perfis que, embora relativamente melhores que a média da carteira, ainda apresentam risco relevante. Na versão revisada, o multiplicador de 1,70 é preservado, mas passa a ser restrito a clientes com probabilidade de inadimplência excepcionalmente baixa, como $PD_i \leq 0,005$.

&emsp; A criação de mais intervalos nas faixas de menor PD permite diferenciar melhor clientes de risco excepcionalmente baixo, muito baixo e baixo, evitando que perfis com probabilidades de inadimplência distintas recebam o mesmo nível de alavancagem. Assim, a redução dos multiplicadores ocorre de forma progressiva conforme o risco aumenta, preservando a lógica de que clientes menos arriscados podem receber maior limite relativo à capacidade de pagamento, enquanto clientes mais arriscados devem ter alavancagem proporcionalmente menor.

&emsp; Essa estrutura também fortalece a consistência matemática do modelo, pois o multiplicador $M_i$ passa a ser definido por uma função por partes $f(PD_i)$, calculada previamente a partir da faixa de risco de cada cliente. Como o $PD_i$ é um parâmetro conhecido antes da otimização, o multiplicador também entra no modelo como parâmetro, mantendo a linearidade da formulação. Além disso, a tabela foi construída respeitando a monotonicidade de risco, garantindo que, se um cliente possui maior probabilidade de inadimplência que outro, ele não poderá receber multiplicador de alavancagem superior.

&emsp; Portanto, o refinamento proposto representa uma evolução em relação à Sprint 1, pois mantém a possibilidade de alavancagem máxima para perfis de risco extremamente favoráveis, mas reduz o risco de concessões excessivamente agressivas em faixas intermediárias de PD. A nova estrutura torna a política de alavancagem mais interpretável, prudente e aderente à lógica de capacidade de pagamento, podendo ser recalibrada futuramente conforme novos dados, feedbacks do parceiro e resultados observados nas simulações do modelo.

### 2.8 Síntese da Formulação

O modelo final de otimização pode ser resumido por:

$$\max Z = \sum_{i \in C} L_i \cdot [ P_i \cdot U_i \cdot INT - (LGD \cdot PD_i \cdot U_i) ]$$

Sujeito a:

1. **Faixa Operacional:** $L_i \in \{0\} \cup [L_{min}, L_{max}]$
2. **Capacidade de Pagamento e Risco:** $L_i \leq M_{g(i)} \cdot CP_i, \quad \forall i \in C$
3. **Equilíbrio de Risco da Carteira:** $\sum_{i \in C} (PD_i - B_{fin}) \cdot L_i \leq 0$


---

## 3. Limitações da modelagem e análise dos efeitos de variações em parâmetros

&emsp; O modelo apresenta limitações relevantes. A primeira diz respeito ao uso do score_propensao_contrato como proxy de utilização do limite: contratação e uso efetivo são comportamentos distintos, e essa aproximação introduz erro sistemático na estimativa de receita, podendo superestimar o retorno de clientes com alta propensão mas baixo engajamento real - levando o banco a ofertar limites maiores do que o comportamento histórico justificaria. A segunda limitação é a estaticidade dos parâmetros: PD, taxa de uso e interchange são tratados como fixos, ignorando que choques econômicos ou mudanças comportamentais podem alterar simultaneamente risco e receita esperada, tornando a política ótima calibrada em dados históricos inadequada para cenários futuros e potencialmente gerando decisões de concessão sistematicamente equivocadas.

&emsp; Em relação aos efeitos de mudanças nos parâmetros, variações na taxa de uso ($U_{i}$) afetam simultaneamente receita e perda esperada, criando efeitos assimétricos por perfil de risco. Para clientes de baixo risco, um aumento em $U_{i}$ eleva a receita de interchange proporcionalmente mais do que a perda esperada, incentivando limites maiores. Para clientes de alto risco, o mesmo aumento amplifica a EAD e pressiona a restrição de inadimplência financeira - podendo forçar redução de limites mesmo antes de atingir o teto operacional. Do ponto de vista da tomada de decisão, isso significa que uma calibração incorreta de $U_{i}$ pode levar o banco a aprovar uma carteira aparentemente rentável que, na prática, concentra risco acima do tolerado - recomendando-se análise de cenários com diferentes faixas de $U_{i}$ antes de implementar a política comercialmente.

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

## 5. Referências

[1] Estatísticas monetárias e de crédito. Disponível em: Banco Central do Brasil.
[https://www.bcb.gov.br/estatisticas/estatisticasmonetariascredito](https://www.bcb.gov.br/estatisticas/estatisticasmonetariascredito).
Acesso em: 29 abr. 2026.

[2] Relatório de Estabilidade Financeira – outubro de 2025. Brasília: Banco Central do Brasil, 2025.
Disponível em: [https://www.bcb.gov.br/content/publicacoes/ref/202510/RELESTAB202510-refPub.pdf](https://www.bcb.gov.br/content/publicacoes/ref/202510/RELESTAB202510-refPub.pdf).
Acesso em: 29 abr. 2026.

[3] Manual de risco e operações. BTG Pactual. Disponível em: [https://investimentos.btgpactual.com/manuais/risco-e-operacoes](https://investimentos.btgpactual.com/manuais/risco-e-operacoes).
Acesso em: 29 abr. 2026.

[4] Relatório de informações financeiras / risco de crédito. Banco Pan. Disponível em: [https://ri.bancopan.com.br/Download.aspx?Arquivo=ObJrtV3+czgG8/hi5FRZxg==&linguagem=pt](https://ri.bancopan.com.br/Download.aspx?Arquivo=ObJrtV3+czgG8/hi5FRZxg==&linguagem=pt).
Acesso em: 29 abr. 2026.
