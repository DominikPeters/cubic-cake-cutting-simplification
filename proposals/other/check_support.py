"""Small exact assignment graphs for support.md. No cake or oracle simulation."""
from collections import Counter
from itertools import permutations, product


def strong(edges, matching):
    """Strong connectivity on contracting the pairs of matching."""
    n = len(matching)
    adj = [{matching[i]} | {j for j in range(n) if (i, j) in edges}
           for i in range(n)]
    for t in range(n):
        for i in range(n):
            if matching[t] in adj[i]:
                adj[i].update(adj[t])
    return all(len(row) == n for row in adj)


def covered(edges, opts):
    """Independently check connectedness and membership of each edge."""
    assert opts
    vertices = {0}
    for _ in range(2 * len(opts[0])):
        for i, j in edges:
            if i in vertices or -1 - j in vertices:
                vertices.update([i, -1 - j])
    return (len(vertices) == 2 * len(opts[0])
            and set().union(*(set(enumerate(m)) for m in opts)) == edges)


def examine(a, opts, counts):
    n = len(opts[0])
    weight = {m: sum(a[i, j] for i, j in enumerate(m)) for m in opts}
    best = max(weight.values())
    m = max(opts, key=weight.get)
    loss = {e: min(best - w for q, w in weight.items() if q[e[0]] == e[1]) for e in a}
    p = [0] * n
    for _ in range(n - 1):
        last = p[:]
        for i, j in a:
            p[m[i]] = max(p[m[i]], last[j] + a[i, j] - a[i, m[i]])
    slack = {(i,j): a[i,m[i]] + p[m[i]] - a[i,j] - p[j] for i,j in a}
    assert all(0 <= s <= loss[e] for e, s in slack.items())
    assert all(sum(slack[i, j] for i, j in enumerate(q)) == best - w
               for q, w in weight.items())
    counts['tables'] += 1
    for h in (1, n, n + 1, 2*n):
        high = {e for e in a if loss[e] < h}
        raw = {e for e in a if n * slack[e] < h}
        kept = [q for q in opts if all((i,j) in raw for i,j in enumerate(q))]
        assert m in kept and all(best - weight[q] < h for q in kept)
        passed = strong(raw, m)
        assert passed == covered(raw, kept)
        counts['screens'] += 1
        counts['ties'] += int(any(n * s == h for s in slack.values()))
        if passed:
            assert raw <= high and strong(high, m)
            counts['covered'] += 1
            counts['strict'] += int(raw < high)
        elif raw - high:
            counts['uncovered high-loss survivors'] += 1


def run():
    counts = Counter()
    for n in (1, 2, 3):
        cells = list(product(range(n), repeat=2))
        matchings = list(permutations(range(n)))
        # All connected matching-covered graphs and all ternary edge tables.
        for mask in product((0, 1), repeat=n*n):
            e = [c for c, bit in zip(cells, mask) if bit]
            opts = [m for m in matchings if set(enumerate(m)) <= set(e)]
            if opts and covered(set(e), opts):
                for table in product((-1, 0, 1), repeat=len(e)):
                    examine(dict(zip(e, table)), opts, counts)
    assert all(counts[k] for k in ('strict', 'ties', 'uncovered high-loss survivors'))
    print(dict(counts))


if __name__ == '__main__':
    run()
