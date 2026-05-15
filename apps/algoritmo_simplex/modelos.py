"""
Módulo de modelos de dados para o sistema de otimização de limites de crédito.

Define as estruturas de dados imutáveis (dataclasses) usadas em todo o pipeline,
representando clientes, parâmetros, avaliações e resultados.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Cliente:
    """Representa um cliente de entrada ja convertido para tipos numericos."""

    token: str
    pd_produto: float
    capacidade_pagamento: float
    score_propensao_contrato: float


@dataclass(frozen=True)
class ParametrosModelo:
    """Agrupa todos os parametros globais usados pelos algoritmos."""

    interchange: float = 0.0175
    lgd: float = 0.80
    limite_minimo: float = 0.0
    limite_maximo_rejeitado: float = 200.0
    limite_maximo: float = 25000.0
    baseline_inadimplencia_financeira: float = 0.0553
    passo_limite: float = 50.0
    taxa_uso: float = 0.70


@dataclass(frozen=True)
class AvaliacaoCliente:
    """Guarda os calculos financeiros de um limite candidato para um cliente."""

    cliente: Cliente
    limite_candidato: float
    renda_esperada: float
    perda_esperada: float
    retorno_esperado: float


@dataclass(frozen=True)
class ResultadoCliente:
    """Representa a decisao final de um algoritmo para um cliente."""

    token: str
    pd_produto: float
    capacidade_pagamento: float
    score_propensao_normalizado: float
    limite_sugerido: float
    renda_esperada: float
    perda_esperada: float
    retorno_esperado: float


@dataclass(frozen=True)
class ResultadoCarteira:
    """Resume os resultados por cliente e as metricas agregadas da carteira."""

    clientes: list[ResultadoCliente]
    limite_total: float
    renda_total: float
    perda_total: float
    retorno_total: float
    inadimplencia_financeira: float
    baseline_inadimplencia_financeira: float
    algoritmo: str = "nao_informado"
