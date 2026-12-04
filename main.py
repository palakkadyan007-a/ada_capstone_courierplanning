"""Demo: python main.py  -> prints the full output trace of a small scenario."""
from datagen import make_parcels
from graph import make_graph, dijkstra, build_path
from planner import plan_trip, plan_all_trips
from sorting import merge_sort
from tsp import brute_force_tsp

CAPACITY = 40  # kg


def main():
    graph = make_graph(12, extra_edges=14, seed=3)
    parcels = make_parcels(15, 12, seed=5)

    print("=== GRAPH (adjacency list, node 0 = depot) ===")
    for u, nb in graph.items():
        print(f"  {u:>2}: {sorted(nb)}")

    print("\n=== PARCELS (unsorted) ===")
    print("  id  kg  prio  deadline(h)  dest  value")
    for p in parcels:
        print(f"  {p.id:>2} {p.weight:>3} {p.priority:>5} {p.deadline:>10} {p.destination:>5} {p.value:>6}")

    r = plan_trip(parcels, graph, CAPACITY)
    print("\n=== PHASE 2a: MERGE SORT (deadline, then priority) ===")
    print("  order:", [p.id for p in r["ordered"]])

    print(f"\n=== PHASE 2b: KNAPSACK DP (capacity {CAPACITY} kg) ===")
    print("  DP row for the last parcel (best value at each capacity 0..%d):" % CAPACITY)
    print(" ", r["dp"][-1])
    print(f"  best value = {r['value']}")
    print("  parcels loaded:", [p.id for p in r["chosen"]],
          f"| weight = {sum(p.weight for p in r['chosen'])}/{CAPACITY} kg")

    print("\n=== PHASE 3a: DIJKSTRA shortest paths from depot ===")
    dist, prev = dijkstra(graph, 0)
    for s in r["stops"]:
        print(f"  0 -> {s:>2}: {dist[s]:>3} km via {build_path(prev, s)}")

    print("\n=== PHASE 3b: NEAREST-NEIGHBOUR TSP ===")
    print("  stop order :", r["order"])
    print("  road route :", r["route"])
    print(f"  total length = {r['length']} km")
    if len(r["stops"]) <= 8:
        _, opt = brute_force_tsp(0, r["stops"], r["dist"])
        print(f"  brute-force optimum = {opt} km -> NN ratio = {r['length']/opt:.2f}")
    print("  arrival times (h):", {k: round(v, 2) for k, v in r["arrival"].items()})
    print("  parcels that miss their deadline:", [p.id for p in r["late"]] or "none")

    print("\n=== ALL TRIPS ===")
    trips, skipped = plan_all_trips(parcels, graph, CAPACITY)
    for i, t in enumerate(trips, 1):
        print(f"  Trip {i}: parcels {[p.id for p in t['chosen']]} | "
              f"route {t['order']} | {t['length']} km | late: {[p.id for p in t['late']]}")
    if skipped:
        print("  undeliverable (too heavy):", [p.id for p in skipped])


if __name__ == "__main__":
    main()
