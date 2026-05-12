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

### Execução 5: análise aprofundada do Simplex com lote de clientes analisados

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
