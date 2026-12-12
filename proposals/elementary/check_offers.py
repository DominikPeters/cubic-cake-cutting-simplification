"""Physical checks of offers.md using exact measures on a finite interval grid.

Test all Ben maximizers. Use a brute-force initial ordinary matching. The small
input sizes here are for verification only, not limits on the proof.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations
from random import Random

from check_favorites import Cake, settle

L = 256  # units per 1/(12k) in all three measures


def paths(holder, gains, k):
    """Keep the shortest path among those achieving the best gain."""
    best = {j: (Q(0), (j,)) for j in range(k) if j not in holder}
    for _ in range(k-2):
        new = best.copy()
        for j in holder:
            options = [(gains[j, w]+d, (j,)+path)
                       for w, (d, path) in best.items() if w != j]
            new[j] = max(options, key=lambda x: (x[0], -len(x[1])))
        best = new
    assert len(best) == k and all(d <= 0 for d, _ in best.values())
    for j, (d, path) in best.items():
        assert len(set(path)) == len(path) and path[0] == j
        assert path[-1] not in holder
        if j in holder:
            assert d == max(gains[j, w]+best[w][0] for w in range(k) if w != j)
    return best


def test(table, lists, late, counts):
    k = len(table)
    labels = range(k)
    assert all(max(x for x in row if x is not None) == 0 for row in table)
    assert -sum(row[i] for i, row in enumerate(table)) <= L//4
    G = [[max(x, -L) if x is not None else -L for x in row] for row in table]
    q, ends = [], []
    for j, cake in enumerate(lists):
        assert cake.pref[-1][:3] == [6*L]*3
        # Linear interpolation extends the bound to the entire interval.
        for u, a, b, _, _ in cake.pref:
            assert max(abs(u-a), abs(u-b)) <= L//16
        end = cake.cut(1, cake.whole, 3*L-G[0][j], late[1], counts)
        ends.append(end)
        q.append(cake.value_at(0, end))
    sites = max(permutations(labels, k-2),
                key=lambda slots: sum(G[i][j]+q[j] for i, j in enumerate(slots, 2)))
    holder = {j: i for i, j in enumerate(sites, 2)}
    free = set(labels) - set(sites)
    counts["temporary missing"] += any(table[i][j] is None for j, i in holder.items())
    gains = {(j, w): G[i][w]+q[w]-G[i][j]-q[j]
             for j, i in holder.items() for w in labels if w != j}
    best = paths(holder, gains, k)
    p = [q[j]+best[j][0] for j in labels]
    suffixes = []
    for j, cake in enumerate(lists):
        assert 0 < p[j] <= q[j]
        if p[j] < q[j]:
            ends[j] = cake.cut(0, (Q(0), ends[j]), p[j], late[0], counts)
            counts["shortening"] += 1
        else:
            early = cake.cut(0, (Q(0), ends[j]), p[j], False, counts)
            if cake.value_at(1, early) < cake.value_at(1, ends[j]):
                counts["keep Alice endpoint"] += 1
        assert cake.value_at(0, ends[j]) == p[j]
        assert cake.value_at(1, ends[j])+G[0][j] <= 3*L
        if j in free:
            assert cake.value_at(1, ends[j])+G[0][j] == 3*L
        # Concatenate the complete physical complement, including null cells.
        point = ends[j]
        for c in range(int(point), len(cake.rows)):
            suffixes.append(tuple((c+1-point)*x for x in cake.rows[c]))
            point = Q(c+1)
    # The half reserved at preparation has the same total for every reader.
    suffixes.extend([(0, 3*k*L, 3*k*L, 0, 0), (6*k*L, 3*k*L, 3*k*L, 0, 0)])
    rest = Cake(suffixes)
    grants = settle(rest, k, late, Counter())
    values = [[lists[j].value_at(r, ends[j]) for j in labels] for r in range(3)]
    def inc(r, owner):
        return sum(rest.value(r, part[owner]) for part in grants)
    added = [[inc(r, owner) for owner in labels] for r in range(3)]
    for r in range(3):
        assert sum(values[r])+sum(added[r]) == k*12*L
    scores = [G[1][j]+values[2][j] for j in labels]
    for ben, score in enumerate(scores):
        if score != max(scores):
            continue
        path = best[ben][1]
        M = [next(iter(free-{path[-1]})), ben, *sites]
        for j, w in zip(path, path[1:]):
            i = holder[j]
            assert G[i][j]+p[j] == G[i][w]+p[w]
            M[i] = w
        assert sorted(M) == list(labels)
        assert sum(G[i][j] for i, j in enumerate(M)) >= -L//2
        for i, j in enumerate(M):
            assert table[i][j] is not None and table[i][j] > -L
            r = i+1 if i < 2 else 0
            assert G[i][j]+values[r][j] == max(G[i][w]+values[r][w] for w in labels)
            for other, w in enumerate(M):
                if table[i][w] is not None:
                    assert (table[i][j]+values[r][j]+added[r][i] >=
                            table[i][w]+values[r][w]+added[r][other])
                    counts["final comparisons"] += 1
        counts["two or more moves"] += len(path) >= 3
        counts["final matchings"] += 1
    counts["instances"] += 1


def make_list(rng):
    # Gaps make Alice and mu reach the same target at different ends.
    x, y = rng.choice((0, 4, 8, 16)), rng.choice((0, 4, 8, 16))
    z = rng.choice((0, 3, 5, 15))
    rows = [(3*L, 3*L-x, 3*L-y), (0, x, y), (z, 0, 0),
            (0, z, z), (L-z, L-z, L-z), (2*L, 2*L, 2*L)]
    return Cake([row+(0, 0) for row in rows])


def main():
    rng = Random(213021)
    counts = Counter()
    for trial in range(360):
        k = 3+trial % 5
        choices = (0, 0, -1, -6, -64, -235, -L, -10**30, None, None, None)
        table = [[rng.choice(choices) for j in range(k)] for i in range(k)]
        for i, row in enumerate(table):
            row[i] = -rng.randrange(1+64//k)
            row[rng.randrange(k)] = 0
        if trial % 15 == 1:
            table = [[0]*k for _ in range(k)]
        lists = [make_list(rng) for _ in range(k)]
        for late in ((True, False, False), (False, True, True)):
            test(table, lists, late, counts)
    for name in ("two or more moves", "temporary missing", "keep Alice endpoint",
                 "shortening", "early plateau", "late plateau"):
        assert counts[name], (name, counts)
    print("Physical offers passed", dict(sorted(counts.items())))


if __name__ == "__main__":
    main()
