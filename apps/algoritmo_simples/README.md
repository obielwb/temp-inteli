# Algoritmo simples de limite pre-aprovado

Este app implementa uma versao simplificada do problema de definicao de limites pre-aprovados de cartao de credito.

## Entrada

A aplicacao pode ler os clientes via console ou por arquivo CSV. O CSV deve conter:

- `token`
- `pd_produto`
- `capacidade_pagamento`
- `score_propensao_contrato`
- `taxa_uso`
- `elegivel`

## Saida

A aplicacao imprime um resumo da carteira no console e, quando `--saida` e informado, grava um CSV com o limite sugerido e as metricas de retorno por cliente.

## Execucao

```bash
python apps/algoritmo_simples/main.py \
  --entrada apps/algoritmo_simples/exemplos/clientes_base.csv \
  --saida apps/algoritmo_simples/exemplos/resultado_base.csv \
  --algoritmo guloso \
  --baseline-financeiro 0.0553
```

Tambem existe o algoritmo `sequencial`, usado como baseline simples de comparacao:

```bash
python apps/algoritmo_simples/main.py \
  --entrada apps/algoritmo_simples/exemplos/clientes_base.csv \
  --saida apps/algoritmo_simples/exemplos/resultado_sequencial.csv \
  --algoritmo sequencial
```

## Organizacao modular

- `modelos.py`: classes de entrada, parametros e resultados.
- `ingestao.py`: leitura de CSV/console e escrita do CSV de saida.
- `restricoes.py`: regras reutilizaveis de limite candidato, retorno esperado e baseline financeiro.
- `algoritmos.py`: estrategias de otimizacao que usam o mesmo contrato.
- `comparar_algoritmos.py`: executa mais de um algoritmo na mesma entrada e gera um resumo comparativo.

Para criar um novo algoritmo, adicione uma funcao em `algoritmos.py` com a assinatura:

```python
def meu_algoritmo(clientes: list[Cliente], parametros: ParametrosModelo) -> ResultadoCarteira:
    ...
```

Depois registre a funcao no dicionario `ALGORITMOS`.

## Comparacao de algoritmos

```bash
python apps/algoritmo_simples/comparar_algoritmos.py \
  --entrada apps/algoritmo_simples/exemplos/clientes_base.csv \
  --saida-resumo apps/algoritmo_simples/exemplos/comparacao_algoritmos.csv \
  --algoritmos guloso sequencial
```

## Testes

```bash
PYTHONPATH=apps/algoritmo_simples python -m unittest discover apps/algoritmo_simples/tests
```
