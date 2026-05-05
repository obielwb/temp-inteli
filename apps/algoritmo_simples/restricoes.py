from __future__ import annotations

from math import floor
from typing import Iterable

from modelos import AvaliacaoCliente, Cliente, ParametrosModelo, ResultadoCarteira, ResultadoCliente


def multiplicador_por_pd(pd_produto: float) -> float:
    """Retorna o multiplicador maximo de alavancagem conforme a faixa de PD."""

    if pd_produto <= 0.10:
        return 1.70
    if pd_produto <= 0.15:
        return 1.40
    if pd_produto <= 0.20:
        return 1.00
    if pd_produto <= 0.30:
        return 0.60
    return 0.30


def normalizar_propensao(clientes: Iterable[Cliente]) -> dict[str, float]:
    """Normaliza o score de propensao por Min-Max para manter escala entre 0 e 1."""

    lista = list(clientes)
    if not lista:
        return {}

    menor = min(cliente.score_propensao_contrato for cliente in lista)
    maior = max(cliente.score_propensao_contrato for cliente in lista)
    if maior == menor:
        return {cliente.token: 1.0 for cliente in lista}

    return {
        cliente.token: (cliente.score_propensao_contrato - menor) / (maior - menor)
        for cliente in lista
    }


def limite_candidato(cliente: Cliente, parametros: ParametrosModelo) -> float:
    """Calcula o maior limite permitido pelas restricoes individuais do cliente."""

    if not cliente.elegivel:
        return 0.0

    teto_por_risco = multiplicador_por_pd(cliente.pd_produto) * cliente.capacidade_pagamento
    teto = min(parametros.limite_maximo, teto_por_risco)

    # O arredondamento para baixo evita sugerir limites fora do passo operacional.
    teto_arredondado = floor(teto / parametros.passo_limite) * parametros.passo_limite

    if teto_arredondado < parametros.limite_minimo:
        return 0.0
    return teto_arredondado


def calcular_retorno(
    limite: float,
    cliente: Cliente,
    propensao_normalizada: float,
    parametros: ParametrosModelo,
) -> tuple[float, float, float]:
    """Calcula renda, perda e retorno esperados para um cliente e limite."""

    renda = parametros.interchange * cliente.taxa_uso * limite * propensao_normalizada
    perda = parametros.lgd * cliente.pd_produto * cliente.taxa_uso * limite
    return renda, perda, renda - perda


def avaliar_clientes(
    clientes: list[Cliente],
    parametros: ParametrosModelo,
) -> list[AvaliacaoCliente]:
    """Aplica as restricoes comuns antes da etapa de escolha do algoritmo."""

    propensoes = normalizar_propensao(clientes)
    avaliacoes: list[AvaliacaoCliente] = []

    for cliente in clientes:
        propensao = propensoes.get(cliente.token, 0.0)
        limite = limite_candidato(cliente, parametros)
        renda, perda, retorno = calcular_retorno(limite, cliente, propensao, parametros)
        motivo_rejeicao = None

        if not cliente.elegivel:
            motivo_rejeicao = "cliente inelegivel pelos filtros de negocio"
        elif limite <= 0:
            motivo_rejeicao = "teto por risco/capacidade abaixo do limite minimo"
        elif retorno <= 0:
            motivo_rejeicao = "retorno esperado nao positivo"

        avaliacoes.append(
            AvaliacaoCliente(
                cliente=cliente,
                propensao_normalizada=propensao,
                limite_candidato=limite,
                renda_esperada=renda,
                perda_esperada=perda,
                retorno_esperado=retorno,
                motivo_rejeicao=motivo_rejeicao,
            )
        )

    return avaliacoes


def pode_incluir_na_carteira(
    avaliacao: AvaliacaoCliente,
    limite_total_atual: float,
    risco_ponderado_atual: float,
    parametros: ParametrosModelo,
) -> bool:
    """Verifica se incluir o cliente preserva a inadimplencia financeira maxima."""

    novo_limite_total = limite_total_atual + avaliacao.limite_candidato
    if novo_limite_total <= 0:
        return False

    novo_risco_ponderado = (
        risco_ponderado_atual
        + avaliacao.cliente.pd_produto * avaliacao.limite_candidato
    )
    nova_inadimplencia = novo_risco_ponderado / novo_limite_total
    return nova_inadimplencia <= parametros.baseline_inadimplencia_financeira


def montar_resultado_carteira(
    clientes: list[Cliente],
    avaliacoes: list[AvaliacaoCliente],
    selecionados: dict[str, str],
    rejeicoes_algoritmo: dict[str, str],
    parametros: ParametrosModelo,
    algoritmo: str,
) -> ResultadoCarteira:
    """Monta uma saida unica para qualquer algoritmo implementado."""

    avaliacoes_por_token = {avaliacao.cliente.token: avaliacao for avaliacao in avaliacoes}
    resultados: list[ResultadoCliente] = []

    for cliente in clientes:
        avaliacao = avaliacoes_por_token[cliente.token]
        selecionado = cliente.token in selecionados

        if selecionado:
            limite = avaliacao.limite_candidato
            renda = avaliacao.renda_esperada
            perda = avaliacao.perda_esperada
            motivo = selecionados[cliente.token]
        else:
            limite = 0.0
            renda = 0.0
            perda = 0.0
            motivo = avaliacao.motivo_rejeicao or rejeicoes_algoritmo.get(cliente.token, "nao selecionado")

        resultados.append(
            ResultadoCliente(
                token=cliente.token,
                pd_produto=cliente.pd_produto,
                capacidade_pagamento=cliente.capacidade_pagamento,
                score_propensao_normalizado=avaliacao.propensao_normalizada,
                taxa_uso=cliente.taxa_uso,
                elegivel=cliente.elegivel,
                limite_sugerido=limite,
                renda_esperada=renda,
                perda_esperada=perda,
                retorno_esperado=renda - perda,
                motivo=motivo,
            )
        )

    limite_total = sum(resultado.limite_sugerido for resultado in resultados)
    renda_total = sum(resultado.renda_esperada for resultado in resultados)
    perda_total = sum(resultado.perda_esperada for resultado in resultados)
    risco_ponderado = sum(
        resultado.pd_produto * resultado.limite_sugerido for resultado in resultados
    )
    inadimplencia_financeira = risco_ponderado / limite_total if limite_total else 0.0

    return ResultadoCarteira(
        clientes=resultados,
        limite_total=limite_total,
        renda_total=renda_total,
        perda_total=perda_total,
        retorno_total=renda_total - perda_total,
        inadimplencia_financeira=inadimplencia_financeira,
        baseline_inadimplencia_financeira=parametros.baseline_inadimplencia_financeira,
        algoritmo=algoritmo,
    )
