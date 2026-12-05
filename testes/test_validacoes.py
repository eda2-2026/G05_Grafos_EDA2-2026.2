import unittest

from src.grafo import Grafo
from src.dados import carregar_grafo
from src.bfs import busca_em_largura
from src.dfs import busca_em_profundidade
from src.dijkstra import dijkstra
from src.floyd_warshall import floyd_warshall, reconstruir_caminho
from src.tsp import tsp


class TestEntradasInvalidas(unittest.TestCase):
    """Verifica se os algoritmos rejeitam entradas invalidas."""

    def setUp(self):
        self.grafo = carregar_grafo()

    def test_origem_inexistente(self):
        for algoritmo in (busca_em_largura, busca_em_profundidade, dijkstra):
            with self.subTest(algoritmo=algoritmo.__name__):
                with self.assertRaises(ValueError):
                    algoritmo(self.grafo, "X", "A")

    def test_destino_inexistente(self):
        for algoritmo in (busca_em_largura, busca_em_profundidade, dijkstra):
            with self.subTest(algoritmo=algoritmo.__name__):
                with self.assertRaises(ValueError):
                    algoritmo(self.grafo, "H", "X")

    def test_criterio_invalido(self):
        with self.assertRaises(ValueError):
            dijkstra(self.grafo, "H", "A", "custo")

        with self.assertRaises(ValueError):
            floyd_warshall(self.grafo, "custo")

        with self.assertRaises(ValueError):
            tsp(self.grafo, "H", ["A", "B"], "custo")

    def test_reconstruir_caminho_vertice_inexistente(self):
        resultado = floyd_warshall(self.grafo, "tempo")

        with self.assertRaises(ValueError):
            reconstruir_caminho(resultado, "H", "X")

    def test_tsp_origem_na_lista_de_atracoes(self):
        with self.assertRaises(ValueError):
            tsp(self.grafo, "H", ["H", "A"], "tempo")

    def test_tsp_atracoes_repetidas(self):
        with self.assertRaises(ValueError):
            tsp(self.grafo, "H", ["A", "A"], "tempo")

    def test_tsp_atracao_inexistente(self):
        with self.assertRaises(ValueError):
            tsp(self.grafo, "H", ["A", "X"], "tempo")

    def test_aresta_com_atracao_inexistente(self):
        with self.assertRaises(ValueError):
            self.grafo.adicionar_aresta("H", "X", 1.0, 5)


class TestGrafoDesconexo(unittest.TestCase):
    """Quando nao existe ligacao entre duas atracoes, nenhum caminho deve ser retornado."""

    def setUp(self):
        self.grafo = Grafo()

        self.grafo.adicionar_atracao("A", "Atracao A", "teste", 30, 0)
        self.grafo.adicionar_atracao("B", "Atracao B", "teste", 30, 0)
        self.grafo.adicionar_atracao("C", "Atracao Isolada", "teste", 30, 0)

        self.grafo.adicionar_aresta("A", "B", 1.0, 5)

    def test_bfs_sem_caminho(self):
        self.assertIsNone(busca_em_largura(self.grafo, "A", "C"))

    def test_dfs_sem_caminho(self):
        self.assertIsNone(busca_em_profundidade(self.grafo, "A", "C"))

    def test_dijkstra_sem_caminho(self):
        self.assertIsNone(dijkstra(self.grafo, "A", "C", "tempo"))

    def test_floyd_sem_caminho(self):
        resultado = floyd_warshall(self.grafo, "tempo")

        self.assertIsNone(reconstruir_caminho(resultado, "A", "C"))

    def test_tsp_sem_roteiro(self):
        self.assertIsNone(tsp(self.grafo, "A", ["B", "C"], "tempo"))


class TestConsistenciaEntreAlgoritmos(unittest.TestCase):
    """Os algoritmos de menor caminho devem concordar entre si."""

    def setUp(self):
        self.grafo = carregar_grafo()
        self.vertices = list(self.grafo.vertices.keys())

    def test_dijkstra_igual_floyd_para_todos_os_pares(self):
        for criterio in ("tempo", "distancia"):

            floyd = floyd_warshall(self.grafo, criterio)

            for origem in self.vertices:
                for destino in self.vertices:

                    if origem == destino:
                        continue

                    with self.subTest(criterio=criterio, origem=origem, destino=destino):

                        resultado = dijkstra(self.grafo, origem, destino, criterio)

                        i = floyd["indices"][origem]
                        j = floyd["indices"][destino]

                        self.assertAlmostEqual(
                            resultado["custo_otimizado"],
                            floyd["distancias"][i][j]
                        )

    def test_dijkstra_nunca_pior_que_bfs_e_dfs(self):
        for origem in self.vertices:
            for destino in self.vertices:

                if origem == destino:
                    continue

                with self.subTest(origem=origem, destino=destino):

                    menor = dijkstra(self.grafo, origem, destino, "tempo")
                    largura = busca_em_largura(self.grafo, origem, destino)
                    profundidade = busca_em_profundidade(self.grafo, origem, destino)

                    self.assertLessEqual(menor["tempo"], largura["tempo"])
                    self.assertLessEqual(menor["tempo"], profundidade["tempo"])

    def test_bfs_usa_menor_numero_de_conexoes(self):
        for origem in self.vertices:
            for destino in self.vertices:

                if origem == destino:
                    continue

                with self.subTest(origem=origem, destino=destino):

                    largura = busca_em_largura(self.grafo, origem, destino)
                    menor = dijkstra(self.grafo, origem, destino, "tempo")

                    self.assertLessEqual(
                        len(largura["caminho"]),
                        len(menor["caminho"])
                    )


if __name__ == "__main__":
    unittest.main()
