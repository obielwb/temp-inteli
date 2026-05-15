"""
Módulo de re-exportação de funções de avaliação.

Fornece acesso conveniente às funções principais de cálculo de métricas e limites.
"""

from __future__ import annotations

from avaliacao import calcular_metricas, limite_maximo_cliente, montar_resultados, multiplicador_por_pd

__all__ = [
    "calcular_metricas",
    "limite_maximo_cliente",
    "montar_resultados",
    "multiplicador_por_pd",
]
