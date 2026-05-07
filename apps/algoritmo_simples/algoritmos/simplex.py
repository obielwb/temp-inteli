from __future__ import annotations

from modelos import Cliente, ParametrosModelo
from avaliacao import limite_maximo_cliente, calcular_metricas
import numpy as np


def otimizar_simplex(clientes: list[Cliente], parametros: ParametrosModelo, ) -> list[float]:
    n = len(clientes)

    # Vetor objetivo: coeficiente de L_i na função objetivo
    c = [
        calcular_metricas(
            limite=1.0,
            cliente=cliente,
            parametros=parametros,
        ).retorno_esperado
        for cliente in clientes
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

        teto = limite_maximo_cliente(cliente, parametros)
        b.append(teto)

    # Restrição global de inadimplência financeira:
    # Σ (PD_i − baseline) × L_i ≤ 0
    linha_inad = [
        cliente.pd_produto - parametros.baseline_inadimplencia_financeira
        for cliente in clientes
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

    # Pós-processamento:
    # abaixo do mínimo operacional → não concessão
    return [
        xi if xi >= parametros.limite_minimo else 0.0
        for xi in x
    ]

def simplex(c, A, b):
    """
    Resolve:
        max c^T x
        s.a. Ax <= b, x >= 0

    tal que:
        c é um array com todos os coeficientes da função objetivo (a parte que a gente sabe de cada cliente que vai ser multiplicada pelo limite sugerido)
        A é uma matriz com os coeficientes das restrições
        b é um array com os limites das restrições
        x é o vetor de variáveis de decisão (o limite sugerido para cada cliente,
        (T é o numero de clientes)
    """

    m, n = A.shape  # Linhas e Colunas de A

    # Montar o tableau inicial
    tableau = np.zeros((m + 1, n + m + 1))  # Cria o tableau

    # Inserir A
    tableau[:m, :n] = A  # Coloca A no tableau

    # Inserir variáveis de folga
    tableau[:m, n:n+m] = np.eye(m)  # eye(m): matriz identidade m x m

    # Inserir b
    tableau[:m, -1] = b  # Coloca b na última coluna

    # Função objetivo
    tableau[-1, :n] = -c # Coloca -c na última linha

    while True:
        # Escolher variável que entra (coeficiente mais negativo na última linha)
        pivot_col = np.argmin(tableau[-1, :-1])

        if tableau[-1, pivot_col] >= 0:
            break  # ótimo encontrado

        # Teste do quociente mínimo
        ratios = []
        for i in range(m):
            if tableau[i, pivot_col] > 0:
                ratios.append(tableau[i, -1] / tableau[i, pivot_col])
            else:
                ratios.append(np.inf)

        pivot_row = np.argmin(ratios)

        if ratios[pivot_row] == np.inf:
            raise Exception("Problema ilimitado")

        # Pivotamento
        pivot = tableau[pivot_row, pivot_col]
        tableau[pivot_row, :] /= pivot

        for i in range(m + 1):
            if i != pivot_row:
                tableau[i, :] -= tableau[i, pivot_col] * tableau[pivot_row, :]

    # Extraindo solução
    x = np.zeros(n)
    for i in range(m):
        basic_var = np.where(tableau[i, :n] == 1)[0]
        if len(basic_var) == 1:
            x[basic_var[0]] = tableau[i, -1]

    z = tableau[-1, -1]

    return x, z