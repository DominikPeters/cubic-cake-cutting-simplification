"""Exact table checks for whole.md, independent of the physical cutting routine."""
from fractions import Fraction as F
from itertools import permutations
from math import lcm
from random import Random

rng = Random(13051)


def prices(table):
    """Complete maximum matching and subtractive support. Scale once for speed."""
    n = len(table)
    den = lcm(*(x.denominator for row in table for x in row))
    w = [[int(x * den) for x in row] for row in table]
    match = max(permutations(range(n)), key=lambda a: sum(w[i][j] for i, j in enumerate(a)))
    price = [0] * n
    for _ in range(n):
        for i, j in enumerate(match):
            for col in range(n):
                price[col] = max(price[col], price[j] + w[i][col] - w[i][j])
    assert min(price) == 0
    for i, j in enumerate(match):
        assert all(w[i][j] - price[j] >= w[i][l] - price[l] for l in range(n))
    return match, [F(x, den) for x in price]


def spread(v):
    return max(v) - min(v)


def midpoints(data):
    a = sorted(set(data))
    return [(l + h) / 2 for l, h in zip(a, a[1:])]


def run(p, t, fixture, frozen):
    k = p + frozen
    N, P = 1000*k, 1000*(k + 2)
    lam = F(1, P**11)
    gamma = lam**15 / P**3
    eta = gamma * lam**10
    delta, g, d, B = lam**5 * eta, lam**3 * eta, eta / P**9, gamma * lam**3
    r = t // 2
    listed = [F(1, 2) + (i - t//2)*d for i in range(t)]
    ordinary = [F(1, 2)] * (p-t)
    if fixture == 1:
        ordinary = [F(i % 2) for i in range(p-t)]
    if fixture == 2:
        listed = [F(i, t-1) for i in range(t)]
        ordinary = [F(rng.randrange(6), 5) for _ in range(p-t)]
    if fixture == 3:
        ordinary = [F(1)] * (p-t)
    if fixture == 4:
        listed = [F(1, 2) + (i-t//2)*B/(lam * (t-1)) for i in range(t)]
    if fixture == 5:
        listed = [F(0), F(1)]
        assert t == 2
        ordinary = [F(1)] * (p-2)
    q = listed + ordinary
    assert min(y-x for x, y in zip(listed, listed[1:])) >= d
    l, h = sorted(q)[r-1], sorted(q)[p-r]
    R = h-l
    assert R >= d
    s = min(F(1), B/(lam*R))
    err = [delta]*t + [eta]*(p-t)
    c = next(mid for mid in midpoints(q)+midpoints(listed)
             if all(sum(sign*lam*s*(z-mid) >= 16*(err[i]+g)
                        for i, z in enumerate(q)) >= r for sign in [-1, 1]))
    assert l <= c <= h and lam*s*R <= B
    assert (lam*d/2 > 16*(delta+g)) and B/(2*p) > 16*(eta+g)
    a = [1 + rng.choice([-1, 0, 1])*err[i]/(2*gamma) for i in range(p)]
    assert all(abs(gamma/a[i]-gamma) <= err[i] for i in range(p))

    def family(sign):
        table = [[a[i] * (lam*(1 + sign*s*(z-c)/4) + err[i]*rng.choice([-1, 0, 1]))
                  for _ in range(p)] for i, z in enumerate(q)]
        match, price = prices(table)
        assert spread(price) <= 4*eta
        return table, match, price

    families = [family(-1), family(1)]

    def net(f, i):
        values, match, price = families[f]
        return values[i][match[i]] - price[match[i]]

    diffs = [net(1, i) - net(0, i) for i in range(p)]
    gaps = sorted(set([-g, g]+[z for z in diffs if -g < z < g]))
    width, shift = max((y-x, (y+x)/2) for x, y in zip(gaps, gaps[1:]))
    assert width >= 2*g/(p+1)
    choices = [int(z > shift) for z in diffs]
    assert min(sum(choices), p-sum(choices)) >= r
    chosen = [(f, families[f][1][i]) for i, f in enumerate(choices)]
    remaining = [(1-f, families[1-f][1][i]) for i, f in enumerate(choices)]
    assert len(set(chosen + remaining)) == 2*p
    first_price = [families[f][2][j] + shift*f for f, j in chosen]
    first = [[families[f][0][i][j] for f, j in chosen] for i in range(p)]
    assert spread(first_price) <= 4*eta + g
    second = [[families[f][0][i][j] for f, j in remaining] for i in range(p)]
    match, h2 = prices(second)
    assert spread(h2) <= B + 8*eta
    # Realized scaled base can require a change of matching. Test its sign as well.
    base = [[2*eta*rng.choice([-1, 0, 1]) for _ in q] for _ in q]
    m, subtract = prices(base)
    u = [max(subtract) - z for z in subtract]
    assert max(u) <= 4*p*eta
    pi = [u[m[i]] - first_price[i] - h2[match[i]] for i in range(p)]
    rates = [(z-min(pi))/gamma for z in pi]
    assert sum(rates) <= F(1, N**12)
    for i in range(p):
        corrected = [(base[i][m[j]] + first[i][j] + second[i][match[j]])/gamma + rates[j]
                     for j in range(p)]
        for j in range(p):
            lead = corrected[i] - corrected[j]
            assert lead >= 0
            if choices[i] != choices[j]:
                assert lead >= g/((p+1)*gamma) > 4*lam**15
    assert 4*lam**15 - (2+8*k)*eta > 4*lam**15*(gamma+eta)
    if fixture == 5:
        # Without clipping, every maximum leftover assignment leaves at least
        # one high reader without the only plus. That reader forces this price.
        assert p >= 3 and lam/4 > gamma
    return (s < 1, m != tuple(range(p)), p*p)


if __name__ == "__main__":
    checks = [run(p, t, f, z) for p in range(3, 8) for t in range(2, p+1)
              for f in range(5 + (t == 2)) for z in [0, 2]]
    print("whole offers:", len(checks), "tables,", sum(x for x, _, _ in checks),
          "clipped,", sum(y for _, y, _ in checks), "base rematches,",
          sum(z for _, _, z in checks), "comparisons")

