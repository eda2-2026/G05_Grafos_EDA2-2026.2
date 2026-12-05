
from src.dados import carregar_grafo
from src.dfs import busca_em_profundidade


def main():

    grafo = carregar_grafo()

    origem = "H"
    destino = "L"

    resultado = busca_em_profundidade(
        grafo,
        origem,
        destino
    )

    print("\n===== BUSCA EM PROFUNDIDADE (DFS) =====")

    if resultado is None:
        print("Nao existe caminho entre as atracoes.")
        return

    print("\nOrigem: Hotel Central")
    print("Destino: Zoologico")

    print("\nCaminho encontrado:")

    for id_atracao in resultado["caminho"]:
        atracao = grafo.obter_atracao(id_atracao)
        print(f" -> {atracao['nome']}")

    print("\nResultados:")

    print(
        f"Quantidade de conexoes: "
        f"{resultado['conexoes']}"
    )

    print(
        f"Distancia total: "
        f"{resultado['distancia']} km"
    )

    print(
        f"Tempo de deslocamento: "
        f"{resultado['tempo']} minutos"
    )

    print(
        f"Vertices explorados: "
        f"{len(resultado['exploracao'])}"
    )


if __name__ == "__main__":
    main()
