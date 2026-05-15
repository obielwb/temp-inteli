from __future__ import annotations

import csv
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any

from modelos import Cliente, ResultadoCarteira

COLUNAS_OBRIGATORIAS = {
    "token",
    "probabilidade_inadimplencia",
    "capacidade_pagamento",
    "propensao_contratacao",
}


def float_decimal(valor: Any) -> float:
    """Converte numeros com ponto ou virgula decimal para float."""

    if isinstance(valor, str):
        return float(valor.replace(",", "."))
    return float(valor)


def carregar_dados(caminho: str | Path) -> list[dict[str, Any]]:
    """Le um arquivo CSV ou Parquet e devolve linhas como dicionarios."""

    caminho = Path(caminho)
    sufixo = caminho.suffix.lower()

    if sufixo == ".csv":
        return _carregar_csv(caminho)
    if sufixo in {".parquet", ".pq"}:
        return _carregar_parquet(caminho)

    raise ValueError(f"Formato nao suportado: '{sufixo}'. Use .csv ou .parquet.")


def _carregar_csv(caminho: Path) -> list[dict[str, Any]]:
    with caminho.open(newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        _validar_colunas(leitor.fieldnames or [])
        return list(leitor)


def _carregar_parquet(caminho: Path) -> list[dict[str, Any]]:
    try:
        import pandas as pd
    except ImportError as erro:
        raise RuntimeError("Leitura de Parquet requer pandas e pyarrow instalados.") from erro

    df = pd.read_parquet(caminho)
    _validar_colunas(df.columns)
    return df.to_dict("records")


def _validar_colunas(colunas: Iterable[str]) -> None:
    faltando = COLUNAS_OBRIGATORIAS - set(colunas)
    if faltando:
        colunas_faltando = ", ".join(sorted(faltando))
        raise ValueError(f"Colunas ausentes no arquivo: {colunas_faltando}")


def pre_processar(linhas: Iterable[Mapping[str, Any]]) -> list[Cliente]:
    """Remove linhas incompletas, normaliza propensao e instancia clientes."""

    registros = [
        linha
        for linha in linhas
        if all(_tem_valor(linha.get(coluna)) for coluna in COLUNAS_OBRIGATORIAS)
    ]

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
    return valor is not None and str(valor).strip() != ""


def _normalizar_minmax(valores: list[float]) -> list[float]:
    if not valores:
        return []

    menor = min(valores)
    maior = max(valores)
    if maior == menor:
        return [0.5 for _ in valores]

    return [(valor - menor) / (maior - menor) for valor in valores]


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
