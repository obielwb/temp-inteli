# Algoritmo simples

## Objetivo

Este artefato descreve a implementação de um algoritmo simples em Python para resolver uma versão simplificada do problema de definição de limites pré-aprovados de cartão de crédito.

O problema original do projeto busca sugerir um limite ótimo por cliente, maximizando retorno esperado e respeitando restrições de risco, capacidade de pagamento e política de crédito. Nesta versão simples, foi implementado um algoritmo guloso, sem bibliotecas externas de otimização, para gerar uma solução possível e auditável.

## Local da implementação

A aplicação foi criada em:

`apps/algoritmo_simples`

Arquivos principais:

- `apps/algoritmo_simples/main.py`: interface de console, leitura de CSV e gravação da saída.
- `apps/algoritmo_simples/modelos.py`: classes padronizadas de entrada, parâmetros e resultados.
- `apps/algoritmo_simples/ingestao.py`: leitura de CSV/console e gravação de resultados.
- `apps/algoritmo_simples/restricoes.py`: funções reutilizáveis de restrições, limite candidato, retorno esperado e baseline financeiro.
- `apps/algoritmo_simples/algoritmos.py`: algoritmos cadastrados com a mesma interface.
- `apps/algoritmo_simples/comparar_algoritmos.py`: execução de múltiplos algoritmos na mesma entrada para comparação.
- `apps/algoritmo_simples/otimizador_credito.py`: compatibilidade com a primeira versão, chamando o algoritmo guloso.
- `apps/algoritmo_simples/tests/test_otimizador_credito.py`: testes unitários.
- `apps/algoritmo_simples/exemplos/*.csv`: entradas e saídas usadas nas execuções.

## Entradas da aplicação

A aplicação pode receber dados por console ou por arquivo CSV.

No modo CSV, cada cliente deve conter os seguintes campos:

| Campo | Descrição |
| --- | --- |
| `token` | Identificador anonimizado do cliente |
| `pd_produto` | Probabilidade de inadimplência do cliente |
| `capacidade_pagamento` | Capacidade de pagamento estimada |
| `score_propensao_contrato` | Score de propensão de contratação |
| `taxa_uso` | Taxa esperada de uso do limite |
| `elegivel` | Indicador de elegibilidade pelos filtros de negócio |

Além disso, a aplicação lê parâmetros globais por linha de comando:

| Parâmetro | Valor padrão | Descrição |
| --- | ---: | --- |
| `--interchange` | `0.0175` | Taxa de interchange |
| `--lgd` | `0.60` | Loss Given Default |
| `--limite-minimo` | `200` | Limite mínimo operacional |
| `--limite-maximo` | `25000` | Limite máximo operacional |
| `--baseline-financeiro` | `0.0553` | Inadimplência financeira máxima permitida |
| `--passo-limite` | `100` | Arredondamento dos limites sugeridos |
| `--taxa-uso-padrao` | `0.75` | Taxa de uso usada quando o CSV não informa o campo |

Exemplo de execução:

```bash
python apps/algoritmo_simples/main.py \
  --entrada apps/algoritmo_simples/exemplos/clientes_base.csv \
  --saida apps/algoritmo_simples/exemplos/resultado_base.csv \
  --algoritmo guloso \
  --baseline-financeiro 0.0553
```

Também é possível executar um algoritmo alternativo de comparação:

```bash
python apps/algoritmo_simples/main.py \
  --entrada apps/algoritmo_simples/exemplos/clientes_base.csv \
  --saida apps/algoritmo_simples/exemplos/resultado_sequencial.csv \
  --algoritmo sequencial
```

Para comparar vários algoritmos em uma única tabela:

```bash
python apps/algoritmo_simples/comparar_algoritmos.py \
  --entrada apps/algoritmo_simples/exemplos/clientes_base.csv \
  --saida-resumo apps/algoritmo_simples/exemplos/comparacao_algoritmos.csv \
  --algoritmos guloso sequencial
```

## Saídas da aplicação

A aplicação apresenta no console:

- limite total sugerido para a carteira;
- renda esperada total;
- perda esperada total;
- retorno esperado total;
- inadimplência financeira estimada;
- baseline financeiro permitido;
- limite sugerido, PD, retorno esperado e motivo da decisão por cliente.

Quando o parâmetro `--saida` é informado, a aplicação também gera um CSV com:

- `token`;
- `pd_produto`;
- `capacidade_pagamento`;
- `score_propensao_normalizado`;
- `taxa_uso`;
- `elegivel`;
- `limite_sugerido`;
- `renda_esperada`;
- `perda_esperada`;
- `retorno_esperado`;
- `motivo`.

## Descrição do algoritmo implementado

O algoritmo segue uma estratégia gulosa. Ele não garante a solução ótima global, mas produz uma solução possível, respeitando as principais restrições do problema simplificado.

Etapas:

1. Lê os clientes e os parâmetros globais.
2. Normaliza o `score_propensao_contrato` pelo método Min-Max, gerando um valor entre 0 e 1.
3. Define um multiplicador máximo de alavancagem conforme a faixa de `pd_produto`:

| Faixa de PD | Multiplicador |
| --- | ---: |
| `PD <= 0,10` | `1,70` |
| `0,10 < PD <= 0,15` | `1,40` |
| `0,15 < PD <= 0,20` | `1,00` |
| `0,20 < PD <= 0,30` | `0,60` |
| `PD > 0,30` | `0,30` |

4. Calcula o limite candidato de cada cliente:

```text
limite_candidato = min(limite_maximo, multiplicador_por_pd * capacidade_pagamento)
```

O valor é arredondado para baixo de acordo com o `passo_limite`. Se ficar abaixo do limite mínimo, o cliente recebe limite zero.

5. Calcula renda, perda e retorno esperados:

```text
renda_esperada = interchange * taxa_uso * limite * propensao_normalizada
perda_esperada = lgd * pd_produto * taxa_uso * limite
retorno_esperado = renda_esperada - perda_esperada
```

6. Remove clientes inelegíveis, clientes com limite candidato abaixo do mínimo e clientes com retorno esperado não positivo.
7. Ordena os candidatos restantes pelo maior retorno esperado por real de limite concedido.
8. Seleciona clientes nessa ordem, desde que a inclusão não ultrapasse o baseline de inadimplência financeira:

```text
sum(PD_i * L_i) / sum(L_i) <= baseline_financeiro
```

9. Gera a saída final com limites sugeridos e motivo da decisão por cliente.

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
  --entrada apps/algoritmo_simples/exemplos/clientes_base.csv \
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
  --entrada apps/algoritmo_simples/exemplos/clientes_base.csv \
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
