import sys
from pathlib import Path

# Adiciona a raiz do projeto ao caminho de importacao
RAIZ_PROJETO = Path(__file__).resolve().parent.parent
sys.path.append(str(RAIZ_PROJETO))

import streamlit as st

from src.dados import carregar_grafo
from src.bfs import busca_em_largura
from src.dfs import busca_em_profundidade
from src.dijkstra import dijkstra
from src.floyd_warshall import floyd_warshall, reconstruir_caminho
from src.tsp import tsp


# --------------------------------------------------
# CONFIGURACAO DA PAGINA
# --------------------------------------------------

st.set_page_config(
    page_title="Turista Inteligente",
    page_icon="🗺️",
    layout="wide"
)


# --------------------------------------------------
# CARREGAMENTO DOS DADOS
# --------------------------------------------------

@st.cache_resource
def obter_grafo():
    return carregar_grafo()


grafo = obter_grafo()


# --------------------------------------------------
# FUNCOES AUXILIARES
# --------------------------------------------------

def nome_atracao(identificador):
    return grafo.vertices[identificador]["nome"]


def calcular_metricas(caminho):
    distancia = 0
    tempo = 0

    for i in range(len(caminho) - 1):
        atual = caminho[i]
        proximo = caminho[i + 1]

        pesos = grafo.adjacencia[atual][proximo]

        distancia += pesos["distancia"]
        tempo += pesos["tempo"]

    return distancia, tempo


def exibir_resultado(caminho, distancia, tempo, criterio=None):
    st.success("Roteiro encontrado!")

    st.subheader("Seu roteiro")

    for i, identificador in enumerate(caminho):
        st.write(f"**{i + 1}.** {nome_atracao(identificador)}")

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric("Conexões", len(caminho) - 1)
    col2.metric("Distância total", f"{distancia:.2f} km")
    col3.metric("Tempo de deslocamento", f"{tempo:.0f} min")

    if criterio:
        st.caption(f"Critério de otimização: {criterio.capitalize()}")


# --------------------------------------------------
# CABECALHO
# --------------------------------------------------

st.title("🗺️ Turista Inteligente")

st.subheader("Planejador de roteiros turísticos")

st.markdown("""
Planeje seu passeio escolhendo atrações e utilizando
algoritmos de grafos para encontrar caminhos entre elas.
""")

# Indicadores gerais
col1, col2, col3 = st.columns(3)

col1.metric("Atrações cadastradas", grafo.quantidade_vertices())
col2.metric("Conexões disponíveis", grafo.quantidade_arestas())
col3.metric("Algoritmos disponíveis", 5)

# Lista das atracoes cadastradas
with st.expander("📍 Ver atrações cadastradas"):

    tabela_atracoes = [
        {
            "ID": identificador,
            "Atração": atracao["nome"],
            "Categoria": atracao["categoria"].capitalize(),
            "Tempo de visita (min)": atracao["tempo_visita"],
            "Entrada (R$)": f"{atracao['custo']:.2f}"
        }
        for identificador, atracao in grafo.vertices.items()
    ]

    st.dataframe(
        tabela_atracoes,
        hide_index=True,
        width="stretch"
    )

st.divider()


# --------------------------------------------------
# FORMULARIO DE PLANEJAMENTO
# --------------------------------------------------

st.header("Monte seu roteiro")

identificadores = list(grafo.vertices.keys())

nomes = {
    identificador: nome_atracao(identificador)
    for identificador in identificadores
}

algoritmos = [
    "Busca em Largura (BFS)",
    "Busca em Profundidade (DFS)",
    "Dijkstra",
    "Floyd-Warshall",
    "Caixeiro Viajante (TSP)"
]

# O algoritmo fica fora do formulario para que os campos
# (destino ou lista de atracoes) mudem assim que ele for escolhido
algoritmo = st.selectbox(
    "Escolha o algoritmo",
    options=algoritmos
)

with st.form("formulario_roteiro"):

    origem = st.selectbox(
        "Onde seu passeio começa?",
        options=identificadores,
        format_func=lambda x: nomes[x]
    )

    criterio = st.selectbox(
        "Critério de otimização",
        options=["tempo", "distancia"],
        format_func=lambda x: "Menor tempo" if x == "tempo" else "Menor distância"
    )

    if algoritmo == "Caixeiro Viajante (TSP)":

        atracoes = st.multiselect(
            "Quais atrações deseja visitar?",
            options=[x for x in identificadores if x != origem],
            format_func=lambda x: nomes[x]
        )

    else:

        destino = st.selectbox(
            "Qual é o seu destino?",
            options=[x for x in identificadores if x != origem],
            format_func=lambda x: nomes[x]
        )

    calcular = st.form_submit_button(
        "Calcular roteiro",
        width="stretch"
    )


# --------------------------------------------------
# EXECUCAO DOS ALGORITMOS
# --------------------------------------------------

if calcular:

    try:

        if algoritmo == "Busca em Largura (BFS)":

            resultado = busca_em_largura(grafo, origem, destino)

            if resultado:
                caminho = resultado["caminho"]
                distancia, tempo = calcular_metricas(caminho)
                exibir_resultado(caminho, distancia, tempo)

            else:
                st.warning("Não foi encontrado um caminho entre as atrações.")

        elif algoritmo == "Busca em Profundidade (DFS)":

            resultado = busca_em_profundidade(grafo, origem, destino)

            if resultado:
                caminho = resultado["caminho"]
                distancia, tempo = calcular_metricas(caminho)
                exibir_resultado(caminho, distancia, tempo)

            else:
                st.warning("Não foi encontrado um caminho entre as atrações.")

        elif algoritmo == "Dijkstra":

            resultado = dijkstra(grafo, origem, destino, criterio)

            if resultado:
                caminho = resultado["caminho"]
                distancia, tempo = calcular_metricas(caminho)
                exibir_resultado(caminho, distancia, tempo, criterio)

            else:
                st.warning("Não foi encontrado um caminho entre as atrações.")

        elif algoritmo == "Floyd-Warshall":

            resultado = floyd_warshall(grafo, criterio)

            caminho = reconstruir_caminho(
                resultado,
                origem,
                destino
            )

            if caminho:
                distancia, tempo = calcular_metricas(caminho)
                exibir_resultado(caminho, distancia, tempo, criterio)

            else:
                st.warning("Não foi encontrado um caminho entre as atrações.")

        elif algoritmo == "Caixeiro Viajante (TSP)":

            if not atracoes:
                st.warning("Selecione pelo menos uma atração para visitar.")

            else:

                resultado = tsp(
                    grafo,
                    origem,
                    atracoes,
                    criterio
                )

                if resultado:
                    caminho = resultado["caminho"]
                    distancia, tempo = calcular_metricas(caminho)
                    exibir_resultado(caminho, distancia, tempo, criterio)

                else:
                    st.warning("Não foi possível construir um roteiro válido.")

    except ValueError as erro:
        st.error(f"Erro ao calcular o roteiro: {erro}")

    except Exception as erro:
        st.error(f"Ocorreu um erro inesperado: {erro}")


# --------------------------------------------------
# RODAPE
# --------------------------------------------------

st.divider()

st.caption(
    "Turista Inteligente | Projeto de Estruturas de Dados e Algoritmos 2"
)