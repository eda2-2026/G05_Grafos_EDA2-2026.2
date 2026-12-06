from src.dados import carregar_grafo
from src.bfs import busca_em_largura
from src.dfs import busca_em_profundidade
from src.dijkstra import dijkstra
from src.floyd_warshall import floyd_warshall, reconstruir_caminho
from src.tsp import tsp


# O TSP testa todas as ordens de visita (n!), entao o tempo cresce muito rapido
MAXIMO_ATRACOES_TSP = 8

def exibir_menu():
    print("\n" + "=" * 45)
    print("          TURISTA INTELIGENTE")
    print("=" * 45)
    print("1 - Visualizar atracoes")
    print("2 - Buscar caminho com BFS")
    print("3 - Buscar caminho com DFS")
    print("4 - Menor caminho com Dijkstra")
    print("5 - Menores caminhos com Floyd-Warshall")
    print("6 - Criar roteiro turistico com TSP")
    print("7 - Visualizar mapa de conexoes")
    print("0 - Sair")
    print("=" * 45)


def exibir_atracoes(grafo):
    print("\n===== ATRACOES DISPONIVEIS =====")

    for id_atracao, atracao in grafo.vertices.items():
        print(
            f"{id_atracao} - {atracao['nome']} "
            f"({atracao['categoria']})"
        )


def exibir_caminho(grafo, resultado):
    if resultado is None:
        print("\nNao foi encontrado um caminho.")
        return

    print("\nCaminho encontrado:")

    for id_atracao in resultado["caminho"]:
        atracao = grafo.obter_atracao(id_atracao)
        print(f" -> {atracao['nome']}")

    print("\nResultados:")

    conexoes = resultado.get(
        "conexoes",
        resultado.get("quarteiroes")
    )

    print(f"Conexoes: {conexoes}")
    print(f"Distancia: {resultado['distancia']} km")
    print(f"Tempo: {resultado['tempo']} minutos")


def escolher_criterio():
    print("\nCriterio de otimizacao:")
    print("1 - Menor tempo")
    print("2 - Menor distancia")

    opcao = input("Escolha: ").strip()

    if opcao == "1":
        return "tempo"

    if opcao == "2":
        return "distancia"

    print("Opcao invalida.")
    return None


def buscar_bfs(grafo):
    print("\n===== BUSCA EM LARGURA (BFS) =====")

    origem = input("ID da atracao de origem: ").strip().upper()
    destino = input("ID da atracao de destino: ").strip().upper()

    resultado = busca_em_largura(grafo, origem, destino)

    exibir_caminho(grafo, resultado)


def buscar_dfs(grafo):
    print("\n===== BUSCA EM PROFUNDIDADE (DFS) =====")

    origem = input("ID da atracao de origem: ").strip().upper()
    destino = input("ID da atracao de destino: ").strip().upper()

    resultado = busca_em_profundidade(grafo, origem, destino)

    exibir_caminho(grafo, resultado)


def buscar_dijkstra(grafo):
    print("\n===== DIJKSTRA =====")

    origem = input("ID da atracao de origem: ").strip().upper()
    destino = input("ID da atracao de destino: ").strip().upper()

    criterio = escolher_criterio()

    if criterio is None:
        return

    resultado = dijkstra(grafo, origem, destino, criterio)

    exibir_caminho(grafo, resultado)

    if resultado is not None:
        print(f"Criterio otimizado: {criterio}")
        print(f"Custo otimizado: {resultado['custo_otimizado']}")


def buscar_floyd(grafo):
    print("\n===== FLOYD-WARSHALL =====")

    origem = input("ID da atracao de origem: ").strip().upper()
    destino = input("ID da atracao de destino: ").strip().upper()

    criterio = escolher_criterio()

    if criterio is None:
        return

    resultado = floyd_warshall(grafo, criterio)

    caminho = reconstruir_caminho(resultado, origem, destino)

    if caminho is None:
        print("\nNao existe caminho entre essas atracoes.")
        return

    distancia_total = 0
    tempo_total = 0

    for i in range(len(caminho) - 1):
        atual = caminho[i]
        proximo = caminho[i + 1]

        pesos = grafo.adjacencia[atual][proximo]

        distancia_total += pesos["distancia"]
        tempo_total += pesos["tempo"]

    print("\nCaminho encontrado:")

    for id_atracao in caminho:
        atracao = grafo.obter_atracao(id_atracao)
        print(f" -> {atracao['nome']}")

    i = resultado["indices"][origem]
    j = resultado["indices"][destino]

    print("\nResultados:")
    print(f"Conexoes: {len(caminho) - 1}")
    print(f"Distancia: {distancia_total} km")
    print(f"Tempo: {tempo_total} minutos")
    print(f"Custo otimizado: {resultado['distancias'][i][j]}")


def criar_roteiro(grafo):
    print("\n===== ROTEIRO TURISTICO (TSP) =====")

    exibir_atracoes(grafo)

    origem = input(
        "\nID da atracao de partida (ex: H): "
    ).strip().upper()

    entrada = input(
        "IDs das atracoes que deseja visitar, separados por virgula: "
    ).strip().upper()

    atracoes = [
        id_atracao.strip()
        for id_atracao in entrada.split(",")
        if id_atracao.strip()
    ]

    if not atracoes:
        print("\nInforme pelo menos uma atracao para visitar.")
        return

    if len(atracoes) > MAXIMO_ATRACOES_TSP:
        print(
            f"\nEscolha no maximo {MAXIMO_ATRACOES_TSP} atracoes. "
            "O TSP testa todas as ordens de visita e ficaria muito lento."
        )
        return

    criterio = escolher_criterio()

    if criterio is None:
        return

    resultado = tsp(grafo, origem, atracoes, criterio)

    if resultado is None:
        print("\nNao foi encontrado um roteiro valido.")
        return

    print("\nMelhor roteiro encontrado:")

    for id_atracao in resultado["caminho"]:
        atracao = grafo.obter_atracao(id_atracao)
        print(f" -> {atracao['nome']}")

    print("\nResultados:")
    print(f"Conexoes: {resultado['conexoes']}")
    print(f"Distancia: {resultado['distancia']} km")
    print(f"Tempo: {resultado['tempo']} minutos")
    print(f"Criterio otimizado: {criterio}")
    print(f"Custo otimizado: {resultado['custo_otimizado']}")


def main():
    grafo = carregar_grafo()

    print("=" * 45)
    print("       BEM-VINDO AO TURISTA INTELIGENTE")
    print("=" * 45)

    print(f"\nAtracoes cadastradas: {grafo.quantidade_vertices()}")
    print(f"Conexoes cadastradas: {grafo.quantidade_arestas()}")

    while True:
        exibir_menu()

        opcao = input("Escolha uma opcao: ").strip()

        try:
            if opcao == "1":
                exibir_atracoes(grafo)

            elif opcao == "2":
                buscar_bfs(grafo)

            elif opcao == "3":
                buscar_dfs(grafo)

            elif opcao == "4":
                buscar_dijkstra(grafo)

            elif opcao == "5":
                buscar_floyd(grafo)

            elif opcao == "6":
                criar_roteiro(grafo)

            elif opcao == "7":
                print("\n===== MAPA DE CONEXOES =====")
                grafo.exibir_grafo()

            elif opcao == "0":
                print("\nObrigado por utilizar o Turista Inteligente!")
                break

            else:
                print("\nOpcao invalida. Tente novamente.")

        except ValueError as erro:
            print(f"\nErro: {erro}")


if __name__ == "__main__":
    main()