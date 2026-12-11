"""Exact finite checks of the one-residue proposal in division.md.

Run with Python 3.10+ and assertions enabled. There are two active buyers.
The round examples compress equal-price cells with proportional values.
This tests the spending and grid invariants, not an RW implementation.
"""

from fractions import Fraction as F
from itertools import product
from math import ceil, floor


def price(good, u):
    return max(good[i] / u[i] for i in (0, 1))


def scale(good, fraction):
    return tuple(fraction * x for x in good)


def market(goods):
    """Maximize the utility product on the two-buyer efficient frontier.

    Give buyer 0 goods in decreasing first-to-second value ratio. In each
    interval the utility product is quadratic in the last fractional share.
    Verify optimality independently by checking the sum of support prices.
    """
    goods = sorted((g for g in goods if any(g)),
                   key=lambda g: F(g[0], sum(g)), reverse=True)
    a, b = F(0), sum(g[1] for g in goods)
    candidates = []
    for x, y in goods:
        if x and y:
            f = (x * b - y * a) / (2 * x * y)
            if 0 < f < 1:
                candidates.append((a + f * x, b - f * y))
        a, b = a + x, b - y
        candidates.append((a, b))
    u = max(candidates, key=lambda v: v[0] * v[1])
    assert min(u) > 0 and sum(price(g, u) for g in goods) == 2
    return u


def append_checks():
    """Every two-good seed with values in {0,1,2} and two positive buyers."""
    vectors = list(product(map(F, range(3)), repeat=2))
    count = steps = 0
    cap = F(1, 4)
    for seed in product(vectors, repeat=2):
        if not all(map(any, zip(*seed))):
            continue
        initial = market(seed)
        # Each seed vector represents eight equal proportional cells.
        assert max(price(g, initial) for g in seed) / 8 <= cap
        for tail in vectors:
            count += 1
            u, used = initial, F(0)
            while used < 1:
                previous = u
                remaining = 1 - used
                step = min([remaining] + [cap * u[i] / v
                                          for i, v in enumerate(tail) if v])
                new_price = price(scale(tail, step), u)
                assert 0 < step <= remaining and new_price <= cap
                assert step == remaining or new_price == cap
                used += step
                # Combining proportional cells here leaves equilibrium unchanged.
                u = market((*seed, scale(tail, used)))
                assert all(x >= y for x, y in zip(u, previous))
                assert price(scale(tail, step), u) <= cap
                # Equivalent to the log-objective increment without logarithms.
                assert u[0] * u[1] >= previous[0] * previous[1] * (1 + new_price)
                steps += 1
            assert u == market((*seed, tail))
    assert count == 576
    return count, steps


def correction(k, a, B, s, cap, q, d, r, goods):
    """Test the corrected support using both possible winning permutations."""
    gamma = a / (10**6 * k**10)
    phi = [x * x / (2 * s) for x in d]
    assert max(phi) < a / 1000
    budget = 5 * k * cap**2 / s + 2 * gamma * cap * k / a
    assert budget < a / 1000
    # Old table has identical rows (-q_0, -q_1), hence additive support q.
    # Stress both extremes of a rounding error on every capped grant.
    err = [gamma * cap if x > B else F(0) for x in r]
    for signs in product(*[(-1, 1) if x else (0,) for x in err]):
        grant = [1 - 4 * a + q[j] + d[j] + signs[j] * err[j] for j in (0, 1)]
        raw = [[r[i] * (goods[j][i] * grant[j] - q[j]) for j in (0, 1)]
               for i in (0, 1)]
        corrected = [[row[j] - phi[j] for j in (0, 1)] for row in raw]
        assert sum(max(row) - row[i] for i, row in enumerate(corrected)) <= budget
        # If buyer i gets label 0 we need p_0-p_1 >= row[1]-row[0].
        gaps = [row[1] - row[0] for row in corrected]
        i, h = sorted((0, 1), key=gaps.__getitem__)
        shift = max(gaps[i], min(F(0), gaps[h]))
        original = shift - phi[0] + phi[1]
        assert raw[i][0] + original >= raw[i][1]
        assert raw[h][1] >= raw[h][0] + original
        assert abs(original) < a / 20


def check_round(B, a, cells, q, goods):
    """One round on two stacks, each with 'cells' equal-price whole cells."""
    k = B**4
    s, cap = a / (10**4 * B**2), a / (10**6 * B**3)
    D = s * B + 3 * cap
    assert F(1, cells) <= cap and D < a / 1000
    assert min(q) == 0 and max(q) <= a / 20
    assert market(goods) == (1, 1)
    t = [1 - 4 * a + z for z in q]
    kept = [F(ceil((x + D) * cells), cells) for x in t]
    assert all(a <= 1 - x <= 6 * a for x in kept)
    old_u = (F(0), F(0))
    cache = {}
    seen_low = set()
    transitions = repeats = updates = 0
    while True:
        # Every released portion in a stack is proportional to the same
        # vector. The append checks test cap enforcement separately.
        u = market([scale(g, 1 - x) for g, x in zip(goods, kept)])
        assert all(x >= y for x, y in zip(u, old_u))
        old_u = u
        r = [1 / x for x in u]
        assert a * sum(r) <= 2
        target = []
        for i in (0, 1):
            if r[i] > B:
                assert i not in seen_low
                end = t[i] + D
                position = end * cells
                if position.denominator != 1:
                    if i in cache:
                        assert cache[i] == position
                        repeats += 1
                    else:
                        cache[i] = position
            else:
                end = F(floor((t[i] + s * r[i]) * cells), cells)
                if i in cache and i not in seen_low:
                    assert end * cells < floor(cache[i])
                    transitions += 1
                seen_low.add(i)
            assert 0 <= end <= kept[i] and 1 - end <= 6 * a
            target.append(end)
        if target == kept:
            break
        kept = target
        updates += 1
        # Strict retreats cross whole cells except the first split per buyer.
        assert updates <= 2 * cells + 2
    d = [end - start for end, start in zip(kept, t)]
    assert all((x == D) if y > B else (-cap <= x - s * y <= 0)
               for x, y in zip(d, r))
    correction(k, a, B, s, cap, q, d, r, goods)
    return updates, len(cache), transitions, repeats


def round_checks():
    # One parameter choice exactly as in the manuscript, with k=2**100.
    B = 2**25
    a = F(1, 2 * 10**5)
    n = 2 * 10**11 * B**3
    cases = [(B, a, n, (F(0), z)) for z in (F(0), a / 25)]
    # Stress instances vary the reserve rate to make a capped buyer cross
    # the cutoff. At this scale the asymptotic contraction is not assumed.
    # t+D = 1 - 1/B - offset/n for a column with q=0.
    B = 16
    n = 10**12 + 15
    examples = {}
    for offset in (F(-1, 2), F(0), F(-15, 16), F(1, 4), F(3, 4), F(2), F(16)):
        a = (F(1, B) + offset / n) / (4 - F(1, 10**4 * B) - F(3, 10**6 * B**3))
        for z in (F(0), F(1, 2 * n), F(1, n), a / 25):
            cases.append((B, a, n, (F(0), z)))
            if not z:
                examples[offset] = cases[-1]
    # In two exclusive stacks the -15/16 offset puts the capped
    # target exactly at a cell end, requiring no new fractional mark.
    exclusive = ((F(1), F(0)), (F(0), F(1)))
    assert check_round(*examples[F(-15, 16)], exclusive) == (0, 0, 0, 0)
    # Zero offset reaches r=B exactly after a split, then goes low.
    assert check_round(*examples[0], exclusive)[2] == 2
    results = []
    for case in cases:
        for x, y in product((F(0), F(1, 2), F(1)), repeat=2):
            results.append(check_round(*case, ((F(1), x), (y, F(1)))))
    updates, splits, switches, repeats = map(sum, zip(*results))
    assert max(r[0] for r in results) >= 2
    assert switches > 0 and splits > switches and repeats > 0
    return len(results), updates, splits, switches, repeats


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable the checks.")
    print("Two-buyer seed/append instances and steps", *append_checks())
    print("Rounds, updates, distinct splits, capped-to-uncapped changes, reuses",
          *round_checks())
