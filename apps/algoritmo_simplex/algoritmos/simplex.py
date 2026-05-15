from __future__ import annotations

from modelos import Cliente, ParametrosModelo
from avaliacao import limite_maximo_cliente, calcular_metricas
import numpy as np


def otimizar_simplex(clientes: list[Cliente], parametros: ParametrosModelo, ) -> list[float]:
    n = len(clientes)

    metricas_unitarias = [
        calcular_metricas(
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

        teto = limite_maximo_cliente(cliente, parametros)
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

    # Pós-processamento:
    # abaixo do mínimo operacional → não concessão
    return [
        float(xi) if xi >= parametros.limite_minimo else 0.0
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

        if tableau[-1, pivot_col] >= -1e-10:
            break  # ótimo encontrado

        # Teste do quociente mínimo
        ratios = []
        for i in range(m):
            if tableau[i, pivot_col] > 1e-10:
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

    # Extraindo solução: uma variavel original so e basica se sua coluna inteira
    # forma um vetor unitario nas linhas de restricao.
    x = np.zeros(n)
    for coluna in range(n):
        coluna_tableau = tableau[:m, coluna]
        linhas_unitarias = np.where(np.isclose(coluna_tableau, 1.0, atol=1e-9))[0]
        if len(linhas_unitarias) != 1:
            continue

        linha = linhas_unitarias[0]
        demais_linhas = np.delete(coluna_tableau, linha)
        if np.all(np.isclose(demais_linhas, 0.0, atol=1e-9)):
            x[coluna] = tableau[linha, -1]

    z = tableau[-1, -1]

    return x, z
