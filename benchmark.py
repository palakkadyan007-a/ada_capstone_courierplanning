"""Phase 4 - runtime tests on growing input sizes + runtime chart."""
import time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from datagen import make_parcels
from graph import make_graph
from planner import plan_trip
from sorting import merge_sort, quick_sort, insertion_sort

SIZES = [(20, 15), (100, 50), (500, 200), (1000, 400), (2000, 800), (4000, 1500)]
CAPACITY = 100


def timeit(f, *a):
    s = time.perf_counter(); f(*a); return time.perf_counter() - s


def main():
    rows = []
    for n, v in SIZES:
        g = make_graph(v, seed=1); ps = make_parcels(n, v, seed=2)
        r = plan_trip(ps, g, CAPACITY)
        t = r["times"]
        sorts = {name: timeit(f, ps) for name, f in
                 [("merge", merge_sort), ("quick", quick_sort), ("insertion", insertion_sort)]}
        rows.append((n, v, len(r["stops"]), t, sorts, r["length"]))
    print(f"{'parcels':>7} {'nodes':>6} {'stops':>6} | {'sort':>9} {'knapsack':>9} {'dijkstra':>9} {'tsp_nn':>9} | route km")
    for n, v, k, t, _, L in rows:
        print(f"{n:>7} {v:>6} {k:>6} | {t['sort']*1e3:>7.2f}ms {t['knapsack']*1e3:>7.2f}ms "
              f"{t['dijkstra']*1e3:>7.2f}ms {t['tsp_nn']*1e3:>7.2f}ms | {L}")
    print("\nSorting comparison (ms):")
    print(f"{'parcels':>7} {'merge':>9} {'quick':>9} {'insertion':>10}")
    for n, _, _, _, s, _ in rows:
        print(f"{n:>7} {s['merge']*1e3:>9.2f} {s['quick']*1e3:>9.2f} {s['insertion']*1e3:>10.2f}")

    ns = [r[0] for r in rows]
    fig, ax = plt.subplots(1, 2, figsize=(11, 4), dpi=130)
    for key in ["sort", "knapsack", "dijkstra", "tsp_nn"]:
        ax[0].plot(ns, [r[3][key] * 1e3 for r in rows], marker="o", label=key)
    ax[0].set_title("Runtime of major steps"); ax[0].set_xlabel("Number of parcels")
    ax[0].set_ylabel("ms (log scale)"); ax[0].set_yscale("log"); ax[0].legend(); ax[0].grid(alpha=.3)
    for key in ["merge", "quick", "insertion"]:
        ax[1].plot(ns, [r[4][key] * 1e3 for r in rows], marker="o", label=key)
    ax[1].set_title("Sorting algorithms compared"); ax[1].set_xlabel("Number of parcels")
    ax[1].set_ylabel("ms (log scale)"); ax[1].set_yscale("log"); ax[1].legend(); ax[1].grid(alpha=.3)
    plt.tight_layout(); plt.savefig("runtime_chart.png")
    print("\nSaved runtime_chart.png")


if __name__ == "__main__":
    main()
