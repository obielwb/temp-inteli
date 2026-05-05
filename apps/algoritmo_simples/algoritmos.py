from __future__ import annotations

from collections.abc import Callable

from modelos import Cliente, ParametrosModelo, ResultadoCarteira
from restricoes import (
    avaliar_clientes,
    montar_resultado_carteira,
    pode_incluir_na_carteira,
)

AlgoritmoOtimizacao = Callable[[list[Cliente], ParametrosModelo], ResultadoCarteira]


def algoritmo_guloso(clientes: list[Cliente], parametros: ParametrosModelo) -> ResultadoCarteira:
    """Seleciona clientes pelo maior retorno esperado por real de limite concedido."""

    avaliacoes = avaliar_clientes(clientes, parametros)
    candidatos = [
        avaliacao
        for avaliacao in avaliacoes
        if avaliacao.motivo_rejeicao is None
    ]

    # Esta e a escolha gulosa: sempre tentar primeiro o maior retorno por unidade de limite.
    candidatos.sort(
        key=lambda avaliacao: (
            avaliacao.retorno_esperado / avaliacao.limite_candidato,
            avaliacao.retorno_esperado,
        ),
        reverse=True,
    )

    selecionados: dict[str, str] = {}
    rejeicoes_algoritmo: dict[str, str] = {}
    limite_total = 0.0
    risco_ponderado = 0.0

    for avaliacao in candidatos:
        token = avaliacao.cliente.token
        if pode_incluir_na_carteira(avaliacao, limite_total, risco_ponderado, parametros):
            selecionados[token] = "selecionado"
            limite_total += avaliacao.limite_candidato
            risco_ponderado += avaliacao.cliente.pd_produto * avaliacao.limite_candidato
        else:
            rejeicoes_algoritmo[token] = "inclusao ultrapassaria baseline financeiro"

    return montar_resultado_carteira(
        clientes=clientes,
        avaliacoes=avaliacoes,
        selecionados=selecionados,
        rejeicoes_algoritmo=rejeicoes_algoritmo,
        parametros=parametros,
        algoritmo="guloso",
    )


def algoritmo_sequencial(clientes: list[Cliente], parametros: ParametrosModelo) -> ResultadoCarteira:
    """Seleciona clientes na ordem de entrada, servindo como baseline de comparacao."""

    avaliacoes = avaliar_clientes(clientes, parametros)
    selecionados: dict[str, str] = {}
    rejeicoes_algoritmo: dict[str, str] = {}
    limite_total = 0.0
    risco_ponderado = 0.0

    for avaliacao in avaliacoes:
        token = avaliacao.cliente.token
        if avaliacao.motivo_rejeicao is not None:
            continue

        # Este algoritmo nao reordena os candidatos; ele ajuda a comparar contra o guloso.
        if pode_incluir_na_carteira(avaliacao, limite_total, risco_ponderado, parametros):
            selecionados[token] = "selecionado"
            limite_total += avaliacao.limite_candidato
            risco_ponderado += avaliacao.cliente.pd_produto * avaliacao.limite_candidato
        else:
            rejeicoes_algoritmo[token] = "inclusao ultrapassaria baseline financeiro"

    return montar_resultado_carteira(
        clientes=clientes,
        avaliacoes=avaliacoes,
        selecionados=selecionados,
        rejeicoes_algoritmo=rejeicoes_algoritmo,
        parametros=parametros,
        algoritmo="sequencial",
    )


ALGORITMOS: dict[str, AlgoritmoOtimizacao] = {
    "guloso": algoritmo_guloso,
    "sequencial": algoritmo_sequencial,
    
}


def executar_algoritmo(
    nome: str,
    clientes: list[Cliente],
    parametros: ParametrosModelo,
) -> ResultadoCarteira:
    """Executa um algoritmo cadastrado usando a interface comum do projeto."""

    try:
        algoritmo = ALGORITMOS[nome]
    except KeyError as erro:
        disponiveis = ", ".join(sorted(ALGORITMOS))
        raise ValueError(f"Algoritmo desconhecido: {nome}. Opcoes: {disponiveis}") from erro

    return algoritmo(clientes, parametros)
