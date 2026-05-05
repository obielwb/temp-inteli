from __future__ import annotations

from algoritmos import algoritmo_guloso
from modelos import Cliente, ParametrosModelo, ResultadoCarteira, ResultadoCliente
from restricoes import calcular_retorno, limite_candidato, multiplicador_por_pd, normalizar_propensao


def otimizar_limites(
    clientes: list[Cliente],
    parametros: ParametrosModelo,
) -> ResultadoCarteira:
    """Mantem compatibilidade com a primeira versao, usando o algoritmo guloso."""

    return algoritmo_guloso(clientes, parametros)


__all__ = [
    "Cliente",
    "ParametrosModelo",
    "ResultadoCarteira",
    "ResultadoCliente",
    "calcular_retorno",
    "limite_candidato",
    "multiplicador_por_pd",
    "normalizar_propensao",
    "otimizar_limites",
]
