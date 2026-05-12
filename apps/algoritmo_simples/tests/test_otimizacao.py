from __future__ import annotations

import unittest
from pathlib import Path

from avaliacao import limite_maximo_cliente, montar_resultados
from ingestao import ler_clientes
from modelos import ParametrosModelo
from algoritmos.branch_bound import otimizar_branch_and_bound
from algoritmos.simplex import otimizar_simplex


class TestOtimizacaoCredito(unittest.TestCase):
    def setUp(self) -> None:
        self.parametros = ParametrosModelo(limite_minimo=200.0)
        caminho = Path(__file__).resolve().parents[1] / "exemplos" / "clientes_analisados.csv"
        self.clientes = ler_clientes(caminho)

    def test_branch_bound_encontra_carteira_positiva_e_respeita_baseline(self) -> None:
        limites = otimizar_branch_and_bound(self.clientes, self.parametros)
        resultado = montar_resultados(self.clientes, limites, self.parametros, "branch_bound")

        self.assertGreater(resultado.limite_total, 0.0)
        self.assertLessEqual(
            resultado.inadimplencia_financeira,
            self.parametros.baseline_inadimplencia_financeira,
        )

        for cliente, limite in zip(self.clientes, limites):
            self.assertLessEqual(limite, limite_maximo_cliente(cliente, self.parametros))
            self.assertTrue(limite == 0.0 or limite >= self.parametros.limite_minimo)

    def test_simplex_e_branch_bound_usam_a_mesma_definicao_de_risco(self) -> None:
        limites_simplex = otimizar_simplex(self.clientes, self.parametros)
        limites_branch_bound = otimizar_branch_and_bound(self.clientes, self.parametros)

        self.assertEqual(limites_simplex, limites_branch_bound)


if __name__ == "__main__":
    unittest.main()
