from __future__ import annotations

from collections.abc import Callable

from modelos import Cliente, ParametrosModelo

from .mock import otimizar_mock
from .simplex import otimizar_simplex

AlgoritmoOtimizacao = Callable[[list[Cliente], ParametrosModelo], list[float]]

ALGORITMOS: dict[str, AlgoritmoOtimizacao] = {
    "mock": otimizar_mock,
    "simplex": otimizar_simplex,
}


def executar_algoritmo(
    nome: str,
    clientes: list[Cliente],
    parametros: ParametrosModelo,
) -> list[float]:
    """Executa uma estrategia cadastrada e devolve limites por cliente."""

    try:
        algoritmo = ALGORITMOS[nome]
    except KeyError as erro:
        disponiveis = ", ".join(sorted(ALGORITMOS))
        raise ValueError(f"Algoritmo desconhecido: {nome}. Opcoes: {disponiveis}") from erro

    limites = algoritmo(clientes, parametros)
    if len(limites) != len(clientes):
        raise ValueError("O algoritmo deve retornar um limite para cada cliente.")
    return limites
