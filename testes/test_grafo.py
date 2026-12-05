
import unittest

from src.grafo import Grafo
from src.dados import carregar_grafo


class TestGrafo(unittest.TestCase):

    def setUp(self):
        self.grafo = Grafo()

    def test_adicionar_atracao(self):
        self.grafo.adicionar_atracao(
            "A", "Museu", "museu", 90, 25
        )

        self.assertTrue(self.grafo.existe_vertice("A"))
        self.assertEqual(
            self.grafo.obter_atracao("A")["nome"],
            "Museu"
        )

    def test_adicionar_aresta(self):
        self.grafo.adicionar_atracao("A", "Museu", "museu", 90, 25)
        self.grafo.adicionar_atracao("B", "Parque", "parque", 60, 0)

        self.grafo.adicionar_aresta("A", "B", 2.5, 10)

        self.assertIn("B", self.grafo.obter_vizinhos("A"))
        self.assertIn("A", self.grafo.obter_vizinhos("B"))

    def test_grafo_nao_direcionado(self):
        self.grafo.adicionar_atracao("A", "Museu", "museu", 90, 25)
        self.grafo.adicionar_atracao("B", "Parque", "parque", 60, 0)

        self.grafo.adicionar_aresta("A", "B", 2.5, 10)

        self.assertEqual(
            self.grafo.adjacencia["A"]["B"]["distancia"],
            self.grafo.adjacencia["B"]["A"]["distancia"]
        )

    def test_quantidade_vertices_e_arestas(self):
        self.grafo.adicionar_atracao("A", "Museu", "museu", 90, 25)
        self.grafo.adicionar_atracao("B", "Parque", "parque", 60, 0)
        self.grafo.adicionar_atracao("C", "Praça", "lazer", 30, 0)

        self.grafo.adicionar_aresta("A", "B", 2, 10)
        self.grafo.adicionar_aresta("B", "C", 3, 15)

        self.assertEqual(self.grafo.quantidade_vertices(), 3)
        self.assertEqual(self.grafo.quantidade_arestas(), 2)

    def test_carregar_dados_csv(self):
        grafo = carregar_grafo()

        self.assertEqual(grafo.quantidade_vertices(), 12)
        self.assertEqual(grafo.quantidade_arestas(), 22)

    def test_atracao_duplicada(self):
        self.grafo.adicionar_atracao("A", "Museu", "museu", 90, 25)

        with self.assertRaises(ValueError):
            self.grafo.adicionar_atracao(
                "A", "Outro Museu", "museu", 60, 10
            )


if __name__ == "__main__":
    unittest.main()
