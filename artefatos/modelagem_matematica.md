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
- [4. Análise de Sensibilidade](#4-análise-de-sensibilidade)
    - [4.1 Aplicação Prática](#41-aplicação-prática)
    - [4.2 Interpretação dos Resultados e Correção de Base Temporal](#42-correção)
    - [4.3 Simulador de Sensibilidade e Estratégia de Concessão](#43-simulador)
    - [4.4 Variações na Função Objetivo](#44-variacoes)
    - [4.5 Restrições e Preços Sombra](#45-restrições-e-preços-sombra)
    - [4.6. Tomada de Decisão em Ambiente Real](#46-tomada-de-decisao)
- [5. Conclusão](#5-conclusão)
- [6. Referências](#6-referências)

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

$$\max Z = \sum_{i \in C} (P_i \cdot L_i \cdot U_i \cdot INT) - (LGD \cdot PD_i \cdot EAD_i)$$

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

&emsp; O limite concedido deve respeitar tanto o teto máximo de 25.000 reais quanto o mínimo operacional de 200 reais. Caso o modelo sugira um valor abaixo do mínimo, este deve ser igualado a zero (não concessão):

$$L_i \in \{0\} \cup [L_{min}, L_{max}]$$

Essa restrição garante que não sejam emitidos cartões com limites irrisórios, mantendo a viabilidade operacional e comercial do produto.

#### 2.6.2 Restrição de capacidade de pagamento

$$L_i \leq M_{g(i)} \cdot CP_i$$

onde $M_{g(i)}$ é o multiplicador da faixa de risco do cliente $i$.

#### 2.6.3 Restrição de monotonicidade de risco

Se um cliente possui PD maior, não pode receber alavancagem maior do que um cliente menos arriscado:

$$PD_a > PD_b \Rightarrow M_{g(a)} \leq M_{g(b)}$$

Essa regra formaliza a política de crédito por risco.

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

| Faixa de PD | Multiplicador ($M_i$) | Interpretação |
| --- | ---: | --- |
| $PD_i \leq 0,10$ | 1,70 | Risco mínimo |
| $0,10 < PD_i \leq 0,15$ | 1,40 | Risco baixo  |
| $0,15 < PD_i \leq 0,20$ | 1,00 | Risco moderado |
| $0,20 < PD_i \leq 0,30$ | 0,60 | Risco alto |
| $PD_i > 0,30$ | 0,30 | Risco muito alto |

**Justificativa**

&emsp; Os limites foram definidos com mais detalhe nas faixas de menor risco, onde há mais clientes e maior potencial de retorno. Os cortes em 0,10, 0,15 e 0,20 ajudam a separar melhor os perfis de maior qualidade e mais confiaveis. Já entre 0,20 e 0,30, os clientes são agrupados como risco alto, com menor alavancagem, e acima de 0,30 ficam os de risco muito alto, com o menor multiplicador. A estrutura também segue as regras de monotonicidade de risco da seção 2.6.3 e pode ser ajustada no futuro conforme os resultados do modelo.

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

## 4. Análise de Sensibilidade

&emsp; A análise de sensibilidade é um instrumento crítico para decisões de crédito em ambientes dinâmicos. Ela investiga como variações em parâmetros-chave do modelo afetam a composição ótima da carteira, os limites concedidos e a rentabilidade esperada. No contexto deste modelo, a sensibilidade é particularmente relevante porque:

(i) os parâmetros são calibrados em dados históricos e não contemplam mudanças comportamentais ou choques externos;

(ii) a decisão está embarcada em sistemas operacionais que, uma vez implantados, têm custo alto para readequação;

(iii) pequenas variações em valores-chave como interchange, LGD ou baselines de risco podem redistribuir significativamente recursos (limites) entre segmentos de clientes.

### 4.1 Aplicação Prática

#### 4.1.1 Por que a análise de sensibilidade importa neste projeto?

&emsp; Em um cenário real, os parâmetros do modelo não são constantes. O banco enfrenta incertezas em múltiplas dimensões:

**Receita esperada (Interchange)**

&emsp; A taxa de interchange ($INT = 1,75\%$) é estabelecida por acordos comerciais com bandeiras de cartão, mas pode sofrer pressão regulatória ou renegociação contratual. Uma mudança de 1,75% para 1,5% reduz a receita esperada de cada cliente em aproximadamente 14%. Isso impacta diretamente a rentabilidade marginal de se conceder limites maiores a clientes de baixo risco, podendo tornar economicamente irracional a alavancagem de 1,7x que hoje é adotada para esse segmento.

**Perdas esperadas (LGD e PD)**

&emsp; O LGD ($LGD = 80\%$) reflete a recuperação histórica em processos de cobrança. Em períodos de crise econômica, como aumentos de desemprego ou renda reduzida, a recuperação tende a cair ainda mais (LGD aumenta), elevando o custo do risco.

&emsp; Simultaneamente, as probabilidades de inadimplência ($PD_i$) podem aumentar de forma geral. Esse efeito duplo amplifica a perda esperada: um cliente com $PD_i = 0,10$ em condições normais pode passar a $PD_i = 0,15$ em recessão, enquanto o $LGD$ sobe de 80% para 90%.

&emsp; A perda esperada daquele cliente, para um limite de R\$ 5.000, taxa de uso de 75% e propensão normalizada $P_i = 0,65$, subiria de R\$ 195,00 para R\$ 329,06, um aumento de 68,8%.

$$\text{Perda}_{\text{base}} = 0{,}80 \times 0{,}10 \times 0{,}75 \times 0{,}65 \times 5{.}000 = 195{,}00$$

$$\text{Perda}_{\text{recessão}} = 0{,}90 \times 0{,}15 \times 0{,}75 \times 0{,}65 \times 5{.}000 = 329{,}06$$

**Taxa de uso (comportamento de consumo)**

&emsp; A premissa adotada (70% a 80% de utilização, sendo 75% a média adotada) reflete padrões observados historicamente. Contudo, a taxa de uso é comportamental e responde a:

* *Mudanças no ciclo econômico:* em períodos de retração, consumo cai, reduzindo $U_i$ e, consequentemente, a receita esperada
* *Saturação do crédito:* se o cliente já possui múltiplos cartões, a taxa marginal de uso pode ser inferior
* *Efeitos de oferecimento:* limites maiores não garantem uso proporcional; o efeito "disponibilidade" pode levar a uso subadditivo

&emsp; Uma redução de 75% para 60% na taxa de uso reduz tanto a receita quanto a perda esperada proporcionalmente, mantendo a razão risco/retorno, embora com menores valores absolutos em ambos os lados.

**Baseline de inadimplência (restrição de portfólio)**

&emsp; O baseline de inadimplência financeira ($B_{fin}$) é usado na restrição de risco agregado:

$$\sum_{i \in C} (PD_i - B_{fin}) \cdot L_i \leq 0$$

&emsp; Este parâmetro reflete a tolerância institucional de risco. Se o banco tiver uma mudança estratégica e desejar tomar mais risco, conseguirá ofertar limites maiores, especialmente aos clientes de baixo risco, aumentando receita mas também risco agregado. Inversamente, um choque de crédito poderia forçar uma redução no $B_{fin}$, contraindo a oferta de limite.

#### 4.1.2 Impactos concretos na tomada de decisão

&emsp; A análise de sensibilidade permite ao banco responder perguntas operacionais críticas:

**Pergunta 1: Qual é a robustez da política atualmente simulada?**

&emsp; Executa-se o modelo sob diferentes cenários (pessimista, base, otimista) para os parâmetros mais incertos: $INT$, $LGD$, $PD_{agregado}$, $U_i$. Para cada cenário, replica-se a otimização e compara-se a solução. Se a política ótima permanece praticamente idêntica entre cenários, ela é robusta. Se muda radicalmente (ex: multiplicadores mudam significativamente entre segmentos, ou a carteira ótima exclui grupos inteiros), a política é frágil e exige revisão mais frequente ou margem de segurança embutida.

&emsp; *Ex:* Se a simulação base sugere oferecer limite máximo a clientes com $PD \leq 0,005$, mas o cenário pessimista (INT 1,5%, LGD 90%, PD global +100 bps) sugere reduzir esse limite em 40%, o gerente de risco deve decidir se reduz a oferta logo (sendo conservador), oferece limite intermediário (50% da simulação base) ou implementa uma recalibração.

**Pergunta 2: Qual parâmetro mais afeta a rentabilidade?**

&emsp; Varia-se um parâmetro de cada vez mantendo os demais fixos, e mede-se a mudança na rentabilidade agregada ($Z$) e no limite médio concedido. Se a rentabilidade é muito sensível a interchange (ex: subir ou descer 0,1% muda $Z$ em > 5%), o banco deve assegurar estabilidade nesse termo contratual. Se é insensível a LGD (ex: mesmo aumentando LGD em 10 pontos percentuais, $Z$ cai < 3%), a incerteza em recuperação é menos crítica.

&emsp; *Ex:* Testes de sensibilidade podem revelar que a rentabilidade é mais sensível a mudanças em $U_i$ (taxa de uso) do que em INT (interchange). Isso indicaria que o banco deve investir mais em compreender e estimular a utilização do cartão do que em renegociar taxas com as bandeiras.

**Pergunta 3: Como mudar a política se um parâmetro se move?**

&emsp; Após identificar sensibilidades críticas, o banco estabelece regras de gatilho. Por exemplo:
- Se taxa de uso cair abaixo de 65%, reduzir multiplicadores por 10% em todos os segmentos
- Se baseline de inadimplência subir para 6%, limitar limites máximos em 30% da capacidade de pagamento
- Se LGD informado subir para 90%, rejeitar clientes com $PD > 0,25$

&emsp; Essas regras são incorporadas em critérios operacionais para aprovação de crédito, evitando que as decisões fiquem descasadas da realidade.

**Pergunta 4: Qual é o pior cenário viável?**

&emsp; A análise de sensibilidade também serve como teste de stress. Coloca-se os parâmetros em seus piores valores plausíveis e verifica-se se a carteira resultante ainda é viável (lucro positivo, risco dentro dos limites). Se mesmo em stress extremo a carteira é lucrativa, há confiança elevada no modelo. Se não, identifica-se quais parâmetros são críticos para a "quebra" da viabilidade, informando onde o banco deve focar monitoramento.

&emsp; *Ex:* Um teste de stress onde INT = 1,2%, LGD = 90%, PD agregado sobe 150 bps e taxa de uso cai para 65% pode revelar que o lucro agregado passa de positivo para breakeven ou pequena perda. Isso sinaliza que em cenários muito adversos, a política precisa ser suspensa ou radicalmente alterada.

#### 4.1.3 Parâmetros prioritários para análise de sensibilidade

&emsp; Dada a complexidade de análise simultânea de todos os parâmetros, recomenda-se priorizar os seguintes:

| Parâmetro | Razão da prioridade | Faixa de variação sugerida |
| --- | --- | --- |
| $INT$ | Define receita bruta; sujeito a negociação e regulação | 1,2% a 2,2% |
| $LGD$ | Incerteza de recuperação; afeta perda esperada | 70% a 90% |
| Taxa de uso agregada ($\bar{U}$) | Comportamental; varia com ciclo econômico | 55% a 85% |
| Baseline de inadimplência ($B_{fin}$) | Reflete apetite de risco; pode ser redef. estratégica | 4,0% a 7,0% |
| $PD_i$ agregada (choque geral) | Reflete condições da economia; afeta carteira toda | -100 bps a +200 bps |
| Multiplicadores ($M_i$) | Definem política de alavancagem por risco | ±30% em torno dos valores base |

#### 4.1.4 Saídas esperadas da análise de sensibilidade

&emsp; Uma análise bem conduzida deve gerar:

1. **Matriz de sensibilidade:** Variações de cada parâmetro (isolado ou combinado) versus impacto em rentabilidade agregada, limite médio por segmento, e número de clientes rejeitados.

2. **Gráficos de tornado:** Ranqueam os parâmetros por magnitude de impacto, facilitando comunicação executiva sobre quais incertezas mais importam.

3. **Tabelas de cenários:** Comparabilidade entre políticas ótimas em cenário base, pessimista, otimista e stress extremo.

4. **Regras de gatilho:** Limiares operacionais por parâmetro que, quando ultrapassados, disparam revisão de política.

5. **Recomendações de monitoramento:** Quais dados devem ser monitorados com maior frequência (ex: diariamente o interchange; semanalmente a taxa de uso; mensalmente o baseline de inadimplência).

#### 4.1.5 Integração com a governança de crédito

&emsp; A análise de sensibilidade não é um exercício analítico isolado, mas um pilar de governança:

* **Documentação:** Toda simulação de sensibilidade, incluindo hipóteses e resultados, é documentada e rastreável para auditoria.

* **Validação periódica:** A cada trimestre (ou quando parâmetros-chave se movem significativamente), a análise é realizada e comparada com a realidade observada. Se os cenários de pior caso ocorrem com frequência, o modelo é recalibrado.

* **Comunicação:** Os resultados de sensibilidade informam atas de comitês de risco e recomendações ao business, conectando análise técnica com decisão estratégica.

* **Flexibilidade:** O modelo é desenhado para ser rápido de reotimizar; mudanças em parâmetros levam a nova política em horas, não semanas.

&emsp; Dessa forma, a análise de sensibilidade transforma o modelo de otimização de uma "solução estática" em uma "ferramenta adaptativa", permitindo ao banco navegar incerteza com mais confiança e rapidez.

### 4.2 Interpretação dos Resultados e Correção de Base Temporal

#### 4.2.1 Diagnóstico: inconsistência temporal entre receita e perda esperada

&emsp; Durante a implementação computacional do modelo e a análise da planilha simuladora, presente na seção 4.3 desta documentação, observou-se que a rentabilidade calculada para clientes muito variados resultava sistematicamente negativa, inclusive para perfis de baixíssimo risco que, intuitivamente, deveriam ser aprovados com folga. A investigação das causas revelou uma **inconsistência de base temporal** entre os componentes da função objetivo.

&emsp; A variável `pd_produto` disponibilizada nos dados, como é padrão em modelos de *credit scoring* baseados em IFRS 9 e nas diretrizes de Basileia, representa a **probabilidade de inadimplência em horizonte de 12 meses** (PD anual). Esse é o horizonte convencional para modelos de risco de crédito, pois captura o ciclo completo de comportamento do cliente ao longo de um ano.

&emsp; A taxa de interchange ($INT = 1,75\%$), por outro lado, é cobrada **a cada ciclo de uso mensal** do cartão. Na formulação original, a receita era calculada para um único ciclo, enquanto a perda esperada era calculada com a PD anual. Isso criava uma assimetria estrutural: a perda esperada embutia 12 meses de risco, mas a receita capturava apenas 1 mês de retorno. O efeito era uma penalização artificial e sistemática da rentabilidade de todos os clientes.

**Ilustração da assimetria:**

&emsp; Para um cliente com $PD_i = 0,12$ (anual), $U_i = 0,75$, $L_i = R\$ 5.000$, $LGD = 80\%$, $INT = 1,75\%$ e $P_i = 0,65$:

| Componente | Formulação anterior | Valor | Base temporal |
| --- | --- | --- | --- |
| Receita esperada | $P_i \cdot U_i \cdot INT \cdot L_i$ | R\$ 42,66 | **1 mês** |
| Perda esperada | $LGD \cdot PD_i \cdot U_i \cdot P_i \cdot L_i$ | R\$ 234,00 | **12 meses (anual)** |
| Rentabilidade ($c_i \cdot L_i$) | receita − perda | **−R\$ 191,34** | Incomparável |

&emsp; A receita de R\$ 42,66 representa o retorno de interchange de um único mês, enquanto a perda de R\$ 234,00 representa o custo esperado de inadimplência ao longo de um ano inteiro. Comparar esses dois valores diretamente é matematicamente inválido, é como comparar o lucro de um dia com o custo de um ano.

#### 4.2.2 Correção aplicada: anualização da receita

&emsp; A solução adotada foi **anualizar a receita de interchange**, multiplicando-a por 12, de modo que ambos os componentes da função objetivo passem a estar expressos na mesma base temporal (anual). A função objetivo corrigida é:

$$\max Z = \sum_{i \in C} L_i \cdot \left[ 12 \cdot P_i \cdot U_i \cdot INT - LGD \cdot PD_i \cdot U_i \cdot P_i \right]$$

&emsp; O coeficiente de rentabilidade por cliente passa a ser:

$$c_i = 12 \cdot P_i \cdot U_i \cdot INT - LGD \cdot PD_i \cdot U_i \cdot P_i$$

&emsp; Aplicando a correção ao mesmo cliente do exemplo anterior:

| Componente | Formulação corrigida | Valor | Base temporal |
| --- | --- | --- | --- |
| Receita esperada anual | $12 \cdot P_i \cdot U_i \cdot INT \cdot L_i$ | R\$ 511,88 | **12 meses** |
| Perda esperada anual | $LGD \cdot PD_i \cdot U_i \cdot P_i \cdot L_i$ | R\$ 234,00 | **12 meses** |
| Rentabilidade ($c_i \cdot L_i$) | receita − perda | **+R\$ 277,88** | Comparável |

&emsp; O cliente passa de uma aparente perda de R\$ 191,34 para um lucro real de R\$ 277,88 ao ano, uma diferença de quase R\$ 470 causada exclusivamente pela inconsistência de base temporal, não por qualquer mudança nos dados ou nas premissas de risco.

#### 4.2.3 Impacto na função objetivo e nas restrições

&emsp; A correção afeta exclusivamente o componente de receita da função objetivo. As **restrições do modelo permanecem inalteradas**, pois:

- A restrição de capacidade de pagamento ($L_i \leq M_{g(i)} \cdot CP_i$) é puramente estrutural e independente de horizonte temporal.
- A restrição de risco da carteira ($\sum (PD_i - B_{fin}) \cdot L_i \leq 0$) usa a PD diretamente, sem produto com receita, portanto não é afetada pelo fator 12.
- Os limites operacionais ($L_i \in \{0\} \cup [L_{min}, L_{max}]$) são definições de domínio, igualmente independentes.

&emsp; A síntese da formulação corrigida (seção 2.8) passa a ser:

$$\max Z = \sum_{i \in C} L_i \cdot \left[ 12 \cdot P_i \cdot U_i \cdot INT - LGD \cdot PD_i \cdot U_i \cdot P_i \right]$$

Sujeito a:

1. **Faixa Operacional:** $L_i \in \{0\} \cup [L_{min}, L_{max}]$
2. **Capacidade de Pagamento e Risco:** $L_i \leq M_{g(i)} \cdot CP_i, \quad \forall i \in C$
3. **Equilíbrio de Risco da Carteira:** $\sum_{i \in C} (PD_i - B_{fin}) \cdot L_i \leq 0$

#### 4.2.4 Impacto na viabilidade da carteira

&emsp; A correção transforma qualitativamente os resultados do modelo. Com a formulação anterior, a condição de viabilidade para aprovação de um cliente (coeficiente positivo) exigia que a receita mensal superasse a perda esperada anual, um critério impossível de cumprir na prática. Com a formulação corrigida, ambos os lados são anuais e o $P_i$ aparece em ambos os termos, cancelando-se algebricamente na condição de break-even:

$$12 \cdot P_i \cdot U_i \cdot INT = LGD \cdot PD_i \cdot U_i \cdot P_i$$

$$INT_{BE} = \frac{LGD \times PD_i}{12}$$

&emsp; Importante notar que, com $P_i$ presente em ambos os termos, ele se cancela na condição de break-even. O limiar de viabilidade passa a depender apenas de $LGD$, $PD_i$ e do fator 12, tornando a análise mais direta e a viabilidade do cliente determinada exclusivamente pelo seu risco de inadimplência em relação ao interchange disponível.

&emsp; Para o cliente com $PD_i = 0,12$ e $LGD = 80\%$:

$$INT_{BE} = \frac{0{,}80 \times 0{,}12}{12} = \frac{0{,}096}{12} = 0{,}008 = 0{,}80\%$$

&emsp; O cliente é rentável com qualquer interchange acima de 0,80%, muito abaixo dos 1,75% praticados. A tabela abaixo resume os break-evens por faixa de risco:

| Faixa de PD | $PD_i$ ref. | $INT_{BE} = LGD \times PD / 12$ | Viável com INT = 1,75%? |
| --- | --- | --- | --- |
| $PD \leq 0,005$ | 0,003 | 0,02% | Sim, ampla margem |
| $0,010 < PD \leq 0,025$ | 0,018 | 0,12% | Sim |
| $0,050 < PD \leq 0,100$ | 0,075 | 0,50% | Sim |
| $0,100 < PD \leq 0,150$ | 0,125 | 0,83% | Sim |
| $0,150 < PD \leq 0,200$ | 0,175 | 1,17% | Sim, margem estreita |
| $0,200 < PD \leq 0,300$ | 0,250 | 1,67% | Sim, margem muito estreita |
| $PD > 0,400$ | 0,450 | 3,00% | Nao, acima dos 1,75% praticados |

&emsp; A tabela revela que a grande maioria dos clientes passa a ser viável após a correção temporal. Os clientes inviáveis são aqueles com PD muito alta ($PD \gtrsim 0,26$ dado $INT = 1,75\%$ e $LGD = 80\%$), o que é coerente com a prática do mercado de cartão de crédito.

#### 4.2.5 Lições para governança e validação de modelos

&emsp; Este episódio ilustra um risco recorrente em modelagem quantitativa aplicada: a **inconsistência de horizonte temporal entre variáveis de fontes distintas**. Scores de risco (PD) são tipicamente produzidos em base anual por bureaus de crédito e modelos internos, enquanto métricas de receita (interchange, taxas mensais) são naturalmente expressas por ciclo de faturamento. Quando essas variáveis são combinadas sem uniformização explícita, os resultados podem ser sistematicamente enviesados, e o viés pode ser difícil de detectar sem análise empírica dos resultados.

&emsp; As práticas de governança recomendadas para evitar este tipo de problema são:

* **Documentar explicitamente o horizonte temporal de cada parâmetro** na especificação do modelo, antes da implementação.
* **Validar a sanidade dos resultados** com casos de referência conhecidos: se clientes de baixíssimo risco estão sendo rejeitados, algo está errado no modelo, não nos clientes.
* **Realizar testes de dimensionalidade**, verificando se todos os termos de uma expressão estão nas mesmas unidades antes de somá-los ou compará-los.
* **Incorporar revisão de resultados extremos** como etapa formal do processo de modelagem: rentabilidade negativa generalizada é sinal de alerta, não conclusão.

### 4.3 Simulador de Sensibilidade e Estratégia de Concessão

#### 4.3.1 Propósito e Justificativa

&emsp; A planilha simuladora de sensibilidade foi desenvolvida como uma ferramenta de transposição entre a teoria estatística e a execução operacional. A sua criação justifica-se pela necessidade de testar a robustez da Função Objetivo ($Z$) e das Restrições de Portfólio sob condições dinâmicas de mercado.

&emsp; Diferente de uma calculadora comum, esta planilha funciona como um ambiente de stress testing, onde é possível alterar premissas globais, como o percentual de perda em caso de incumprimento (LGD) ou a receita de Interchange, e observar o impacto imediato na viabilidade financeira de cada faixa de risco (G1 a G10).

[Clique aqui](https://docs.google.com/spreadsheets/d/1fsBJQzx4EJV4qB-PSUlNBnQTlM8qMN6Q2dS7lqE9Cnw/edit?usp=sharing) para acessar a planilha na íntegra. Crie uma cópia para modificar seus parâmetros livremente.

#### 4.3.2 Estrutura e Dinamismo

&emsp; A arquitetura da planilha foi desenhada para garantir a integridade dos dados através de três camadas interdependentes:

- **Centralização de Parâmetros:** Todas as fórmulas de rentabilidade e risco estão ligadas às abas "Resumo do Modelo" e "Política de multiplicadores". Isso permite que a estratégia de risco seja alterada de forma centralizada (ex: ajustando o baseline de inadimplência financeira $B_{fin}$ ou alterando os multiplicadores de alavancagem), sem a necessidade de editar fórmulas individuais.

<div align="center">
  <sub>Figura 1: Aba de Resumo do modelo</sub><br>
  <img src="../assets/resumo_modelo.png" alt="Aba de Resumo do modelo" style="max-width:100%; height:auto;">
  <br><sup>Fonte: Autoria própria (2026).</sup>
</div>

<div align="center">
  <sub>Figura 2: Aba de Política de multiplicadores</sub><br>
  <img src="../assets/parametros.png" alt="Aba de Política de multiplicadores" style="max-width:100%; height:auto;">
  <br><sup>Fonte: Autoria própria (2026).</sup>
</div>

- **Cenários de Stress (Impacto Macroeconômico):** O simulador integra quatro cenários (Base, Pessimista, Otimista e Stress Regulatório) via funções de busca dinâmica. Isso permite ao analista de política de crédito prever em que ponto uma carteira lucrativa se torna deficitária perante um choque de mercado.

<div align="center">
  <sub>Figura 3: Seção de cenários</sub><br>
  <img src="../assets/risco.png" alt="Seção de cenários" style="max-width:100%; height:auto;">
  <br><sup>Fonte: Autoria própria (2026).</sup>
</div>

- **Lógica Decisória Binária:** O campo de Status automatiza a regra de concessão, aprovando o limite apenas se houver convergência entre lucro marginal positivo e conformidade com o teto de risco do banco.

<div align="center">
  <sub>Figura 4: Aba de Análise de sensibilidade</sub><br>
  <img src="../assets/analise.png" alt="Aba de Análise de sensibilidade" style="max-width:100%; height:auto;">
  <br><sup>Fonte: Autoria própria (2026).</sup>
</div>

&emsp; Na tabela mais abaixo da imagem na figura 4, é possível ver 15 clientes. A primeira linha (linha 10) detalha um cliente-exemplo base. A partir daí, todas as alterações feitas, mudando diferentes fatores, como a probabilidade de inadimplência e propensão a contratação, foram coloridas de rosa.

<div align="center">
  <sub>Figura 5: Análise de sensibilidade com clientes reais do Banco Pan</sub><br>
  <img src="../assets/clientes_reais.png" alt="Análise de sensibilidade com clientes reais do Banco Pan" style="max-width:100%; height:auto;">
  <br><sup>Fonte: Autoria própria (2026).</sup>
</div>

&emsp; Na figura 5, é possível ver uma tabela semelhante, mas utilizando dados reais do banco de dados fornecido pelo parceiro. A análise de sensibilidade, aplicada ao cenário real, ajuda a perceber o quanto cada cliente está sendo rentável para o banco, e pode motivar possíveis tomadas de decisão dos analistas de crédito.

&emsp; A escolha dos 15 clientes analisados foi feita de forma aleatória. Mais detalhes dessa análise dos dados podem ser encontrados no documento `analise_exploratoria.md` e no jupyter notebook presente em `notebooks/notebook.ipynb`.

&emsp; Com essas mudanças, comparando com o cenário-base, é possível ver se a rentabilidade aumenta ou diminui, bem como também a variação da contribuição da inadimplência financeira e o Status.

**Tabelas pós-alteração**

&emsp; Após realizar as alterações na função objetivo descritas na seção 4.2, os valores das tabelas de análise de sensibilidade foram positivamente alterados. As figuras 6 e 7 abaixo mostram as tabelas com os valores atualizados. É possível notar que a rentabilidade por cliente ficou bem mais positiva do que anteriormente. Também foram adicionados gráficos de barras e de dispersão para melhor visualização dos dados.

<div align="center">
  <sub>Figura 6: Análise de sensibilidade com clientes reais do Banco Pan (pós alteração)</sub><br>
  <img src="../assets/reais_pos_alteracao.png" alt="Análise de sensibilidade com clientes reais do Banco Pan (pós alteração)" style="max-width:100%; height:auto;">
  <br><sup>Fonte: Autoria própria (2026).</sup>
</div>

<div align="center">
  <sub>Figura 7: Análise de sensibilidade com clientes fictícios do Banco Pan (pós alteração)</sub><br>
  <img src="../assets/ficticios_pos_alteracao.png" alt="Análise de sensibilidade com clientes fictícios do Banco Pan (pós alteração)" style="max-width:100%; height:auto;">
  <br><sup>Fonte: Autoria própria (2026).</sup>
</div>

&emsp; Para operacionalizar a análise de sensibilidade com dados reais, foi construída uma aba de configuração do Solver (Figuras 8 e 9) contendo os 15 clientes selecionados da base do parceiro, com suas respectivas probabilidades de inadimplência, propensões normalizadas, capacidades de pagamento e multiplicadores de alavancagem. As células da coluna $L_i$​ são as variáveis de decisão otimizadas pelo Solver, e a função objetivo $Z$ e a restrição de risco da carteira são calculadas automaticamente a partir dos parâmetros centralizados na aba "Resumo do Modelo".

<div align="center">
  <sub>Figura 8: Aba de solver</sub><br>
  <img src="../assets/solver.png" alt="Parâmetros no open solver" style="max-width:100%; height:auto;">
  <br><sup>Fonte: Autoria própria (2026).</sup>
</div>

<div align="center">
  <sub>Figura 9: Tabela do solver</sub><br>
  <img src="../assets/tabela_solver.png" alt="Tabela do solver" style="max-width:100%; height:auto;">
  <br><sup>Fonte: Autoria própria (2026).</sup>
</div>

&emsp; Um ajuste necessário para viabilizar a solução foi a calibração do baseline de inadimplência financeira $B_{fin}$​. O valor original de 5,53%, extraído dos dados históricos do parceiro, tornava o modelo inviável com os 15 clientes selecionados, pois todos possuem PD acima desse patamar, o que saturava a restrição de risco independentemente dos limites concedidos. Após testes, identificou-se que $B_{fin} = 7,23\%$ é o menor valor que permite solução ótima com esse conjunto de clientes, sendo adotado como parâmetro do exercício. Essa calibração reflete uma tolerância de risco ligeiramente superior à histórica, justificável pelo perfil da amostra selecionada.

&emsp; O modelo foi resolvido utilizando o algoritmo Simplex LP via solver CBC, gerando a solução ótima com $Z = R\$ 851{,}66$ e a restrição de risco da carteira ativa (folga zero). A partir dessa solução, foi gerado o Relatório de Sensibilidade (Figuras 10 e 11), que apresenta, para cada variável de decisão $L_i$​, o valor ótimo encontrado, o custo reduzido e os intervalos permissíveis do coeficiente objetivo, e para cada restrição, o preço sombra, o RHS e os intervalos de validade. A análise detalhada desses resultados é apresentada nas seções 4.4 e 4.5.

<div align="center">
  <sub>Figura 10: Relatório de sensibilidade</sub><br>
  <img src="../assets/relatorio_1.png" alt="Relatório de sensibilidade" style="max-width:100%; height:auto;">
  <br><sup>Fonte: Autoria própria (2026).</sup>
</div>

<div align="center">
  <sub>Figura 11: Relatório de sensibilidade (restrições)</sub><br>
  <img src="../assets/relatorio_2.png" alt="Relatório de sensibilidade (restrições)" style="max-width:100%; height:auto;">
  <br><sup>Fonte: Autoria própria (2026).</sup>
</div>

#### 4.3.3 Contribuições para a Análise de Risco

&emsp; A utilização desta ferramenta traz contribuições analíticas fundamentais para a defesa do projeto:

- **Identificação de Clientes:** Através da métrica de Contribuição da Inadimplência Financeira, o simulador permite identificar clientes que, apesar de gerarem lucro ($Z > 0$), possuem um PD superior ao $B_{fin}$. Estes clientes são classificados como "Revisar", pois o seu crescimento descontrolado no portfólio violaria a restrição central de segurança.

- **Ajuste de Alavancagem Conservadora:** A planilha demonstra matematicamente que a alavancagem de 1,70x (G1, para $PD_i \leq 0,005$) só é sustentável em níveis de risco excepcionalmente baixo. Para perfis de maior risco, o simulador valida a necessidade de multiplicadores progressivamente reduzidos (de 0,55x a 0,20x para faixas de maior PD) para evitar a destruição de valor, refletindo a tabela de 10 faixas definida na seção 2.7.

- **Ponderação pela Propensão ($P_i$):** A propensão contratual como peso na função objetivo, tanto na receita quanto na perda esperada, permite que o modelo priorize clientes com maior probabilidade de aceitar a oferta e maior impacto econômico esperado, otimizando o ROE (Return on Equity) da operação.

- **Visibilidade do Ponto de Equilíbrio (Break-even):** A análise permite visualizar com clareza o trade-off entre receita e risco, servindo como base técnica para futuras negociações de taxas de interchange ou políticas de recuperação de crédito.

### 4.4 Variações na Função Objetivo

&emsp; A função objetivo do modelo de concessão de crédito é composta por múltiplos componentes (interchange, taxa de uso, probabilidade de inadimplência, LGD, propensão) que determinam a rentabilidade esperada. Uma análise de sensibilidade na função objetivo investiga como mudanças nestes coeficientes alteram a solução ótima, ou seja, quais limites são ofertados a cada cliente e qual é a rentabilidade total da carteira.

#### 4.4.1 Conceito e importância

&emsp; Lembre-se da função objetivo, já com a correção de uniformização temporal descrita na seção 4.2:

$$\max Z = \sum_{i \in C} L_i \cdot \left[ 12 \cdot P_i \cdot U_i \cdot INT - LGD \cdot PD_i \cdot U_i \cdot P_i \right]$$

&emsp; O fator 12 anualiza a receita de interchange para que ela seja comparável à perda esperada, que já está expressa em base anual via $PD_i$. Note que $P_i$ aparece em ambos os termos, tanto na receita quanto na perda, ponderando o retorno esperado pela propensão do cliente a contratar o produto. Os coeficientes do limite de cada cliente ($L_i$) são:

$$c_i = P_i \cdot U_i \cdot \left( 12 \cdot INT - LGD \cdot PD_i \right)$$

&emsp; Esta forma fatorada evidencia que o sinal de $c_i$ depende exclusivamente da comparação entre $12 \cdot INT$ (receita anualizada por unidade de uso) e $LGD \cdot PD_i$ (perda esperada por unidade de uso), a propensão $P_i$ apenas escala a magnitude, sem alterar a direção da decisão. Se este coeficiente variar (por mudança em INT, LGD ou PD), a solução ótima pode mudar radicalmente:

- Se o coeficiente é alto e positivo, o cliente é altamente rentável; deve receber limite máximo
- Se o coeficiente fica negativo, o cliente vira um "custo líquido"; deve ser rejeitado
- Se o coeficiente reduz marginalmente, o limite concedido pode reduzir, mas o cliente continua rentável

#### 4.4.2 Exemplo numérico aplicado

&emsp; Considere um cliente hipotético com os seguintes dados:

| Parâmetro | Valor Atual | Descrição |
| --- | --- | --- |
| $P_i$ | 0,65 | Propensão normalizada |
| $U_i$ | 0,75 | Taxa de uso |
| $PD_i$ | 0,12 | Probabilidade de inadimplência **anual** |
| $INT$ | 1,75% | Taxa de interchange por ciclo mensal |
| $LGD$ | 80% | Loss Given Default |
| $CP_i$ | R\$ 5.000 | Capacidade de pagamento |
| $M_{g(i)}$ | 1,10 | Multiplicador (faixa $0,10 < PD \leq 0,15$) |

**Cenário Base:**

$$c_i^{base} = 0{,}65 \times 0{,}75 \times (12 \times 0{,}0175 - 0{,}80 \times 0{,}12)$$
$$c_i^{base} = 0{,}4875 \times (0{,}210 - 0{,}096) = 0{,}4875 \times 0{,}114 = +0{,}05558$$

&emsp; O coeficiente é *positivo*: cada real concedido a este cliente gera retorno líquido anual de aproximadamente 5,6 centavos. Com limite de $1{,}10 \times 5.000 = R\$ 5.500$, a rentabilidade esperada deste cliente seria de aproximadamente R\$ 305,66 ao ano. O cliente seria aprovado.

**Cenário Pessimista (INT cai para 1,5%, PD sobe para 0,25):**

$$c_i^{pessimista} = 0{,}65 \times 0{,}75 \times (12 \times 0{,}0150 - 0{,}80 \times 0{,}25)$$
$$c_i^{pessimista} = 0{,}4875 \times (0{,}180 - 0{,}200) = 0{,}4875 \times (-0{,}020) = -0{,}00975$$

&emsp; Marginalmente negativo, o cliente passa a ser rejeitado. Note que com Pi na perda, variações moderadas de PD (como de 0,12 para 0,15) não são suficientes para rejeitar o cliente; é necessária uma deterioração mais expressiva do risco (PD próxima a 0,25 com queda de interchange) para que o coeficiente vire negativo.

**Cenário Otimista (INT sobe para 2,0%, PD cai para 0,08):**

$$c_i^{otimista} = 0{,}65 \times 0{,}75 \times (12 \times 0{,}0200 - 0{,}80 \times 0{,}08)$$
$$c_i^{otimista} = 0{,}4875 \times (0{,}240 - 0{,}064) = 0{,}4875 \times 0{,}176 = +0{,}08580$$

&emsp; Coeficiente positivo e mais robusto. O cliente seria aprovado com folga, gerando aproximadamente R\$ 471,90 de retorno anual no limite de R\$ 5.500.

**Interpretação para decisão:**

&emsp; Com a formulação corrigida, incluindo $P_i$ na perda esperada e anualização da receita, a carteira passa a apresentar coeficientes positivos para a grande maioria dos clientes de risco baixo a moderado. A análise de sensibilidade passa a distinguir com precisão os poucos segmentos que de fato destroem valor (PD muito alta), separando-os dos que são viáveis mesmo em cenários pessimistas.

#### 4.4.3 Análise de break-even do coeficiente

&emsp; O *break-even* ocorre quando $c_i = 0$. Com a formulação fatorada:

$$P_i \cdot U_i \cdot (12 \cdot INT - LGD \cdot PD_i) = 0$$

&emsp; Como $P_i > 0$ e $U_i > 0$, o break-even depende exclusivamente do parêntese:

$$12 \cdot INT = LGD \cdot PD_i \quad \Rightarrow \quad INT_{BE} = \frac{LGD \times PD_i}{12}$$

&emsp; Importante: $P_i$ cancela algebricamente, o que significa que a viabilidade econômica de um cliente é determinada pelo seu risco ($PD_i$) e pelo retorno unitário ($INT$), independentemente da sua propensão. A propensão afeta apenas a magnitude do lucro ou da perda, não a direção da decisão de concessão.

&emsp; Para o cliente hipotético ($PD_i = 0,12$, $LGD = 80\%$):

$$INT_{BE} = \frac{0{,}80 \times 0{,}12}{12} = \frac{0{,}096}{12} = 0{,}008 = 0{,}80\%$$

&emsp; O cliente é rentável com qualquer interchange acima de 0,80%, bem abaixo dos 1,75% praticados. Para um cliente de risco moderado-alto (ex: $PD_i = 0,25$):

$$INT_{BE} = \frac{0{,}80 \times 0{,}25}{12} = \frac{0{,}200}{12} \approx 0{,}0167 = 1{,}67\%$$

&emsp; Este cliente exigiria interchange de 1,67%, marginalmente abaixo dos 1,75% praticados, portanto ainda viável com folga mínima. Para um cliente de risco muito alto (ex: $PD_i = 0,45$):

$$INT_{BE} = \frac{0{,}80 \times 0{,}45}{12} = \frac{0{,}360}{12} = 0{,}030 = 3{,}00\%$$

&emsp; Interchange break-even de 3,00%, inviável com os 1,75% praticados. A tabela abaixo resume os break-evens por faixa de risco:

| Faixa de PD | $PD_i$ ref. | $INT_{BE} = LGD \times PD / 12$ | Viável com INT = 1,75%? |
| --- | --- | --- | --- |
| $PD \leq 0,005$ | 0,003 | 0,02% | Sim, ampla margem |
| $0,010 < PD \leq 0,025$ | 0,018 | 0,12% | Sim |
| $0,050 < PD \leq 0,100$ | 0,075 | 0,50% | Sim |
| $0,100 < PD \leq 0,150$ | 0,125 | 0,83% | Sim |
| $0,150 < PD \leq 0,200$ | 0,175 | 1,17% | Sim, margem estreita |
| $0,200 < PD \leq 0,300$ | 0,250 | 1,67% | Sim, margem muito estreita |
| $PD > 0,400$ | 0,450 | 3,00% | Nao, acima dos 1,75% praticados |

&emsp; A tabela confirma que a correção temporal e a inclusão de $P_i$ na perda produzem um modelo bem calibrado: a fronteira de inviabilidade ocorre em PD elevadas (acima de aproximadamente 0,26), condizente com a prática de mercado.

### 4.5 Restrições e Preços Sombra

&emsp; Em otimização linear, as restrições delimitam a região viável de soluções. A análise de sensibilidade sobre as restrições fornece dois tipos complementares de informação: o que se extrai dos **limites (RHS) das restrições**, o quanto cada restrição está sendo aproveitada ou tem folga na solução ótima, e o que se obtém dos **preços sombra**, o valor marginal de relaxar cada restrição em uma unidade. Compreender ambos é essencial para decisões operacionais de crédito.

#### 4.5.1 O que revelam os limites das restrições

&emsp; Cada restrição do modelo possui um **lado direito (RHS)** que define sua fronteira. A análise dos limites investiga duas perguntas:

**1. A restrição está ativa ou tem folga?**

Uma restrição está **ativa** (*binding*) quando a solução ótima a atinge exatamente, não há margem sobrando. Uma restrição tem **folga** (*slack > 0*) quando a solução ótima fica aquém do limite, significando que aquela fronteira não está limitando a decisão no momento.

| Situação | Significado prático |
| --- | --- |
| Restrição **ativa** (folga = 0) | O limite está sendo uma barreira real; relaxá-lo permitiria uma solução melhor |
| Restrição **inativa** (folga > 0) | O limite não restringe a solução atual; apertá-lo não mudaria o resultado até certo ponto |

**2. O que muda se o limite (RHS) for alterado?**

Variar o RHS de uma restrição ativa é equivalente a mudar a política ou tolerância do banco. No modelo de concessão de crédito, isso tem interpretação direta:

- **Aumentar $B_{fin}$** (tolerância de risco da carteira): permite aprovar clientes com PD maior, expandindo carteira e potencialmente a rentabilidade, mas assumindo mais risco esperado.
- **Reduzir $L_{max}$** (teto de limite operacional): restringe a oferta de limite mesmo a clientes de baixo risco; pode ser imposto por regulação ou política interna.
- **Alterar $M_{g(i)} \cdot CP_i$** (capacidade de pagamento por cliente): equivale a reavaliar a renda estimada ou a política de multiplicador; afeta quantos clientes chegam ao teto de capacidade.

**Exemplo numérico, limites das restrições:**

&emsp; Considere a restrição de risco da carteira com os 15 clientes do modelo ($B_{fin} = 7,23\%$, valores da solução ótima obtida via Solver):

$$\sum_{i \in C} (PD_i - B_{fin}) \cdot L_i \leq 0$$

&emsp; Na solução ótima encontrada, o somatório $\sum (PD_i - B_{fin}) \cdot L_i = 0$ exatamente, a restrição está **ativa**, com folga zero. O banco está operando no limite máximo de risco tolerado: qualquer acréscimo de limite a um cliente com $PD_i > B_{fin}$ só seria possível reduzindo o limite de outro cliente de risco mais baixo. Isso é evidenciado pelo Cliente 10, que recebeu limite intermediário de R\$ 2.765, valor determinado precisamente para que a restrição de risco feche em zero.

&emsp; As restrições de capacidade de pagamento dos clientes com coeficiente positivo e PD abaixo de $B_{fin}$ (C03, C06, C08, C11, C12) estão **ativas**, esses clientes receberam o limite máximo permitido. Os demais, com PD acima de $B_{fin}$, ficaram no piso mínimo de R\$ 200 para não pressionar a restrição de risco.

| Restrição | Folga na Solução Ótima | Status | Interpretação |
| --- | --- | --- | --- |
| Risco da carteira ($B_{fin} = 7,23\%$) | 0 | **Ativa** | Gargalo real; banco opera no limite máximo de risco tolerado |
| Limite máximo operacional ($L_{max}$) | Alta (nenhum cliente atingiu R\$ 25k) | Inativa | Teto não restringe; capacidade de pagamento é o gargalo secundário |
| Capacidade de pagamento ($PD_i < B_{fin}$) | 0 | **Ativa** | Clientes de baixo risco receberam limite máximo permitido |
| Capacidade de pagamento ($PD_i > B_{fin}$) | Alta (limitados ao piso) | Inativa | Restrição de risco os força ao mínimo antes da capacidade |

#### 4.5.2 O que revelam os preços sombra

&emsp; O **preço sombra** (ou **multiplicador dual**) de uma restrição ativa mede o ganho marginal na função objetivo ($Z$) obtido ao relaxar o RHS dessa restrição em uma unidade. Ele responde: *"Quanto a rentabilidade da carteira aumentaria se eu pudesse ampliar este limite em uma unidade?"*

**Interpretação formal:**

- Se $\lambda > 0$: a restrição está ativa e limitando a solução; relaxá-la aumenta $Z$.
- Se $\lambda = 0$: a restrição está inativa (tem folga); alterá-la não muda $Z$ no intervalo atual.
- O preço sombra é válido apenas dentro de um **intervalo de RHS**, fora dele, a base de variáveis ativas muda e o preço sombra deixa de ser constante.

**Preços sombra das restrições do modelo (resultado do Solver):**

&emsp; Na solução ótima com os 15 clientes e $B_{fin} = 7,23\%$, os preços sombra obtidos foram:

- **Restrição de risco da carteira:** $\lambda_{risco} = 1{,}3903$, a restrição está **ativa** (folga zero), e este é o resultado mais rico do relatório: cada aumento de 1 ponto percentual no $B_{fin}$ (de 7,23% para 8,23%) geraria aproximadamente R\$ 1.390 adicionais de rentabilidade total da carteira. O risco é, de fato, o gargalo da solução.
- **Restrições de capacidade dos clientes com $PD_i < B_{fin}$ (no teto):** $\lambda_i = c_i - \lambda_{risco} \cdot (PD_i - B_{fin})$, esses clientes têm PD abaixo do baseline, de modo que ampliar sua capacidade de pagamento alivia simultaneamente a restrição de risco, gerando retorno duplo.
- **Restrições de capacidade dos clientes com $PD_i > B_{fin}$ (no piso):** $\lambda_i = 0$, aumentar a capacidade de pagamento desses clientes não gera ganho, pois a restrição de risco os impede de receber mais limite independentemente da renda.

**Exemplo aplicado, preço sombra de risco e de capacidade:**

&emsp; O Cliente 08 ($PD_i = 0,080$, $c_i = 0,03789$) está no teto com limite R\$ 4.080. Como $PD_i < B_{fin}$, cada real adicional de limite concedido a ele **reduz** a pressão sobre a restrição de risco (contribuição negativa ao somatório). Seu preço sombra de capacidade é $\lambda_8 = 0,03789 - 1{,}3903 \times (0{,}080 - 0{,}0723) \approx 0{,}02718$, ou seja, cada R\$ 1.000 adicional de capacidade de pagamento vale aproximadamente R\$ 27,18 de rentabilidade.

&emsp; Já o Cliente 01 ($PD_i = 0,126 > B_{fin}$) está no piso com R\$ 200. Aumentar sua renda estimada não o ajuda, a restrição de risco o manteria no mínimo de qualquer forma.

#### 4.5.3 Exemplo numérico integrado: limites e preços sombra

&emsp; Os valores abaixo são extraídos diretamente da solução ótima do Solver com os 15 clientes do modelo ($LGD = 80\%$, $B_{fin} = 7,23\%$, $INT = 1,75\%$, $Z = R\$ 851{,}66$):

| Restrição | Valor Final | Folga | Preço Sombra ($\lambda$) | Interpretação conjunta |
| --- | --- | --- | --- | --- |
| Risco da carteira ($B_{fin} = 7,23\%$) | 0 | 0 (ativa) | 1,3903 | Gargalo real: cada +1% em $B_{fin}$ vale R\$ 1.390 de rentabilidade |
| Limite máximo operacional ($L_{max}$) | Nenhum no teto | Alta | 0 | Inativa: capacidade de pagamento é o gargalo secundário |
| Cap. pagamento, Cliente 08 ($PD = 0,080$) | R\$ 4.080 | 0 | 0,02718 | Ativa: cliente de baixo risco alivia restrição de risco ao crescer |
| Cap. pagamento, Cliente 12 ($PD = 0,078$) | R\$ 5.100 | 0 | 0,02662 | Ativa: menor PD da carteira, maior benefício marginal por real de renda |
| Cap. pagamento, Cliente 10 ($PD = 0,103$, intermediário) | R\$ 2.765 |, |, | Na restrição de risco: limite calibrado para fechar a restrição em zero |
| Cap. pagamento, Cliente 01 ($PD = 0,126 > B_{fin}$) | R\$ 200 | 5.365 | 0 | Inativa: PD acima do baseline força piso independente de renda |

**Leitura integrada:**

- A restrição de risco é o **único gargalo real** da carteira, com preço sombra de 1,3903. Qualquer expansão da carteira passa necessariamente por aumentar o $B_{fin}$ ou substituir clientes de PD alta por clientes de PD mais baixa.
- Os clientes com $PD_i < B_{fin}$ (C03, C06, C08, C11, C12) têm preços sombra de capacidade positivos e decrescentes conforme a PD sobe, quanto menor a PD, mais valioso é o aumento de renda, pois o cliente alivia a restrição de risco ao mesmo tempo que gera mais receita.
- O Cliente 10 ($PD = 0,103$) ficou em valor intermediário de R\$ 2.765, nem no teto nem no piso, porque é exatamente o cliente que "fecha" a restrição de risco: seu limite foi calibrado pelo solver para que a soma $(PD_i - B_{fin}) \cdot L_i$ da carteira inteira iguale zero.
- Os clientes com $PD_i > B_{fin}$ estão no piso de R\$ 200 com preço sombra zero: aumentar a renda estimada deles não tem efeito, pois a restrição de risco os impede de receber mais limite de qualquer forma.

#### 4.5.4 Intervalo de validade do preço sombra

&emsp; Preços sombra são válidos apenas dentro de um intervalo do RHS ao redor da solução ótima. Se o limite for alterado além desse intervalo, a base de variáveis ativas muda e o preço sombra deixa de ser constante.

&emsp; Para a restrição de risco da carteira, a análise de perturbação indica que o preço sombra permanece em zero para acréscimos de até 0,15 no RHS e reduções de até 0,04. Fora desse intervalo, a restrição pode tornar-se ativa (em caso de redução agressiva do $B_{fin}$) ou irrelevante por outras razões estruturais.

&emsp; Conhecer esses intervalos permite ao banco saber até onde pode ajustar a política, por exemplo, reduzir o $B_{fin}$ para ser mais conservador, sem precisar reotimizar o modelo inteiro.

### 4.6 Tomada de Decisão em Ambiente Real

&emsp; As análises de coeficientes da função objetivo, preços sombra e intervalos de sensibilidade não são exercícios teóricos: formam a base de decisões operacionais em contextos de incerteza.

#### 4.6.1 Cenários com variações de demanda

**Situação Real:**

&emsp; O mercado de cartão de crédito é altamente sensível a ciclos econômicos. Em retração, dois efeitos ocorrem simultaneamente:

1. **A propensão a contratar cartão cai**: menos clientes chegam solicitando limite
2. **A qualidade de risco piora**: clientes que chegam têm PD mais alta (renda reduzida, desemprego)

**Como a análise de sensibilidade apoia decisão:**

- Executar análise de cenários com diferentes distribuições de PD (atual vs. recessão)
- Medir, para cada cenário, qual é a política ótima e qual é o preço sombra de risco
- Se em recessão o preço sombra de risco sobe além de 1,3903 (valor atual), isso sinaliza que a restrição de risco torna-se ainda mais restritiva, portanto, devem-se rejeitar mais clientes para manter o baseline
- Decidir, ainda em bom ambiente, qual será a política em recessão: essa decisão é melhor quando baseada em simulação do que em intuição

**Exemplo prático:**

- Cenário Base: com 15 clientes, rentabilidade = R\$ 851,66, restrição de risco **ativa** (folga = 0, preço sombra = 1,3903)
- Cenário Recessão: PD de todos os clientes sobe +200 bps
  - Resultado: clientes antes marginalmente viáveis (como C10, em valor intermediário) cruzam para PD > $B_{fin}$; a restrição de risco força reduções de limite nos demais; preço sombra sobe, sinalizando custo crescente de cada unidade de risco
  - Decisão: contrair carteira priorizando apenas clientes com $PD_i$ bem abaixo de $B_{fin}$, onde o preço sombra de capacidade é mais alto

#### 4.6.2 Cenários com variação de custos

**Situação Real:**

&emsp; Os custos de operação de cartão incluem processamento de transações, gestão de risco, cobrança e coberturas securitárias. Uma mudança regulatória ou operacional pode alterar esses custos.

**Como a análise apoia decisão:**

- Incorporar custos como "coeficiente negativo" adicional na função objetivo
- Se custo por cliente sobe de zero para R\$ 50, o coeficiente de cada cliente reduz proporcionalmente
- Reexecuta-se análise de sensibilidade para identificar quais clientes cruzam para coeficiente negativo

**Exemplo prático:**

- Cenário Base: custo = 0, Cliente 11 com $c_i = +0,00303$ e limite R\$ 4.930 (aprovado)
- Cenário Custo Aumentado: custo operacional de R\$ 20 por cliente reduz $Z$ total em R\$ 20 por cliente aprovado
- Decisão: clientes com coeficiente muito baixo ($c_i \approx 0,003$) tornam-se inviáveis e devem ser excluídos da política de concessão

#### 4.6.3 Cenários com variação de capacidade (restrições)

**Situação Real:**

&emsp; O banco tem restrições de capital, quantidade de analistas e limite de risco regulatório. Essas capacidades podem mudar.

**Como a análise apoia decisão:**

- Cada cenário de capacidade é traduzido em mudança de parâmetro de restrição
- Reexecuta-se modelo; compara-se preço sombra anterior vs. novo
- Se preço sombra de risco sai de zero e torna-se positivo quando $B_{fin}$ é reduzido, sinaliza que risco passa a ser gargalo

**Exemplo prático (Cenário: Regulador reduz limite de risco agregado):**

- Situação atual: $B_{fin} = 10,23\%$, restrição inativa, preço sombra = 0
- Novo regulatório: $B_{fin}$ reduzido para 8,00%
- Interpretação: dependendo da distribuição de PDs dos clientes aprovados, a restrição pode tornar-se ativa; clientes com $PD_i > B_{fin}^{novo}$ teriam contribuição positiva ao risco agregado e forçariam redução de outros limites
- Decisão: monitorar a PD média ponderada da carteira e ajustar a política de multiplicadores preventivamente

#### 4.6.4 Framework de decisão integrado

&emsp; Em ambientes reais com múltiplas incertezas, um framework estruturado de decisão é:

1. **Calibração da solução atual:** executar modelo com dados e parâmetros de hoje; documentar política ótima, distribuição de limites, rentabilidade, risco agregado e preços sombra.

2. **Definição de cenários e triggers:** identificar quais variáveis são críticas (PD, INT, LGD, capacidade de clientes); para cada variável, definir variações realistas e **triggers operacionais** que disparam reotimização.

3. **Análise prospectiva:** executar modelo em cada cenário; comparar preços sombra; identificar qual parâmetro, se mudar, mais afeta a solução (análise de tornado).

4. **Documentação de regras de decisão:** criar tabelas "E-se" ("Se PD sobe 100 bps, ENTÃO limites caem para X"); documentar até onde a política é robusta; identificar os limites além dos quais a carteira ótima muda drasticamente.

5. **Monitoramento contínuo:** coletar dados de parâmetros-chave em tempo real; quando parâmetro atinge trigger, executar reotimização; comunicar mudanças de política ao business.

#### 4.6.5 Ganhos práticos da análise integrada

&emsp; Uma operação de crédito que usa análise de sensibilidade estruturada consegue:

**1. Decisões mais rápidas:** em vez de debater a política quando uma variável se move, já há recomendação pré-calculada; tempo de aprovação de novo cliente reduz com menos subjetividade.

**2. Menos erros sistemáticos:** sem análise, decisões por intuição levam a vieses; com análise, o critério é consistente e auditável.

**3. Alocação eficiente de recursos:** análise de preço sombra revela onde investir, por exemplo, refinar a estimativa de renda dos clientes com preço sombra alto (como Cliente 09, $\lambda = 0,01187$) tem retorno econômico direto; não faz sentido investir o mesmo esforço nos clientes rejeitados.

**4. Governança e conformidade:** toda decisão tem rastreabilidade ("limite X foi concedido porque modelo recomenda Y em cenário Z"); facilita auditoria interna/externa e compliance com regulação (ex: IFRS 9), que também adota LGD como componente de cálculo de perdas esperadas.

**5. Comunicação executiva:** preços sombra traduzem análise técnica em linguagem de negócio; facilita alinhamento estratégico com a liderança da instituição.

## 5. Conclusão

&emsp; A modelagem matemática proposta impacta o projeto de forma direta ao transformar uma decisão de crédito baseada apenas em critérios qualitativos em uma estrutura analítica, replicável e auditável. Com isso, o projeto passa a contar com uma base formal para apoiar a definição de limites, a priorização de clientes e o controle de risco da carteira.

Do ponto de vista prático, essa formulação permite:

* padronizar a tomada de decisão entre clientes com perfis distintos;
* equilibrar rentabilidade e risco de forma mensurável;
* incorporar regras de política de crédito de forma explícita;
* reduzir a subjetividade na concessão de limites;
* facilitar a calibragem futura do modelo com novos dados;
* apoiar a validação técnica e a governança da solução.

&emsp; Assim, a modelagem não apenas descreve o problema, mas estrutura uma solução operacional para o projeto, conectando negócio, dados e restrições matemáticas em uma mesma lógica de decisão.

## 6. Referências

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

[5] BERTSIMAS, D.; TSITSIKLIS, J. N. Introduction to Linear Optimization. Belmont: Athena Scientific, 1997.
- Referência fundamental para teoria de otimização linear, análise de sensibilidade, preços sombra (multiplicadores duais) e intervalos de validade de soluções ótimas.

[6] BASEL COMMITTEE ON BANKING SUPERVISION. Principles for the Sound Management of Operational Risk. Basel: Bank for International Settlements, 2011. Disponível em: [https://www.bis.org/publ/bcbs195.pdf](https://www.bis.org/publ/bcbs195.pdf).
Acesso em: 29 abr. 2026.
- Referência para stress testing, cenários adversos e avaliação de robustez de políticas de risco em instituições financeiras.

[7] EUROPEAN BANKING AUTHORITY (EBA). Guidelines on Credit Risk Management and Loan Origination. EBA/GL/2020/06, 2020. Disponível em: [https://www.eba.europa.eu/regulation-and-policy/credit-policies-and-practices](https://www.eba.europa.eu/regulation-and-policy/credit-policies-and-practices).
Acesso em: 29 abr. 2026.
- Normatização de boas práticas em originação de crédito, aprovação de limites e análise de sensibilidade em decisões de concessão.

[8] INTERNATIONAL FINANCIAL REPORTING STANDARDS (IFRS). IFRS 9 - Financial Instruments: Recognition and Measurement. Edição 2021. Londres: IFRS Foundation, 2021.
- Base conceitual para cálculo de perdas esperadas (Expected Credit Loss), integração de PD, EAD e LGD em modelos de provisão, alinhamento com análises de stress.

[9] BANK FOR INTERNATIONAL SETTLEMENTS (BIS). Regulatory treatment of ECLs: The next steps after IFRS 9. Disponível em: [https://www.bis.org/fsi/fsibriefs/brief13.htm](https://www.bis.org/fsi/fsibriefs/brief13.htm).
Acesso em: 29 abr. 2026.
- Discussão sobre implementação de modelos dinâmicos de perda esperada e sensibilidade a cenários macroeconômicos em carteiras de crédito.

[10] RESTI, A.; SIRONI, A. Risk Management and Shareholders' Value in Banking: From Risk Measurement Models to Capital Allocation Policies. Chichester: Wiley Finance, 2007.
- Referência para metodologias de apreçamento de risco, alavancagem de capital por segmento de cliente e análise de trade-offs entre rentabilidade e risco agregado.

[11] GORDON, M. J. The Investment, Financing and Valuation of the Corporation. Homewood: Irwin, 1962.
- Fundamentação teórica para a análise de coeficientes de rentabilidade e decisões de alocação de recursos sob restrições de capital.

[12] BANCO PAN. Política de Gestão de Risco de Crédito. Disponível em: [https://ri.bancopan.com.br](https://ri.bancopan.com.br).
Acesso em: 29 abr. 2026.
- Diretrizes internas do Banco Pan para estruturação de políticas de concessão, limites por segmento de risco e monitoramento de carteira.

[13] BANCO CENTRAL DO BRASIL. Circular nº 3.644/13: Disciplina a constituição e manutenção de provisão para créditos de liquidação duvidosa. Brasília: BCB, 2013. Disponível em: [https://www.bcb.gov.br/nor/circular-3644-2013](https://www.bcb.gov.br/nor/circular-3644-2013).
Acesso em: 29 abr. 2026.
- Regulação brasileira sobre provisão de crédito e metodologias de cálculo de perdas esperadas, alinhadas a IFRS 9.

[14] BANCO CENTRAL DO BRASIL. Avaliação de riscos e testes de sensibilidade em portfólios de crédito. Disponível em: [https://www.bcb.gov.br/content/publicacoes](https://www.bcb.gov.br/content/publicacoes).
Acesso em: 29 abr. 2026.
- Orientações do regulador para execução de análises de sensibilidade em carteiras, identificação de parâmetros críticos e definição de triggers de recalibração.

[15] THOMAS, L. C. A survey of credit and behavioural scoring: Forecasting financial risk of lending to consumers. International Journal of Forecasting, v. 16, n. 2, p. 149-172, 2000.
- Fundamentação para modelos de scoring de probabilidade de inadimplência e uso de propensão em decisões de concessão.


