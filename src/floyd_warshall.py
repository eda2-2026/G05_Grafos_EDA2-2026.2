
def floyd_warshall(grafo, criterio="tempo"):

    if criterio not in ("tempo", "distancia"):
        raise ValueError("Criterio deve ser tempo ou distancia")

    vertices = list(grafo.vertices.keys())
    n = len(vertices)

    # Associar cada vertice a uma posicao na matriz
    indices = {
        vertice: i
        for i, vertice in enumerate(vertices)
    }

    # Inicializar matriz com infinito
    distancias = [
        [float("inf")] * n
        for _ in range(n)
    ]

    # Matriz para reconstruir os caminhos
    proximos = [
        [None] * n
        for _ in range(n)
    ]

    # Distancia de um vertice para ele mesmo
    for i in range(n):
        distancias[i][i] = 0
        proximos[i][i] = i

    # Inserir as arestas do grafo
    for origem in vertices:

        i = indices[origem]

        for destino, pesos in grafo.obter_vizinhos(origem).items():

            j = indices[destino]

            peso = pesos[criterio]

            distancias[i][j] = peso
            proximos[i][j] = j

    # Algoritmo Floyd-Warshall
    for k in range(n):

        for i in range(n):

            for j in range(n):

                novo_custo = distancias[i][k] + distancias[k][j]

                if novo_custo < distancias[i][j]:

                    distancias[i][j] = novo_custo

                    proximos[i][j] = proximos[i][k]

    return {
        "vertices": vertices,
        "indices": indices,
        "distancias": distancias,
        "proximos": proximos,
        "criterio": criterio
    }


def reconstruir_caminho(resultado, origem, destino):

    indices = resultado["indices"]
    proximos = resultado["proximos"]

    if origem not in indices or destino not in indices:
        raise ValueError("Vertice inexistente")

    i = indices[origem]
    j = indices[destino]

    if proximos[i][j] is None:
        return None

    caminho = [origem]

    while origem != destino:

        i = indices[origem]

        proximo = proximos[i][j]

        origem = resultado["vertices"][proximo]

        caminho.append(origem)

    return caminho
