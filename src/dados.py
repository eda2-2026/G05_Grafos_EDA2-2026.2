
import csv
from pathlib import Path

from src.grafo import Grafo


# Caminho da pasta principal do projeto
PASTA_PROJETO = Path(__file__).resolve().parent.parent

PASTA_DADOS = PASTA_PROJETO / "dados"


def carregar_grafo():

    grafo = Grafo()

    # Carregar atracoes
    caminho_atracoes = PASTA_DADOS / "atracoes.csv"

    with open(caminho_atracoes, "r", encoding="utf-8") as arquivo:

        leitor = csv.DictReader(arquivo)

        for linha in leitor:

            grafo.adicionar_atracao(
                linha["id"],
                linha["nome"],
                linha["categoria"],
                linha["tempo_visita"],
                linha["custo"]
            )

    # Carregar conexoes
    caminho_conexoes = PASTA_DADOS / "conexoes.csv"

    with open(caminho_conexoes, "r", encoding="utf-8") as arquivo:

        leitor = csv.DictReader(arquivo)

        for linha in leitor:

            grafo.adicionar_aresta(
                linha["origem"],
                linha["destino"],
                linha["distancia_km"],
                linha["tempo_min"]
            )

    return grafo
