# Pipeline modular de limite pre-aprovado

Este app implementa um fluxo simples para sugerir limites pré-aprovados de cartão de crédito. A ideia principal é separar cada etapa para facilitar leitura, testes e troca de algoritmos.

## Fluxo

1. Carregar CSV ou Parquet.
2. Validar as colunas obrigatórias.
3. Remover linhas incompletas e normalizar `propensao_contratacao` por MinMax.
4. Executar o algoritmo escolhido.
5. Montar métricas individuais e agregadas da carteira.
6. Imprimir o resultado e, opcionalmente, salvar um CSV.

## Entrada

O arquivo precisa ter as colunas:

- `token`
- `probabilidade_inadimplencia`
- `capacidade_pagamento`
- `propensao_contratacao`

Campos extras são ignorados. A taxa de uso é um parametro global do modelo.

## Execucao

```bash
PYTHONPATH=apps/algoritmo_simplex \
python apps/algoritmo_simplex/main.py \
  --entrada apps/algoritmo_simplex/exemplos/clientes.csv \
  --algoritmo simplex
```

Para salvar a saída:

```bash
PYTHONPATH=apps/algoritmo_simplex \
python apps/algoritmo_simplex/main.py \
  --entrada apps/algoritmo_simplex/exemplos/clientes.csv \
  --saida apps/algoritmo_simplex/exemplos/resultado_base.csv \
  --algoritmo branch_bound
```

## Organização

- `modelos.py`: dataclasses de entrada, parâmetros e resultados.
- `ingestao.py`: leitura, validação e pré-processamento.
- `avaliacao.py`: cálculos financeiros e agregação da carteira.
- `restricoes.py`: compatibilidade para funções de avaliação e restrição.
- `algoritmos/`: estratégias plugáveis que retornam uma lista de limites.
- `algoritmos/simplex.py`: implementação do Simplex para a relaxação linear continua.
- `algoritmos/branch_bound.py`: implementação do Branch and Bound para respeitar o limite mínimo operacional.
- `pipeline.py`: orquestração do fluxo completo.
- `main.py`: interface de linha de comando.
- `exemplos/`: arquivos de entrada para execução local.

## Algoritmos

Todo algoritmo deve seguir a assinatura:

```python
def meu_algoritmo(clientes: list[Cliente], parametros: ParametrosModelo) -> list[float]:
    ...
```

O retorno deve ter um limite por cliente, na mesma ordem recebida. Depois, registre a função em `algoritmos/__init__.py`.

Algoritmos atuais:

- `simplex`: algoritmo padrão, com relaxação linear contínua resolvida por tableau e pivotamento.
- `branch_bound`: alternativa que evita limites positivos abaixo do limite mínimo operacional.

## Validacao local

```bash
PYTHONPATH=apps/algoritmo_simplex python apps/algoritmo_simplex/main.py \
  --entrada apps/algoritmo_simplex/exemplos/clientes.csv \
  --algoritmo simplex
```
