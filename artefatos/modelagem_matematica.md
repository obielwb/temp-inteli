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
    - [4.2 Simulador de Sensibilidade e Estratégia de Concessão](#42-simulador)
    - [4.3 Variações na Função Objetivo](#43-variações-na-função-objetivo)
    - [4.4 Restrições e Preços Sombra](#44-restrições-e-preços-sombra)
    - [4.5 Tomada de Decisão em Ambiente Real](#45-tomada-de-decisão-em-ambiente-real)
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
| $LGD$ | 60% | loss given default adotado |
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

&emsp; O LGD ($LGD = 60\%$) reflete a recuperação histórica em processos de cobrança. Em períodos de crise econômica, como aumentos de desemprego ou renda reduzida, a recuperação tende a cair (LGD aumenta), aumentando o custo do risco. 

&emsp; Simultaneamente, as probabilidades de inadimplência ($PD_i$) podem aumentar de forma geral. Esse efeito duplo amplifica a perda esperada: um cliente com $PD_i = 0,10$ em condições normais pode passar a $PD_i = 0,15$ em recessão, enquanto o $LGD$ sobe de 60% para 70%.

&emsp; A perda esperada daquele cliente, para um limite de 5 mil reais, subiria de 300 reais para 525 reais, um aumento de 75%.

**Taxa de uso (comportamento de consumo)**

&emsp; A premissa adotada (70% - 80% de utilização) reflete padrões observados historicamente. Contudo, a taxa de uso é comportamental e responde a:

* *Mudanças no ciclo econômico:* em períodos de retração, consumo cai, reduzindo $U_i$ e, consequentemente, a receita esperada
* *Saturação do crédito:* se o cliente já possui múltiplos cartões, a taxa marginal de uso pode ser inferior
* *Efeitos de oferecimento:* limites maiores não garantem uso proporcional; o efeito "disponibilidade" pode levar a uso subadditivo

&emsp; Uma redução de 75% para 60% na taxa de uso reduz a receita em 20%, mas reduz a perda esperada em apenas 20% também, mantendo a proporção risco/retorno, embora com menores valores absolutos em ambos os lados.

**Baseline de inadimplência (restrição de portfólio)**

&emsp; O baseline de inadimplência financeira ($B_{fin} = 5,53\%$) é usado na restrição de risco agregado:

$$\sum_{i \in C} (PD_i - B_{fin}) \cdot L_i \leq 0$$

&emsp; Este parâmetro reflete a tolerância institucional de risco. Se o banco tiver uma mudança estratégica e desejar tomar mais risco (por exemplo, aumentando $B_{fin}$ para 6,5%), conseguirá ofertar limites maiores, especialmente aos clientes de baixo risco, aumentando receita mas também risco agregado. Inversamente, um choque de crédito poderia forçar o banco a reduzir $B_{fin}$ para 4,5%, contraindo a oferta de limite.

#### 4.1.2 Impactos concretos na tomada de decisão

&emsp; A análise de sensibilidade permite ao banco responder perguntas operacionais críticas:

**Pergunta 1: Qual é a robustez da política atualmente simulada?**

&emsp; Executa-se o modelo sob diferentes cenários (pessimista, base, otimista) para os parâmetros mais incertos: $INT$, $LGD$, $PD_{agregado}$, $U_i$. Para cada cenário, replica-se a otimização e compara-se a solução. Se a política ótima permanece praticamente idêntica entre cenários, ela é robusta. Se muda radicalmente (ex: multiplicadores mudam significativamente entre segmentos, ou a carteira ótima exclui grupos inteiros), a política é frágil e exige revisão mais frequente ou margem de segurança embutida.

&emsp; *Ex:* Se a simulação base sugere oferecer limite máximo a clientes com $PD \leq 0,10$, mas o cenário pessimista (INT 1,5%, LGD 70%, PD global +100 bps, ou seja, basis points, o que indica um aumento de 1 ponto percentual) sugere reduzir esse limite em 40%, o gerente de risco deve decidir se:
- Reduz a oferta logo (sendo conservador);
- Oferece limite intermediário (50% da simulação base);
- Implementa uma recalibração.

**Pergunta 2: Qual parâmetro mais afeta a rentabilidade?**

&emsp; Varia-se um parâmetro de cada vez mantendo os demais fixos, e mede-se a mudança na rentabilidade agregada ($Z$) e no limite médio concedido. Se a rentabilidade é muito sensível a interchange (ex: subir ou descer 0,1% muda $Z$ em > 5%), o banco deve assegurar estabilidade nesse termo contratual. Se é insensível a LGD (ex: mesmo dobrando LGD, $Z$ cai < 3%), a incerteza em recuperação é menos crítica.

&emsp; *Ex:* Testes de sensibilidade podem revelar que a rentabilidade é mais sensível a mudanças em $U_i$ (taxa de uso) do que em INT (interchange). Isso indicaria que o banco deve investir mais em compreender e estimular a utilização do cartão do que em renegociar interfaces com bandeiras.

**Pergunta 3: "Como mudar a política se um parâmetro se move?"**

&emsp; Após identificar sensibilidades críticas, o banco estabelece regras de gatilho. Por exemplo:
- Se taxa de uso cair abaixo de 65%, reduzir multiplicadores por 10% em todos os segmentos
- Se baseline de inadimplência subir para 6%, capped limites máximos em 30% da capacidade de pagamento
- Se LGD informado subir para 70%, rejeitar clientes com $PD > 0,25$

&emsp; Essas regras são incorporadas em critérios operacionais para aprovação de crédito, evitando que as decisões fiquem descasadas da realidade.

**Pergunta 4: "Qual é o pior cenário viável?"**

&emsp; A análise de sensibilidade também serve como teste de stress. Coloca-se os parâmetros em seus piores valores plausíveis e verifica-se se a carteira resultante ainda é viável (lucro positivo, risco dentro dos limites). Se mesmo em stress extreme a carteira é lucrativa, há confiança elevada no modelo. Se não, identifica-se quais parâmetros são críticos para "quebra" da viabilidade, informando onde o banco deve focar monitoramento.

&emsp; *Ex:* Um teste de stress onde INT = 1,2%, LGD = 75%, PD agregado sobe 150 bps, e taxa de uso cai para 65% pode revelar que lucro agregado passa de positivo para breakeven ou pequena perda. Isso sinaliza que em cenários muito adversos, a política precisa ser suspensa ou radicalmente alterada.

#### 4.1.3 Parâmetros prioritários para análise de sensibilidade

&emsp; Dada a complexidade de análise simultânea de todos os parâmetros, recomenda-se priorizar os seguintes:

| Parâmetro | Razão da prioridade | Faixa de variação sugerida |
| --- | --- | --- |
| $INT$ | Define receita bruta; sujeito a negociação e regulação | 1,2% a 2,2% |
| $LGD$ | Incerteza de recuperação; afeta perda esperada | 50% a 80% |
| Taxa de uso agregada ($\bar{U}$) | Comportamental; varia com ciclo econômico | 55% a 85% |
| Baseline de inadimplência ($B_{fin}$) | Reflete apetite de risco; pode ser redef. estratégica | 4,0% a 7,0% |
| $PD_i$ agregada (choque geral) | Reflete condições da economia; afeta carteira toda | -100 bps a +200 bps |
| Multiplicadores ($M_i$) | Definem política de alavancagem por risco | ±30% em torno dos valores base |

#### 4.1.4 Saídas esperadas da análise de sensibilidade

&emsp; Uma análise bem conduzida deve gerar:

1. **Matriz de sensibilidade:** Variações de cada parâmetro (isolado ou combinado) versus impacto em rentabilidade agregada, limite médio por segmento, e número de clientes rejeitados.

2. **Gráficos de tornado:** Ranqueam os parâmetros por magnitude de impacto, facilitando comunicação executiva sobre quais incertezas mais importam.

3. **Tabelas de cenários:** Comparabilidade entre políticas ótimas em cenário base, pessimista, otimista e stress extreme.

4. **Regras de gatilho:** Limiares operacionais por parâmetro que, quando ultrapassados, disparam revisão de política.

5. **Recomendações de monitoramento:** Quais dados devem ser monitorados com maior frequência (ex: diariamente o interchange; semanalmente a taxa de uso; mensalmente o baseline de inadimplência).

#### 4.1.5 Integração com a governança de crédito

&emsp; A análise de sensibilidade não é um exercício analítico isolado, mas um pilar de governança:

* **Documentação:** Toda simulação de sensibilidade, incluindo hipóteses e resultados, é documentada e rastreável para auditoria.

* **Validação periódica:** A cada trimestre (ou quando parâmetros-chave se movem significativamente), a análise é realizada e comparada com a realidade observada. Se os "worst-case scenarios" ocorrem com frequência, o modelo é recalibrado.

* **Comunicação:** Os resultados de sensibilidade informam atas de comitês de risco e recomendações ao business, conectando análise técnica com decisão estratégica.

* **Flexibilidade:** O modelo é desenhado para ser rápido de reotimizar; mudanças em parâmetros levam a nova política em horas, não semanas.

&emsp; Dessa forma, a análise de sensibilidade transforma o modelo de otimização de uma "solução estática" em uma "ferramenta adaptativa", permitindo ao banco navegar incerteza com mais confiança e rapidez.

### 4.2 Simulador de Sensibilidade e Estratégia de Concessão

#### 4.2.1 Propósito e Justificativa

&emsp; A planilha simuladora de sensibilidade foi desenvolvido como uma ferramenta de transposição entre a teoria estatística e a execução operacional. A sua criação justifica-se pela necessidade de testar a robustez da Função Objetivo ($Z$) e das Restrições de Portfólio sob condições dinâmicas de mercado.

Diferente de uma calculadora comum, esta planilha funciona como um ambiente de stress testing, onde é possível alterar premissas globais, como o percentual de perda em caso de incumprimento (LGD) ou a receita de Interchange, e observar o impacto imediato na viabilidade financeira de cada faixa de risco (G1 a G5).

[Clique aqui](https://docs.google.com/spreadsheets/d/1AB7zQWmLdkRs1wpAGvBasnTDOBi-l0lrIZjLOGkUJKU/edit?usp=sharing) para acessar a planilha na íntegra. Crie uma cópia para modificar seus parâmetros livremente.

#### 4.2.2 Estrutura e Dinamismo

A arquitetura da planilha foi desenhada para garantir a integridade dos dados através de três camadas interdependentes:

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

#### 4.2.3 Contribuições para a Análise de Risco

&emsp; A utilização desta ferramenta traz contribuições analíticas fundamentais para a defesa do projeto:

- **Identificação de Clientes:** Através da métrica de Contribuição da Inadimplência Financeira, o simulador permite identificar clientes que, apesar de gerarem lucro ($Z > 0$), possuem um PD superior ao $B_{fin}$. Estes clientes são classificados como "Revisar", pois o seu crescimento descontrolado no portfólio violaria a restrição central de segurança.

- **Ajuste de Alavancagem Conservadora:** A planilha demonstra matematicamente que a alavancagem de 1.7x (G1) só é sustentável em níveis de baixíssimo risco. Para perfis de maior risco, o simulador valida a necessidade de multiplicadores reduzidos (0.6x ou 0.3x) para evitar a destruição de valor.

- **Ponderação pela Propensão ($P_i$):** A propensão contratual como peso na função objetivo permite priorizar a alocação de capital para clientes que têm maior probabilidade de aceitar a oferta, otimizando o ROE (Return on Equity) da operação.

- **Visibilidade do Ponto de Equilíbrio (Break-even):** A análise permite visualizar com clareza o trade-off entre receita e risco, servindo como base técnica para futuras negociações de taxas de interchange ou políticas de recuperação de crédito.

### 4.3 Variações na Função Objetivo

&emsp; A função objetivo do modelo de concessão de crédito é composta por múltiplos componentes (interchange, taxa de uso, probabilidade de inadimplência, LGD) que determinam a rentabilidade esperada. Uma análise de sensibilidade na função objetivo investiga como mudanças nestes coeficientes alteram a solução ótima — ou seja, quais limites são ofertados a cada cliente e qual é a rentabilidade total da carteira.

#### 4.3.1 Conceito e importância

&emsp; Lembre-se da função objetivo:

$$\max Z = \sum_{i \in C} L_i \cdot [ P_i \cdot U_i \cdot INT - (LGD \cdot PD_i \cdot U_i) ]$$

&emsp; Os coeficientes do limite de cada cliente ($L_i$) são:

$$c_i = P_i \cdot U_i \cdot INT - (LGD \cdot PD_i \cdot U_i)$$

&emsp; Este "coeficiente de rentabilidade" reflete o retorno marginal de conceder um real adicional ao cliente $i$. Se este coeficiente variar (por mudança em INT, LGD, $U_i$ ou PD), a solução ótima pode mudar radicalmente:

- Se o coeficiente é alto e positivo, o cliente é altamente rentável, deve receber limite máximo
- Se o coeficiente fica negativo, o cliente vira um "custo líquido", deve ser rejeitado
- Se o coeficiente reduz marginalmente, o limite concedido pode reduzir, mas cliente continua rentável

#### 4.3.2 Exemplo numérico aplicado

&emsp; Considere um cliente hipotético com os seguintes dados:

| Parâmetro | Valor Atual | Descrição |
| --- | --- | --- |
| $P_i$ | 0,65 | Propensão normalizada |
| $U_i$ | 0,75 | Taxa de uso |
| $PD_i$ | 0,12 | Probabilidade de inadimplência |
| $INT$ | 1,75% | Taxa de interchange |
| $LGD$ | 60% | Loss Given Default |
| $CP_i$ | R$ 5.000 | Capacidade de pagamento |
| $M_{g(i)}$ | 1,4 | Multiplicador (faixa de risco) |

**Cenário Base:**

$$c_i^{base} = 0,65 \times 0,75 \times 0,0175 - (0,60 \times 0,12 \times 0,75)$$
$$c_i^{base} = 0,0085625 - 0,054 = -0,0454$$

&emsp; O coeficiente é *negativo*, o que significa que cada real concedido a este cliente gera perda líquida de 4,54 centavos. Portanto, na situação base, o modelo não concederia limite (rejeitaria o cliente).

**Cenário Otimista (INT sobe para 2,0%, PD cai para 0,08%):**

$$c_i^{otimista} = 0,65 \times 0,75 \times 0,0200 - (0,60 \times 0,08 \times 0,75)$$
$$c_i^{otimista} = 0,00975 - 0,036 = -0,02625$$

&emsp; Ainda negativo, mas menos prejudicial. O cliente continuaria sendo rejeitado, porém por menor margem.

**Cenário Muito Otimista (INT sobe para 2,5%, PD cai para 0,08%, LGD reduz para 50%):**

$$c_i^{muito\_otimista} = 0,65 \times 0,75 \times 0,0250 - (0,50 \times 0,08 \times 0,75)$$
$$c_i^{muito\_otimista} = 0,0121875 - 0,03 = -0,0178$$

&emsp; Ainda negativo! Mesmo em cenário otimista, este cliente (com $PD_i = 0,12$, relativamente alto) não viria rentável.

**Interpretação para decisão:**

&emsp; Este exemplo ilustra um impacto crítico: variações nos coeficientes podem rejeitar clientes completamente (incluindo o limite em zero) ou aceitar com limite máximo, sem "zona cinzenta" de limite marginal. Para este cliente específico, seria necessária uma mudança muito mais dramática (ex: INT = 3,0% e PD = 0,05%) para torná-lo viável.

#### 4.3.3 Análise de break-even do coeficiente

&emsp; Uma aplicação prática importante é identificar em que valores dos parâmetros um cliente muda de rejeitado para aceito. Para o cliente anterior, o *break-even* (ponto de equilíbrio) ocorre quando $c_i = 0$:

$$P_i \cdot U_i \cdot INT = LGD \cdot PD_i \cdot U_i$$

$$INT = \frac{LGD \times PD_i}{P_i}$$

&emsp; Substituindo valores:

$$INT = \frac{0,60 \times 0,12}{0,65} = \frac{0,072}{0,65} = 0,1108 = 11,08\%$$

&emsp; Isso significa: este cliente só seria rentável se a taxa de interchange fosse 11,08%, o que é impossível no mercado real (está ofertado em 1,75%). Portanto, a rejeição é robusta a variações realísticas.

&emsp; Para um cliente de melhor perfil (ex: $PD_i = 0,05$, $P_i = 0,85$):

$$INT = \frac{0,60 \times 0,05}{0,85} = \frac{0,03}{0,85} = 0,0353 = 3,53\%$$

&emsp; Este cliente seria rentável se INT > 3,53%, o que ainda é superior aos 1,75% atuais, mas é um break-even mais realista. Uma renegociação de 100 bps de melhoria em interchange tornaria este cliente viável.



### 4.4 Restrições e Preços Sombra

&emsp; Em otimização linear, as restrições definem a região viável de soluções. Os **preços sombra** (ou **multiplicadores duais**) medem o valor marginal de relaxar uma restrição em uma unidade. Compreender isso é crucial para decisões operacionais de crédito.

#### 4.4.1 Conceito de preço sombra

&emsp; Considere a restrição de risco agregado do modelo:

$$\sum_{i \in C} (PD_i - B_{fin}) \cdot L_i \leq 0$$

&emsp; O **preço sombra** desta restrição, denotado por $\lambda$, responde: "Se eu relaxar este limite em 1 unidade (ou seja, permitir $\sum (PD_i - B_{fin}) \cdot L_i \leq 1$ em vez de 0), quanto a função objetivo ($Z$) aumentará?"

**Interpretação:**

- Se $\lambda > 0$: relaxar a restrição (permitir mais risco) aumentaria a rentabilidade.
- Se $\lambda = 0$: a restrição não está ativa (não limita a solução); relaxá-la não teria efeito.
- Se $\lambda < 0$: teoricamente não ocorre em restrições de desigualdade com direção "$\leq$"

#### 4.4.2 Preços sombra das restrições principais

**Restrição 1: Equilíbrio de Risco da Carteira**

$$\sum_{i \in C} (PD_i - B_{fin}) \cdot L_i \leq 0$$

&emsp; Suponha que após otimização, o preço sombra é $\lambda_{risco} = 0,15$ (significativo e positivo). Isso significa:

- Se o banco aumentar o baseline de inadimplência de 5,53% para 5,53% + 1 bps (ou seja, relaxa a restrição em 1 unidade), a rentabilidade ($Z$) aumentaria em 0,15 (ou R$ 15.000, se Z está em centenas de milhares)
- Ou seja: cada 100 bps de aumento no baseline de risco tolerado agregaria R$ 15.000 de rentabilidade esperada

&emsp; Isso revela que risco é um fator ativo limitante. Se o banco está disposto a aumentar apetite de risco (estratégia), há retorno material a capturar.

**Restrição 2: Capacidade de Pagamento**

Para a restrição por cliente:

$$L_i \leq M_{g(i)} \cdot CP_i$$

&emsp; O preço sombra $\lambda_i$ por cliente mede: "Se eu aumentar a capacidade de pagamento de cliente $i$ em R$ 1, quanto a rentabilidade sobe?"

&emsp; Se $\lambda_i = 0,30$ para cliente de baixo risco, significa que cada real adicional em capacidade de pagamento permitiria oferecer um limite maior com retorno líquido de R$ 0,30. Isso informa onde investir em análise de renda (se houver dúvida, priorize clientes com $\lambda_i$ alto).

**Restrição 3: Limites Operacionais**

$$L_i \in \{0\} \cup [L_{min}, L_{max}]$$

&emsp; Se o preço sombra do limite máximo ($L_{max} = R\$ 25.000$) é $\lambda_{max} = 0,02$, significa que permitir clientes a atingir R$ 26.000 (em vez de 25k) adicionaria R$ 0,02 de retorno por cliente. Se existem muitos clientes neste limite, o impacto agregado é material; se são poucos, é marginal.

#### 4.4.3 Exemplo numérico: Análise de preços sombra aplicada

&emsp; Supondo uma simulação do modelo com 10.000 clientes:

| Parâmetro/Restrição | Valor da Solução | Preço Sombra | Interpretação |
| --- | --- | --- | --- |
| Rentabilidade Total ($Z$) | R$ 2.500.000 | — | Valor ótimo encontrado |
| Baseline de Inadimplência | 5,53% | $\lambda = 0,12$ | Cada 1% de aumento no baseline aumentaria Z em R$ 120k |
| Limite Máximo Operacional | R$ 25.000 | $\lambda = 0,015$ | Aumentar teto em R$ 1k tornaria 10k clientes R$ 150 mais rentáveis |
| Capacidade de Pagamento (Segmento Baixo Risco) | Ativa | $\lambda_i = 0,45$ | Cada R$ 1 extra em renda neste segmento gera R$ 0,45 de limite adicional rentável |
| Capacidade de Pagamento (Segmento Alto Risco) | Ativa | $\lambda_i = 0,08$ | Cada R$ 1 extra em renda neste segmento gera apenas R$ 0,08 de limite adicional |

**Decisões a partir desta análise:**

1. **Preço Sombra = 0,12:** A restrição de risco é ativa e valiosa. Recomendação: não expandir baseline sem validação rigorosa de mercado.

2. **Teto de Limite Máximo (Preço Sombra = 0,015):** Baixo impacto. Se o banco quiser elevar de R$ 25k para R$ 27k, o benefício é marginal (R$ 200k para 10k clientes), não justifica reorganização operacional.

3. **Renda no Segmento de Baixo Risco (Preço Sombra = 0,45):** Alto impacto. Recomendação: **investir em refinamento de estimativa de renda neste segmento**. Se conseguir adicionar precisão (ex: renda estimada em vez de declarada), o retorno é material (R$ 0,45 por real capturado).

4. **Renda no Segmento de Alto Risco (Preço Sombra = 0,08):** Baixo impacto. Recomendação: **não priorizar análise de renda aqui**; o ganho marginal é pequeno.

#### 4.4.4 Intervalo de validade do preço sombra

&emsp; Preços sombra são válidos apenas em um intervalo ao redor da solução ótima. Se você relaxar uma restrição muito além deste intervalo ("intervalo de sensibilidade"), o preço sombra muda porque a base de variáveis ativas pode mudar.

&emsp; Exemplo: relaxar baseline de inadimplência de 5,53% para 6,5% (+97 bps) talvez mantenha o preço sombra em 0,12. Mas relaxar para 10% (+447 bps) pode mudar a solução tão drasticamente que o preço sombra já não se aplica (novas restrições ficam ativas).

&emsp; Uma análise completa de sensibilidade reporta o **intervalo de validade** do preço sombra:

$$5,53\% - X \leq B_{fin} \leq 5,53\% + Y$$

&emsp; Dentro deste intervalo, o preço sombra é aproximadamente $\lambda = 0,12$.

### 4.5 Tomada de Decisão em Ambiente Real

&emsp; As análises de coeficientes da função objetivo, preços sombra e intervalos de sensibilidade não são exercícios teóricos: formam a base de decisões operacionais em contextos de incerteza.

#### 4.5.1 Cenários com variações de demanda

**Situação Real:**

&emsp; O mercado de cartão de crédito é altamente sensível a ciclos econômicos. Em retração, dois efeitos ocorrem simultaneamente:

1. **A propensão a contratar cartão cai**: menos clientes chegam solicitando limite
2. **A qualidade de risco piora**: clientes que chegam têm PD mais alta (renda reduzida, desemprego)

**Como a análise de sensibilidade apoia decisão:**

- Executar análise de cenários com diferentes distribuições de PD (atual vs. recessão)
- Medir, para cada cenário, qual é a política ótima e qual é o preço sombra de risco
- Se em recessão o preço sombra de risco sobe de 0,12 para 0,30, isso sinaliza que risco fica muito mais valioso (restrição ativa); portanto, **devem-se rejeitar mais clientes** (reduzir carteira para manter risco)
- Decidir, ainda em bom ambiente, qual será a política em recessão: essa decisão é melhor quando baseada em simulação do que em intuição

**Exemplo prático:**

- Cenário Base: com 10k clientes, rentabilidade = R$ 2,5M, risco em 5,53%
- Cenário Recessão: reduz-se simulação com PD +200 bps, recupera-se nova solução
 - Resultado: com 8k clientes (rejeitar 2k), rentabilidade = R$ 1,8M, risco em 4,5% (abaixo do limite original)
 - Decisão: "Em recessão, contrai-se carteira em 20% para manter aderência a risco"

#### 4.5.2 Cenários com variação de custos

**Situação Real:**

&emsp; Os custos de operação de cartão incluem: processamento de transações, gestão de risco, cobrança, coberturas securitárias, etc. Uma mudança regulatória ou operacional pode alterar custos.

**Como a análise apoia decisão:**

- Incorporar custos como "coeficiente negativo" adicional na função objetivo
- Se custo por cliente sobe de zero para R$ 50, o coeficiente de cada cliente reduz em R$ 50
- Reexecuta-se análise de sensibilidade: qual é o novo preço sombra de risco?
 - Se antes era 0,12 e agora é 0,08, significa custos "apertaram" a rentabilidade; portanto risco fica menos valioso
 - Decision: "Com custos maiores, rejeitamos mais clientes de risco alto"

**Exemplo prático:**

- Cenário Base: custo = 0, coeficiente cliente de risco médio = -0,045
- Cenário Custo Aumentado: custo = R$ 30, coeficiente cliente de risco médio = -0,075 (mais negativo, menos viável)
- Decision: limites máximos para risco médio caem de modo automático (menos clientes viáveis)

#### 4.5.3 Cenários com variação de capacidade (restrições)

**Situação Real:**

&emsp; O banco tem restrições de capital, quantidade de analistas, limite de risco regulatório. Essas capacidades podem mudar (ex: banco recebe capital novo, contrata analistas, regulador reduz limite de risco agregado).

**Como a análise apoia decisão:**

- Cada cenário de capacidade é traduzido em mudança de parâmetro de restrição
- Reexecuta-se modelo; compara-se preço sombra anterior vs. novo
 - Se preço sombra de risco sobe quando capacidade reduz, sinaliza que risco é gargalo
 - Se preço sombra de renda (multiplicador de capacidade de pagamento) sobe, sinaliza que "capacidade de clientes" é o gargalo
- Decision baseada em qual restrição é crítica: alocar recursos (analistas, capital) onde mais importa

**Exemplo prático (Cenário: Regulador reduz limite de risco agregado):**

- Antes: $B_{fin} = 5,53\%$ com preço sombra 0,12
- Novo regulatório: $B_{fin} = 4,00\%$ com preço sombra (reestimado) = 0,35
- Interpretação: risco ficou **muito mais restritivo** (preço sombra triplicou)
- Decision: "Devemos parar de aprovações de clientes de risco alto imediatamente; ajustar modelo para priorizar baixo risco"

#### 4.5.4 Framework de decisão integrado

&emsp; Em ambientes reais com múltiplas incertezas, um framework estruturado de decisão é:

1. **Calibração da solução atual:**
  - Executar modelo com dados e parâmetros de hoje
  - Documentar: política ótima, distribuição de limites, rentabilidade, risco agregado, preços sombra

2. **Definição de cenários e triggers:**
  - Identificar quais variáveis são críticas (ex: PD, INT, capacidade de clientes)
  - Para cada variável, definir "patches" realistas (ex: PD pode variar -100 a +300 bps)
  - Definir **triggers operacionais**: mudanças em parâmetros que disparam reoptimização

3. **Análise prospectiva:**
  - Executar modelo em cada cenário
  - Comparecer preço sombra (determina sensibilidade de decisão)
  - Identificar qual parâmetro, se mudar, mais afeta a solução (análise de tornado)

4. **Documentação de regras de decisão:**
  - Criar tabelas de "E-se": "Se PD sobe 100 bps, ENTÃO limites caem para X"
  - Documentar para comitê de risco: "Nossas decisões de concessão são robustas até PD + 150 bps"
  - Identificar limites de robustez: "Acima de PD + 200 bps, a carteira ótima muda drasticamente"

5. **Monitoramento contínuo:**
  - Coletar dados de parâmetros-chave em tempo real (PD observada vs. estimada, INT negociado, taxa de uso observada)
  - Comparar com cenários de sensibilidade
  - Quando parâmetro atinge trigger (ex: PD observada sobe 100 bps), executar reoptimização
  - Comunicar mudanças de política ao business

#### 4.5.5 Ganhos práticos da análise integrada

&emsp; Uma operação de crédito que usa análise de sensibilidade estruturada consegue:

**1. Decisões mais rápidas:**
- Em vez de "debater" a política quando variável se move, já há recomendação pré-calculada
- Tempo de aprovação de novo cliente reduz (menos subjetividade)

**2. Menos erros sistemáticos:**
- Sem análise, decisões por "intuição" levam a vieses (ex: aprovadores locais podem ser muito conservadores ou liberais)
- Com análise, critério é consistente e auditável

**3. Alocação eficiente de recursos:**
- Análise de preço sombra revela onde investir (ex: "melhore estimativa de renda em segmento de baixo risco")
- Não dispersa recursos em análises de baixo retorno

**4. Governança e conformidade:**
- Toda decisão tem rastreabilidade: "limite X foi concedido porque modelo recomenda Y em cenário Z"
- Facilita auditoria interna/externa e compliance com regulação (ex: IFRS 9)

**5. Comunicação executiva:**
- Preços sombra traduzem análise técnica em linguagem de negócio ("cada bps de risco extra vale R$ 120k de rentabilidade")
- Facilita alinhamento estratégico com C-suite

### 4.6. Interpretação dos atuais resultados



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


