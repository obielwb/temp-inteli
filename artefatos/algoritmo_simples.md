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

### Execução 1: cenário base

Comando:

```bash
python apps/algoritmo_simples/main.py \
  --entrada apps/algoritmo_simples/exemplos/clientes_analisados.csv \
  --saida apps/algoritmo_simples/exemplos/resultado_base.csv \
  --baseline-financeiro 0.0553
```

Resultado obtido:

| Métrica | Valor |
| --- | ---: |
| Limite total sugerido | R$ 15.600,00 |
| Renda esperada total | R$ 193,35 |
| Perda esperada total | R$ 101,11 |
| Retorno esperado total | R$ 92,24 |
| Inadimplência financeira estimada | 1,47% |
| Baseline financeiro permitido | 5,53% |

Clientes selecionados:

| Cliente | Limite sugerido | PD | Motivo |
| --- | ---: | ---: | --- |
| C001 | R$ 8.500,00 | 1,20% | selecionado |
| C002 | R$ 7.100,00 | 1,80% | selecionado |

Observação: os demais clientes foram rejeitados por retorno esperado não positivo ou por inelegibilidade.

### Execução 2: cenário conservador

Comando:

```bash
python apps/algoritmo_simples/main.py \
  --entrada apps/algoritmo_simples/exemplos/clientes_conservador.csv \
  --saida apps/algoritmo_simples/exemplos/resultado_conservador.csv \
  --baseline-financeiro 0.0600
```

Resultado obtido:

| Métrica | Valor |
| --- | ---: |
| Limite total sugerido | R$ 25.500,00 |
| Renda esperada total | R$ 288,02 |
| Perda esperada total | R$ 161,67 |
| Retorno esperado total | R$ 126,35 |
| Inadimplência financeira estimada | 1,40% |
| Baseline financeiro permitido | 6,00% |

Clientes selecionados:

| Cliente | Limite sugerido | PD | Motivo |
| --- | ---: | ---: | --- |
| K001 | R$ 10.200,00 | 1,00% | selecionado |
| K002 | R$ 8.500,00 | 1,40% | selecionado |
| K003 | R$ 6.800,00 | 2,00% | selecionado |

Observação: este cenário mostra uma carteira com mais clientes de baixo risco e maior limite total concedido.

### Execução 3: cenário restritivo

Comando:

```bash
python apps/algoritmo_simples/main.py \
  --entrada apps/algoritmo_simples/exemplos/clientes_restritivo.csv \
  --saida apps/algoritmo_simples/exemplos/resultado_restritivo.csv \
  --baseline-financeiro 0.0400
```

Resultado obtido:

| Métrica | Valor |
| --- | ---: |
| Limite total sugerido | R$ 0,00 |
| Renda esperada total | R$ 0,00 |
| Perda esperada total | R$ 0,00 |
| Retorno esperado total | R$ 0,00 |
| Inadimplência financeira estimada | 0,00% |
| Baseline financeiro permitido | 4,00% |

Observação: nenhum cliente foi selecionado, pois os perfis elegíveis apresentaram retorno esperado não positivo na formulação simplificada.

### Execução 4: baseline financeiro apertado

Comando:

```bash
python apps/algoritmo_simples/main.py \
  --entrada apps/algoritmo_simples/exemplos/clientes_analisados.csv \
  --saida apps/algoritmo_simples/exemplos/resultado_baseline_apertado.csv \
  --baseline-financeiro 0.0130
```

Resultado obtido:

| Métrica | Valor |
| --- | ---: |
| Limite total sugerido | R$ 8.500,00 |
| Renda esperada total | R$ 111,56 |
| Perda esperada total | R$ 45,90 |
| Retorno esperado total | R$ 65,66 |
| Inadimplência financeira estimada | 1,20% |
| Baseline financeiro permitido | 1,30% |

Clientes selecionados:

| Cliente | Limite sugerido | PD | Motivo |
| --- | ---: | ---: | --- |
| C001 | R$ 8.500,00 | 1,20% | selecionado |

Observação: o cliente C002 tinha retorno esperado positivo no cenário base, mas foi rejeitado nesta execução porque sua inclusão ultrapassaria o baseline financeiro de 1,30%.

## Resultados obtidos

O algoritmo conseguiu gerar soluções diferentes para diferentes parâmetros de entrada. Nos cenários com clientes de menor risco, a aplicação sugeriu limites positivos e manteve a inadimplência financeira abaixo do baseline configurado. Em cenários mais restritivos, a aplicação retornou limite zero para clientes que não atendiam aos critérios de retorno esperado ou risco.

Mesmo sem garantir otimalidade global, a implementação atende à versão simplificada do problema porque:

- lê os parâmetros necessários da carteira e do modelo;
- apresenta saída completa no console e em arquivo CSV;
- sugere limites por cliente respeitando regras de negócio;
- documenta execuções com diferentes entradas e parâmetros;
- mantém rastreabilidade do motivo de cada decisão.
