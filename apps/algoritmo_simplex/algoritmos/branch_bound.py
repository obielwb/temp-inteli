"""
Módulo para implementação do algoritmo Branch and Bound para otimização de limites de crédito.
Garante soluções inteiras evitando a 'zona proibida' entre 0 e o limite mínimo.
"""

import heapq
import numpy as np

from modelos import Cliente, ParametrosModelo
from avaliacao import calcular_limite_maximo_cliente, avaliar_rentabilidade_por_cliente

def resolver_relaxacao_lp(clientes: list[Cliente], parametros: ParametrosModelo, bounds: list[tuple[float, float]]) -> tuple[float, list[float]]:
    """
    Resolve o LP contínuo usando algoritmo guloso (Mochila Fracionária).
    É a solução exata para a relaxação contínua deste problema e roda em O(N log N).
    Usamos este solver porque o Simplex básico não lida nativamente com L_min (b negativo na conversão).

    Args:
        clientes: Lista de clientes.
        parametros: Parâmetros do modelo.
        bounds: Limites inferior e superior para cada variável (L_i).

    Returns:
        Tupla com o lucro total e a lista de valores L_i ótimos.
        Retorna (-inf, []) se o nó for inviável.
    """
    n = len(clientes)
    L = [0.0] * n  # Valores iniciais das variáveis (limites)
    
    c = []  # Coeficientes da função objetivo (retorno por unidade de limite)
    w = []  # Pesos (risco por unidade de limite)
    for cliente in clientes:
        # Calcula métricas unitárias (para L=1.0) para obter retorno e perda por real concedido
        metricas_unitarias = avaliar_rentabilidade_por_cliente(1.0, cliente, parametros)
        peso_risco = metricas_unitarias.perda_esperada - parametros.baseline_inadimplencia_financeira
        c.append(metricas_unitarias.retorno_esperado)
        w.append(peso_risco)

    for i in range(n):
        lb, ub = bounds[i]
        if lb > ub:
            return -np.inf, []
            
    lucro_total = 0.0
    risco_acumulado = 0.0
    
    # Inicializa com L_min (ou 0) conforme os bounds
    for i in range(n):
        lb, ub = bounds[i]
        L[i] = lb
        lucro_total += c[i] * lb
        risco_acumulado += w[i] * lb
        
    candidatos = []
    for i in range(n):
        lb, ub = bounds[i]
        capacidade_restante = ub - lb
        
        if capacidade_restante <= 1e-9:
            continue
        if c[i] <= 0:
            continue
            
        if w[i] <= 0:
            # Melhora risco e dá lucro: dá o máximo
            L[i] += capacidade_restante
            lucro_total += c[i] * capacidade_restante
            risco_acumulado += w[i] * capacidade_restante
        else:
            # Dá lucro, mas piora risco: ordena pela eficiência (retorno / risco)
            eficiencia = c[i] / w[i]
            candidatos.append((eficiencia, i, capacidade_restante))
            
    candidatos.sort(key=lambda x: x[0], reverse=True)
    
    for eficiencia, i, capacidade_restante in candidatos:
        margem_risco = -risco_acumulado
        if margem_risco <= 1e-9:
            break # Estourou inadimplência global
            
        delta = min(capacidade_restante, margem_risco / w[i])
        L[i] += delta
        lucro_total += c[i] * delta
        risco_acumulado += w[i] * delta
        
    # Se ainda tiver risco acumulado acima de zero com os limites mínimos forçados, nó é inviável
    if risco_acumulado > 1e-5:
        return -np.inf, []
        
    return lucro_total, L


def otimizar_branch_and_bound(clientes: list[Cliente], parametros: ParametrosModelo) -> list[float]:
    """
    Executa o Branch and Bound para garantir que nenhum limite sugerido caia
    na "zona proibida" (entre 0 e o Limite Mínimo), mantendo a otimização global.

    Args:
        clientes: Lista de clientes.
        parametros: Parâmetros do modelo.

    Returns:
        Lista de limites ótimos para cada cliente.
    """
    n = len(clientes)
    L_min = parametros.limite_minimo
    
    # Bounds iniciais: (0, teto) para clientes viáveis, (0,0) para inviáveis
    initial_bounds = []
    for cliente in clientes:
        teto = calcular_limite_maximo_cliente(cliente, parametros)
        retorno = avaliar_rentabilidade_por_cliente(1.0, cliente, parametros).retorno_esperado
        if retorno <= 0 or teto < L_min:
            initial_bounds.append((0.0, 0.0))  # Cliente inviável
        else:
            initial_bounds.append((0.0, teto))  # Cliente viável
            
    # Resolve relaxação na raiz
    best_lucro = -np.inf
    best_L = None
    
    pq = []  # Fila de prioridade máxima (usando negativo para simular max-heap com min-heap)
    
    lucro_raiz, L_raiz = resolver_relaxacao_lp(clientes, parametros, initial_bounds)
    if lucro_raiz == -np.inf:
        return [0.0] * n 
        
    # Fila de prioridade máxima (usamos negativo pq heapq é min-heap)
    heapq.heappush(pq, (-lucro_raiz, 0, initial_bounds, L_raiz))
    
    iteracoes = 0
    MAX_ITER = 50000 # Evita loop infinito em bases muito complexas
    
    while pq and iteracoes < MAX_ITER:
        iteracoes += 1
        neg_lucro, level, bounds, L = heapq.heappop(pq)
        lucro_relaxado = -neg_lucro
        
        # Poda: nó atual nunca baterá a melhor solução que já achamos
        if lucro_relaxado <= best_lucro + 1e-5:
            continue
            
        is_integer = True
        branch_idx = -1
        
        # Procura variáveis na "zona proibida" (entre 0 exclusivo e L_min exclusivo)
        for i in range(n):
            if 1e-5 < L[i] < L_min - 1e-5:
                is_integer = False
                branch_idx = i
                break
                
        if is_integer:
            # Solução viável encontrada com lucro melhor
            if lucro_relaxado > best_lucro:
                best_lucro = lucro_relaxado
                best_L = L
            continue
            
        # Ramo 1: Forçar reprovação (L_i = 0)
        bounds_zero = list(bounds)
        bounds_zero[branch_idx] = (0.0, 0.0)
        lucro_zero, L_zero = resolver_relaxacao_lp(clientes, parametros, bounds_zero)
        if lucro_zero > best_lucro:
            heapq.heappush(pq, (-lucro_zero, level + 1, bounds_zero, L_zero))
            
        # Ramo 2: Forçar aprovação (L_i >= L_min)
        teto = bounds[branch_idx][1]
        if teto >= L_min:
            bounds_min = list(bounds)
            bounds_min[branch_idx] = (L_min, teto)
            lucro_min, L_min_sol = resolver_relaxacao_lp(clientes, parametros, bounds_min)
            if lucro_min > best_lucro:
                heapq.heappush(pq, (-lucro_min, level + 1, bounds_min, L_min_sol))
                
    if best_L is None:
        return [0.0] * n
        
    return best_L
