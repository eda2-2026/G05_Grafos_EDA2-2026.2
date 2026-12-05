
class Grafo:
    def __init__(self):
        # Informacoes de cada ponto turistico
        self.vertices = {}

        # Lista de adjacencia
        self.adjacencia = {}

    def adicionar_atracao(self, id, nome, categoria,
                          tempo_visita, custo):

        if id in self.vertices:
            raise ValueError(f"Atracao {id} ja cadastrada")

        self.vertices[id] = {
            "nome": nome,
            "categoria": categoria,
            "tempo_visita": int(tempo_visita),
            "custo": float(custo)
        }

        self.adjacencia[id] = {}

    def adicionar_aresta(self, origem, destino,
                         distancia, tempo):

        if origem not in self.vertices:
            raise ValueError(f"Origem {origem} inexistente")

        if destino not in self.vertices:
            raise ValueError(f"Destino {destino} inexistente")

        # Grafo nao direcionado: ida e volta
        self.adjacencia[origem][destino] = {
            "distancia": float(distancia),
            "tempo": float(tempo)
        }

        self.adjacencia[destino][origem] = {
            "distancia": float(distancia),
            "tempo": float(tempo)
        }

    def obter_vizinhos(self, vertice):
        if vertice not in self.adjacencia:
            raise ValueError("Vertice inexistente")

        return self.adjacencia[vertice]

    def existe_vertice(self, vertice):
        return vertice in self.vertices

    def obter_atracao(self, vertice):
        return self.vertices.get(vertice)

    def quantidade_vertices(self):
        return len(self.vertices)

    def quantidade_arestas(self):
        return sum(
            len(vizinhos)
            for vizinhos in self.adjacencia.values()
        ) // 2

    def exibir_grafo(self):
        for vertice, vizinhos in self.adjacencia.items():

            nome = self.vertices[vertice]["nome"]

            print(f"\n{vertice} - {nome}")

            for vizinho, peso in vizinhos.items():
                nome_vizinho = self.vertices[vizinho]["nome"]

                print(
                    f"  -> {nome_vizinho}: "
                    f"{peso['distancia']} km, "
                    f"{peso['tempo']} min"
                )
