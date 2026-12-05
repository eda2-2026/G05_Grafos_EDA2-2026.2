
from src.dados import carregar_grafo
from src.tsp import tsp


def demonstrar(grafo, criterio):
    origem = "H"

    # Atrações selecionadas para o roteiro
    atracoes = ["A", "B", "E", "F"]

    resultado = tsp(
        grafo,
        origem,
        atracoes,
        criterio
    )

    print(f"\n===== TSP: {criterio.upper()} =====")

    if resultado is None:
        print("Nao existe um circuito valido.")
        return

    print("\nMelhor roteiro:")

    for id_atracao in resultado["caminho"]:
        atracao = grafo.obter_atracao(id_atracao)
        print(f" -> {atracao['nome']}")

    print("\nResultados:")
    print(f"Conexoes: {resultado['conexoes']}")
    print(f"Distancia: {resultado['distancia']} km")
    print(f"Tempo: {resultado['tempo']} minutos")
    print(f"Custo otimizado: {resultado['custo_otimizado']}")


def main():
    grafo = carregar_grafo()

    print("\n===== ALGORITMO TSP =====")

    demonstrar(grafo, "tempo")
    demonstrar(grafo, "distancia")


if __name__ == "__main__":
    main()
