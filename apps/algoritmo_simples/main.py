from __future__ import annotations

import argparse
from pathlib import Path

from algoritmos import ALGORITMOS, executar_algoritmo
from ingestao import ler_clientes_console, ler_clientes_csv, salvar_resultado_csv
from modelos import ParametrosModelo, ResultadoCarteira


def imprimir_resultado(resultado: ResultadoCarteira) -> None:
    """Imprime no console o resumo da carteira e a decisao por cliente."""

    print("\n=== Resumo da carteira ===")
    print(f"Algoritmo utilizado: {resultado.algoritmo}")
    print(f"Limite total sugerido: R$ {resultado.limite_total:,.2f}")
    print(f"Renda esperada total: R$ {resultado.renda_total:,.2f}")
    print(f"Perda esperada total: R$ {resultado.perda_total:,.2f}")
    print(f"Retorno esperado total: R$ {resultado.retorno_total:,.2f}")
    print(f"Inadimplencia financeira estimada: {resultado.inadimplencia_financeira:.2%}")
    print(f"Baseline financeiro permitido: {resultado.baseline_inadimplencia_financeira:.2%}")

    print("\n=== Limites por cliente ===")
    for cliente in resultado.clientes:
        print(
            f"{cliente.token}: limite=R$ {cliente.limite_sugerido:,.2f} | "
            f"PD={cliente.pd_produto:.2%} | retorno=R$ {cliente.retorno_esperado:,.2f} | "
            f"{cliente.motivo}"
        )


def criar_parser() -> argparse.ArgumentParser:
    """Define a interface de linha de comando da aplicacao."""

    parser = argparse.ArgumentParser(
        description="Algoritmo simples para sugestao de limites pre-aprovados de credito."
    )
    parser.add_argument("--entrada", type=Path, help="Arquivo CSV com os clientes.")
    parser.add_argument("--saida", type=Path, help="Arquivo CSV para gravar os resultados.")
    parser.add_argument(
        "--algoritmo",
        choices=sorted(ALGORITMOS),
        default="guloso",
        help="Algoritmo usado para escolher os limites.",
    )
    parser.add_argument("--taxa-uso-padrao", type=float, default=0.75)
    parser.add_argument("--interchange", type=float, default=0.0175)
    parser.add_argument("--lgd", type=float, default=0.60)
    parser.add_argument("--limite-minimo", type=float, default=200.0)
    parser.add_argument("--limite-maximo", type=float, default=25000.0)
    parser.add_argument("--baseline-financeiro", type=float, default=0.0553)
    parser.add_argument("--passo-limite", type=float, default=100.0)
    return parser


def criar_parametros(args: argparse.Namespace) -> ParametrosModelo:
    """Converte argumentos de CLI para o objeto de parametros compartilhado."""

    return ParametrosModelo(
        interchange=args.interchange,
        lgd=args.lgd,
        limite_minimo=args.limite_minimo,
        limite_maximo=args.limite_maximo,
        baseline_inadimplencia_financeira=args.baseline_financeiro,
        passo_limite=args.passo_limite,
    )


def main() -> None:
    """Executa o fluxo completo: ingestao, algoritmo, impressao e saida opcional."""

    args = criar_parser().parse_args()
    parametros = criar_parametros(args)

    # A ingestao fica isolada para qualquer algoritmo receber os mesmos dados.
    clientes = (
        ler_clientes_csv(args.entrada, args.taxa_uso_padrao)
        if args.entrada
        else ler_clientes_console(args.taxa_uso_padrao)
    )

    resultado = executar_algoritmo(args.algoritmo, clientes, parametros)
    imprimir_resultado(resultado)

    if args.saida:
        salvar_resultado_csv(resultado, args.saida)
        print(f"\nResultado salvo em: {args.saida}")


if __name__ == "__main__":
    main()
