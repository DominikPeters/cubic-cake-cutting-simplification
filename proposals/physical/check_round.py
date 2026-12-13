"""Exact fixtures for round.md. The asymptotic matrix estimate is analytical."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random


# This small sign matrix permits explicit inverses after any permitted erasures.
# Only two auxiliary rows are used in the fixtures.
M = 128
COLS = list(product((-1, 1), repeat=2)) * (M // 4)
T = M // 32
DEPTH = 4
SIGMA = F(1, 2**DEPTH)


def lift(h, erased):
    assert len(erased) <= M // 16
    counts = Counter(c for i, c in enumerate(COLS) if i not in erased)
    assert len(counts) == 4
    x = [F(0) if i in erased else F(c[h], 4 * counts[c])
         for i, c in enumerate(COLS)]
    assert all(not x[i] for i in erased)
    assert max(map(abs, x)) <= F(64, M)
    for j in range(2):
        assert sum(c[j] * z for c, z in zip(COLS, x)) == int(j == h)
    return x


def private_endpoints(seed, h):
    """Follow one band's density exactly. Positions are grid indices in the cell."""
    rng = Random(seed)
    n = 2 ** (DEPTH + 1)
    rows = range(M)
    x, y = lift(h, set()), lift(1-h, set())
    # On the initial band the auxiliary densities are 2 and 0.
    initial = [1 + SIGMA * (x[i]-y[i]) for i in rows]
    densities = [[v] * n for v in initial]
    auxiliary = [2] * n
    endpoints = []
    a, z = 0, n

    def prefix(i, q):
        return sum(densities[i][:q])

    def interior(left, right):
        return [(i, q) for i, q, _ in endpoints if left < q < right]

    for depth in range(DEPTH):
        before = len(endpoints)
        while len(interior(a, z)) < T:
            row = rng.randrange(M)
            # Register either one endpoint or both ends of a single query.
            for q in rng.sample(range(a + 1, z), rng.choice((1, 2))):
                endpoints.append((row, q, prefix(row, q)))
        assert len(endpoints)-before >= (T if not depth else F(T-1, 2))
        used = interior(a, z)
        assert T <= len(used) <= T+1
        x = lift(h, {i for i, _ in used})
        mid = (a + z) // 2
        a, z = min(((a, mid), (mid, z)), key=lambda v: len(interior(*v)))
        assert len(interior(a, z)) <= F(T+1, 2)
        new = [2 ** (depth+2) if a <= t < z else 0 for t in range(n)]
        assert sum(new) == sum(auxiliary)
        for i in rows:
            for t in range(n):
                densities[i][t] += SIGMA * x[i] * (new[t] - auxiliary[t])
            assert sum(densities[i]) == n * initial[i]
            assert min(densities[i]) >= F(1, 2)
            assert max(densities[i]) <= F(3, 2)
        auxiliary = new
        for i, q, value in endpoints:
            assert prefix(i, q) == value
        for t in range(n):
            for j in range(2):
                result = sum(COLS[i][j]*(densities[i][t]-1) for i in rows)
                assert result == SIGMA * (int(h == j)*auxiliary[t]-1)
    return len(endpoints)


def terminal_subsets():
    """Check all subset tilts for small conditional mass vectors."""
    cases = 0
    for parts in product(range(6), repeat=4):
        if sum(parts) > 10:
            continue
        p = [F(a, 10) for a in parts]
        u = sum(p)
        loss = F(0)
        for bits in product((0, 1), repeat=4):
            b = sum(x*s for x, s in zip(p, bits))
            new = [x*(1+b-s) for x, s in zip(p, bits)]
            assert sum(new)+(1-u)*(1+b) == 1
            assert b-sum(x*s for x, s in zip(new, bits)) == b*(1-b)
            loss += b*(1-b)
            cases += 1
        assert loss / 16 == (2*u-u*u-sum(x*x for x in p))/4
        assert loss / 16 >= F(12, 100)*u
    assert F(12, 100) * F(144, 1000) > 2 * F(6, 1000)
    return cases


def corrupted_labels():
    """Start with equal labels in each band and perturb many cells together."""
    k = M + 1
    q = k // 2
    b = F(q, k)
    # Each band gives b to a fixed union Y before the terminal change.
    # Use different erased rows across all unfinished bands in the first block.
    changes = [F(0)] * M
    for t in range(3*q//4):
        erased = {(3*t+j) % M for j in range(T-1)}
        x = lift(0, erased)
        for i, w in enumerate(x):
            change = -SIGMA*w*b*(1-b)/q
            if i in erased:
                assert not change
            changes[i] += change
    assert sum(v*c[0] for v, c in zip(changes, COLS)) == -SIGMA*F(3, 4)*b*(1-b)
    assert sum(v*c[1] for v, c in zip(changes, COLS)) == 0
    eps = SIGMA / (1000*k*k)
    assert max(map(abs, changes)) > 2*k*eps
    # One-sided caps allow a single large negative error in a normalized row.
    errors = [eps]*(k-1) + [-(k-1)*eps]
    assert sum(errors) == 0 and sum(map(abs, errors)) <= 2*k*eps
    assert (1 + 2*M/SIGMA)*2*k*eps <= F(6, 1000)


def offer_combinations():
    """Each original sign column becomes a pair of nonnegative columns."""
    k = 8*M
    hcols = [tuple((1+s*y)//2 for y in col) for col in COLS for s in (1, -1)]
    assert all(0 <= x <= 1 for col in hcols for x in col)

    def check_coordinate(w, h):
        for j in range(2):
            assert sum(col[j]*z for col, z in zip(hcols, w)) == int(h == j)

    def nonnegative_lift(h, erased):
        x = lift(h, {i//2 for i in erased})
        w = [s*z for z in x for s in (1, -1)]
        check_coordinate(w, h)
        assert all(w[i] == 0 for i in erased)
        return w

    base = [nonnegative_lift(h, set()) for h in range(2)]
    target_sum = F(1, M)
    corrected = [[v + (target_sum-sum(pair))/2 for v, pair in zip(w, zip(*base))]
                 for w in base]
    gap = SIGMA/(2*M)
    for h in range(2):
        check_coordinate(corrected[h], h)
        nonnegative_lift(h, {0, 1, 7, 13, 33, 105, 144, 212})
        assert max(map(abs, corrected[h])) <= F(129, M)
    assert all(SIGMA*sum(pair)/2 == gap for pair in zip(*corrected))
    c = F(1, 48)
    low_margin = c*gap/k
    assert (M-SIGMA)*low_margin/SIGMA >= c/(4*k)
    center = F(1, 2)+gap/2
    for t in (-gap, 0, gap, 2*gap):
        advantage = (F(1, 2)+t-center)/k
        assert abs(advantage) >= gap/(2*k) > low_margin
        assert (advantage > 0) == (t >= gap)


if __name__ == "__main__":
    assert __debug__
    readings = sum(private_endpoints(seed, seed % 2) for seed in range(8))
    subsets = terminal_subsets()
    corrupted_labels()
    offer_combinations()
    print(f"Verified {readings} private endpoint readings over {8*DEPTH} shrinks, "
          f"{subsets} subset tilts, a simultaneous perturbation of 48 bands, "
          "and nonnegative offer combinations.")
