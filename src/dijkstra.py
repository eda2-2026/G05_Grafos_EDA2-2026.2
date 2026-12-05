
import heapq


def dijkstra(grafo, origem, destino, criterio="tempo"):

    if not grafo.existe_vertice(origem):
        raise ValueError("Origem inexistente")

    if not grafo.existe_vertice(destino):
        raise ValueError("Destino inexistente")

    if criterio not in ("tempo", "distancia"):
        raise ValueError("Criterio deve ser tempo ou distancia")

    # Inicializar distancias
    distancias = {
        vertice: float("inf")
        for vertice in grafo.vertices
    }

    distancias[origem] = 0

    # Guardar predecessores
    predecessores = {origem: None}

    # Fila de prioridade: (custo, vertice)
    fila = [(0, origem)]

    # Vertices explorados
    exploracao = []

    while fila:

        custo_atual, atual = heapq.heappop(fila)

        # Ignorar entradas desatualizadas
        if custo_atual > distancias[atual]:
            continue

        exploracao.append(atual)

        # Encontrou o destino
        if atual == destino:
            break

        # Percorrer vizinhos
        for vizinho, pesos in grafo.obter_vizinhos(atual).items():

            peso = pesos[criterio]

            novo_custo = custo_atual + peso

            # Encontrou um caminho melhor?
            if novo_custo < distancias[vizinho]:

                distancias[vizinho] = novo_custo

                predecessores[vizinho] = atual

                heapq.heappush(
                    fila,
                    (novo_custo, vizinho)
                )

    # Verificar se existe caminho
    if destino not in predecessores:
        return None

    # Reconstruir caminho
    caminho = []

    atual = destino

    while atual is not None:
        caminho.append(atual)
        atual = predecessores[atual]

    caminho.reverse()

    # Calcular distancia e tempo totais
    distancia_total = 0
    tempo_total = 0

    for i in range(len(caminho) - 1):

        origem_aresta = caminho[i]
        destino_aresta = caminho[i + 1]

        pesos = grafo.adjacencia[origem_aresta][destino_aresta]

        distancia_total += pesos["distancia"]
        tempo_total += pesos["tempo"]

    return {
        "caminho": caminho,
        "conexoes": len(caminho) - 1,
        "distancia": distancia_total,
        "tempo": tempo_total,
        "custo_otimizado": distancias[destino],
        "criterio": criterio,
        "exploracao": exploracao
    }
