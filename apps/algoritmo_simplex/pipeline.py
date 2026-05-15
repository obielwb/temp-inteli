"""
Módulo do pipeline principal para processamento de dados e otimização.

Coordena as etapas de carregamento, pré-processamento, otimização e montagem dos resultados.
"""

from __future__ import annotations

from pathlib import Path

from algoritmos import executar_algoritmo
from avaliacao import montar_resultados
from ingestao import carregar_dados, pre_processar
from modelos import ParametrosModelo, ResultadoCarteira


def executar_pipeline(
    caminho_arquivo: str | Path,
    algoritmo: str,
    parametros: ParametrosModelo,
) -> ResultadoCarteira:
    """Executa o fluxo completo de leitura, otimização e montagem da carteira.

    Args:
        caminho_arquivo: Caminho para o arquivo de entrada (CSV ou Parquet).
        algoritmo: Nome do algoritmo de otimização a usar.
        parametros: Parâmetros globais do modelo.

    Returns:
        Resultado completo da carteira otimizada.
    """
    linhas = carregar_dados(caminho_arquivo)
    clientes = pre_processar(linhas)
    limites = executar_algoritmo(algoritmo, clientes, parametros)
    return montar_resultados(clientes, limites, parametros, algoritmo)
