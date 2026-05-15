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


def float_decimal(valor: Any) -> float:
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
        if all(_tem_valor(linha.get(coluna)) for coluna in COLUNAS_OBRIGATORIAS)
    ]

    # Extrai propensões para normalização
    propensoes = [
        float_decimal(linha["propensao_contratacao"])
        for linha in registros
    ]
    propensoes_normalizadas = _normalizar_minmax(propensoes)

    clientes: list[Cliente] = []
    for linha, propensao in zip(registros, propensoes_normalizadas):
        clientes.append(
            Cliente(
                token=str(linha["token"]),
                pd_produto=float_decimal(linha["probabilidade_inadimplencia"]),
                capacidade_pagamento=float_decimal(linha["capacidade_pagamento"]),
                score_propensao_contrato=propensao,
            )
        )
    return clientes


def _tem_valor(valor: Any) -> bool:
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


def salvar_resultado_csv(resultado: ResultadoCarteira, caminho: str | Path) -> None:
    """Salva os resultados da carteira em um arquivo CSV.

    Args:
        resultado: Resultado da otimização da carteira.
        caminho: Caminho para o arquivo de saída.
    """
    import csv
    from pathlib import Path

    caminho = Path(caminho)
    with caminho.open("w", newline="", encoding="utf-8") as arquivo:
        writer = csv.writer(arquivo)
        # Cabeçalho
        writer.writerow([
            "token",
            "pd_produto",
            "capacidade_pagamento",
            "score_propensao_normalizado",
            "limite_sugerido",
            "renda_esperada",
            "perda_esperada",
            "retorno_esperado",
        ])
        # Dados
        for cliente in resultado.clientes:
            writer.writerow([
                cliente.token,
                cliente.pd_produto,
                cliente.capacidade_pagamento,
                cliente.score_propensao_normalizado,
                cliente.limite_sugerido,
                cliente.renda_esperada,
                cliente.perda_esperada,
                cliente.retorno_esperado,
            ])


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
