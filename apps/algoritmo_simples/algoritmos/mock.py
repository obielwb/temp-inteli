from __future__ import annotations

from avaliacao import limite_maximo_cliente
from modelos import Cliente, ParametrosModelo


def otimizar_mock(clientes: list[Cliente], parametros: ParametrosModelo) -> list[float]:
    """Algoritmo simples para validar o fluxo modular sem otimizacao real."""

    limites: list[float] = []
    for cliente in clientes:
        limite = limite_maximo_cliente(cliente, parametros)
        if limite < parametros.limite_minimo:
            limite = 0.0
        limites.append(limite)
    return limites
