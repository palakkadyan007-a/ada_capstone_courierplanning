"""Phase 3 - customer graph and Dijkstra's shortest path.
Graph format: adjacency list  {node: [(neighbour, distance_km), ...]}
Node 0 is the depot; every other node is a customer location."""
import heapq
import random


def make_graph(num_nodes, extra_edges=None, seed=1):
    """Random connected undirected graph: a random spanning tree guarantees
    connectivity, then extra edges add alternative roads."""
    rng = random.Random(seed)
    g = {i: [] for i in range(num_nodes)}

    def add(a, b, w):
        g[a].append((b, w)); g[b].append((a, w))

    for v in range(1, num_nodes):
        add(v, rng.randrange(0, v), rng.randint(1, 20))
    extra = extra_edges if extra_edges is not None else num_nodes * 2
    for _ in range(extra):
        a, b = rng.sample(range(num_nodes), 2) if num_nodes > 1 else (0, 0)
        add(a, b, rng.randint(1, 20))
    return g


def dijkstra(graph, source):
    """Min-heap Dijkstra, O((V+E) log V). Returns (dist, prev)."""
    dist = {v: float("inf") for v in graph}
    prev = {v: None for v in graph}
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue                      # stale heap entry
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v], prev[v] = nd, u
                heapq.heappush(heap, (nd, v))
    return dist, prev


def build_path(prev, target):
    path = []
    while target is not None:
        path.append(target); target = prev[target]
    return path[::-1]
