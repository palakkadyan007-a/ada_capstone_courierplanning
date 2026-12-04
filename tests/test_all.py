"""Correctness evidence: python -m unittest discover -s tests -v  (run from project folder)"""
import sys, os, itertools, random, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from datagen import make_parcels
from graph import make_graph, dijkstra
from knapsack import knapsack
from sorting import merge_sort, quick_sort, insertion_sort, parcel_key
from tsp import shortest_path_matrix, nearest_neighbour, brute_force_tsp, tour_length


class Tests(unittest.TestCase):
    def test_sorts_match_python_sorted(self):
        ps = make_parcels(200, 30, seed=4)
        ref = sorted(ps, key=parcel_key)
        for f in (merge_sort, quick_sort, insertion_sort):
            self.assertEqual(f(ps), ref)

    def test_knapsack_matches_brute_force(self):
        for seed in range(5):
            ps = make_parcels(10, 8, seed=seed, max_weight=9)
            cap = 25
            best = max(sum(p.value for p in c)
                       for r in range(len(ps) + 1) for c in itertools.combinations(ps, r)
                       if sum(p.weight for p in c) <= cap)
            val, chosen, _ = knapsack(ps, cap)
            self.assertEqual(val, best)
            self.assertLessEqual(sum(p.weight for p in chosen), cap)
            self.assertEqual(sum(p.value for p in chosen), val)

    def test_dijkstra_matches_floyd_warshall(self):
        g = make_graph(15, seed=9); n = len(g); INF = float("inf")
        fw = [[INF] * n for _ in range(n)]
        for u in g:
            fw[u][u] = 0
            for v, w in g[u]:
                fw[u][v] = min(fw[u][v], w)
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    fw[i][j] = min(fw[i][j], fw[i][k] + fw[k][j])
        for s in g:
            d, _ = dijkstra(g, s)
            self.assertEqual([d[t] for t in range(n)], fw[s])

    def test_nn_is_valid_tour_and_not_better_than_optimal(self):
        g = make_graph(20, seed=2)
        stops = [3, 7, 11, 15, 18]
        dist, _ = shortest_path_matrix(g, [0] + stops)
        order = nearest_neighbour(0, stops, dist)
        self.assertEqual(order[0], 0); self.assertEqual(order[-1], 0)
        self.assertEqual(sorted(order[1:-1]), sorted(stops))
        _, opt = brute_force_tsp(0, stops, dist)
        self.assertGreaterEqual(tour_length(order, dist), opt)


if __name__ == "__main__":
    unittest.main()
