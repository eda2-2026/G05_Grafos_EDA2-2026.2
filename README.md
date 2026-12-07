# 🗺️ Turista Inteligente

**Grupo G05 · Estruturas de Dados e Algoritmos 2 (2026.2)**

Planejador de roteiros turísticos que usa **algoritmos de grafos** para encontrar caminhos entre atrações de uma cidade. Cada atração é um **vértice** e cada ligação entre duas atrações é uma **aresta não direcionada**, com dois pesos: **distância (km)** e **tempo de deslocamento (min)**.

#### Link Video: https://youtu.be/xLiYAq9pdRk


## Interface

### Tela inicial
![Tela inicial](docs/img/tela_inicial.png)

### Menor caminho com Dijkstra
![Resultado do Dijkstra](docs/img/resultado_dijkstra.png)

### Roteiro com o Caixeiro Viajante (TSP)
![Resultado do TSP](docs/img/resultado_tsp.png)


## Algoritmos implementados

| Algoritmo | Arquivo | O que faz no projeto |
|---|---|---|
| Busca em Largura (BFS) | `src/bfs.py` | Encontra o caminho com o **menor número de conexões** entre duas atrações |
| Busca em Profundidade (DFS) | `src/dfs.py` | Encontra **um** caminho entre duas atrações explorando o grafo em profundidade |
| Dijkstra | `src/dijkstra.py` | Encontra o caminho de **menor tempo ou menor distância** entre duas atrações |
| Floyd-Warshall | `src/floyd_warshall.py` | Calcula os menores caminhos **entre todos os pares** de atrações |
| Caixeiro Viajante (TSP) | `src/tsp.py` | Monta o **melhor roteiro** para visitar várias atrações escolhidas, usando os menores caminhos do Floyd-Warshall |

Dijkstra, Floyd-Warshall e TSP permitem escolher o critério de otimização: **menor tempo** ou **menor distância**.

## Estrutura do projeto

```
├── dados/
│   ├── atracoes.csv        # Atrações (vértices): id, nome, categoria, tempo de visita, custo
│   └── conexoes.csv        # Conexões (arestas): origem, destino, distância e tempo
├── src/
│   ├── grafo.py            # Classe Grafo (lista de adjacência)
│   ├── dados.py            # Carrega o grafo a partir dos CSVs
│   ├── bfs.py
│   ├── dfs.py
│   ├── dijkstra.py
│   ├── floyd_warshall.py
│   └── tsp.py
├── interface/
│   └── app.py              # Interface web com Streamlit
├── testes/                 # Testes automatizados (unittest)
├── demonstracao_*.py       # Demonstrações de cada algoritmo no terminal
├── main.py                 # Menu interativo no terminal
└── requirements.txt
```

## Como executar

### 1. Preparar o ambiente

Requer **Python 3.10+**.

```bash
python -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\activate

pip install -r requirements.txt
```

### 2. Interface web (Streamlit)

```bash
streamlit run interface/app.py
```

A interface abre no navegador. Basta escolher o algoritmo, a atração de origem, o destino (ou as atrações a visitar, no TSP) e o critério de otimização.

### 3. Menu no terminal

```bash
python main.py
```

As atrações são escolhidas pelo **ID** (ex.: `H` para o Hotel Central). A opção 1 do menu lista todas as atrações com seus IDs.

### 4. Demonstrações de cada algoritmo

```bash
python demonstracao_bfs.py
python demonstracao_dfs.py
python demonstracao_dijkstra.py
python demonstracao_floyd.py
python demonstracao_tsp.py
```

### 5. Testes

```bash
python -m unittest discover -s testes -t .
```

## Dados

As atrações e conexões ficam em `dados/`. Para adicionar uma nova atração, inclua uma linha em `atracoes.csv` e as ligações dela em `conexoes.csv`. O grafo é montado automaticamente a partir desses arquivos.

<div align="center">

## Membros da Equipe

<table>
  <tr>
    <td align="center">
      <a href="https://github.com/Beatriz-ge">
        <img src="https://avatars.githubusercontent.com/u/129804255?v=4" width="120" alt="Beatriz Lins"><br>
        <sub><b>Beatriz Lins - 222021844</b></sub>
      </a>
    </td>
    <td align="center">
      <a href="https://github.com/dudaa28">
        <img src="https://avatars.githubusercontent.com/u/164348330?v=4" width="120" alt="Maria Eduarda"><br>
        <sub><b>Maria Eduarda - 222037577</b></sub>
      </a>
    </td>
  </tr>
</table>

</div>
