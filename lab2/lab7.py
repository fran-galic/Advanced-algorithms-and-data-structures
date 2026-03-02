from typing import List, Iterable, Dict, Any, Tuple, Union

NoneType = type(None)


class EdgePossibility:

    def __init__(self, prob: float, value: int) -> None:
        self.prob = prob
        self.value = value

    def __str__(self) -> str:
        return f'{self.prob:2.f}: {self.value}'

    def __repr__(self) -> str:
        return f'EdgePossibility({self.prob}, {self.value})'


class EdgeWeightDistribution:

    def __init__(self, *possibilities: EdgePossibility) -> None:
        self._possibilities = self.__normalize(possibilities)

    @staticmethod
    def __normalize(possibilities: Iterable[Union[EdgePossibility, tuple]]) -> Dict[int, float]:
        possibilities = list(map(lambda p: p if isinstance(p, EdgePossibility) else EdgePossibility(*p), possibilities))
        total_prob = sum(map(lambda p: p.prob, possibilities))
        if total_prob == 0.00:
            total_prob = 1e-3
        return {pos.value: round(pos.prob / total_prob, 2) for pos in possibilities}

    def value_prob(self, value: int) -> float:
        return self._possibilities.get(value, 0.0)

    def iter_possibilities(self):
        for val, prob in self._possibilities.items():
            yield val, prob

    def __repr__(self) -> str:
        possibilities_repr = ', '.join(
            map(lambda value_prob: f'EdgePossibility({value_prob[1]}, {value_prob[0]})', self.iter_possibilities()))
        return f'EdgeWeightDistribution({possibilities_repr})'

    def __eq__(self, other) -> bool:
        if isinstance(other, EdgeWeightDistribution):
            return self._possibilities == other._possibilities
        return False


ProbEdgeGraph = List[List[Union[EdgeWeightDistribution, NoneType]]]


def create_adj_matrix(n_nodes: int) -> ProbEdgeGraph:
    return [[None] * n_nodes for _ in range(n_nodes)]


class DisjointSetForest:

    def __init__(self):
        self._parents = {}

    @staticmethod
    def create_forest(nodes: Iterable[int]) -> 'DisjointSetForest':
        forest = DisjointSetForest()
        forest._parents.update({n: n for n in nodes})
        return forest

    def make_set(self, node: int) -> bool:
        if node in self._parents:
            return False
        self._parents[node] = node
        return True

    def find(self, node: int) -> int:
        # TODO: Find the node representative, compress the structure (if necessary) and return the
        if node not in self._parents:
            raise KeyError(f'Node {node} is not present in the disjoint-set forest')

        cur = node
        while True:
            parent = self._parents[cur]
            if parent == cur:
                root = cur
                break
            grand = self._parents[parent]
            if grand != parent:
                self._parents[cur] = grand
            cur = parent

        cur = node
        while self._parents[cur] != cur:
            nxt = self._parents[cur]
            self._parents[cur] = root
            cur = nxt

        return root

    def union(self, node_a: int, node_b: int) -> None:
        # TODO: Union the two sets.
        rep_a = self.find(node_a)
        rep_b = self.find(node_b)
        if rep_a == rep_b:
            return
        self._parents[rep_b] = rep_a


def kruskal(G: ProbEdgeGraph) -> ProbEdgeGraph:
    n_nodes = len(G)
    forest = DisjointSetForest.create_forest(range(n_nodes))
    MST = create_adj_matrix(n_nodes)

    # TODO: Determine the MST
    bag = []
    for i, row in enumerate(G):
        for j in range(i + 1, n_nodes):
            dist = row[j]
            if dist is None:
                dist = G[j][i]
            if dist is None:
                continue

            exp_w = 0.0
            for val, prob in dist.iter_possibilities():
                exp_w += (val * prob)

            bag.append((exp_w, i, j, dist))

    bag.sort(key=lambda t: t[0])

    picked = 0
    target = n_nodes - 1
    for exp_w, u, v, dist in bag:
        if picked == target:
            break
        if forest.find(u) != forest.find(v):
            forest.union(u, v)
            MST[u][v] = dist
            MST[v][u] = dist
            picked += 1
    return MST
