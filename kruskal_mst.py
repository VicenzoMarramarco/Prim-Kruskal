from __future__ import annotations
from typing import List, Tuple, Dict, Set, Optional

Edge = Tuple[int, str, str]  # (peso, u, v)


class UnionFind:
	def __init__(self, vertices: Set[str]):
		self.parent: Dict[str, str] = {v: v for v in vertices}
		self.rank: Dict[str, int] = {v: 0 for v in vertices}

	def find(self, x: str) -> str:
		if self.parent[x] != x:
			self.parent[x] = self.find(self.parent[x])
		return self.parent[x]

	def union(self, a: str, b: str) -> bool:
		ra, rb = self.find(a), self.find(b)
		if ra == rb:
			return False
		if self.rank[ra] < self.rank[rb]:
			self.parent[ra] = rb
		elif self.rank[ra] > self.rank[rb]:
			self.parent[rb] = ra
		else:
			self.parent[rb] = ra
			self.rank[ra] += 1
		return True


def kruskal_mst(edge_list: List[Tuple[str, str, int]]) -> Tuple[List[Tuple[str, str, int]], int]:
	"""
	Algoritmo de Kruskal para Árvore Geradora Mínima.

	Parâmetros:
		edge_list: lista de arestas (u, v, w) de um grafo não-direcionado.

	Retorna:
		(arestas_da_mst, peso_total)
	"""
	if not edge_list:
		return [], 0

	vertices: Set[str] = set()
	for u, v, _ in edge_list:
		vertices.add(u)
		vertices.add(v)

	uf = UnionFind(vertices)

	# Ordena por peso ascendente
	edges_sorted: List[Edge] = sorted(((w, u, v) for u, v, w in edge_list))

	mst: List[Tuple[str, str, int]] = []
	total = 0
	for w, u, v in edges_sorted:
		if uf.union(u, v):
			mst.append((u, v, w))
			total += w
			if len(mst) == len(vertices) - 1:
				break

	# Verifica conectividade (se não alcançou |V|-1 arestas)
	if len(mst) != len(vertices) - 1:
		raise ValueError("O grafo não é conexo; MST incompleta.")

	return mst, total


if __name__ == "__main__":
	# Mesmo grafo usado em prim_mst.py. Ajuste os pesos aqui se necessário.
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
		("D", "F", 8),   # troque para 12 se for o caso na sua leitura
		("D", "E", 20),
		("E", "F", 19),   # troque para 10 se na sua leitura for 10
		("F", "H", 11),
		("H", "I", 9),
		("G", "I", 11),
	]

	mst, total = kruskal_mst(edges)
	print("MST por Kruskal (u - v : w):")
	for u, v, w in mst:
		print(f"{u} - {v} : {w}")
	print(f"Peso total: {total}")

