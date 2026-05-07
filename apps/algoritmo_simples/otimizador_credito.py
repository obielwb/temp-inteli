from __future__ import annotations

from algoritmos import executar_algoritmo
from avaliacao import calcular_metricas, limite_maximo_cliente, montar_resultados, multiplicador_por_pd
from ingestao import carregar_dados, pre_processar
from modelos import Cliente, ParametrosModelo, ResultadoCarteira, ResultadoCliente


def otimizar_limites(
    clientes: list[Cliente],
    parametros: ParametrosModelo,
    algoritmo: str = "simplex",
) -> ResultadoCarteira:
    """Mantem uma entrada simples para executar um algoritmo e montar a carteira."""

    limites = executar_algoritmo(algoritmo, clientes, parametros)
    return montar_resultados(clientes, limites, parametros, algoritmo)


__all__ = [
    "Cliente",
    "ParametrosModelo",
    "ResultadoCarteira",
    "ResultadoCliente",
    "calcular_metricas",
    "carregar_dados",
    "limite_maximo_cliente",
    "montar_resultados",
    "multiplicador_por_pd",
    "otimizar_limites",
    "pre_processar",
]
