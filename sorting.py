"""Phase 2 - sorting. Merge sort is the main algorithm (stable, O(n log n)
in best/avg/worst case). Quick sort and insertion sort are included only so
the benchmark can compare them."""


def parcel_key(p):
    """Earliest deadline first; ties -> higher priority first; then id."""
    return (p.deadline, -p.priority, p.id)


def merge_sort(items, key=parcel_key):
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):      # <= keeps the sort stable
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    out.extend(left[i:]); out.extend(right[j:])
    return out


def insertion_sort(items, key=parcel_key):
    a = list(items)
    for i in range(1, len(a)):
        cur, j = a[i], i - 1
        while j >= 0 and key(a[j]) > key(cur):
            a[j + 1] = a[j]; j -= 1
        a[j + 1] = cur
    return a


def quick_sort(items, key=parcel_key):
    a = list(items)
    if len(a) <= 1:
        return a
    pivot = key(a[len(a) // 2])
    return (quick_sort([x for x in a if key(x) < pivot], key)
            + [x for x in a if key(x) == pivot]
            + quick_sort([x for x in a if key(x) > pivot], key))
