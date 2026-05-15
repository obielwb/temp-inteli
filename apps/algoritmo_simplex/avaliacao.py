from __future__ import annotations

from math import floor

from modelos import (
    AvaliacaoCliente,
    Cliente,
    ParametrosModelo,
    ResultadoCarteira,
    ResultadoCliente,
)

# Faixas de PD (Probabilidade de Inadimplência) com seus respectivos multiplicadores de alavancagem.
# Cada tupla representa (PD máximo, multiplicador).
FAIXAS_MULTIPLICADOR: list[tuple[float, float]] = [
    (0.10, 1.70),
    (0.15, 1.40),
    (0.20, 1.00),
    (0.30, 0.60),
    (float("inf"), 0.30),
]


def multiplicador_por_pd(pd_produto: float) -> float:
    """Retorna o multiplicador de alavancagem para a faixa de PD.

    Args:
        pd_produto: Probabilidade de inadimplência do produto do cliente.

    Returns:
        Multiplicador correspondente à faixa de PD.
    """
    for pd_maximo, multiplicador in FAIXAS_MULTIPLICADOR:
        if pd_produto <= pd_maximo:
            return multiplicador
    return FAIXAS_MULTIPLICADOR[-1][1]


def limite_maximo_cliente(cliente: Cliente, parametros: ParametrosModelo) -> float:
    """Calcula o teto operacional individual antes da otimização.

    O limite é determinado pelo mínimo entre o limite máximo global e o limite baseado no risco,
    arredondado para baixo ao passo definido.

    Args:
        cliente: Dados do cliente.
        parametros: Parâmetros globais do modelo.

    Returns:
        Limite máximo possível para o cliente.
    """
    # Calcula o limite baseado no risco: multiplicador * capacidade de pagamento
    teto_por_risco = multiplicador_por_pd(cliente.pd_produto) * cliente.capacidade_pagamento
    # Limite final é o mínimo entre global e por risco
    teto = min(parametros.limite_maximo, teto_por_risco)
    # Arredonda para baixo ao passo definido
    return floor(teto / parametros.passo_limite) * parametros.passo_limite


def calcular_metricas(
    limite: float,
    cliente: Cliente,
    parametros: ParametrosModelo,
) -> AvaliacaoCliente:
    """Calcula renda, perda e retorno esperados para um limite definido.

    Args:
        limite: Limite de crédito proposto.
        cliente: Dados do cliente.
        parametros: Parâmetros globais do modelo.

    Returns:
        Avaliação financeira do limite para o cliente.
    """
    # Exposure at Default (EAD): limite * taxa de uso esperada
    ead = limite * parametros.taxa_uso
    # Renda esperada: propensão * EAD * interchange * 12 (anualizado)
    renda = (
        cliente.score_propensao_contrato
        * ead
        * parametros.interchange
    ) * 12
    # Perda esperada: LGD * PD * EAD * propensão
    perda = parametros.lgd * cliente.pd_produto * ead * cliente.score_propensao_contrato

    return AvaliacaoCliente(
        cliente=cliente,
        limite_candidato=limite,
        renda_esperada=renda,
        perda_esperada=perda,
        retorno_esperado=renda - perda,
    )


def montar_resultados(
    clientes: list[Cliente],
    limites_otimos: list[float],
    parametros: ParametrosModelo,
    algoritmo: str,
) -> ResultadoCarteira:
    """Monta os resultados individuais e o resumo agregado da carteira.

    Args:
        clientes: Lista de clientes processados.
        limites_otimos: Limites otimizados para cada cliente.
        parametros: Parâmetros globais do modelo.
        algoritmo: Nome do algoritmo usado.

    Returns:
        Resultado agregado da carteira.

    Raises:
        ValueError: Se o número de limites não corresponder ao número de clientes.
    """
    if len(clientes) != len(limites_otimos):
        raise ValueError("A quantidade de limites deve ser igual a quantidade de clientes.")

    resultados: list[ResultadoCliente] = []
    for cliente, limite in zip(clientes, limites_otimos):
        avaliacao = calcular_metricas(limite, cliente, parametros)
        resultados.append(
            ResultadoCliente(
                token=cliente.token,
                pd_produto=cliente.pd_produto,
                capacidade_pagamento=cliente.capacidade_pagamento,
                score_propensao_normalizado=cliente.score_propensao_contrato,
                limite_sugerido=float(round(limite, 2)),
                renda_esperada=float(round(avaliacao.renda_esperada, 2)),
                perda_esperada=float(round(avaliacao.perda_esperada, 2)),
                retorno_esperado=float(round(avaliacao.retorno_esperado, 2)),
            )
        )

    # Cálculos agregados da carteira
    limite_total = sum(resultado.limite_sugerido for resultado in resultados)
    renda_total = sum(resultado.renda_esperada for resultado in resultados)
    perda_total = sum(resultado.perda_esperada for resultado in resultados)
    retorno_total = sum(resultado.retorno_esperado for resultado in resultados)
    # Inadimplência financeira: perda esperada por real de limite concedido
    inadimplencia = perda_total / limite_total if limite_total > 0 else 0.0

    return ResultadoCarteira(
        clientes=resultados,
        limite_total=float(round(limite_total, 2)),
        renda_total=float(round(renda_total, 2)),
        perda_total=float(round(perda_total, 2)),
        retorno_total=float(round(retorno_total, 2)),
        inadimplencia_financeira=float(round(inadimplencia, 6)),
        baseline_inadimplencia_financeira=parametros.baseline_inadimplencia_financeira,
        algoritmo=algoritmo,
    )
