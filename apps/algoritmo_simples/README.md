# Pipeline modular de limite pre-aprovado

Este app implementa um fluxo simples para sugerir limites pre-aprovados de cartao
de credito. A ideia principal e separar cada etapa para facilitar leitura,
testes e troca de algoritmos.

## Fluxo

1. Carregar CSV ou Parquet.
2. Validar as colunas obrigatorias.
3. Remover linhas incompletas e normalizar `score_propensao_contrato` por MinMax.
4. Executar o algoritmo escolhido.
5. Montar metricas individuais e agregadas da carteira.
6. Imprimir o resultado e, opcionalmente, salvar um CSV.

## Entrada

O arquivo precisa ter as colunas:

- `token`
- `pd_produto`
- `capacidade_pagamento`
- `score_propensao_contrato`

Campos extras em CSVs antigos, como `taxa_uso` e `elegivel`, sao ignorados. A
taxa de uso agora e um parametro global do modelo.

## Execucao

```bash
python apps/algoritmo_simples/main.py \
  --entrada apps/algoritmo_simples/exemplos/clientes_base.csv \
  --algoritmo simplex
```

Para salvar a saida:

```bash
python apps/algoritmo_simples/main.py \
  --entrada apps/algoritmo_simples/exemplos/clientes_base.csv \
  --saida apps/algoritmo_simples/exemplos/resultado_base.csv \
  --algoritmo mock
```

## Organizacao

- `modelos.py`: dataclasses de entrada, parametros e resultados.
- `ingestao.py`: leitura, validacao e pre-processamento.
- `avaliacao.py`: calculos financeiros e agregacao da carteira.
- `algoritmos/`: estrategias plugaveis que retornam uma lista de limites.
- `pipeline.py`: orquestracao do fluxo completo.
- `main.py`: interface de linha de comando.

## Algoritmos

Todo algoritmo deve seguir a assinatura:

```python
def meu_algoritmo(clientes: list[Cliente], parametros: ParametrosModelo) -> list[float]:
    ...
```

O retorno deve ter um limite por cliente, na mesma ordem recebida. Depois, registre
a funcao em `algoritmos/__init__.py`.

Algoritmos atuais:

- `simplex`: ponto de entrada mockado para a futura implementacao com `linprog`.
- `mock`: retorna o teto individual calculado pelas regras simples de avaliacao.

## Testes

```bash
PYTHONPATH=apps/algoritmo_simples python -m unittest discover apps/algoritmo_simples/tests
```
