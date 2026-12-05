
def busca_em_profundidade(grafo, origem, destino):

    if not grafo.existe_vertice(origem):
        raise ValueError("Origem inexistente")

    if not grafo.existe_vertice(destino):
        raise ValueError("Destino inexistente")

    # Pilha LIFO
    pilha = [origem]

    # Vertices descobertos
    visitados = {origem}

    # Predecessores para reconstruir o caminho
    predecessores = {origem: None}

    ordem_exploracao = []

    while pilha:

        atual = pilha.pop()

        ordem_exploracao.append(atual)

        if atual == destino:
            break

        vizinhos = grafo.obter_vizinhos(atual)

        # Inverter para manter a ordem de cadastro
        for vizinho in reversed(list(vizinhos)):

            if vizinho not in visitados:

                visitados.add(vizinho)

                predecessores[vizinho] = atual

                pilha.append(vizinho)

    # Verificar se encontrou o destino
    if destino not in predecessores:
        return None

    # Reconstruir caminho
    caminho = []

    atual = destino

    while atual is not None:
        caminho.append(atual)
        atual = predecessores[atual]

    caminho.reverse()

    # Calcular distancia e tempo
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
        "conexoes": len(caminho) - 1,
        "distancia": distancia_total,
        "tempo": tempo_total,
        "exploracao": ordem_exploracao
    }
