"""
Módulo de algoritmos de otimização para sugestão de limites de crédito.

Contém implementações dos algoritmos Simplex e Branch and Bound,
além de uma interface unificada para execução.
"""

from __future__ import annotations

from collections.abc import Callable

from modelos import Cliente, ParametrosModelo

from .simplex import otimizar_simplex
from .branch_bound import otimizar_branch_and_bound

# Tipo para funções de otimização: recebem clientes e parâmetros, retornam limites
AlgoritmoOtimizacao = Callable[[list[Cliente], ParametrosModelo], list[float]]

# Dicionário com algoritmos disponíveis
ALGORITMOS: dict[str, AlgoritmoOtimizacao] = {
    "simplex": otimizar_simplex,
    "branch_bound": otimizar_branch_and_bound,
}


def executar_algoritmo(
    nome: str,
    clientes: list[Cliente],
    parametros: ParametrosModelo,
) -> list[float]:
    """Executa uma estratégia cadastrada e devolve limites por cliente.

    Args:
        nome: Nome do algoritmo a ser usado (ex: "simplex", "branch_bound").
        clientes: Lista de clientes a serem processados.
        parametros: Parâmetros globais do modelo.

    Returns:
        Lista de limites otimizados, um para cada cliente.

    Raises:
        ValueError: Se o algoritmo não existir ou retornar limites inconsistentes.
    """
    try:
        algoritmo = ALGORITMOS[nome]
    except KeyError as erro:
        disponiveis = ", ".join(sorted(ALGORITMOS))
        raise ValueError(f"Algoritmo desconhecido: {nome}. Opções: {disponiveis}") from erro

    limites = algoritmo(clientes, parametros)
    if len(limites) != len(clientes):
        raise ValueError("O algoritmo deve retornar um limite para cada cliente.")
    return limites
