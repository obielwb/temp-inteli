from __future__ import annotations

from collections.abc import Callable

from modelos import Cliente, ParametrosModelo

from .mock import otimizar_mock
from .simplex import otimizar_simplex
from .branch_bound import otimizar_branch_and_bound

AlgoritmoOtimizacao = Callable[[list[Cliente], ParametrosModelo], list[float]]

ALGORITMOS: dict[str, AlgoritmoOtimizacao] = {
    "mock": otimizar_mock,
    "simplex": otimizar_simplex,
    "branch_bound": otimizar_branch_and_bound,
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
