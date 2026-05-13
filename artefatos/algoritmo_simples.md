# Algoritmo simples

## Objetivo

Este artefato descreve a implementação de um algoritmo simples em Python para resolver uma versão simplificada do problema de definição de limites pré-aprovados de cartão de crédito.

O problema original do projeto busca sugerir um limite ótimo por cliente, maximizando retorno esperado e respeitando restrições de risco, capacidade de pagamento e política de crédito. Nesta versão simples, foi implementado o algoritmo simplex, sem bibliotecas externas de otimização, para gerar uma solução possível e auditável.

## Local da implementação

A aplicação foi criada em:

`apps/algoritmo_simples`

Arquivos principais:

- `apps/algoritmo_simples/main.py`: interface de console, leitura de CSV e gravação da saída.
- `apps/algoritmo_simples/modelos.py`: classes padronizadas de entrada, parâmetros e resultados.
- `apps/algoritmo_simples/ingestao.py`: leitura de CSV/console e gravação de resultados.
- `apps/algoritmo_simples/restricoes.py`: funções reutilizáveis de restrições, limite candidato, retorno esperado e baseline financeiro.
- `apps/algoritmo_simples/algoritmos.py`: algoritmos cadastrados com a mesma interface.
- `apps/algoritmo_simples/exemplos/*.csv`: entradas teste usadas nas execuções.
- `apps/algoritmo_simples/algoritmos/simplex.py`: implementação do algoritmo simplex
- `apps/algoritmo_simples/algoritmos/branch_bound.py`: implementação do algoritmo branch and bound para comparação.

## Entradas da aplicação

A aplicação pode receber dados por console ou por arquivo CSV.

No modo CSV, cada cliente deve conter os seguintes campos:

| Campo | Descrição |
| --- | --- |
| `token` | Identificador anonimizado do cliente |
| `pd_produto` | Probabilidade de inadimplência do cliente |
| `capacidade_pagamento` | Capacidade de pagamento estimada |
| `score_propensao_contrato` | Score de propensão de contratação |

Além disso, a aplicação lê parâmetros globais por linha de comando:

| Parâmetro | Valor padrão | Descrição |
| --- | ---: | --- |
| `--interchange` | `0.0175` | Taxa de interchange |
| `--lgd` | `0.60` | Loss Given Default |
| `--limite-minimo` | `200` | Limite mínimo operacional |
| `--limite-maximo` | `25000` | Limite máximo operacional |
| `--baseline-financeiro` | `0.0553` | Inadimplência financeira máxima permitida |
| `--passo-limite` | `100` | Arredondamento dos limites sugeridos |
| `--taxa-uso-padrao` | `0.75` | Taxa de uso usada para todos os clientes |

Exemplo de execução:

```bash
python apps/algoritmo_simples/main.py `
  --entrada apps/algoritmo_simples/exemplos/clientes_analisados.csv ` # caminho do CSV de entrada
  --saida apps/algoritmo_simples/exemplos/resultado_base.csv ` # caminho do CSV de saída (opcional, se não informado, a aplicação só apresenta resultados no console)
  --algoritmo simplex ` # algoritmo a ser usado (opcional, default: simplex)
  --baseline-financeiro 0.0553 # parâmetros globais (opcional, cada um tem seu valor default
```

Também é possível executar um algoritmo alternativo de comparação:

```bash
python apps/algoritmo_simples/main.py `
  --entrada apps/algoritmo_simples/exemplos/clientes_analisados.csv `
  --algoritmo branch_bound
```

Obs: É necessário digitar ``` ` ``` no final de cada linha para indicar que o comando continua na linha seguinte. No Linux, pode-se usar `\` para o mesmo propósito.


## Saídas da aplicação

A aplicação apresenta no console:

- Algoritmo utilizado;
- Total de clientes;
- Limite total sugerido;
- Renda esperada total;
- Perda esperada total;
- Retorno esperado total;
- Inadimplencia financeira estimada;
- Baseline financeiro permitido;

E, para cada cliente:

token: limite=R$ X | PD=Y% | propensao=Z | retorno=R$ W

Em que X é o limite sugerido, Y é a probabilidade de inadimplência, Z é o score de propensão normalizado e W é o retorno esperado do cliente.

Quando o parâmetro `--saida` é informado, a aplicação também gera um CSV com:

- `token`;
- `pd_produto`;
- `capacidade_pagamento`;
- `score_propensao_normalizado`;
- `limite_sugerido`;
- `renda_esperada`;
- `perda_esperada`;
- `retorno_esperado`;

## Descrição dos algoritmos implementados

### Pipeline completo

O aplicativo segue um fluxo de processamento em cinco etapas:

1. **Carregamento de dados**: Lê o arquivo CSV de entrada com informações dos clientes (`token`, `pd_produto`, `capacidade_pagamento`, `score_propensao_contrato`).

2. **Pré-processamento**: Normaliza os dados para uso posterior pelos algoritmos.

3. **Otimização**: Executa um dos algoritmos de otimização disponíveis (simplex ou branch_bound) para calcular os limites sugeridos para cada cliente, respeitando restrições de risco, capacidade de pagamento e política de crédito.

4. **Cálculo de métricas**: Para cada cliente com limite sugerido, calcula as métricas financeiras (renda esperada, perda esperada, retorno esperado, inadimplência ponderada).

5. **Montagem de resultados**: Agrega os resultados individuais em um sumário da carteira e prepara a saída para console e/ou arquivo CSV.

### Cálculo de limite máximo individual

Antes da otimização, a aplicação calcula um teto de limite para cada cliente baseado em sua probabilidade de inadimplência (PD) e capacidade de pagamento:

1. Define um multiplicador de alavancagem conforme a faixa de PD:

| Faixa de PD | Multiplicador |
| --- | ---: |
| `PD ≤ 0,10` | `1,70` |
| `0,10 < PD ≤ 0,15` | `1,40` |
| `0,15 < PD ≤ 0,20` | `1,00` |
| `0,20 < PD ≤ 0,30` | `0,60` |
| `PD > 0,30` | `0,30` |

2. Calcula o teto operacional:

```text
teto = min(limite_maximo, multiplicador_pd × capacidade_pagamento)
```

3. Arredonda o teto para baixo de acordo com o `passo_limite` (ex: arredonda para o múltiplo mais próximo de 50).

### Cálculo de métricas financeiras

Para cada cliente e um limite candidato L, a aplicação calcula:

```text
ead = L × taxa_uso

renda_esperada = score_propensao × ead × interchange × 12
perda_esperada = lgd × pd_produto × ead × score_propensao

retorno_esperado = renda_esperada - perda_esperada
```

Onde:
- `ead` (Exposure at Default): limite × taxa de uso esperada
- `renda_esperada`: retorno anual estimado com base na taxa de interchange
- `perda_esperada`: perda esperada pela inadimplência (estimada)
- `retorno_esperado`: lucro líquido esperado do cliente

Obs: A renda é multiplicada por 12 para anualizar o valor, algo que já é feito na perda_esperada

### Algoritmo Simplex (padrão)

O algoritmo **Simplex** é a abordagem padrão e resolve o problema como um programa linear:

**Maximizar:**
```text
Σ retorno_esperado_i × L_i
```

**Sujeito a:**

1. **Restrições individuais**: cada cliente recebe um limite que respeita seu teto de limite e é não negativo
   ```text
   0 ≤ L_i ≤ limite_maximo_cliente_i  (para todo cliente i)
   ```

2. **Restrição global de inadimplência financeira**: a carteira total respeita o baseline
   ```text
   Σ (PD_i - baseline) × L_i ≤ 0
   ```
   Esta restrição garante que a inadimplência média ponderada não ultrapasse o baseline.

**Com este pós-processamento:**

- **Eligibilidade**: clientes com retorno esperado negativo são forçados a receber limite zero
   ```text
   L_i = 0  (se retorno_esperado_i < 0)
   ```

- **Limite mínimo**: clientes com limite sugerido abaixo do mínimo operacional recebem zero
   ```text
   L_i ← 0  (se L_i < limite_minimo)
   ```

- **Passo do limite**: o limite sujerido é arredondado para baixo de acordo com o passo definido
   ```text
    L_i ← floor(L_i / passo_limite) × passo_limite
   ```

O algoritmo simplex resolve esta formulação através do método de pivotamento, encontrando a solução ótima em tempo polinomial. A solução final respeita todas as restrições e maximiza o retorno total esperado da carteira.

### Algoritmo Branch and Bound (alternativo)

O algoritmo **Branch and Bound** é uma abordagem mais conservadora que evita a "zona proibida" entre 0 (exclusivo) e o limite mínimo operacional (exclusivo).

**Motivação**: O simplex pode sugerir limites fracionários na zona proibida (ex: R$ 150 quando o mínimo é R$ 200). Branch and Bound força cada cliente para uma de duas decisões binarias:

- **Rejeição total**: `L_i = 0`
- **Aprovação completa**: `L_i ≥ limite_minimo`

**Estratégia:**

1. Define bounds iniciais para cada cliente:
   - Clientes com retorno esperado negativo ou teto < limite_minimo: `[0, 0]` (rejeitados)
   - Demais clientes: `[0, limite_maximo_cliente]` (candidatos)

2. Resolve a relaxação LP contínua usando um **algoritmo guloso de mochila fracionária** (problema de alocação de risco fracionário):
   - Primeiro, aloca o limite mínimo a todos os candidatos (se viável)
   - Depois, distribui a margem de risco restante pelos clientes em ordem de eficiência (retorno/risco)

3. Procura variáveis na zona proibida (valores entre 0 e limite_minimo):
   - Se encontrar, faz branching em dois ramos:
     - **Ramo zero**: força `L_i = 0` e resolve novamente
     - **Ramo mínimo**: força `L_i ≥ limite_minimo` e resolve novamente

4. Usa **poda**: descarta ramos cuja melhor solução possível (relaxação) não bate a melhor solução inteira já encontrada.

5. Retorna a solução viável com maior retorno esperado.

**Complexidade**: O branch and bound pode explorar até 2^n nós em casos patológicos, mas a poda típica reduz drasticamente essa exploração. A implementação limita a 50 mil iterações para evitar execução indefinida.

## Testes executados

Foi executada a suíte de testes unitários:

```bash
PYTHONPATH=apps/algoritmo_simples python -m unittest discover apps/algoritmo_simples/tests
```

Resultado:

```text
Ran 5 tests in 0.001s
OK
```

Os testes verificam:

- cálculo do limite candidato respeitando multiplicador por PD e arredondamento;
- cliente inelegível recebendo limite zero;
- resultado da carteira respeitando o baseline financeiro definido.
- aplicação modular das restrições antes dos algoritmos;
- execução de dois algoritmos pela mesma interface (`guloso` e `sequencial`).

## Execuções documentadas

Comando:

```bash
python apps/algoritmo_simples/main.py \
  --entrada apps/algoritmo_simples/exemplos/clientes_analisados.csv \
  --algoritmo simplex
```

Resultado obtido:

| Métrica | Valor |
| --- | ---: |
| Total de clientes avaliados | 15 |
| Clientes com limite aprovado | 4 |
| Limite total sugerido | R$ 11.650,00 |
| Renda esperada total | R$ 715,06 |
| Perda esperada total | R$ 636,86 |
| Retorno esperado total | R$ 78,20 |
| Inadimplência financeira estimada | 5,4666% |
| Baseline financeiro permitido | 5,53% |
| Margem remanescente até o baseline | 0,0634 p.p. |

O resultado consolidado mostra uma carteira viável dentro do limite de risco configurado. A inadimplência financeira estimada foi calculada como a razão entre a perda esperada total e o limite total sugerido:

$$\text{Inadimplência financeira estimada} = \frac{636,86}{11.650,00} = 5,4666\%$$

Como o valor obtido ficou abaixo do baseline de 5,53%, a solução respeita a restrição global de risco e ainda preserva uma margem de 0,0634 ponto percentual. Na prática, isso significa que o Simplex não apenas maximizou o retorno esperado, mas também manteve o risco financeiro agregado dentro do apetite definido para a carteira.

#### Lógica de decisão aplicada pelo Simplex

O Simplex resolve a alocação contínua dos limites buscando maximizar o retorno esperado da carteira. Para cada cliente, o algoritmo avalia o retorno marginal de conceder R$ 1,00 adicional de limite e respeita simultaneamente três grupos de restrições:

1. **Teto individual de crédito:** cada cliente só pode receber até o menor valor entre o limite máximo operacional e o limite calculado pela combinação de PD e capacidade de pagamento.
2. **Rentabilidade individual:** clientes com retorno esperado negativo são travados em limite zero, pois aumentariam a exposição da carteira sem compensação econômica.
3. **Risco financeiro agregado:** a carteira precisa manter a perda esperada por real concedido abaixo do baseline financeiro de 5,53%.

A restrição global usada na execução pode ser interpretada como:

$$\sum_i(\text{perda esperada unitária}_i - B_{fin}) \cdot L_i \leq 0$$

Assim, clientes cuja perda esperada unitária fica abaixo do baseline ajudam a criar margem de risco, enquanto clientes acima do baseline só são aceitos quando seu retorno compensa e quando a carteira ainda permanece dentro do limite agregado.

Clientes aprovados pelo Simplex nesta execução:

| Cliente | Tipo de decisão | Limite sugerido | PD | Propensão normalizada | Renda esperada | Perda esperada | Retorno esperado |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 10197088 | Âncora de risco e retorno líquido | R$ 4.050,00 | 12,70% | 12,43% | R$ 74,01 | R$ 35,81 | R$ 38,20 |
| 1277668 | Aprovado com maior consumo de risco | R$ 4.400,00 | 24,40% | 66,54% | R$ 430,41 | R$ 400,08 | R$ 30,33 |
| 10198375 | Aprovado com retorno incremental | R$ 1.400,00 | 25,10% | 45,70% | R$ 94,06 | R$ 89,94 | R$ 4,12 |
| 10194633 | Aprovado com retorno incremental | R$ 1.800,00 | 25,00% | 44,06% | R$ 116,58 | R$ 111,03 | R$ 5,55 |

#### Análise por três tipos representativos de cliente

##### Tipo 1: cliente âncora de risco e retorno líquido - token 10197088

Este cliente possui PD de 12,70%, capacidade de pagamento de R$ 2.900,00 e propensão original de 0,164, normalizada para 12,43% dentro do lote. O teto calculado para ele foi de R$ 4.050,00, valor integralmente utilizado pelo Simplex.

Mesmo com uma propensão comercial menor que a de outros clientes, este perfil apresenta uma perda esperada unitária de apenas 0,8841% por real de limite concedido, muito abaixo do baseline financeiro de 5,53%. Por isso, além de gerar retorno positivo, ele melhora o equilíbrio de risco da carteira. No limite aprovado de R$ 4.050,00, os valores obtidos foram:

| Indicador | Valor |
| --- | ---: |
| Limite sugerido | R$ 4.050,00 |
| Renda esperada | R$ 74,01 |
| Perda esperada | R$ 35,81 |
| Retorno esperado | R$ 38,20 |
| Perda esperada / limite | 0,8841% |
| Diferença frente ao baseline | -4,6459 p.p. |

A lógica da decisão é que esse cliente funciona como uma âncora de risco: ele contribui com o maior retorno líquido individual da execução e, ao mesmo tempo, consome pouco risco financeiro relativo. Esse perfil ajuda a viabilizar a aprovação de clientes mais rentáveis em receita bruta, mas com perda esperada unitária maior.

##### Tipo 2: cliente aprovado com maior consumo de risco - token 1277668

Este cliente possui PD de 24,40%, capacidade de pagamento de R$ 7.350,00 e propensão original de 0,460, normalizada para 66,54%. O teto de crédito calculado foi de R$ 4.400,00, também aprovado integralmente pelo Simplex.

O caso é relevante porque sua perda esperada unitária é de 9,0927%, acima do baseline de 5,53%. Isoladamente, portanto, ele pressiona a restrição de inadimplência financeira. Ainda assim, o cliente foi aprovado porque sua alta propensão gera renda esperada suficiente para manter retorno positivo e porque a composição da carteira, especialmente com o cliente 10197088, mantém o risco agregado abaixo do limite permitido.

| Indicador | Valor |
| --- | ---: |
| Limite sugerido | R$ 4.400,00 |
| Renda esperada | R$ 430,41 |
| Perda esperada | R$ 400,08 |
| Retorno esperado | R$ 30,33 |
| Perda esperada / limite | 9,0927% |
| Diferença frente ao baseline | +3,5627 p.p. |

A lógica da decisão é de otimização de portfólio: o cliente não é escolhido por ser o menos arriscado, mas por gerar retorno líquido positivo relevante. O Simplex aceita esse consumo adicional de risco porque a carteira como um todo permanece aderente ao baseline financeiro.

##### Tipo 3: cliente rejeitado por retorno esperado negativo - token 11893136

Este cliente possui PD de 34,70%, capacidade de pagamento de R$ 3.875,00 e a maior propensão original do lote, 0,643, normalizada para 100,00%. Apesar do forte sinal comercial, o risco de crédito domina a avaliação econômica. O teto calculado seria de R$ 1.150,00, mas o limite final foi R$ 0,00.

Se o teto fosse concedido, o cliente geraria renda esperada de R$ 169,05 e perda esperada de R$ 223,47, resultando em retorno esperado negativo de R$ -54,42. Além disso, a perda esperada unitária seria de 19,4320%, muito acima do baseline de 5,53%.

| Indicador | Valor |
| --- | ---: |
| Teto operacional calculado | R$ 1.150,00 |
| Limite sugerido | R$ 0,00 |
| Renda esperada no teto | R$ 169,05 |
| Perda esperada no teto | R$ 223,47 |
| Retorno esperado no teto | R$ -54,42 |
| Perda esperada / limite no teto | 19,4320% |
| Diferença frente ao baseline | +13,9020 p.p. |

A lógica da decisão é direta: alta propensão de contratação não é suficiente para justificar a concessão quando a perda esperada supera a renda esperada. Nesse caso, o Simplex preserva a rentabilidade e o controle de risco ao impor limite zero.

#### Interpretação executiva da execução

A execução evidencia que o Simplex não toma decisões apenas pelo PD, pela propensão ou pela capacidade de pagamento de forma isolada. A decisão final depende da combinação entre retorno marginal, teto operacional e efeito do cliente sobre a restrição financeira da carteira. O resultado aprovado concentra limite em quatro clientes com retorno esperado positivo e exclui perfis que deteriorariam o objetivo econômico ou consumiriam risco sem ganho financeiro proporcional.

Em termos de negócio, a recomendação final é defensável porque:

- maximiza retorno esperado positivo de R$ 78,20 no lote analisado;
- mantém a inadimplência financeira estimada em 5,4666%, abaixo do baseline de 5,53%;
- aprova clientes que contribuem economicamente para a carteira;
- rejeita clientes de retorno negativo, mesmo quando há alta propensão comercial;
- demonstra rastreabilidade por cliente, permitindo explicar cada limite sugerido.

## Resultados obtidos

O algoritmo conseguiu gerar soluções diferentes para diferentes parâmetros de entrada. Nos cenários com clientes de menor risco, a aplicação sugeriu limites positivos e manteve a inadimplência financeira abaixo do baseline configurado. Em cenários mais restritivos, a aplicação retornou limite zero para clientes que não atendiam aos critérios de retorno esperado ou risco.

Mesmo sendo uma versão simplificada do problema real de concessão de crédito, a implementação atende aos objetivos definidos para este artefato porque:

- lê os parâmetros necessários da carteira e do modelo;
- apresenta saída completa no console e em arquivo CSV;
- sugere limites por cliente respeitando regras de negócio;
- documenta execuções com diferentes entradas e parâmetros;
- mantém rastreabilidade do motivo de cada decisão.
