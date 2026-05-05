from __future__ import annotations

import csv
from pathlib import Path

from modelos import Cliente, ResultadoCarteira


def float_decimal(valor: str) -> float:
    """Converte numeros com ponto ou virgula decimal para float."""

    return float(valor.replace(",", "."))


def bool_elegivel(valor: str) -> bool:
    """Converte valores textuais comuns para um booleano de elegibilidade."""

    return valor.strip().lower() in {"1", "true", "sim", "s", "yes", "y"}


def ler_clientes_csv(caminho: Path, taxa_uso_padrao: float) -> list[Cliente]:
    """Le clientes de um CSV e devolve uma lista padronizada de Cliente."""

    clientes: list[Cliente] = []
    with caminho.open(newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            clientes.append(
                Cliente(
                    token=linha["token"],
                    pd_produto=float_decimal(linha["pd_produto"]),
                    capacidade_pagamento=float_decimal(linha["capacidade_pagamento"]),
                    score_propensao_contrato=float_decimal(linha["score_propensao_contrato"]),
                    taxa_uso=float_decimal(linha.get("taxa_uso") or str(taxa_uso_padrao)),
                    elegivel=bool_elegivel(linha.get("elegivel", "1")),
                )
            )
    return clientes


def ler_clientes_console(taxa_uso_padrao: float) -> list[Cliente]:
    """Le clientes manualmente pelo console usando o mesmo contrato do CSV."""

    quantidade = int(input("Quantidade de clientes: ").strip())
    clientes: list[Cliente] = []

    for indice in range(1, quantidade + 1):
        print(f"\nCliente {indice}")
        token = input("token: ").strip() or f"cliente_{indice}"
        pd_produto = float_decimal(input("pd_produto (0 a 1): ").strip())
        capacidade = float_decimal(input("capacidade_pagamento: ").strip())
        propensao = float_decimal(input("score_propensao_contrato: ").strip())
        taxa_uso_texto = input(f"taxa_uso [padrao {taxa_uso_padrao}]: ").strip()
        elegivel_texto = input("elegivel? [s/N]: ").strip() or "s"

        clientes.append(
            Cliente(
                token=token,
                pd_produto=pd_produto,
                capacidade_pagamento=capacidade,
                score_propensao_contrato=propensao,
                taxa_uso=float_decimal(taxa_uso_texto) if taxa_uso_texto else taxa_uso_padrao,
                elegivel=bool_elegivel(elegivel_texto),
            )
        )

    return clientes


def salvar_resultado_csv(resultado: ResultadoCarteira, caminho: Path) -> None:
    """Grava o resultado padronizado para comparar algoritmos em outro momento."""

    campos = [
        "token",
        "pd_produto",
        "capacidade_pagamento",
        "score_propensao_normalizado",
        "taxa_uso",
        "elegivel",
        "limite_sugerido",
        "renda_esperada",
        "perda_esperada",
        "retorno_esperado",
        "motivo",
    ]
    with caminho.open("w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        for cliente in resultado.clientes:
            escritor.writerow({campo: getattr(cliente, campo) for campo in campos})
