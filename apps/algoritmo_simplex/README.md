# Pipeline modular de limite pre-aprovado

Este app implementa um fluxo simples para sugerir limites pre-aprovados de cartao
de credito. A ideia principal e separar cada etapa para facilitar leitura,
testes e troca de algoritmos.

## Fluxo

1. Carregar CSV ou Parquet.
2. Validar as colunas obrigatorias.
3. Remover linhas incompletas e normalizar `propensao_contratacao` por MinMax.
4. Executar o algoritmo escolhido.
5. Montar metricas individuais e agregadas da carteira.
6. Imprimir o resultado e, opcionalmente, salvar um CSV.

## Entrada

O arquivo precisa ter as colunas:

- `token`
- `probabilidade_inadimplencia`
- `capacidade_pagamento`
- `propensao_contratacao`

Campos extras sao ignorados. A taxa de uso e um parametro global do modelo.

## Execucao

```bash
PYTHONPATH=apps/algoritmo_simples \
python apps/algoritmo_simples/main.py \
  --entrada apps/algoritmo_simples/exemplos/clientes.csv \
  --algoritmo simplex
```

Para salvar a saida:

```bash
PYTHONPATH=apps/algoritmo_simples \
python apps/algoritmo_simples/main.py \
  --entrada apps/algoritmo_simples/exemplos/clientes.csv \
  --saida apps/algoritmo_simples/exemplos/resultado_base.csv \
  --algoritmo branch_bound
```

## Organizacao

- `modelos.py`: dataclasses de entrada, parametros e resultados.
- `ingestao.py`: leitura, validacao e pre-processamento.
- `avaliacao.py`: calculos financeiros e agregacao da carteira.
- `restricoes.py`: compatibilidade para funcoes de avaliacao e restricao.
- `algoritmos/`: estrategias plugaveis que retornam uma lista de limites.
- `algoritmos/simplex.py`: implementacao do Simplex para a relaxacao linear continua.
- `algoritmos/branch_bound.py`: implementacao do Branch and Bound para respeitar o limite minimo operacional.
- `pipeline.py`: orquestracao do fluxo completo.
- `main.py`: interface de linha de comando.
- `exemplos/`: arquivos de entrada para execucao local.

## Algoritmos

Todo algoritmo deve seguir a assinatura:

```python
def meu_algoritmo(clientes: list[Cliente], parametros: ParametrosModelo) -> list[float]:
    ...
```

O retorno deve ter um limite por cliente, na mesma ordem recebida. Depois, registre
a funcao em `algoritmos/__init__.py`.

Algoritmos atuais:

- `simplex`: algoritmo padrao, com relaxacao linear continua resolvida por tableau e pivotamento.
- `branch_bound`: alternativa que evita limites positivos abaixo do limite minimo operacional.

## Validacao local

```bash
PYTHONPATH=apps/algoritmo_simples python apps/algoritmo_simples/main.py \
  --entrada apps/algoritmo_simples/exemplos/clientes.csv \
  --algoritmo simplex
```
