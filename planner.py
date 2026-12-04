"""Glue: sort -> knapsack -> Dijkstra -> nearest-neighbour -> ETA check."""
import time
from sorting import merge_sort
from knapsack import knapsack
from tsp import shortest_path_matrix, nearest_neighbour, tour_length, expand_route

SPEED_KMH = 30.0


def plan_trip(parcels, graph, capacity, depot=0, timings=None):
    """Plan ONE trip from the given parcels. Returns a result dict."""
    t = {}
    s = time.perf_counter(); ordered = merge_sort(parcels); t["sort"] = time.perf_counter() - s
    s = time.perf_counter(); best, chosen, dp = knapsack(ordered, capacity); t["knapsack"] = time.perf_counter() - s
    stops = sorted({p.destination for p in chosen} - {depot})
    nodes = [depot] + stops
    s = time.perf_counter(); dist, prev = shortest_path_matrix(graph, nodes); t["dijkstra"] = time.perf_counter() - s
    s = time.perf_counter(); order = nearest_neighbour(depot, stops, dist); t["tsp_nn"] = time.perf_counter() - s
    length = tour_length(order, dist)
    # arrival time at each stop -> check deadlines
    arrival, clock = {}, 0.0
    for a, b in zip(order, order[1:]):
        clock += dist[a][b] / SPEED_KMH
        arrival.setdefault(b, clock)
    late = [p for p in chosen if arrival.get(p.destination, 0) > p.deadline]
    return dict(ordered=ordered, value=best, chosen=chosen, dp=dp, stops=stops,
                order=order, length=length, route=expand_route(order, prev),
                arrival=arrival, late=late, times=t, dist=dist)


def plan_all_trips(parcels, graph, capacity, depot=0):
    """Repeat trips until every parcel is loaded (parcels heavier than the
    van are reported as undeliverable)."""
    left = [p for p in parcels if p.weight <= capacity]
    skipped = [p for p in parcels if p.weight > capacity]
    trips = []
    while left:
        r = plan_trip(left, graph, capacity, depot)
        if not r["chosen"]:
            break
        trips.append(r)
        ids = {p.id for p in r["chosen"]}
        left = [p for p in left if p.id not in ids]
    return trips, skipped
