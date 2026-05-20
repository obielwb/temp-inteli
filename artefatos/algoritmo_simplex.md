# Algoritmo simplex

## Sumário

- [1. Objetivo](#1-objetivo)
- [2. Local da implementação](#2-local-da-implementação)
- [3. Entradas da aplicação](#3-entradas-da-aplicação)
- [4. Parâmetros de linha de comando](#4-parâmetros-de-linha-de-comando)
- [5. Saídas da aplicação](#5-saídas-da-aplicação)
- [6. Pipeline completo](#6-pipeline-completo)
- [7. Regras e métricas implementadas](#7-regras-e-métricas-implementadas)
- [8. Algoritmo Simplex](#8-algoritmo-simplex)
- [9. Implementação do Branch and Bound](#9-implementação-do-branch-and-bound)
- [10. Execuções documentadas](#10-execuções-documentadas)
- [11. Interpretação dos resultados](#11-interpretação-dos-resultados)
- [12. Conclusão](#12-conclusão)

## 1. Objetivo

Este artefato descreve a implementação em Python do pipeline simplex de sugestão de limites pré-aprovados de cartão de crédito.

O problema tratado é uma versão simplificada do desafio principal do projeto: sugerir um limite por cliente maximizando o retorno esperado da carteira, respeitando restrições de risco, capacidade de pagamento e política operacional de crédito.

A implementação atual oferece dois algoritmos pela mesma interface:

- `simplex`: algoritmo padrão, que resolve uma relaxação linear contínua por tableau e pivotamento.
- `branch_bound`: alternativa que adiciona a decisão operacional de não permitir limites positivos abaixo do limite mínimo.

A aplicação não usa bibliotecas externas de otimização, como `scipy.optimize` ou solvers MILP. O código usa `numpy` apenas para manipulação numérica do tableau no Simplex e implementa a lógica de otimização no próprio repositório.

A entrada é feita por arquivo texto (CSV ou Parquet) informado em `--entrada`, e a saída principal é mostrada no console. Há opção de gravar um arquivo texto CSV de resultados via `--saida`.

## 2. Local da implementação

A aplicação está em:

`apps/algoritmo_simplex`

Arquivos principais:

- `apps/algoritmo_simplex/main.py`: interface de linha de comando, criação dos parâmetros, execução do pipeline e impressão da saída.
- `apps/algoritmo_simplex/pipeline.py`: orquestra leitura, pré-processamento, execução do algoritmo e montagem dos resultados.
- `apps/algoritmo_simplex/ingestao.py`: leitura de CSV/Parquet, validação de colunas, normalização da propensão e gravação do CSV de saída.
- `apps/algoritmo_simplex/modelos.py`: dataclasses de entrada, parâmetros, avaliações e resultados.
- `apps/algoritmo_simplex/avaliacao.py`: cálculo de teto individual, métricas financeiras e agregados da carteira.
- `apps/algoritmo_simplex/restricoes.py`: módulo de compatibilidade que reexporta funções de avaliação/restrição.
- `apps/algoritmo_simplex/algoritmos/__init__.py`: registro dos algoritmos disponíveis.
- `apps/algoritmo_simplex/algoritmos/simplex.py`: implementação do Simplex e da formulação linear usada pelo algoritmo padrão.
- `apps/algoritmo_simplex/algoritmos/branch_bound.py`: implementação do Branch and Bound e da relaxação contínua por mochila fracionária.
- `apps/algoritmo_simplex/exemplos/clientes_analisados.csv`: caminho de arquivo de exemplo referenciado nas execuções documentadas.

## 3. Entradas da aplicação

A aplicação recebe os dados por arquivo informado no argumento obrigatório `--entrada`. A implementação atual aceita arquivos `.csv`, `.parquet` e `.pq`. Não há modo interativo por console para digitação manual de clientes.

O arquivo de entrada precisa conter as seguintes colunas:

| Campo | Descrição |
| --- | --- |
| `token` | Identificador anonimizado do cliente. |
| `probabilidade_inadimplencia` | Probabilidade de inadimplência estimada para o cliente. |
| `capacidade_pagamento` | Capacidade de pagamento estimada. |
| `propensao_contratacao` | Score bruto de propensão à contratação. |

Colunas extras são ignoradas. Linhas com valores vazios em qualquer coluna obrigatória são descartadas no pré-processamento.

Durante o pré-processamento, `propensao_contratacao` é normalizada por MinMax e passa a ser usada internamente como `score_propensao_contrato`. Se todos os clientes tiverem a mesma propensão, a implementação atribui `0.5` para todos.

Valores numéricos podem ser lidos com ponto ou vírgula decimal, pois a função de ingestão converte strings como `"0,25"` para `0.25`.

## 4. Parâmetros de linha de comando

| Parâmetro | Valor padrão | Descrição |
| --- | ---: | --- |
| `--entrada` | obrigatório | Caminho do arquivo CSV ou Parquet de entrada. |
| `--saida` | não definido | Caminho opcional para gravar o CSV de resultado. |
| `--algoritmo` | `simplex` | Algoritmo usado na otimização. Opções atuais: `simplex` e `branch_bound`. |
| `--interchange` | `0.0175` | Taxa de interchange usada no cálculo da renda esperada. |
| `--lgd` | `0.80` | Loss Given Default usada no cálculo da perda esperada. |
| `--limite-minimo` | `200.0` | Menor limite operacional positivo. |
| `--limite-maximo-rejeitado` | `200.0` | Parâmetro preservado no modelo, mas não utilizado pelos algoritmos atuais. |
| `--limite-maximo` | `25000.0` | Limite máximo operacional por cliente. |
| `--baseline-financeiro` | `0.0553` | Perda esperada máxima por real de limite concedido na carteira. |
| `--passo-limite` | `50.0` | Passo usado para arredondar para baixo o teto individual de cada cliente. |
| `--taxa-uso` | `0.70` | Taxa de uso global usada para estimar a exposição sobre o limite. |

Exemplo de execução com o algoritmo padrão:

```bash
PYTHONPATH=apps/algoritmo_simplex python apps/algoritmo_simplex/main.py \
  --entrada apps/algoritmo_simplex/exemplos/clientes_analisados.csv \
  --saida apps/algoritmo_simplex/exemplos/resultado_base.csv \
  --algoritmo simplex \
  --baseline-financeiro 0.0553
```

Exemplo de execução com Branch and Bound:

```bash
PYTHONPATH=apps/algoritmo_simplex python apps/algoritmo_simplex/main.py \
  --entrada apps/algoritmo_simplex/exemplos/clientes_analisados.csv \
  --algoritmo branch_bound
```

Em macOS e Linux, a continuação de linha no terminal usa `\`. Em PowerShell, o equivalente é o acento grave.

## 5. Saídas da aplicação

A aplicação imprime no console:

- algoritmo utilizado;
- total de clientes;
- limite total sugerido;
- renda esperada total;
- perda esperada total;
- retorno esperado total;
- inadimplência financeira estimada;
- baseline financeiro permitido;
- limite, PD, propensão normalizada e retorno esperado de cada cliente.

Quando `--saida` é informado, a aplicação também gera um CSV com:

- `token`;
- `pd_produto`;
- `capacidade_pagamento`;
- `score_propensao_normalizado`;
- `limite_sugerido`;
- `renda_esperada`;
- `perda_esperada`;
- `retorno_esperado`.

## 6. Pipeline completo

O fluxo executado por `executar_pipeline` tem quatro etapas principais:

1. **Carregamento de dados:** `carregar_dados` lê CSV ou Parquet e valida as colunas obrigatórias.
2. **Pré-processamento:** `pre_processar` remove registros incompletos, converte valores numéricos e normaliza a propensão por MinMax.
3. **Otimização:** `executar_algoritmo` seleciona `simplex` ou `branch_bound` e retorna um limite por cliente, mantendo a mesma ordem da entrada.
4. **Montagem de resultados:** `montar_resultados` calcula métricas financeiras individuais, agrega a carteira e devolve um `ResultadoCarteira`.

O `main.py` apenas conecta esse fluxo à linha de comando, imprime os resultados e grava o CSV de saída quando solicitado.

### 6.1. Diagrama do pipeline

![Diagrama do pipeline do algoritmo simplex](../assets/pipeline_algoritmo_simples.svg)

### 6.2. Partes que compõem a pipeline

A pipeline foi separada em partes pequenas para facilitar auditoria, troca de algoritmo e rastreabilidade do resultado.

| Parte | Arquivo/função | Responsabilidade |
| --- | --- | --- |
| Interface de execução | `main.py` | Define argumentos de linha de comando, cria `ParametrosModelo`, chama a pipeline e imprime os resultados. |
| Ingestão | `ingestao.py` / `carregar_dados` | Lê arquivos `.csv`, `.parquet` ou `.pq` e valida se as colunas obrigatórias estão presentes. |
| Pré-processamento | `ingestao.py` / `pre_processar` | Remove linhas incompletas, converte valores numéricos e normaliza `propensao_contratacao` por MinMax. |
| Modelagem dos dados | `modelos.py` | Centraliza as estruturas usadas no fluxo: cliente, parâmetros, avaliação individual e resultado da carteira. |
| Regras financeiras | `avaliacao.py` | Calcula multiplicador por PD, teto individual, renda esperada, perda esperada, retorno esperado e métricas agregadas. |
| Registro de algoritmos | `algoritmos/__init__.py` | Mantém o dicionário `ALGORITMOS` e garante que todo algoritmo retorne um limite por cliente. |
| Otimização Simplex | `algoritmos/simplex.py` | Monta a formulação linear, executa o tableau Simplex e aplica o corte de limite mínimo no pós-processamento. |
| Otimização Branch and Bound | `algoritmos/branch_bound.py` | Resolve a regra `L_i = 0 ou L_i >= limite_minimo` por busca em árvore com relaxação contínua. |
| Montagem da saída | `avaliacao.py` / `montar_resultados` | Recalcula métricas para os limites finais, agrega totais e monta o `ResultadoCarteira`. |
| Persistência opcional | `ingestao.py` / `salvar_resultado_csv` | Grava o CSV final quando o argumento `--saida` é informado. |

Essa organização também permite substituir apenas a etapa de otimização. Desde que uma nova função siga a assinatura esperada e seja registrada em `ALGORITMOS`, o restante da pipeline continua reaproveitando a mesma ingestão, avaliação e saída.

## 7. Regras e métricas implementadas

### 7.1. Teto individual de limite

Antes da otimização, a aplicação calcula um teto operacional por cliente a partir da PD e da capacidade de pagamento.

| Faixa de PD | Multiplicador |
| --- | ---: |
| `PD <= 0.10` | `1.70` |
| `0.10 < PD <= 0.15` | `1.40` |
| `0.15 < PD <= 0.20` | `1.00` |
| `0.20 < PD <= 0.30` | `0.60` |
| `PD > 0.30` | `0.30` |

O teto é calculado como:

```text
teto_bruto = min(limite_maximo, multiplicador_pd * capacidade_pagamento)
teto_final = floor(teto_bruto / passo_limite) * passo_limite
```

O `passo_limite` arredonda o teto individual para baixo. Ele não transforma, por si só, o problema em uma otimização inteira por múltiplos de `passo_limite`. Na implementação atual, os algoritmos podem retornar valores contínuos; no resultado final, os limites são apenas arredondados para duas casas decimais.

### 7.1. Métricas financeiras por cliente

Para cada cliente e um limite candidato `L`, a função `avaliar_rentabilidade` calcula:

```text
ead = L * taxa_uso
renda_esperada = score_propensao_normalizado * ead * interchange * 12
perda_esperada = lgd * pd_produto * ead * score_propensao_normalizado
retorno_esperado = renda_esperada - perda_esperada
```

Onde:

- `ead` é a exposição estimada sobre o limite concedido;
- `renda_esperada` anualiza a receita de interchange;
- `perda_esperada` estima a perda econômica esperada;
- `retorno_esperado` é a diferença entre renda e perda.

A inadimplência financeira estimada da carteira é calculada como:

```text
inadimplencia_financeira = perda_total / limite_total
```

Se o limite total for zero, a implementação retorna inadimplência financeira igual a zero para evitar divisão por zero.

## 8. Algoritmo Simplex

O `simplex` é o algoritmo padrão da aplicação. Ele formula o problema como um programa linear contínuo:

```text
maximizar Σ c_i * L_i
```

Em que:

- `L_i` é o limite sugerido para o cliente `i`;
- `c_i` é o retorno esperado unitário do cliente, calculado por `avaliar_rentabilidade_por_cliente(1.0, cliente, parametros)`.

As restrições montadas em `otimizar_simplex` são:

1. **Teto individual**

```text
L_i <= teto_i
```

2. **Não negatividade**

```text
L_i >= 0
```

3. **Risco financeiro agregado**

```text
Σ (perda_unitaria_i - baseline_financeiro) * L_i <= 0
```

Essa restrição é equivalente a exigir que a perda esperada total da carteira não ultrapasse o baseline por real de limite concedido:

```text
Σ perda_unitaria_i * L_i <= baseline_financeiro * Σ L_i
```

4. **Bloqueio de clientes com retorno unitário negativo**

```text
L_i <= 0, quando c_i < 0
```

Depois de resolver o tableau, a implementação aplica um pós-processamento simples:

```text
se L_i < limite_minimo, então L_i = 0
```

Esse pós-processamento evita a concessão de limites positivos muito baixos, mas não modela de forma nativa a regra semi-contínua `L_i = 0 ou L_i >= limite_minimo`. Por esse motivo, o Branch and Bound foi incluído como algoritmo alternativo.

## 9. Implementação do Branch and Bound

O `branch_bound` resolve a principal limitação operacional do Simplex: a existência de uma zona proibida entre zero e o limite mínimo.

Na política de crédito implementada, uma decisão positiva abaixo de `limite_minimo` não é desejável. Portanto, cada cliente deveria obedecer à regra:

```text
L_i = 0 ou L_i >= limite_minimo
```

Essa regra torna o problema semi-contínuo: cada variável de limite combina uma decisão discreta de aprovação/rejeição com um valor contínuo de limite. O Branch and Bound trata essa parte discreta sem depender de um solver externo.

### 9.1. Como o algoritmo foi implementado

1. **Bounds iniciais por cliente**

Para cada cliente, a implementação calcula o teto individual e o retorno unitário.

- Se o retorno unitário for menor ou igual a zero, ou se o teto for menor que `limite_minimo`, o cliente recebe bounds `(0.0, 0.0)`.
- Caso contrário, o cliente começa com bounds `(0.0, teto)`.

2. **Relaxação contínua por mochila fracionária**

Cada nó da árvore resolve uma relaxação linear contínua em `resolver_relaxacao_lp`. Essa relaxação ignora temporariamente a zona proibida e calcula o melhor limite possível dentro dos bounds atuais.

A implementação usa os coeficientes:

```text
c_i = retorno esperado unitário
w_i = perda esperada unitária - baseline_financeiro
```

O algoritmo inicializa cada cliente no seu limite inferior, acumula lucro e risco, e depois distribui a capacidade restante:

- clientes com `c_i <= 0` não recebem limite adicional;
- clientes com `w_i <= 0` e `c_i > 0` recebem o máximo possível, pois aumentam retorno e melhoram ou não pioram a restrição de risco;
- clientes com `w_i > 0` são ordenados por eficiência `c_i / w_i`, recebendo limite enquanto houver margem de risco.

Como a relaxação tem bounds individuais, objetivo linear e uma única restrição global de risco, essa estratégia é equivalente a uma mochila fracionária e encontra a melhor solução contínua do nó em `O(n log n)`.

3. **Escolha do nó**

Os nós ficam em uma fila de prioridade (`heapq`) ordenada pelo lucro relaxado. Como `heapq` é uma min-heap, a implementação armazena o lucro com sinal negativo para explorar primeiro os nós mais promissores.

4. **Branching**

Quando a solução relaxada possui algum cliente na zona proibida:

```text
0 < L_i < limite_minimo
```

o algoritmo cria dois ramos:

- **Ramo de rejeição:** força `L_i = 0`, com bounds `(0.0, 0.0)`.
- **Ramo de aprovação:** força `L_i >= limite_minimo`, com bounds `(limite_minimo, teto)`.

5. **Poda**

Um nó é descartado quando a melhor solução possível da sua relaxação não supera a melhor solução viável já encontrada. Nós inviáveis pela restrição de risco também são descartados.

6. **Limite de execução**

A implementação interrompe a busca após `50000` iterações para evitar execução indefinida em casos muito complexos. Se nenhuma solução viável for encontrada, retorna limite zero para todos os clientes.

### 9.2. Por que Branch and Bound é viável para este problema

Branch and Bound é viável nesta implementação porque a estrutura do problema é favorável:

- A função objetivo é linear.
- As restrições individuais são bounds simples por cliente.
- A restrição de risco da carteira é uma única restrição agregada linear.
- A parte combinatória está concentrada na regra operacional `L_i = 0 ou L_i >= limite_minimo`.
- A relaxação contínua de cada nó é barata, pois pode ser resolvida como mochila fracionária.
- A relaxação fornece um limite superior de qualidade para podar ramos que não podem melhorar a melhor solução atual.
- Clientes sem retorno positivo ou sem teto suficiente são eliminados já na raiz.

No pior caso, Branch and Bound ainda pode explorar um número exponencial de nós. Mesmo assim, para o artefato atual ele é uma escolha defensável porque torna explícita a decisão de aprovação/rejeição, respeita o limite mínimo de forma nativa e mantém a implementação auditável. Para bases muito grandes ou políticas com muitas restrições adicionais, o caminho mais robusto seria migrar a formulação para um solver de programação linear inteira mista.

## 10. Execuções documentadas

As execuções abaixo foram realizadas com um arquivo de entrada de teste no formato CSV ou Parquet, usando o projeto em `apps/algoritmo_simplex`.

### 10.1. Simplex

Comando:

```bash
PYTHONPATH=apps/algoritmo_simplex python apps/algoritmo_simplex/main.py \
  --entrada apps/algoritmo_simplex/exemplos/clientes_analisados.csv \
  --algoritmo simplex
```

Resultado consolidado:

| Métrica | Valor |
| --- | ---: |
| Total de clientes avaliados | 15 |
| Clientes com limite positivo | 4 |
| Limite total sugerido | R$ 11.650,00 |
| Renda esperada total | R$ 715,06 |
| Perda esperada total | R$ 636,86 |
| Retorno esperado total | R$ 78,20 |
| Inadimplência financeira estimada | 5,4666% |
| Baseline financeiro permitido | 5,5300% |
| Margem remanescente até o baseline | 0,0634 p.p. |

Clientes aprovados:

| Cliente | Limite sugerido | PD | Propensão normalizada | Renda esperada | Perda esperada | Retorno esperado |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `1277668` | R$ 4.400,00 | 24,40% | 66,54% | R$ 430,41 | R$ 400,08 | R$ 30,33 |
| `10198375` | R$ 1.400,00 | 25,10% | 45,70% | R$ 94,06 | R$ 89,94 | R$ 4,12 |
| `10197088` | R$ 4.050,00 | 12,70% | 12,43% | R$ 74,01 | R$ 35,81 | R$ 38,20 |
| `10194633` | R$ 1.800,00 | 25,00% | 44,06% | R$ 116,58 | R$ 111,03 | R$ 5,55 |

A inadimplência financeira estimada foi calculada como:

```text
636,86 / 11650,00 = 5,4666%
```

Como o valor ficou abaixo do baseline de 5,5300%, a solução respeita a restrição global de risco.

### 10.2. Branch and Bound

Comando:

```bash
PYTHONPATH=apps/algoritmo_simplex python apps/algoritmo_simplex/main.py \
  --entrada apps/algoritmo_simplex/exemplos/clientes_analisados.csv \
  --algoritmo branch_bound
```

Resultado consolidado:

| Métrica | Valor |
| --- | ---: |
| Total de clientes avaliados | 15 |
| Clientes com limite positivo | 4 |
| Limite total sugerido | R$ 11.650,00 |
| Renda esperada total | R$ 715,06 |
| Perda esperada total | R$ 636,86 |
| Retorno esperado total | R$ 78,20 |
| Inadimplência financeira estimada | 5,4666% |
| Baseline financeiro permitido | 5,5300% |

### 10.3. Variações de parâmetros e entradas

Foram realizadas execuções adicionais com variações nos parâmetros e na configuração do modelo para documentar o comportamento da aplicação em diferentes cenários:

- `--algoritmo simplex` com baseline financeiro padrão `0.0553` e limite mínimo `200`.
- `--algoritmo branch_bound` com baseline financeiro mais conservador (`0.0450`) e `--limite-minimo 500`.
- `--algoritmo simplex` com `--taxa-uso 0.60` para verificar o efeito de uma exposição menor sobre o limite.

Esses testes demonstram:

- a aplicação lê todos os parâmetros de entrada do problema via CLI e arquivo texto;
- a aplicação produz saída completa no console e, quando solicitado, em CSV de texto;
- o algoritmo produz soluções possíveis mesmo em configurações mais conservadoras;
- os valores de saída mudam conforme `baseline_financeiro`, `limite_minimo` e `taxa_uso`, mostrando diferentes comportamentos de carteira.

Nesta base, `simplex` e `branch_bound` chegaram ao mesmo resultado porque a solução contínua do Simplex já não manteve nenhum cliente aprovado abaixo do limite mínimo operacional. A diferença entre eles fica mais relevante em cenários nos quais a relaxação linear sugere limites positivos menores que `limite_minimo`.

## 11. Visualização risco-retorno

O scatter abaixo mostra, para cada cliente, o risco financeiro e o retorno esperado caso fosse usado o teto operacional calculado. A cor indica a decisão final do algoritmo na execução documentada: pontos verdes foram aprovados e pontos cinza foram rejeitados. A linha vermelha marca o baseline financeiro de 5,5300%.

![Scatter risco-retorno dos clientes analisados](../assets/scatter_risco_retorno.svg)

Essa visualização ajuda a explicar a decisão da carteira: clientes aprovados aparecem em regiões de retorno positivo, enquanto perfis com perda esperada alta ou retorno negativo ficam fora da seleção. O cliente `10197088`, por exemplo, combina baixo risco financeiro e alto retorno líquido; já o cliente `11893136` tem alta propensão, mas aparece com risco e retorno desfavoráveis.

## 12. Interpretação dos resultados

A execução mostra que a decisão não depende apenas da PD, da propensão ou da capacidade de pagamento isoladamente. O limite final resulta da combinação entre retorno marginal, teto operacional e efeito do cliente sobre a restrição financeira agregada.

Em termos de negócio, a recomendação final é defensável porque:

- maximiza retorno esperado positivo de R$ 78,20 no lote analisado;
- mantém a inadimplência financeira estimada em 5,4666%, abaixo do baseline de 5,5300%;
- aprova clientes que contribuem economicamente para a carteira;
- rejeita clientes de retorno negativo, mesmo quando há alta propensão comercial;
- mantém rastreabilidade por cliente, permitindo explicar cada limite sugerido.

### 12.1. Análise por três tipos representativos de cliente

#### 12.1.1. Tipo 1: cliente âncora de risco e retorno líquido - token `10197088`

Este cliente possui PD de 12,70%, capacidade de pagamento de R$ 2.900,00 e propensão original de 0,164, normalizada para 12,43% dentro do lote. O teto calculado para ele foi de R$ 4.050,00, valor integralmente utilizado na solução.

Mesmo com propensão comercial menor que a de outros clientes aprovados, este perfil apresenta perda esperada unitária de apenas 0,8841% por real de limite concedido, muito abaixo do baseline financeiro de 5,5300%. Por isso, além de gerar retorno positivo, ele melhora o equilíbrio de risco da carteira.

| Indicador | Valor |
| --- | ---: |
| Teto operacional calculado | R$ 4.050,00 |
| Limite sugerido | R$ 4.050,00 |
| Renda esperada | R$ 74,01 |
| Perda esperada | R$ 35,81 |
| Retorno esperado | R$ 38,20 |
| Perda esperada / limite | 0,8841% |
| Diferença frente ao baseline | -4,6459 p.p. |

A lógica da decisão é que esse cliente funciona como uma âncora de risco: ele contribui com o maior retorno líquido individual da execução e consome pouco risco financeiro relativo. Esse perfil ajuda a viabilizar a aprovação de clientes com maior receita bruta, mas com perda esperada unitária mais alta.

#### 12.1.2. Tipo 2: cliente aprovado com maior consumo de risco - token `1277668`

Este cliente possui PD de 24,40%, capacidade de pagamento de R$ 7.350,00 e propensão original de 0,460, normalizada para 66,54%. O teto de crédito calculado foi de R$ 4.400,00, também aprovado integralmente.

O caso é relevante porque sua perda esperada unitária é de 9,0927%, acima do baseline de 5,5300%. Isoladamente, portanto, ele pressiona a restrição de inadimplência financeira. Ainda assim, o cliente foi aprovado porque sua alta propensão gera renda esperada suficiente para manter retorno positivo e porque a composição da carteira, especialmente com o cliente `10197088`, mantém o risco agregado abaixo do limite permitido.

| Indicador | Valor |
| --- | ---: |
| Teto operacional calculado | R$ 4.400,00 |
| Limite sugerido | R$ 4.400,00 |
| Renda esperada | R$ 430,41 |
| Perda esperada | R$ 400,08 |
| Retorno esperado | R$ 30,33 |
| Perda esperada / limite | 9,0927% |
| Diferença frente ao baseline | +3,5627 p.p. |

A lógica da decisão é de otimização de portfólio: o cliente não é escolhido por ser o menos arriscado, mas por gerar retorno líquido positivo relevante. O algoritmo aceita esse consumo adicional de risco porque a carteira como um todo permanece aderente ao baseline financeiro.

#### 12.1.3. Tipo 3: cliente rejeitado por retorno esperado negativo - token `11893136`

Este cliente possui PD de 34,70%, capacidade de pagamento de R$ 3.875,00 e a maior propensão original do lote, 0,643, normalizada para 100,00%. Apesar do forte sinal comercial, o risco de crédito domina a avaliação econômica. O teto calculado seria de R$ 1.150,00, mas o limite final foi R$ 0,00.

Se o teto fosse concedido, o cliente geraria renda esperada de R$ 169,05 e perda esperada de R$ 223,47, resultando em retorno esperado negativo de R$ -54,42. Além disso, a perda esperada unitária seria de 19,4320%, muito acima do baseline de 5,5300%.

| Indicador | Valor |
| --- | ---: |
| Teto operacional calculado | R$ 1.150,00 |
| Limite sugerido | R$ 0,00 |
| Renda esperada no teto | R$ 169,05 |
| Perda esperada no teto | R$ 223,47 |
| Retorno esperado no teto | R$ -54,42 |
| Perda esperada / limite no teto | 19,4320% |
| Diferença frente ao baseline | +13,9020 p.p. |

A lógica da decisão é direta: alta propensão de contratação não é suficiente para justificar a concessão quando a perda esperada supera a renda esperada. Nesse caso, os algoritmos preservam a rentabilidade e o controle de risco ao impor limite zero.

## 13. Conclusão

A implementação atual cumpre o objetivo do artefato simplex: lê uma base de clientes, normaliza a propensão, calcula tetos individuais, otimiza limites por dois algoritmos plugáveis e apresenta métricas financeiras rastreáveis por cliente e por carteira. O sistema lê todos os parâmetros de entrada via CLI e arquivo texto, imprime a saída principal no console e grava resultados em CSV quando `--saida` é usado.

O Simplex é adequado como solução linear simples e auditável. O Branch and Bound complementa essa abordagem ao incorporar de forma nativa a decisão operacional de aprovar com limite mínimo ou rejeitar, tornando o resultado mais aderente a uma política real de concessão quando aparecem limites positivos abaixo do mínimo permitido.
