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
    """Executa o fluxo completo de leitura, otimizacao e montagem da carteira."""

    linhas = carregar_dados(caminho_arquivo)
    clientes = pre_processar(linhas)
    limites = executar_algoritmo(algoritmo, clientes, parametros)
    return montar_resultados(clientes, limites, parametros, algoritmo)
