"""Rational checks for cost.md. No simulation of physical cuts."""

from fractions import Fraction as F
from random import Random
from math import log


def null_direction(columns):
    # Return a sparse dependence among constraint columns, or None.
    basis = {}
    for j, col in columns.items():
        work = {r: F(v) for r, v in col.items() if v}
        coeff = {j: F(1)}
        while work:
            pivot = min(work)
            if pivot not in basis:
                basis[pivot] = work, coeff
                break
            old, vec = basis[pivot]
            ratio = work[pivot] / old[pivot]
            for a, b in ((work, old), (coeff, vec)):
                for key, val in b.items():
                    a[key] = a.get(key, F(0)) - ratio * val
                    if not a[key]:
                        del a[key]
        else:
            return coeff


def step(x, direction):
    delta = min((1 - x[j]) / a if a > 0 else -x[j] / a
                for j, a in direction.items())
    assert delta > 0
    for j, a in direction.items():
        x[j] += delta * a
        assert 0 <= x[j] <= 1
    assert any(x[j].denominator == 1 for j in direction)


def balance(lists, weights, bound):
    """One choice per residual label and list, by vertices and recursive splits."""
    m, d = len(lists[0]), len(weights)
    units = [i for row in lists for i in row]
    if m == 1:
        return [units]
    h = m // 2
    x = {u: F(h, m) for u in units}
    while True:
        columns = {}
        for j, row in enumerate(lists):
            for u in row:
                if x[u].denominator > 1:
                    columns[u] = {j: 1}
                    columns[u].update({r + len(lists): w[u] for r, w in enumerate(weights)})
        vec = null_direction(columns)
        if vec is None:
            break
        step(x, vec)
    assert len(columns) <= 2*d
    left, right = [], []
    for row in lists:
        assert sum(x[u] for u in row) == h
        sorted_units = sorted(row, key=x.get, reverse=True)
        left.append(sorted_units[:h])
        right.append(sorted_units[h:])
    for w in weights:
        target = sum(w[t] for t in units) * F(h, m)
        assert sum(x[t] * w[t] for t in units) == target
        assert abs(sum(w[t] for row in left for t in row) - target) <= 2*d*bound
    return balance(left, weights, bound) + balance(right, weights, bound)


def check_balance(rng):
    calls = 0
    for m in range(2, 10):
        for q in (1, 2, 4):
            for d in (1, 2, 3):
                weights = [[rng.randint(-5, 5) for _ in range(m*q)] for _ in range(d)]
                groups = [list(range(i*m, (i+1)*m)) for i in range(q)]
                out = balance(groups, weights, 5)
                assert sorted(t for bundle in out for t in bundle) == list(range(m*q))
                for bundle in out:
                    assert [t//m for t in bundle] == list(range(q))
                    for w in weights:
                        assert abs(sum(w[t] for t in bundle)-F(sum(w), m)) <= 6*d*5
                calls += 1
    return calls


def check_drop(rng):
    count = moved = 0
    for k in (2, 3, 4, 5):
        for q in (1, 2, 4):
            for d in (1, 2):
                n = k*q
                weights = [[rng.randint(-3, 3) for t in range(n)] for _ in range(d)]
                items = [(t, j) for t in range(n) for j in range(k)]
                # A fractional transportation table with exact column sums.
                x = {a: F(1, 2*k) + F(int(a[0] % k == a[1]), 2) for a in items}
                start = dict(x)
                dropped = set()
                while True:
                    frac = [a for a in items if x[a].denominator > 1]
                    if not frac:
                        break
                    for j in range(k):
                        if j in dropped:
                            continue
                        for w in weights:
                            assert sum(w[t]*(x[t,j]-start[t,j]) for t in range(n)) == 0
                        if sum(v == j for _, v in frac) <= 2*d + 2:
                            dropped.add(j)
                    columns = {}
                    for t, j in frac:
                        c = {t: 1, n+j: 1}
                        if j not in dropped:
                            c.update({n+k+d*j+i: w[t] for i, w in enumerate(weights)})
                            moved += 1
                        columns[t, j] = c
                    vec = null_direction(columns)
                    assert vec
                    step(x, vec)
                for t in range(n):
                    assert sum(x[t,j] for j in range(k)) == 1
                for j in range(k):
                    assert sum(x[t,j] for t in range(n)) == q
                    w = [sum(row[t] for row in weights) for t in range(n)]
                    z = [v+F(rng.choice((-1, 1)), 32) for v in w]
                    err = abs(sum(z[t]*(x[t,j]-start[t,j]) for t in range(n)))
                    assert err <= (2*d+2)*(max(map(abs, z))+F(1, 32))+F(2*q, 32)
                count += 1
    assert moved
    return count, moved



def check_lists():
    for k in (8, 12, 16):
        q = (k-2) * (9000//(k-2) + 1)
        assert q >= max(2048*log(16*4), 48*2)
        assert q % 2 == 0
        # Paired deviations in common denominator 8kq. Every half has
        # a different value within each cluster row. Full units tie per list.
        denom = 8*k*q
        seen = set()
        for t in range(k*q):
            a = (-1)**(t//k)*denom
            left, right = a + (t+1), a - (t+1)
            assert left+right == 2*a
            seen.update((left, right))
        assert len(seen) == 2*k*q
        for eps in (F(1, 2), F(1, 10**50)):
            assert eps*q > eps*q/8
        # Two active recipients take (+,-),(-,+) every list. Cycling the
        # remaining units among all other recipients gives zero totals.
        pairs = [(1, -1), (-1, 1), (1, 1), (-1, -1)]*(k//4)
        assert sum(a*b for a, b in pairs) == 0
        for r in (0, 1):
            total = [0]*k
            for idx in range(q):
                off = idx % (k-2)
                row = pairs[:2] + pairs[2+off:] + pairs[2:2+off]
                for j, v in enumerate(row):
                    total[j] += v[r]
            assert total[r] == q and total[1-r] == -q and all(x == 0 for x in total[2:])
    return 3


def check_tree():
    count = 0
    for k in range(1, 120):
        for a in range(1, k+1):
            m = k-a
            children = [] if not m else [m]*(k//m) + [k % m]
            assert k**3 - sum(n**3 for n in children) >= k*k*a
            count += 1
    return count


if __name__ == "__main__":
    random = Random(1171)
    print("residual balancing", check_balance(random))
    print("dropping tables, constrained incidences", check_drop(random))
    print("large measured examples", check_lists())
    print("tree potentials", check_tree())
