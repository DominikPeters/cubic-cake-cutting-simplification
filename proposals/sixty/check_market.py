"""Exact arithmetic fixtures for market.md. This is not a cake-cutting simulator."""

from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt
from random import Random


def root_ceiling(x, power):
    """Smallest integer s with s**power >= x."""
    lo, hi = 0, 1
    while hi**power < x:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**power >= x:
            hi = mid
        else:
            lo = mid
    return hi


def sizes(k):
    a = F(1, 10**5 * (root_ceiling(k + 1, 100) - 1))
    c = a / 1000
    slots = root_ceiling(k**76, 100)
    bound = 1 + k / (a * slots)
    z = k * bound**2
    ceiling = 1 + isqrt((z.numerator - 1) // z.denominator)
    assert (ceiling - 1) ** 2 < z <= ceiling**2
    cap = a / (10**5 * ceiling)
    gamma = a / (10**6 * k**10)
    return a, c, slots, bound, cap, gamma


def quotas(ratios, errors, slots, bound):
    """Enumerate the finite prefix program and retain a canonical minimizer."""
    values = [(bound + r)**3 * e**2 for r, e in zip(ratios, errors)]
    best = min(
        (max([v for i, v in enumerate(values) if i not in exact] + [F(0)]), exact)
        for s in range(min(slots, len(values)) + 1)
        for exact in combinations(range(len(values)), s)
    )
    ordered = sorted(values, reverse=True)
    assert best[0] == (ordered[slots] if slots < len(ordered) else 0)
    return best


def signed_identity(r, h, own_error, rival_error, c, bound=F(1)):
    d = lambda w: -c * bound / (bound + w)**2
    phi = lambda w: -c * bound * (bound + 2 * w) / (bound + w)**2
    own = phi(r) + r * own_error
    other = phi(h) + h * rival_error
    raw = r * (d(r) + own_error - d(h) - rival_error) - own + other
    exact = c * bound * (r-h)**2 / ((bound + r) * (bound + h)**2) + (h - r) * rival_error
    assert raw == exact
    if h <= r:
        assert raw >= 0
    assert raw >= -(bound + h)**3 * rival_error**2 / (4 * c * bound)
    return raw


def test_parameters():
    for k in (2, 10, 10**5, 10**12, 10**40, 10**100):
        a, c, slots, bound, cap, gamma = sizes(k)
        error = 8 * cap**2 * bound**3
        assert error <= 8 * a**2 * bound / (10**10 * k)
        assert k * error / (4*c*bound) + 2 * gamma * cap * k / a < a / 1000
        assert c + a / 10**5 + a / 1000 < a / 20
        assert 3 * k**2 * F(1, (1000*k)**8) < a / 20
        assert 4*a - a/20 - cap > a + cap
        assert 4*a + c + 2*cap < 6*a
        assert F(6*a + 2*cap, 1-cap) <= 9*a
        assert slots <= k


def test_joint_program():
    rng = Random(52831)
    counts = dict(tables=0, rival_pairs=0, other_minimizer=0)
    for k in (2, 5, 7, 10, 12):
        a, c, slots, bound, cap, gamma = sizes(k)
        for t in range(12):
            n = 1 if not t else k
            weights = [rng.randrange(1, 100) for _ in range(n)]
            if t == 1:
                weights[0] = 10**7
            ratios = [k * w / (a * sum(weights)) for w in weights]
            assert sum(ratios) * a == k
            errors = [-cap * rng.randrange(0, 127) / 127 for _ in ratios]
            if t == 1:
                errors[0] = F(0)
            objective, exact = quotas(ratios, errors, slots, bound)
            top = sorted(range(n), key=ratios.__getitem__, reverse=True)[:slots]
            if n > slots and set(top) != set(exact):
                counts["other_minimizer"] += 1
            assert objective <= 8 * cap**2 * bound**3
            actual = [F(0) if i in exact else e for i, e in enumerate(errors)]
            deficits = []
            for r, e in zip(ratios, actual):
                deficit = F(0)
                for h, rival_error in zip(ratios, actual):
                    raw = signed_identity(r, h, e, rival_error, c, bound)
                    deficit = max(deficit, -raw + 2*r*gamma*cap)
                    counts["rival_pairs"] += 1
                deficits.append(deficit)
                correction = -c * bound * (bound + 2 * r) / (bound+r)**2 + r*e
                assert -c-a/10**5 <= correction <= 0
            assert sum(deficits) < a/1000
            counts["tables"] += 1
    assert counts["other_minimizer"]
    return counts


def test_adverse_sign():
    # Nearly equal ratios make the linear term exceed the favorable square.
    c, e = F(1, 100), F(-1, 10**6)
    r, h = F(1), F(1) + F(1, 10**4)
    assert signed_identity(r, h, F(0), e, c) < 0
    assert signed_identity(h, r, F(0), e, c) > 0
    ratios = (F(1, 100), F(1), F(100), F(10**12))
    errors = (F(0), F(-1, 10), F(-1, 10**8))
    return sum(
        1 for r, h, e, eh in product(ratios, ratios, errors, errors)
        if signed_identity(r, h, e, eh, c) >= 0
    )


def test_obstructions():
    for k in (2, 3, 9, 1000, 10**10):
        xi = F(1, k**12)
        target = F(1, k)
        assert 1 - xi - (k-1)*(target + xi) == target - k*xi
        assert k*xi <= F(1, k**10)
    values = [
        [F(1, 2), F(1, 2), 0, 0],
        [1, 0, 1, 0],
        [0, 1, 0, 1],
    ]
    shares = [
        [F(2, 3), F(2, 3), 0, 0],
        [F(1, 3), 0, 1, 0],
        [0, F(1, 3), 0, 1],
    ]
    utilities = [sum(x*v for x, v in zip(row, vals)) for row, vals in zip(shares, values)]
    assert utilities == [F(2, 3), F(4, 3), F(4, 3)]
    prices = [max(v/u for v, u in zip(col, utilities)) for col in zip(*values)]
    for col in zip(*shares):
        assert sum(col) == 1
    for row in shares:
        assert sum(x*y for x, y in zip(row, prices)) == 1


if __name__ == "__main__":
    test_parameters()
    print(test_joint_program())
    print("Additional nonnegative comparisons", test_adverse_sign())
    test_obstructions()
    print("Parameter, quota, sign, and obstruction checks passed.")
