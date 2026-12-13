"""Exact local tests for signs.md. The asymptotic matrix proof is separate."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def solve(matrix, rhs):
    """Solve one nonsingular rational square system."""
    a = [list(map(F, row)) + [F(v)] for row, v in zip(matrix, rhs)]
    for j in range(len(a)):
        i = next(i for i in range(j, len(a)) if a[i][j])
        a[i], a[j] = a[j], a[i]
        a[j] = [z / a[j][j] for z in a[j]]
        for i in range(len(a)):
            if i != j:
                a[i] = [x - a[i][j] * y for x, y in zip(a[i], a[j])]
    return [row[-1] for row in a]


def test_erasure_and_price():
    # A full-spark toy matrix illustrates the identities. It is not a
    # substitute for the Gaussian conditioning estimates at large k.
    d, m = 2, 10
    mat = [[F(i + 1, m + 1) ** j for j in range(1, 3 * d + 1)] for i in range(m)]
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    ambient = [F(j, 101) for j in range(3 * d)]
    price = F(23, 101)
    n, r = 0, 0
    for count in range(1, d + 1):
        for e in combinations(range(m), count):
            for h in range(2 * d):
                y = solve([mat[i][2*d:2*d+count] for i in e], [-mat[i][h] for i in e])
                v = [F(j == h) for j in range(2*d)] + y + [F(0)] * (d-count)
                assert all(dot(mat[i], v) == 0 for i in e)
                # Move zero total inside a selected leaf. Old observations
                # survive for rows in e and outside both interior bins.
                left = [z + q/17 for z, q in zip(ambient, v)]
                right = [z - q/17 for z, q in zip(ambient, v)]
                for i, row in enumerate(mat):
                    assert dot(row, left) + dot(row, right) == 2 * dot(row, ambient)
                    if i in e:
                        assert dot(row, left) == dot(row, ambient)
                n += 1
    for audience in combinations(range(m), 3*d+1):
        observed = [dot(mat[i], ambient) + price for i in audience]
        explanation = solve([mat[i] + [1] for i in audience], observed)
        assert explanation == ambient + [price]
        r += 1
    return n, r


def test_variance():
    count = 0
    for a in range(41):
        for b in range(41 - a):
            p = [F(a,40), F(40-a-b,40), F(b,40)]
            z = [-1, 0, 1]
            mean = p[2] - p[0]
            var = p[0] + p[2] - mean**2
            s = int(p[2] > F(1,2)) - int(p[0] > F(1,2))
            assert abs(mean-s) <= 4 * var
            tilted = [p[i] * (1 + (mean-z[i])/2) for i in range(3)]
            assert sum(tilted) == 1 and min(tilted) >= 0
            assert tilted[2] - tilted[0] == mean - var/2
            count += 1
    return count


def test_leaves():
    rng = Random(4392)
    digits = 15
    for unit in (F(1), F(1193, 773)):
        # Store a root flag and signed dyadic terms, each scaled by unit.
        leaves = [(F(1), 1, [])]
        for n in range(1, 201):
            i = rng.randrange(len(leaves))
            mass, flag, terms = leaves.pop(i)
            t = F(rng.randint(1, 4096), 8192)
            v = t * mass / unit
            step = F(1)
            while step > v:
                step /= 2
            fresh = []
            for _ in range(digits):
                if step <= v:
                    fresh.append(step)
                    v -= step
                step /= 2
            y = unit * sum(fresh)
            assert (1-F(1, 10000))*t*mass <= y <= t*mass
            leaves.extend([(y, 0, fresh), (mass-y, flag, terms + [-z for z in fresh])])
            assert sum(f for _, f, _ in leaves) == 1
            assert sum(len(z) for _, _, z in leaves) <= 2 * digits * n
        assert sum(v for v, _, _ in leaves) == 1
        assert all(v == f + unit*sum(z) for v,f,z in leaves)
    return 400


def test_sparse():
    # Finite instance of the disjoint interval argument for sparse sums.
    terms = [F(h, 2**i) for h, i in product((-1, 1), range(9))] + [F(0)]
    sums = {x + y for x, y in product(terms, repeat=2)}
    unit, tolerance = F(1193,773), F(1, 100000)
    pairs = [(v, w) for v, w in product(sums, repeat=2) if w]
    assert all(abs(v - unit*w) > tolerance*abs(w) for v, w in pairs)
    return len(pairs)


if __name__ == "__main__":
    assert __debug__
    updates, recoveries = test_erasure_and_price()
    print(f"Checked {updates} erasure updates, {recoveries} free price recoveries, "
          f"{test_variance()} majority tilts, {test_leaves()} dyadic splits, "
          f"and {test_sparse()} sparse comparisons.")

