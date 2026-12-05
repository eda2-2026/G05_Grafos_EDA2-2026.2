
from collections import deque


def busca_em_largura(grafo, origem, destino):

    # Verificar se os vertices existem
    if not grafo.existe_vertice(origem):
        raise ValueError("Origem inexistente")

    if not grafo.existe_vertice(destino):
        raise ValueError("Destino inexistente")

    # Fila FIFO
    fila = deque([origem])

    # Vertices ja descobertos
    visitados = {origem}

    # Guarda de onde cada vertice veio
    predecessores = {origem: None}

    # Ordem de exploracao
    ordem_exploracao = []

    while fila:

        atual = fila.popleft()

        ordem_exploracao.append(atual)

        # Encontrou o destino
        if atual == destino:
            break

        # Percorrer os vizinhos
        for vizinho in grafo.obter_vizinhos(atual):

            if vizinho not in visitados:

                visitados.add(vizinho)

                predecessores[vizinho] = atual

                fila.append(vizinho)

    # Verificar se existe caminho
    if destino not in predecessores:
        return None

    # Reconstruir o caminho
    caminho = []

    atual = destino

    while atual is not None:
        caminho.append(atual)
        atual = predecessores[atual]

    caminho.reverse()

    # Calcular distancia e tempo total
    distancia_total = 0
    tempo_total = 0

    for i in range(len(caminho) - 1):

        origem_aresta = caminho[i]
        destino_aresta = caminho[i + 1]

        peso = grafo.adjacencia[origem_aresta][destino_aresta]

        distancia_total += peso["distancia"]
        tempo_total += peso["tempo"]

    return {
        "caminho": caminho,
        "quarteiroes": len(caminho) - 1,
        "distancia": distancia_total,
        "tempo": tempo_total,
        "exploracao": ordem_exploracao
    }
