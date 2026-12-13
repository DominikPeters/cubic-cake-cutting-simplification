"""Exact checks for the random pairing and table test in variance.md."""

from fractions import Fraction as F
from itertools import combinations, permutations
from math import factorial
from random import Random


def variance(values):
    k = len(values)
    return F(sum(v*v for v in values), k) - F(sum(values), k)**2


def contrast(table, i, j):
    return [a-b for a, b in zip(table[i], table[j])]


def signs(k):
    return [[(-1)**((i & s).bit_count()) for s in range(k)] for i in range(k)]


def check(table, matchings):
    k = len(table)
    ids = range(k)
    pairs = list(combinations(ids, 2))
    delta = max(max(row) - min(row) for row in table)
    threshold = F(delta**2, 4)
    assert delta
    # Use only the union of the supplied matchings as the open graph.
    # Other matchings within this graph could only increase visibility.
    visible = set()
    counted = 0
    for j in ids:
        holders = {p[j] for p in matchings}
        assert len(holders) >= 2
        if min(variance(contrast(table, a, b)) for a, b in combinations(holders, 2)) >= threshold:
            counted += 1
    for p, q in combinations(matchings, 2):
        x = [contrast(table, p[j], q[j]) for j in ids]
        squares = [0] * k
        for s, u in pairs:
            d = [row[s]-row[u] for row in x]
            assert sum(d) == 0 and max(map(abs, d)) <= 2*delta
            for j, h in pairs:
                y = (d[j]-d[h])**2
                squares[j] += y
                squares[h] += y
                if y >= threshold:
                    visible.add((j, h, s, u))
        for j in ids:
            mean = F(squares[j], (k-1)*len(pairs))
            assert mean >= F(2*k, k-1)*variance(x[j])

    p = F(len(visible), len(pairs)**2)
    assert p >= F(counted, 64*k)
    # Count outcomes at two distinct pair positions without replacement.
    joint = sum(j2 not in (j, h) and h2 not in (j, h)
                and s2 not in (s, u) and u2 not in (s, u)
                for j, h, s, u in visible for j2, h2, s2, u2 in visible)
    remaining = (k-2)*(k-3)//2
    prob = F(joint, len(pairs)**2 * remaining**2)
    assert prob <= p**2 * F(len(pairs), remaining)**2
    if k <= 5:
        # Independently enumerate all ordered label and piece permutations.
        first = second = 0
        orders = [[tuple(sorted(seq[j:j+2])) for j in range(0, k-1, 2)]
                  for seq in permutations(ids)]
        for a in orders:
            for b in orders:
                n = sum(x+y in visible for x, y in zip(a, b))
                first += n
                second += n*(n-1)
        m = k//2
        assert F(first, factorial(k)**2) == m*p
        assert F(second, factorial(k)**2) == m*(m-1)*prob
    return counted


if __name__ == "__main__":
    rng = Random(103)
    cases = mixed = 0
    for k in range(4, 9):
        ids = list(range(k))
        for _ in range(12):
            rng.shuffle(ids)
            matchings = [ids.copy(), ids[1:]+ids[:1], rng.sample(ids, k)]
            table = [[rng.randrange(3) for s in ids] for i in ids]
            count = check(table, matchings)
            mixed += 0 < count < k
            cases += 1
        if k in (4, 8):
            assert check(signs(k), matchings) == k
    assert mixed
    print(f"Visibility and pair counts on {cases} tables, {mixed} with partial coverage")
    for k in (4, 8, 16, 32, 64):
        table = signs(k)
        for i, j in combinations(range(k), 2):
            assert variance(contrast(table, i, j)) == (1 if i == 0 else 2)
    print("Binary sign tables through size 64")
