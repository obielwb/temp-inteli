from __future__ import annotations

from modelos import Cliente, ParametrosModelo


def otimizar_simplex(clientes: list[Cliente], parametros: ParametrosModelo) -> list[float]:
    """Ponto de entrada futuro para o modelo Simplex."""

    # Futuro: montar a funcao objetivo para maximizar retorno esperado.
    # Futuro: montar bounds individuais de limite para cada cliente.
    # Futuro: montar restricoes globais, incluindo baseline de inadimplencia.
    # Futuro: chamar scipy.optimize.linprog(method="highs") e traduzir a solucao.
    return [0.0 for _ in clientes]
