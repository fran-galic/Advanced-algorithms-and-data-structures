from typing import Tuple, List, Union, Generator
INF = float('inf')
AdjMatrix = List[List[int]]

def create_adj_matrix(n_nodes: int) -> AdjMatrix:
	return [[0] * n_nodes for _ in range(n_nodes)]

class BellmanFordNode:
	def __init__(self, d_value=INF, prev_node=None):
		self.d = d_value
		self.prev = prev_node

	def __str__(self):
		return f'{self.prev}/{self.d}'

	def __repr__(self):
		return f'BellmanFordNode(d={self.d}, prev={self.prev})'

	def __eq__(self, other):
		if isinstance(other, BellmanFordNode):
			return (self.d, self.prev) == (other.d, other.prev)
		return False

class NegativeCycleError(Exception):
	pass

EdgeIterator = Generator[Tuple[int, int, int], None, None]

class BellmanFordSolution:
	def __init__(self, start: int, solution: List[BellmanFordNode]) -> None:
		self.start = start
		self.distances = solution

	def path_to(self, node: int) -> Tuple[List[int], int]:
		if node >= len(self.distances) or node < 0:
			raise ValueError(f'Invalid node passed as argument to function, must be within: [0, {len(self.distances) - 1}]')

		path = []
		distance = INF

		# TODO: Implement the path finding and fill out the distance
		if self.distances[node].d == INF:
			return [], INF

		distance = self.distances[node].d

		cur = node
		seen = set()
		while cur is not None:
            # da ne izbjegne infinite petlju
			if cur in seen:
				return [], INF
			seen.add(cur)

			path.append(cur)
			if cur == self.start:
				break
			cur = self.distances[cur].prev

		# u slucaju da ne dodemo do starta, onda nikad nije ni bilo validnog puta
		if not path or path[-1] != self.start:
			return [], INF

		path.reverse()
		return path, distance

	@staticmethod
	def _create_initial_solution(nodes: int) -> List[BellmanFordNode]:
		return [BellmanFordNode() for _ in range(nodes)]

	@staticmethod
	def edges(W: AdjMatrix) -> EdgeIterator:
		for i, row in enumerate(W):
			for j, val in enumerate(row):
				if val != 0:
					yield i, j, val

	@staticmethod
	def solve(W: AdjMatrix, start: int) -> 'BellmanFordSolution':
		n_nodes = len(W)
		D = BellmanFordSolution._create_initial_solution(n_nodes)

		# TODO: Solve the problem with the Bellman-Ford algorithm.
		D[start].d = 0
		D[start].prev = None

		# Relax all edges V-1 times
		for _ in range(n_nodes - 1):
			updated = False
			for u, v, w in BellmanFordSolution.edges(W):
				if D[u].d != INF and D[u].d + w < D[v].d:
					D[v].d = D[u].d + w
					D[v].prev = u
					updated = True
			# mala optimizacija: ako nije bilo updejatanja ondda mozemo ranije stati
			if not updated:
				break

		for u, v, w in BellmanFordSolution.edges(W):
			if D[u].d != INF and D[u].d + w < D[v].d:
				raise NegativeCycleError('Negativni ciklus detektiran :0')

		return BellmanFordSolution(start, D)

	def __repr__(self) -> str:
		return f'BellmanFordSolution({self.start}, {self.distances})'

