"""
Módulo de re-exportação de funções de avaliação.

Fornece acesso conveniente às funções principais de cálculo de métricas e limites.
"""

from __future__ import annotations

from avaliacao import avaliar_rentabilidade_por_cliente, calcular_limite_maximo_cliente, montar_resultados, multiplicador_por_pd

__all__ = [
    "avaliar_rentabilidade_por_cliente",
    "calcular_limite_maximo_cliente",
    "montar_resultados",
    "multiplicador_por_pd",
]
