from __future__ import annotations

import argparse
from pathlib import Path

from algoritmos import ALGORITMOS
from ingestao import salvar_resultado_csv
from modelos import ParametrosModelo, ResultadoCarteira
from pipeline import executar_pipeline


def imprimir_resultado(resultado: ResultadoCarteira) -> None:
    """Imprime no console o resumo da carteira e a decisão por cliente.

    Args:
        resultado: Resultado da otimização da carteira.
    """
    print("\n=== Resumo da carteira ===")
    print(f"Algoritmo utilizado: {resultado.algoritmo}")
    print(f"Total de clientes: {len(resultado.clientes)}")
    print(f"Limite total sugerido: R$ {resultado.limite_total:,.2f}")
    print(f"Renda esperada total: R$ {resultado.renda_total:,.2f}")
    print(f"Perda esperada total: R$ {resultado.perda_total:,.2f}")
    print(f"Retorno esperado total: R$ {resultado.retorno_total:,.2f}")
    print(f"Inadimplência financeira estimada: {resultado.inadimplencia_financeira:.4%}")
    print(f"Baseline financeiro permitido: {resultado.baseline_inadimplencia_financeira:.4%}")

    print("\n=== Limites por cliente ===")
    for cliente in resultado.clientes:
        print(
            f"{cliente.token}: limite=R$ {cliente.limite_sugerido:,.2f} | "
            f"PD={cliente.pd_produto:.2%} | "
            f"propensao={cliente.score_propensao_normalizado:.2f} | "
            f"retorno=R$ {cliente.retorno_esperado:,.2f}"
        )


def criar_parser() -> argparse.ArgumentParser:
    """Define a interface de linha de comando da aplicação.

    Returns:
        Parser configurado com os argumentos necessários.
    """
    parser = argparse.ArgumentParser(
        description="Pipeline modular para sugestão de limites pré-aprovados de crédito."
    )
    parser.add_argument("--entrada", type=Path, required=True, help="Arquivo CSV ou Parquet com dados dos clientes.")
    parser.add_argument("--saida", type=Path, help="Arquivo CSV para gravar os resultados (opcional).")
    parser.add_argument(
        "--algoritmo",
        choices=sorted(ALGORITMOS),
        default="simplex",
        help="Algoritmo usado para escolher os limites (padrão: simplex).",
    )
    parser.add_argument("--interchange", type=float, default=0.0175, help="Taxa de interchange (padrão: 0.0175).")
    parser.add_argument("--lgd", type=float, default=0.80, help="Loss Given Default (padrão: 0.80).")
    parser.add_argument("--limite-minimo", type=float, default=200.0, help="Limite mínimo operacional (padrão: 200.0).")
    parser.add_argument("--limite-maximo-rejeitado", type=float, default=200.0, help="Limite máximo para rejeitados (padrão: 200.0).")
    parser.add_argument("--limite-maximo", type=float, default=25000.0, help="Limite máximo global (padrão: 25000.0).")
    parser.add_argument("--baseline-financeiro", type=float, default=0.0553, help="Baseline de inadimplência financeira (padrão: 0.0553).")
    parser.add_argument("--passo-limite", type=float, default=50.0, help="Passo para arredondamento de limites (padrão: 50.0).")
    parser.add_argument("--taxa-uso", type=float, default=0.70, help="Taxa de uso esperada do limite (padrão: 0.70).")
    return parser


def criar_parametros(args: argparse.Namespace) -> ParametrosModelo:
    """Converte argumentos de CLI para o objeto de parâmetros compartilhado.

    Args:
        args: Argumentos parseados da linha de comando.

    Returns:
        Objeto ParametrosModelo com os valores configurados.
    """
    return ParametrosModelo(
        interchange=args.interchange,
        lgd=args.lgd,
        limite_minimo=args.limite_minimo,
        limite_maximo_rejeitado=args.limite_maximo_rejeitado,
        limite_maximo=args.limite_maximo,
        baseline_inadimplencia_financeira=args.baseline_financeiro,
        passo_limite=args.passo_limite,
        taxa_uso=args.taxa_uso,
    )


def main() -> None:
    """Executa o fluxo completo: ingestão, algoritmo, impressão e saída opcional."""
    args = criar_parser().parse_args()
    parametros = criar_parametros(args)

    resultado = executar_pipeline(args.entrada, args.algoritmo, parametros)
    imprimir_resultado(resultado)

    if args.saida:
        salvar_resultado_csv(resultado, args.saida)
        print(f"\nResultado salvo em: {args.saida}")


if __name__ == "__main__":
    main()
