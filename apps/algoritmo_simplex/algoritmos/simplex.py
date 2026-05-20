"""
Módulo para implementação do algoritmo Simplex para otimização de limites de crédito.
Resolve o problema de programação linear para maximizar retorno sujeito a restrições de risco.
"""

from __future__ import annotations

from modelos import Cliente, ParametrosModelo
from avaliacao import limite_maximo_cliente, avaliar_rentabilidade_por_cliente
import numpy as np


def otimizar_simplex(clientes: list[Cliente], parametros: ParametrosModelo, ) -> list[float]:
    """
    Otimiza os limites de crédito usando o algoritmo Simplex.

    Maximiza o retorno esperado total sujeito a restrições de risco individual e global.

    Args:
        clientes: Lista de clientes.
        parametros: Parâmetros do modelo.

    Returns:
        Lista de limites ótimos para cada cliente.
    """

    n = len(clientes)

    # Calcula métricas unitárias para cada cliente (retorno e perda por real de limite)
    metricas_unitarias = [
        avaliar_rentabilidade_por_cliente(
            limite=1.0,
            cliente=cliente,
            parametros=parametros,
        )
        for cliente in clientes
    ]

    # Vetor objetivo: coeficiente de L_i na função objetivo
    c = [
        metricas.retorno_esperado
        for metricas in metricas_unitarias
    ]

    # Matriz A e vetor b — forma padrão Ax ≤ b
    A = []
    b = []

    # Restrições individuais:
    # L_i ≤ min(L_max, multiplicador × capacidade_pagamento)
    for idx, cliente in enumerate(clientes):
        linha = [0.0] * n
        linha[idx] = 1.0
        A.append(linha)

        teto = limite_maximo_cliente(cliente, parametros) # renomear função para verbo
        b.append(teto)

    # Restrição global de inadimplência financeira:
    # Σ (perda_esperada_unitaria_i − baseline) × L_i ≤ 0
    linha_inad = [
        metricas.perda_esperada - parametros.baseline_inadimplencia_financeira
        for metricas in metricas_unitarias
    ]
    A.append(linha_inad)
    b.append(0.0)

    # Restrições para clientes com retorno esperado negativo:
    # L_i = 0 (representado como L_i ≤ 0, já que L_i ≥ 0 por padrão)
    for idx, retorno in enumerate(c):
        if retorno < 0:
            linha_zero = [0.0] * n
            linha_zero[idx] = 1.0
            A.append(linha_zero)
            b.append(0.0)

    x, _ = simplex(
        np.array(c),
        np.array(A),
        np.array(b),
    )

    # Pós-processamento: limites abaixo do mínimo operacional são rejeitados
    return [
        float(xi) if xi >= parametros.limite_minimo else 0.0
        for xi in x
    ]

def simplex(c, A, b):
    """
    Implementa o algoritmo Simplex para resolver problemas de programação linear.

    Resolve:
        max c^T x
        s.a. Ax <= b, x >= 0

    Args:
        c: Vetor de coeficientes da função objetivo (array numpy).
        A: Matriz de restrições (array numpy).
        b: Vetor de limites das restrições (array numpy).

    Returns:
        Tupla (x, z) onde x é o vetor solução ótimo e z é o valor ótimo da função objetivo.
    """

    m, n = A.shape  # Linhas e Colunas de A

    # Monta o tableau inicial para o Simplex
    tableau = np.zeros((m + 1, n + m + 1))  # Linhas: restrições + objetivo, Colunas: variáveis + folga + RHS

    # Insere a matriz A
    tableau[:m, :n] = A  # Coloca A no tableau

    # Insere variáveis de folga (para converter <= em =)
    tableau[:m, n:n+m] = np.eye(m)  # Matriz identidade para folga

    # Insere o vetor b (lados direitos das restrições)
    tableau[:m, -1] = b  # Última coluna

    # Função objetivo: -c (para maximização)
    tableau[-1, :n] = -c  # Última linha, primeiras n colunas

    while True:
        # Escolhe variável que entra na base (coeficiente mais negativo na linha objetivo)
        pivot_col = np.argmin(tableau[-1, :-1])

        if tableau[-1, pivot_col] >= -1e-10:
            break  # Ótimo encontrado (todos coeficientes >= 0)

        # Teste do quociente mínimo para escolher variável que sai
        ratios = []
        for i in range(m):
            if tableau[i, pivot_col] > 1e-10:
                ratios.append(tableau[i, -1] / tableau[i, pivot_col])
            else:
                ratios.append(np.inf)

        pivot_row = np.argmin(ratios)

        if ratios[pivot_row] == np.inf:
            raise Exception("Problema ilimitado")  # Não há solução ótima

        # Pivotamento: atualiza o tableau
        pivot = tableau[pivot_row, pivot_col]
        tableau[pivot_row, :] /= pivot

        for i in range(m + 1):
            if i != pivot_row:
                tableau[i, :] -= tableau[i, pivot_col] * tableau[pivot_row, :]

    # Extrai a solução: variáveis básicas têm valor na última coluna
    x = np.zeros(n)
    for coluna in range(n):
        coluna_tableau = tableau[:m, coluna]  
        linhas_unitarias = np.where(np.isclose(coluna_tableau, 1.0, atol=1e-9))[0]
        if len(linhas_unitarias) != 1:
            continue  # Não é básica

        linha = linhas_unitarias[0]
        demais_linhas = np.delete(coluna_tableau, linha)
        if np.all(np.isclose(demais_linhas, 0.0, atol=1e-9)):
            x[coluna] = tableau[linha, -1]  # Valor da variável básica

    z = tableau[-1, -1]  # Valor ótimo da função objetivo

    return x, z
