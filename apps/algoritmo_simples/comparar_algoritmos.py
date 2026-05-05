from __future__ import annotations

import argparse
import csv
from pathlib import Path

from algoritmos import ALGORITMOS, executar_algoritmo
from ingestao import ler_clientes_csv
from main import criar_parametros


def salvar_resumo_comparacao(linhas: list[dict[str, object]], caminho: Path) -> None:
    """Grava as metricas agregadas de cada algoritmo em um CSV comparativo."""

    campos = [
        "algoritmo",
        "limite_total",
        "renda_total",
        "perda_total",
        "retorno_total",
        "inadimplencia_financeira",
        "baseline_inadimplencia_financeira",
        "clientes_com_limite",
    ]
    with caminho.open("w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(linhas)


def criar_parser() -> argparse.ArgumentParser:
    """Define a CLI especifica para comparar algoritmos no mesmo conjunto de dados."""

    parser = argparse.ArgumentParser(
        description="Compara diferentes algoritmos de limite usando a mesma entrada."
    )
    parser.add_argument("--entrada", type=Path, required=True, help="CSV com os clientes.")
    parser.add_argument(
        "--saida-resumo",
        type=Path,
        required=True,
        help="CSV de saida com metricas por algoritmo.",
    )
    parser.add_argument(
        "--algoritmos",
        nargs="+",
        choices=sorted(ALGORITMOS),
        default=sorted(ALGORITMOS),
        help="Lista de algoritmos a comparar.",
    )
    parser.add_argument("--taxa-uso-padrao", type=float, default=0.75)
    parser.add_argument("--interchange", type=float, default=0.0175)
    parser.add_argument("--lgd", type=float, default=0.60)
    parser.add_argument("--limite-minimo", type=float, default=200.0)
    parser.add_argument("--limite-maximo", type=float, default=25000.0)
    parser.add_argument("--baseline-financeiro", type=float, default=0.0553)
    parser.add_argument("--passo-limite", type=float, default=100.0)
    return parser


def main() -> None:
    """Executa todos os algoritmos pedidos e salva uma tabela comparativa."""

    args = criar_parser().parse_args()
    parametros = criar_parametros(args)
    clientes = ler_clientes_csv(args.entrada, args.taxa_uso_padrao)
    linhas: list[dict[str, object]] = []

    for nome_algoritmo in args.algoritmos:
        resultado = executar_algoritmo(nome_algoritmo, clientes, parametros)
        clientes_com_limite = sum(
            1 for cliente in resultado.clientes if cliente.limite_sugerido > 0
        )

        linhas.append(
            {
                "algoritmo": resultado.algoritmo,
                "limite_total": resultado.limite_total,
                "renda_total": resultado.renda_total,
                "perda_total": resultado.perda_total,
                "retorno_total": resultado.retorno_total,
                "inadimplencia_financeira": resultado.inadimplencia_financeira,
                "baseline_inadimplencia_financeira": resultado.baseline_inadimplencia_financeira,
                "clientes_com_limite": clientes_com_limite,
            }
        )

    salvar_resumo_comparacao(linhas, args.saida_resumo)
    print(f"Resumo comparativo salvo em: {args.saida_resumo}")


if __name__ == "__main__":
    main()
