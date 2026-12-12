"""Finite checks for queries.md. Python 3.10+, no external packages.

The graph examples and the plateau examples exercise separate interfaces.
No claim of reachability from the first cake-cutting call is needed.
"""
from itertools import accumulate, product


def partitions(n, prefix=()):
    """Canonical lists with 0 public and positive integers private blocks."""
    if len(prefix) == n:
        yield prefix
        return
    for owner in range(max(prefix, default=0) + 2):
        yield from partitions(n, prefix + (owner,))


def nested(older, newer):
    image = {}
    for u, v in zip(older, newer):
        if u and (not v or image.setdefault(u, v) != v):
            return False
    return True


def ordered(labels, owner, last=None):
    """Sort only by the immediate parent, optionally ending at one label."""
    return sorted(labels, key=lambda i: (last is not None and owner[i] == owner[last],
                                         owner[i], i == last, i))


def runs(order, parent):
    return 0 if not order else 1 + sum(parent[i] != parent[j]
                                        for i, j in zip(order, order[1:]))


def order_checks(n):
    labels = list(range(n))
    classes = list(partitions(n))
    previous = {p: [q for q in classes if nested(q, p)] for p in classes}
    pairs = triples = 0
    for current in classes:
        for parent in previous[current]:
            pairs += 1
            private = sorted(set(current) - {0})
            pieces = [ordered([i for i in labels if current[i] == j], parent)
                      for j in private]
            total = sum(runs(piece, parent) for piece in pieces)
            assert total <= max(current) + max(parent)
            destination = next((i for i in labels if parent[i] != 0), None)
            direct = ordered(labels, parent, destination)
            if destination is not None:
                assert direct[-1] == destination
            assert runs(direct, parent) <= 1 + max(parent)
            # Unrecut grants public in the current trial stay public
            # farther out. Each quota run is absorbed or stays public.
            for older in previous[parent]:
                triples += 1
                for i in labels:
                    if not current[i]:
                        assert not parent[i] and not older[i]
                for segment in [direct, *pieces]:
                    for i, j in zip(segment, segment[1:]):
                        if parent[i] == parent[j]:
                            assert parent[i] or not (older[i] or older[j])
    return len(classes), pairs, triples


def interleaving():
    # Reduced instances check the edge pattern independently of asymptotic cutoffs.
    # Contract the diagonal matching. Off-diagonal arcs point to label owners.
    counts = []
    for k in (40, 80, 160, 320):
        starts = (0, k // 2)
        labels = list(range(k))
        edges, remove = set(), set()
        for base in starts:
            width = k // 2
            for j in range(width):
                col = j + base
                gap = 2 if j % 5 == 1 else 10
                for d in range(gap):
                    edges.add((base + (j - d) % width, col))
                if j % 5 == 1:
                    cross = (width - base, col)
                    edges.add(cross)
                    if j > 1:
                        remove.add(cross)
        assert len(remove) == k // 5 - 2
        survivor = edges - remove
        for reverse in (False, True):
            access = {0}
            adj = {i: [] for i in labels}
            for a, b in survivor:
                if reverse:
                    a, b = b, a
                adj[a].append(b)
            stack = [0]
            while stack:
                for j in adj[stack.pop()]:
                    if j not in access:
                        access.add(j)
                        stack.append(j)
            assert len(access) == k

        def owner(arcs):
            classes = [set() for _ in labels]
            for i, j in arcs:
                classes[j].add(1 + (2 * i) // k)
            return [next(iter(s)) if len(s) == 1 else 0 for s in classes]

        parent, fresh = owner(edges), owner(survivor)
        assert runs(ordered(labels, parent), parent) == 3
        count = runs(ordered(labels, fresh), parent)
        assert count == 2 * len(remove) + 3
        counts.append((k, count))

    # Exact large-scale parameter inequalities, without building the graph.
    for exponent in (240, 500, 1000):
        k = 10 * 2**exponent
        log = (2*k - 1).bit_length()
        depth = (log - 1).bit_length()
        factor = 1024**depth
        d = k // factor
        g = 700*d
        e = (4*k//5)*g + 3*(k//5)
        assert 4 < d < g < k//2 and d*d > 1000*k
        assert 500*k*k < e*factor <= 500*1024*k*k
        assert 4*g//5 >= 100*d
    return counts


def plateaus():
    # A logical run of five unit intervals. Enumerate every half-step
    # endpoint choice compatible with one mark for each integer amount.
    trials = 0
    for weights in product(range(3), repeat=5):
        raw = list(accumulate((x for x in weights for _ in range(2)), initial=0))
        w = raw[-1] // 2
        if not w:
            continue
        choices = [[0]] + [[s for s in range(1, 10) if raw[s] == 2*r]
                           for r in range(1, w)]
        assert all(choices)
        for marks in product(*choices):
            assert all(x < y for x, y in zip(marks, marks[1:]))
            # The second measure assigns unit mass to each interval.
            for i, j in product(range(w), repeat=2):
                extra = int(i > j)
                count = 3 + extra
                expected = 3*w + (j-i) % w
                assert 2*count*w + raw[marks[j]] - raw[marks[i]] == 2*expected < 8*w
                assert 0 <= extra*10 + marks[j] - marks[i] < 10
                trials += 1
    return trials


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    print("Five labels, partitions, adjacent and triple histories", *order_checks(5))
    print("Fresh sorting, size and old block runs", interleaving())
    print("Plateau and wrap checks", plateaus())
