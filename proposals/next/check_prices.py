"""Exact finite checks for prices.md, using integer units scaled by n!.
Examples concern table contracts. No numerical optimization package is needed.
"""
from itertools import combinations, permutations, product
from math import factorial
from random import Random


def fit(n, x):
    """Minimum kth slack via an integral search in scaled units on a square table."""
    scale = factorial(n)
    # A simple cycle has at most n reverse arcs. Its mean is integral at this scale.
    best = None
    for exc in combinations(x, min(n - 1, len(x))):
        arcs = [(n + j, i, scale * a, 0) for (i, j), a in x.items()]
        arcs.extend((i, n + j, -scale * a, 1) for (i, j), a in x.items() if (i, j) not in exc)

        def feasible(b):
            z = [0] * (2 * n)
            for _ in range(2 * n):
                changed = False
                for i, j, a, t in arcs:
                    v = z[i] + a + b * t
                    if v < z[j]:
                        z[j] = v
                        changed = True
                if not changed:
                    return z
            return None

        lo, hi = -1, scale * max(x.values(), default=0)
        while hi - lo > 1:
            mid = (hi + lo) // 2
            if feasible(mid) is None:
                lo = mid
            else:
                hi = mid
        if best is None or hi < best[0]:
            best = hi, feasible(hi), exc
        if hi == 0:
            break
    b, z, exc = best
    assert z is not None
    residual = {e: scale * a - (z[e[0]] - z[n + e[1]]) for e, a in x.items()}
    assert all(r >= 0 and (e in exc or r <= b) for e, r in residual.items())
    return b, z, exc


def test_prices():
    rng = Random(12334)
    count = positive = decoded = clipped = wraps = losses = checks = 0
    for n in (1, 2, 3, 4):
        size = factorial(n)
        off = [(i, j) for i in range(n) for j in range(n) if i != j]
        stream = product(range(3), repeat=len(off)) if n < 4 else (
            [rng.randrange(19) for _ in off] for _ in range(36))
        for values in stream:
            x = dict(zip(off, values))
            x.update({(i, i): 0 for i in range(n)})
            if count % 4 == 2:
                del x[off[0]]
            b, z, exc = fit(n, x)
            positive += b > 0
            count += 1
            for w in [1, 3, 8, 17, 37, 97]:
                marks = {a % w for a in z} | {x[e] * size % w for e in exc}
                assert len(marks) <= 2 * n + min(n - 1, len(x))
                for (i, j), raw in x.items():
                    a = raw * size
                    if a >= 4 * w:
                        clipped += 1
                        continue
                    y = a if (i, j) in exc else max(0, z[i] - z[n+j])
                    assert 0 <= y <= a <= y + b
                    start, end = (0, 0) if y == 0 else (
                        (0, a % w) if (i, j) in exc else (z[n+j] % w, z[i] % w))
                    assert {start, end} <= marks | {0}
                    q = y // w + int(start > end)
                    assert q <= 4 and q * w + end - start == y
                    wraps += start > end
                    # Every monotone prefix reading gives a nonnegative replay.
                    assert q * (w // 3) + end // 3 - start // 3 >= 0
                    decoded += 1
            # Independent actual assignment losses, private columns are shared.
            for _ in range(3):
                c = [rng.randint(-30, 30) for _ in range(n)]
                r = [rng.randint(-30, 30) for _ in range(n)]
                table = {e: size * (r[e[0]] + c[e[1]] - a) for e, a in x.items()}
                matchings = [set(enumerate(p)) for p in permutations(range(n))]
                feasible = [(m, sum(table[e] for e in m)) for m in matchings if m <= x.keys()]
                opt = max(v for m, v in feasible)
                if b:
                    assert sum(all(v <= opt - b for m, v in feasible if e in m) for e in x) >= n
                    losses += 1
                # Random additive lower bounds for comparison to the optimal kth residual.
                col = [rng.randint(-45, 45) for _ in range(n)]
                row = [min(size * x[i, j] + col[j] for j in range(n) if (i, j) in x)
                       for i in range(n)]
                slack = sorted((size*a - row[i] + col[j] for (i, j), a in x.items()), reverse=True)
                assert slack[n-1] >= b and min(slack) >= 0
                checks += 1
    assert positive and clipped and wraps
    print(f"Price fits {count}, positive {positive}, kth comparisons {checks}, loss checks {losses}")
    print(f"Unclipped decodings {decoded}, wrapped {wraps}, four-copy clips {clipped}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    test_prices()
