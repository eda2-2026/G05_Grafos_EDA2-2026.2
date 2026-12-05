
from itertools import permutations
from src.floyd_warshall import floyd_warshall, reconstruir_caminho


def tsp(grafo, origem, atracoes, criterio="tempo"):

    if criterio not in ("tempo", "distancia"):
        raise ValueError("Criterio deve ser tempo ou distancia")

    if not grafo.existe_vertice(origem):
        raise ValueError("Origem inexistente")

    for atracao in atracoes:
        if not grafo.existe_vertice(atracao):
            raise ValueError(f"Atracao {atracao} inexistente")

    if origem in atracoes:
        raise ValueError("A origem nao deve estar na lista de atracoes")

    if len(atracoes) != len(set(atracoes)):
        raise ValueError("Existem atracoes repetidas")

    # Calcula os menores caminhos entre todos os vertices
    resultado_floyd = floyd_warshall(grafo, criterio)

    pontos = [origem] + list(atracoes)

    menor_custo = float("inf")
    melhor_caminho = None

    # Testa todas as ordens de visita
    for permutacao in permutations(atracoes):

        roteiro = [origem] + list(permutacao) + [origem]

        custo_total = 0
        roteiro_valido = True

        for i in range(len(roteiro) - 1):

            atual = roteiro[i]
            proximo = roteiro[i + 1]

            indice_atual = resultado_floyd["indices"][atual]
            indice_proximo = resultado_floyd["indices"][proximo]

            custo = resultado_floyd["distancias"][
                indice_atual
            ][indice_proximo]

            if custo == float("inf"):
                roteiro_valido = False
                break

            custo_total += custo

        if roteiro_valido and custo_total < menor_custo:
            menor_custo = custo_total
            melhor_caminho = roteiro

    if melhor_caminho is None:
        return None

    # Expande o roteiro usando os caminhos encontrados pelo Floyd
    caminho_completo = []

    for i in range(len(melhor_caminho) - 1):

        trecho = reconstruir_caminho(
            resultado_floyd,
            melhor_caminho[i],
            melhor_caminho[i + 1]
        )

        if caminho_completo:
            caminho_completo.extend(trecho[1:])
        else:
            caminho_completo.extend(trecho)

    # Calcula distância e tempo do percurso completo
    distancia_total = 0
    tempo_total = 0

    for i in range(len(caminho_completo) - 1):

        atual = caminho_completo[i]
        proximo = caminho_completo[i + 1]

        pesos = grafo.adjacencia[atual][proximo]

        distancia_total += pesos["distancia"]
        tempo_total += pesos["tempo"]

    return {
        "caminho": caminho_completo,
        "conexoes": len(caminho_completo) - 1,
        "distancia": distancia_total,
        "tempo": tempo_total,
        "custo_otimizado": menor_custo,
        "criterio": criterio
    }
