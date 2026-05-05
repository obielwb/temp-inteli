import unittest

from algoritmos import ALGORITMOS, executar_algoritmo
from modelos import Cliente, ParametrosModelo
from restricoes import avaliar_clientes, limite_candidato


class OtimizadorCreditoTest(unittest.TestCase):
    def test_limite_candidato_respeita_multiplicador_e_passo(self):
        cliente = Cliente("A", 0.12, 1234, 10, 0.75)
        parametros = ParametrosModelo(passo_limite=100)

        self.assertEqual(limite_candidato(cliente, parametros), 1700)

    def test_cliente_inelegivel_recebe_limite_zero(self):
        cliente = Cliente("A", 0.02, 5000, 10, 0.75, elegivel=False)
        resultado = executar_algoritmo("guloso", [cliente], ParametrosModelo())

        self.assertEqual(resultado.clientes[0].limite_sugerido, 0)
        self.assertIn("inelegivel", resultado.clientes[0].motivo)

    def test_resultado_respeita_baseline_financeiro(self):
        clientes = [
            Cliente("baixo", 0.02, 5000, 100, 0.75),
            Cliente("medio", 0.08, 3000, 90, 0.75),
            Cliente("alto", 0.30, 3000, 80, 0.75),
        ]
        parametros = ParametrosModelo(baseline_inadimplencia_financeira=0.06)
        resultado = executar_algoritmo("guloso", clientes, parametros)

        self.assertLessEqual(
            resultado.inadimplencia_financeira,
            parametros.baseline_inadimplencia_financeira,
        )

    def test_restricoes_sao_reutilizadas_antes_dos_algoritmos(self):
        clientes = [
            Cliente("baixo", 0.02, 5000, 100, 0.75),
            Cliente("alto", 0.30, 3000, 80, 0.75),
        ]

        avaliacoes = avaliar_clientes(clientes, ParametrosModelo())

        self.assertEqual(len(avaliacoes), 2)
        self.assertGreater(avaliacoes[0].limite_candidato, 0)
        self.assertIsNotNone(avaliacoes[1].motivo_rejeicao)

    def test_dois_algoritmos_rodam_com_a_mesma_interface(self):
        clientes = [
            Cliente("A", 0.012, 5000, 850, 0.75),
            Cliente("B", 0.018, 4200, 820, 0.72),
            Cliente("C", 0.080, 3000, 700, 0.75),
        ]
        parametros = ParametrosModelo(baseline_inadimplencia_financeira=0.0553)

        resultados = {
            nome: executar_algoritmo(nome, clientes, parametros)
            for nome in ("guloso", "sequencial")
        }

        self.assertIn("guloso", ALGORITMOS)
        self.assertIn("sequencial", ALGORITMOS)
        self.assertEqual(resultados["guloso"].algoritmo, "guloso")
        self.assertEqual(resultados["sequencial"].algoritmo, "sequencial")
        self.assertEqual(len(resultados["guloso"].clientes), len(clientes))
        self.assertEqual(len(resultados["sequencial"].clientes), len(clientes))


if __name__ == "__main__":
    unittest.main()
