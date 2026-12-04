"""Phase 3 - route ordering with the nearest-neighbour TSP approximation."""
import itertools
from graph import dijkstra, build_path


def shortest_path_matrix(graph, nodes):
    """Run Dijkstra from every stop; keep distances and predecessor maps."""
    dist, prev = {}, {}
    for s in nodes:
        d, p = dijkstra(graph, s)
        dist[s] = {t: d[t] for t in nodes}
        prev[s] = p
    return dist, prev


def nearest_neighbour(depot, stops, dist):
    """Greedy O(k^2) tour: always drive to the closest unvisited stop, then
    return to the depot. No optimality guarantee for general graphs, but it
    is fast and usually within ~25% of optimal on road-like graphs."""
    order, cur, left = [depot], depot, set(stops)
    while left:
        nxt = min(left, key=lambda s: (dist[cur][s], s))
        order.append(nxt); left.remove(nxt); cur = nxt
    order.append(depot)
    return order


def tour_length(order, dist):
    return sum(dist[a][b] for a, b in zip(order, order[1:]))


def brute_force_tsp(depot, stops, dist):
    """Exact optimum (k! permutations) - only for tiny k, used to measure the
    approximation ratio of nearest neighbour."""
    best = min(itertools.permutations(stops),
               key=lambda perm: tour_length([depot, *perm, depot], dist))
    order = [depot, *best, depot]
    return order, tour_length(order, dist)


def expand_route(order, prev):
    """Turn the stop order into the full node-by-node road route."""
    full = [order[0]]
    for a, b in zip(order, order[1:]):
        full.extend(build_path(prev[a], b)[1:])
    return full
