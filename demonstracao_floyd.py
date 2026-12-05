
from src.dados import carregar_grafo

from src.floyd_warshall import (
    floyd_warshall,
    reconstruir_caminho
)


def demonstrar(grafo, criterio):

    resultado = floyd_warshall(grafo, criterio)

    origem = "H"
    destino = "L"

    caminho = reconstruir_caminho(
        resultado,
        origem,
        destino
    )

    i = resultado["indices"][origem]
    j = resultado["indices"][destino]

    custo = resultado["distancias"][i][j]

    print(f"\n===== FLOYD-WARSHALL: {criterio.upper()} =====")

    if caminho is None:
        print("Nao existe caminho.")
        return

    print("\nCaminho encontrado:")

    distancia_total = 0
    tempo_total = 0

    for id_atracao in caminho:

        atracao = grafo.obter_atracao(id_atracao)

        print(f" -> {atracao['nome']}")

    # Calcular os dois indicadores da rota
    for posicao in range(len(caminho) - 1):

        origem_aresta = caminho[posicao]
        destino_aresta = caminho[posicao + 1]

        pesos = grafo.adjacencia[origem_aresta][destino_aresta]

        distancia_total += pesos["distancia"]
        tempo_total += pesos["tempo"]

    print("\nResultados:")

    print(f"Conexoes: {len(caminho) - 1}")

    print(f"Distancia: {distancia_total} km")

    print(f"Tempo: {tempo_total} minutos")

    print(f"Custo otimizado: {custo}")


def main():

    grafo = carregar_grafo()

    print("\n===== ALGORITMO FLOYD-WARSHALL =====")

    demonstrar(grafo, "tempo")

    demonstrar(grafo, "distancia")


if __name__ == "__main__":
    main()
