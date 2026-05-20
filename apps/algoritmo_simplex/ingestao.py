from __future__ import annotations

import csv
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any

from modelos import Cliente, ResultadoCarteira

# Colunas obrigatórias no arquivo de entrada
COLUNAS_OBRIGATORIAS = {
    "token",
    "probabilidade_inadimplencia",
    "capacidade_pagamento",
    "propensao_contratacao",
}


def decimal_para_float(valor: Any) -> float:
    """Converte números com ponto ou vírgula decimal para float.

    Args:
        valor: Valor a ser convertido.

    Returns:
        Valor convertido para float.
    """
    if isinstance(valor, str):
        return float(valor.replace(",", "."))
    return float(valor)


def carregar_dados(caminho: str | Path) -> list[dict[str, Any]]:
    """Lê um arquivo CSV ou Parquet e devolve linhas como dicionários.

    Args:
        caminho: Caminho para o arquivo de entrada.

    Returns:
        Lista de dicionários representando as linhas do arquivo.

    Raises:
        ValueError: Se o formato não for suportado.
    """
    caminho = Path(caminho)
    sufixo = caminho.suffix.lower()

    if sufixo == ".csv":
        return _carregar_csv(caminho)
    if sufixo in {".parquet", ".pq"}:
        return _carregar_parquet(caminho)

    raise ValueError(f"Formato não suportado: '{sufixo}'. Use .csv ou .parquet.")


def _carregar_csv(caminho: Path) -> list[dict[str, Any]]:
    """Carrega dados de um arquivo CSV."""
    with caminho.open(newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        _validar_colunas(leitor.fieldnames or [])
        return list(leitor)


def _carregar_parquet(caminho: Path) -> list[dict[str, Any]]:
    """Carrega dados de um arquivo Parquet usando pandas."""
    try:
        import pandas as pd
    except ImportError as erro:
        raise RuntimeError("Leitura de Parquet requer pandas e pyarrow instalados.") from erro

    df = pd.read_parquet(caminho)
    _validar_colunas(df.columns)
    return df.to_dict("records")


def _validar_colunas(colunas: Iterable[str]) -> None:
    """Valida se todas as colunas obrigatórias estão presentes."""
    faltando = COLUNAS_OBRIGATORIAS - set(colunas)
    if faltando:
        colunas_faltando = ", ".join(sorted(faltando))
        raise ValueError(f"Colunas ausentes no arquivo: {colunas_faltando}")


def pre_processar(linhas: Iterable[Mapping[str, Any]]) -> list[Cliente]:
    """Remove linhas incompletas, normaliza propensão e instancia clientes.

    Args:
        linhas: Linhas brutas do arquivo.

    Returns:
        Lista de objetos Cliente processados.
    """
    # Filtra linhas com valores válidos em todas as colunas obrigatórias
    registros = [
        linha
        for linha in linhas
        if all(_nao_nulo_nao_vazio(linha.get(coluna)) for coluna in COLUNAS_OBRIGATORIAS)
    ]

    # Extrai propensões para normalização
    propensoes = [
        decimal_para_float(linha["propensao_contratacao"])
        for linha in registros
    ]
    propensoes_normalizadas = _normalizar_minmax(propensoes)

    clientes: list[Cliente] = []
    for linha, propensao in zip(registros, propensoes_normalizadas):
        clientes.append(
            Cliente(
                token=str(linha["token"]),
                pd_produto=decimal_para_float(linha["probabilidade_inadimplencia"]),
                capacidade_pagamento=decimal_para_float(linha["capacidade_pagamento"]),
                score_propensao_contrato=propensao,
            )
        )
    return clientes


def _nao_nulo_nao_vazio(valor: Any) -> bool:
    """Verifica se um valor é considerado válido (não nulo e não vazio)."""
    return valor is not None and str(valor).strip() != ""


def _normalizar_minmax(valores: list[float]) -> list[float]:
    """Normaliza uma lista de valores para o intervalo [0, 1] usando min-max."""
    if not valores:
        return []
    minimo = min(valores)
    maximo = max(valores)
    if minimo == maximo:
        return [1.0] * len(valores)  # Se todos iguais, define como 1.0
    return [(v - minimo) / (maximo - minimo) for v in valores]


def ler_clientes(caminho: str | Path) -> list[Cliente]:
    """Executa leitura e pre-processamento em uma unica chamada."""

    return pre_processar(carregar_dados(caminho))


def salvar_resultado_csv(resultado: ResultadoCarteira, caminho: Path) -> None:
    """Grava o resultado padronizado da carteira em CSV."""

    campos = [
        "token",
        "pd_produto",
        "capacidade_pagamento",
        "score_propensao_normalizado",
        "limite_sugerido",
        "renda_esperada",
        "perda_esperada",
        "retorno_esperado",
    ]
    with caminho.open("w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        for cliente in resultado.clientes:
            escritor.writerow({campo: getattr(cliente, campo) for campo in campos})
