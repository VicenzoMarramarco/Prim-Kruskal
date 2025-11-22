from __future__ import annotations
from typing import Dict, List, Tuple, Set, Optional
import heapq

Graph = Dict[str, Dict[str, int]]
Edge = Tuple[int, str, str]  # (peso, u, v)


def prim_mst(graph: Graph, start: Optional[str] = None) -> Tuple[List[Tuple[str, str, int]], int]:
    """
    Algoritmo de Prim para Árvore Geradora Mínima (AGM/MST).

    Parâmetros:
        graph: dicionário de adjacência não-direcionado {u: {v: w, ...}, ...}
        start: vértice inicial (opcional). Se None, usa o primeiro vértice do grafo.

    Retorna:
        (arestas_da_mst, peso_total)
    """
    if not graph:
        return [], 0

    # Garante que é não-direcionado (simetriza se necessário)
    for u, nbrs in list(graph.items()):
        for v, w in list(nbrs.items()):
            graph.setdefault(v, {})
            if u not in graph[v] or graph[v][u] != w:
                graph[v][u] = w

    if start is None:
        start = next(iter(graph))

    visited: Set[str] = set([start])
    edges_heap: List[Edge] = []

    def push_edges(u: str):
        for v, w in graph[u].items():
            if v not in visited:
                heapq.heappush(edges_heap, (w, u, v))

    push_edges(start)

    mst_edges: List[Tuple[str, str, int]] = []
    total_weight = 0

    while edges_heap and len(visited) < len(graph):
        w, u, v = heapq.heappop(edges_heap)
        if v in visited:
            continue
        visited.add(v)
        mst_edges.append((u, v, w))
        total_weight += w
        push_edges(v)

    # Verifica conectividade
    if len(visited) != len(graph):
        raise ValueError("O grafo não é conexo; a MST não cobre todos os vértices.")

    return mst_edges, total_weight


def build_graph_from_edges(edges: List[Tuple[str, str, int]]) -> Graph:
    g: Graph = {}
    for u, v, w in edges:
        g.setdefault(u, {})[v] = w
        g.setdefault(v, {})[u] = w
    return g


if __name__ == "__main__":
    # Grafo lido da imagem (pode ajustar aqui se necessário)
    edges = [
        ("A", "B", 8),
        ("A", "C", 12),
        ("B", "C", 13),
        ("B", "D", 25),
        ("B", "E", 9),
        ("C", "D", 14),
        ("C", "G", 21),
        ("D", "G", 12),
        ("D", "I", 16),
        ("D", "H", 12),
        ("D", "F", 8),  # se na sua leitura for 12, troque para 12
        ("D", "E", 20),
        ("E", "F", 19),  # se na sua leitura for 10, troque para 10
        ("F", "H", 11),
        ("H", "I", 9),
        ("G", "I", 11),
    ]

    graph = build_graph_from_edges(edges)
    mst, total = prim_mst(graph, start="A")

    print("MST (u - v : w):")
    for u, v, w in mst:
        print(f"{u} - {v} : {w}")
    print(f"Peso total: {total}")
