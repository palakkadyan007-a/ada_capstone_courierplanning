"""Phase 2 - 0/1 knapsack by dynamic programming: choose the set of parcels
for ONE trip that maximises total value without exceeding van capacity."""


def knapsack(parcels, capacity):
    """Returns (best_value, chosen_parcels, dp_table).
    dp[i][w] = best value using the first i parcels with capacity w.
    Time O(n*W), space O(n*W)."""
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        p = parcels[i - 1]
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]                       # skip parcel
            if p.weight <= w:                             # or take it
                dp[i][w] = max(dp[i][w], dp[i - 1][w - p.weight] + p.value)
    # backtrack to recover which parcels were taken
    chosen, w = [], capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(parcels[i - 1])
            w -= parcels[i - 1].weight
    chosen.reverse()
    return dp[n][capacity], chosen, dp


def greedy_by_ratio(parcels, capacity):
    """Baseline for comparison only: value/weight greedy (not optimal)."""
    total, load, chosen = 0, 0, []
    for p in sorted(parcels, key=lambda p: p.value / p.weight, reverse=True):
        if load + p.weight <= capacity:
            chosen.append(p); load += p.weight; total += p.value
    return total, chosen
