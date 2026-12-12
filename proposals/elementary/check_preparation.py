"""Exact finite checks of the peeling proof and batch estimates."""
from fractions import Fraction as Q
from math import isqrt
from random import Random


def dependence(points):
    """One linear dependence on four columns (1,x,y), any rank."""
    rows = [[Q(1)]*4]+[list(map(Q, coord)) for coord in zip(*points)]
    pivots = []
    for c in range(4):
        r = len(pivots)
        lead = next((t for t in range(r, 3) if rows[t][c]), None)
        if lead is None:
            continue
        rows[lead], rows[r] = rows[r], rows[lead]
        rows[r] = [v/rows[r][c] for v in rows[r]]
        for j in range(3):
            if j != r:
                rows[j] = [u-rows[j][c]*v for u, v in zip(rows[j], rows[r])]
        pivots.append(c)
    free = next(c for c in range(4) if c not in pivots)
    d = [Q(0)]*4
    d[free] = Q(1)
    for r, c in enumerate(pivots):
        d[c] = -rows[r][free]
    assert sum(d) == 0 and min(d) < 0 < max(d)
    return d


def reorder(points):
    n = len(points)
    if n < 2:
        return list(range(n))
    w = {i: Q(n-2, n) for i in range(n)}
    removed = []
    for m in range(n, 2, -1):
        for i in w:
            w[i] *= Q(m-3, m-2)
        while True:
            active = [i for i in w if 0 < w[i] < 1][:4]
            if len(active) < 4:
                break
            direction = dependence([points[i] for i in active])
            step = min(((1-w[i]) if d > 0 else -w[i])/d
                       for i, d in zip(active, direction) if d)
            for i, d in zip(active, direction):
                w[i] += step*d
        assert min(w.values()) == 0 and max(w.values()) <= 1
        assert sum(w.values()) == m-3
        assert all(sum(points[i][c]*w[i] for i in w) == 0 for c in range(2))
        drop = next(i for i in w if w[i] == 0)
        removed.append(drop)
        del w[drop]
    return list(w)+removed[::-1]


def verify_ordering():
    rng = Random(749)
    total = 0
    # Unit size here corresponds to 1/N. Independently permuting the same
    # masses makes the total readings equal. Include ranks zero and one.
    for n in range(1, 21):
        for mode in range(6):
            mu = [Q(rng.randrange(9), 8) for _ in range(n)]
            a, b = mu[:], mu[:]
            if mode >= 1:
                rng.shuffle(a)
            if mode >= 2:
                rng.shuffle(b)
            if mode == 2:
                b = a[:]
            points = [(x-u, y-u) for u, x, y in zip(mu, a, b)]
            order = reorder(points)
            assert sorted(order) == list(range(n))
            for c in range(2):
                running = Q(0)
                for i in order:
                    # Even if the two masses are disjoint inside the cell,
                    # their early and late placements bound every subcut.
                    assert -3 <= running-mu[i] <= running+(a, b)[c][i] <= 3
                    running += points[i][c]
                    assert abs(running) <= 2
                assert running == 0
            total += 1
    return total


def verify_constants():
    sizes = [*range(3, 5001), *(10**j+u for j in range(4, 25) for u in (-1, 0, 1))]
    for k in sizes:
        s = 1+isqrt(k-1)
        n = k//s
        h0, extra = divmod(k, n)
        assert (n-extra)*h0+extra*(h0+1) == k
        for h in {h0, h0+bool(extra)}:
            assert s <= h <= 2*s and s*h >= k
            mass, err = Q(h, 2*k), Q(6, 2048*s)
            assert err/mass <= Q(12, 2048) < 1
            assert err/h+(mass+err)*Q(6, 2048*h) < Q(1, 192*k)
        assert Q(6, 2048*k) < Q(1, 192*k)
    return len(sizes)


if __name__ == "__main__":
    print("Peeling passed", verify_ordering(), "families and", verify_constants(), "batch sizes")
