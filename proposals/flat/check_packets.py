"""Exact finite checks of packets.md and the measured-exit inequality."""

from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial


def mask(matching):
    k = len(matching)
    return sum(1 << (k * j + i) for j, i in enumerate(matching))


def connected(graph, k):
    """Follow incidence paths from reader zero."""
    rows = 1
    columns = [(graph >> (k * j)) & ((1 << k) - 1) for j in range(k)]
    for _ in range(k):
        for col in columns:
            if rows & col:
                rows |= col
    return rows == (1 << k) - 1


def check_certificates(k):
    """A necessary condition for survival, for every base matching difference."""
    orders = list(permutations(range(k)))
    matchings = {mask(order): order for order in orders}
    graphs = {0}
    for edges in matchings:
        graphs.update([graph | edges for graph in graphs])
    signals = [z for z in product(range(3), repeat=k) if min(z) == 0 < max(z)]
    graphs_checked = marked = 0
    differences = set()
    for graph in graphs:
        if graph.bit_count() > 3 * k - 2 or not connected(graph, k):
            continue
        contained = [m for edges, m in matchings.items() if not edges & ~graph]
        graphs_checked += 1
        marked += len(contained)
        for z in signals:
            # All edge incidences occur among the contained matchings.
            by_label = [set(m[j] for m in contained) for j in range(k)]
            j = max(range(k), key=lambda a: max(z[i] for i in by_label[a])
                    - min(z[i] for i in by_label[a]))
            p = max(contained, key=lambda m: z[m[j]])
            q = min(contained, key=lambda m: z[m[j]])
            d = tuple(z[x] - z[y] for x, y in zip(p, q))
            assert sum(d) == 0 and (k - 1) * d[j] >= max(z)
            differences.add(d)
    # The offset a(P) - a(Q) can be arbitrary. Compute the largest number
    # of permutations in any admissible weight window. Units are 1/k^2.
    # The window has width < 2*range(z)/k^2 <= 4/k^2 <= 1 in these units.
    for d in differences:
        weights = Counter(sum((2 * s + 1 - k) * x for s, x in zip(order, d))
                          for order in orders)
        assert max(weights.values()) * (1 + (k + 1) // 2) <= factorial(k)
    assert graphs_checked and differences
    print(f"k={k}: {graphs_checked} certificate graphs, {marked} marked, "
          f"{len(differences)} distinct comparison vectors")


def check_host_cuts():
    """Read the proposed cuts in units of a whole host."""
    for k in range(2, 33):
        t = [F(2 * s - k - 1, k * k) for s in range(1, k + 1)]
        for sign in (1, -1):
            rates = [F(1, k) + sign * step for step in t]
            assert min(rates) > 0 and sum(rates) == 1
        supplements = [1 - F(1, k)] * (k - 1) + [(k - 1) * F(1, k)]
        for x in (0, F(1, k ** 19), F(1, 10 ** 80)):
            packets = [(F(1, k) + step) * (F(1, 2) + x)
                       + (F(1, k) - step) * (F(1, 2) - x) for step in t]
            assert sum(packets) == 1
            assert all(fixed + packet == 1 + 2 * step * x
                       for fixed in supplements for packet, step in zip(packets, t))
    print("Host cuts and supplements for sizes 2 through 32")


def check_split():
    """Two linked blocks. Rows 5,6,7 are high. Try three restriction histories."""
    k = 8
    orders = list(permutations(range(k)))
    core, low, high = {0, 1}, {2, 3, 4}, {5, 6, 7}
    block = low | high
    checks = 0
    for restricted in (block, low, high):
        readers = [core, block, block, block, block, restricted, {0, 2}, {3, 1}]
        valid = [m for m in orders if all(i in col for i, col in zip(m, readers))]
        assert all(set(m[j] for m in valid) == col for j, col in enumerate(readers))
        assert connected(sum(1 << (k*j+i) for j, col in enumerate(readers) for i in col), k)
        mixed = [j for j, col in enumerate(readers) if col & low and col & high]
        r = len(high) - sum(col == high for col in readers)
        assert 0 < r < len(mixed)
        # Only the set of labels assigned to high readers affects weight.
        groups = {}
        for m in valid:
            key = tuple(j for j, i in enumerate(m) if i in high)
            groups[key] = groups.get(key, 0) | mask(m)
        for graph in groups.values():
            assert not connected(graph, k)
        for order in orders:
            winners = set(sorted(mixed, key=order.__getitem__)[-r:])
            # Strip common terms and scale increments by k^2/delta.
            weights = {key: sum(2 * (2 * order[j] + 1 - k) for j in key)
                       for key in groups}
            best = max(weights.values())
            optimal = [key for key, w in weights.items() if best == w]
            assert all(best - w >= 4 for w in weights.values() if w != best)
            assert len(optimal) == 1 and set(optimal[0]).intersection(mixed) == winners
            checks += 1
    print(f"Linked blocks: {checks} splits, including restricted labels")


def check_measured_exit():
    # Readings of U, X, S and the rest, in integer units of 1/12 of T.
    rows = [(F(u, 12), F(x, 12), F(s, 12), F(x - s, u))
            for u in range(1, 13) for x in range(13 - u) for s in range(13 - u - x)
            if abs(x - s) <= u]
    checks = 0
    for (p, x, s, z), (q, y, t, w) in product(rows, repeat=2):
        if p >= q and z != w:
            assert p * abs(z - w) <= abs(x - y) + abs(s - t) + abs(p - q)
            checks += 1
    print(f"Measured returns: {checks} pairs of normalized readings")


if __name__ == "__main__":
    for size in (2, 3, 4):
        check_certificates(size)
    check_host_cuts()
    check_split()
    check_measured_exit()
