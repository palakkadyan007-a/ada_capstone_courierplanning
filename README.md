**Name:** Palak Kadyan
**Roll Number:** 2501060078
**Course:** BCA AI and DS Sem-3

# Smart Courier Planner (Capstone Prototype)

Given a list of parcels and a road network, the system decides **which parcels to load**, **in what order to drive**, and **how long the route is**.

```
python main.py                                  # demo with full output trace
python benchmark.py                             # runtime tests + runtime_chart.png
python -m unittest discover -s tests -v         # correctness tests
```
Only Python 3 is needed (matplotlib is used just for the chart in `benchmark.py`).

---
## Phase 1 - Design

**Problem.** One van (capacity `W` kg) starts at a depot (node 0). Many parcels wait, each with a weight, priority, deadline and destination. For each trip: (1) pick the parcels that give the most benefit without overloading the van, (2) find the shortest roads to the customers, (3) order the stops into a short round trip, (4) repeat for remaining parcels.

**Data design**

| Item | Format |
|---|---|
| Parcel | `Parcel(id, weight kg, priority 1-5, deadline hours, destination node)` |
| Parcel value | `10*priority + (24 - deadline)` (min 1): urgent, high-priority parcels are worth more |
| Graph | Undirected weighted adjacency list `{node: [(neighbour, km), ...]}`, node 0 = depot |
| Van | Capacity in kg, speed 30 km/h (for ETA / deadline check) |

**Pipeline**

```
parcels --> [Merge sort] --> [0/1 Knapsack DP] --> chosen parcels --> destinations
                                                                        |
        route + length  <-- [Nearest-neighbour TSP] <-- [Dijkstra from each stop]
```

| Step | Algorithm | Why chosen | Complexity |
|---|---|---|---|
| Prioritise | Merge sort (key: deadline, then priority desc) | Stable, O(n log n) in every case; insertion sort is O(n^2) | O(n log n) |
| Load the van | 0/1 knapsack DP | Each parcel is taken whole or not at all; greedy is not optimal | O(n*W) |
| Distances | Dijkstra (min-heap) | Non-negative road lengths | O(k (V+E) log V) for k stops |
| Visit order | Nearest-neighbour TSP | TSP is NP-hard; NN is a fast approximation | O(k^2) |

Dijkstra gives a shortest-distance matrix between the depot and stops, and nearest-neighbour then orders the stops using that matrix. The road route is rebuilt from Dijkstra's predecessor maps.

## Phase 2 - Sorting and knapsack
`sorting.py`, `knapsack.py`. The demo (`output_demo.txt`) shows the sorted order, the DP row (best value for every capacity 0..40) and the loaded parcels. Sample result: capacity 40 kg, best value 351, parcels `[13, 12, 14, 11, 15, 8, 4, 10]`, exactly 40/40 kg. The DP table is backtracked to recover the chosen parcels. A value/weight greedy baseline is also included for comparison.

## Phase 3 - Graph and route
`graph.py`, `tsp.py`. Sample: stop order `[0, 4, 3, 10, 6, 7, 0]`, road route `[0, 4, 3, 2, 5, 10, 6, 10, 1, 7, 1, 0]`, total **100 km**. Brute force confirms the optimum is also 100 km (ratio 1.00) for this small case. The program also reports arrival times and flags parcels that miss deadlines (here parcel 13, deadline 1.5 h).

## Phase 4 - Performance (see `output_benchmark.txt`, `runtime_chart.png`)

| Parcels | Nodes | Stops | Sort | Knapsack | Dijkstra | NN-TSP |
|---|---|---|---|---|---|---|
| 20 | 0.04 ms | 0.51 ms | 0.15 ms | 0.01 ms |
| 500 | 1.05 ms | 16.61 ms | 18.64 ms | 0.34 ms |
| 2000 | 6.07 ms | 61.55 ms | 165.19 ms | 1.29 ms |
| 4000 | 19.16 ms | 119.15 ms | 287.95 ms | 1.39 ms |

Findings
* At 4000 parcels, Merge Sort took 13.41 ms, while Insertion Sort took 776.38 ms, showing that Merge Sort is much more efficient for larger inputs in this benchmark.
* Knapsack (linear in n) and repeated Dijkstra (stops x graph size) dominate runtime; sorting and TSP are negligible. NN-TSP stays under 1 ms because the number of stops is small.
* Correctness tests: sorts equal Python's `sorted`; knapsack equals brute force on 5 random sets; Dijkstra equals Floyd-Warshall from every source; NN gives a valid tour never shorter than the brute-force optimum.

**Note:** Benchmark execution times may vary depending on the system configuration, processor, memory and background processes. The results shown were obtained on my system.

Optimisation ideas
* Knapsack: keep only one DP row (O(W) memory) plus a "taken" bit table, or restrict to the first K parcels by deadline.
* Dijkstra: run it only from stops, stop early once all stops are settled, or use A* / contraction hierarchies on real maps.
* TSP: add a 2-opt improvement pass after nearest neighbour, or use Christofides (1.5x guarantee) when distances satisfy the triangle inequality (shortest-path distances do).
* Deadlines: NN ignores deadlines (parcel 13 is late in the demo). A deadline-aware insertion heuristic or adding a lateness penalty to the knapsack value would fix this.
* Multi-van planning, time windows and traffic-dependent edge weights are natural extensions.

## Files
`models.py` data classes | `sorting.py` | `knapsack.py` | `graph.py` | `tsp.py` | `planner.py` pipeline | `datagen.py` | `main.py` demo | `benchmark.py` | `tests/test_all.py` | `output_*.txt` and `runtime_chart.png` evidence.

## Limitations
Graph and parcels are randomly generated (seeded, reproducible). Runtimes are from one machine and one run, so treat them as trends, not exact numbers.
