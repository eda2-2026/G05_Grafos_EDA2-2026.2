
import unittest

from src.dados import carregar_grafo
from src.bfs import busca_em_largura
from src.dfs import busca_em_profundidade
from src.dijkstra import dijkstra
from src.floyd_warshall import floyd_warshall, reconstruir_caminho
from src.tsp import tsp


class TestAlgoritmos(unittest.TestCase):

    def setUp(self):
        self.grafo = carregar_grafo()

    def test_bfs(self):
        resultado = busca_em_largura(self.grafo, "H", "L")

        self.assertIsNotNone(resultado)
        self.assertEqual(resultado["caminho"][0], "H")
        self.assertEqual(resultado["caminho"][-1], "L")
        self.assertEqual(resultado["quarteiroes"], 3)

    def test_dfs(self):
        resultado = busca_em_profundidade(self.grafo, "H", "L")

        self.assertIsNotNone(resultado)
        self.assertEqual(resultado["caminho"][0], "H")
        self.assertEqual(resultado["caminho"][-1], "L")
        self.assertGreater(len(resultado["caminho"]), 1)
        
    def test_dijkstra_tempo(self):
        resultado = dijkstra(self.grafo, "H", "L", "tempo")

        self.assertEqual(resultado["tempo"], 35.0)
        self.assertEqual(resultado["custo_otimizado"], 35.0)

    def test_dijkstra_distancia(self):
        resultado = dijkstra(self.grafo, "H", "L", "distancia")

        self.assertEqual(resultado["distancia"], 7.5)
        self.assertEqual(resultado["custo_otimizado"], 7.5)

    def test_floyd_warshall(self):
        resultado = floyd_warshall(self.grafo, "tempo")

        caminho = reconstruir_caminho(resultado, "H", "L")

        self.assertEqual(caminho[0], "H")
        self.assertEqual(caminho[-1], "L")

        i = resultado["indices"]["H"]
        j = resultado["indices"]["L"]

        self.assertEqual(resultado["distancias"][i][j], 35.0)

    def test_tsp_tempo(self):
        resultado = tsp(
            self.grafo,
            "H",
            ["A", "B", "E", "F"],
            "tempo"
        )

        self.assertIsNotNone(resultado)
        self.assertEqual(resultado["caminho"][0], "H")
        self.assertEqual(resultado["caminho"][-1], "H")
        self.assertEqual(resultado["tempo"], 44.0)

    def test_tsp_distancia(self):
        resultado = tsp(
            self.grafo,
            "H",
            ["A", "B", "E", "F"],
            "distancia"
        )

        self.assertIsNotNone(resultado)
        self.assertEqual(resultado["distancia"], 9.0)


if __name__ == "__main__":
    unittest.main()
