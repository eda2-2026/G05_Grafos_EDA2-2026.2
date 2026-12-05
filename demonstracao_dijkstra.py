
from src.dados import carregar_grafo
from src.dijkstra import dijkstra


def demonstrar(grafo, criterio):

    resultado = dijkstra(
        grafo,
        "H",
        "L",
        criterio
    )

    print(f"\n===== DIJKSTRA: {criterio.upper()} =====")

    if resultado is None:
        print("Nao existe caminho.")
        return

    print("\nCaminho encontrado:")

    for id_atracao in resultado["caminho"]:

        atracao = grafo.obter_atracao(id_atracao)

        print(f" -> {atracao['nome']}")

    print("\nResultados:")

    print(f"Conexoes: {resultado['conexoes']}")

    print(f"Distancia: {resultado['distancia']} km")

    print(f"Tempo: {resultado['tempo']} minutos")

    print(
        f"Custo otimizado: "
        f"{resultado['custo_otimizado']}"
    )

    print(
        f"Vertices explorados: "
        f"{len(resultado['exploracao'])}"
    )


def main():

    grafo = carregar_grafo()

    print("\n===== ALGORITMO DE DIJKSTRA =====")

    print("Origem: Hotel Central")
    print("Destino: Zoologico")

    demonstrar(grafo, "tempo")

    demonstrar(grafo, "distancia")


if __name__ == "__main__":
    main()
