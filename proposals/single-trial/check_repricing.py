"""Exact local tests of repricing.md, including the finite-menu obstruction."""

from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def mixed_example(k, outside, bias, account):
    """Actual support before and after changing the masses at outside labels."""
    F = 128 * k * outside
    gap = account / 10**6
    assert 0 < gap < bias < account < outside
    r, i, j, extra = range(4)
    core = range(k-4)
    heavy = list(range(k-6))
    lx, ly = k-6, k-5
    bx, by = [k-4, k-3], [k-2, k-1]
    a = [{h: Q(0) for h in heavy} for _ in core]
    a[r].update({lx: 0, ly: 0, bx[0]: 0, by[0]: 0})
    a[i].update({lx: bias, ly: -bias+gap})
    a[j][ly] = a[extra][lx] = 0
    a += [{lx: outside, bx[0]: 0, bx[1]: 0} for _ in bx]
    a += [{ly: outside, by[0]: 0, by[1]: 0} for _ in by]
    # Check the table with the old X and Y grants in place, up to a
    # common row constant. No outside reader reads both light grants.
    old = [dict(row) for row in a]
    old[i][lx] -= bias
    old[i][ly] += bias
    for group, label in ((bx, lx), (by, ly)):
        for agent in group:
            old[agent][label] -= outside
    assert all(max(row.values()) - min(row.values()) == (gap if t == i else 0)
               for t, row in enumerate(old))

    # In entrance units, divide by F only at the quota calculation.
    price = [outside if label in bx+by else Q(0) for label in range(k)]
    holders = [t for t in core if t not in (r, i)] + [i, by[0], *bx, r, by[1]]
    assert sorted(holders) == list(range(k))
    assert sum(price) < F/2
    equal = (F - sum(price)) / k
    quotas = [p + equal for p in price]
    assert min(quotas) > 0 and sum(quotas) == F
    assert quotas[bx[0]] - F/k >= outside/2
    assert quotas[bx[0]] - F/k > 10*account
    for label, t in enumerate(holders):
        assert a[t][label] + quotas[label] == max(a[t][l] + quotas[l] for l in a[t])

    # Check that support is componentwise minimal via relaxation.
    support = [Q(0)] * k
    for _ in range(k):
        support = [max([0] + [a[t][l]-a[t][label]+support[l] for l in a[t]])
                   for label, t in enumerate(holders)]
    assert price == support

    # With the two outside values changed only inside V, both demand
    # the first B_X. No rearrangement of the matching repairs this.
    zeta = outside/2
    assert account < zeta < quotas[bx[1]]/2
    disturbed = list(quotas)
    disturbed[bx[0]] += zeta
    disturbed[bx[1]] -= zeta
    assert sum(disturbed) == F
    for t in bx:
        paid = {l: a[t][l] + disturbed[l] for l in a[t]}
        assert paid[bx[0]] - max(paid[l] for l in (lx, bx[1])) == zeta

    # Two signed orders on the freed hosts, keeping the very same new
    # baseline, compared through the two matchings in the mixed example.
    p = [t for t in core if t not in (extra, j)] + [extra, j, *bx, *by]
    n = list(p)
    assert p[:2] == [r, i]
    n[0], n[1] = n[1], n[0]
    def value(m, sign):
        return sum(a[t][l] + quotas[l] + (bias*sign*((l == 0)-(l == 1)) if t == i else 0)
                   for l, t in enumerate(m))
    delta = [value(n, sign)-value(p, sign) for sign in (-1, 1)]
    assert delta[1] - delta[0] == 4*bias


def shares():
    # Row states (c/U, R/U, E/U). Use deliberately coarse share
    # tolerances to test the implications on a range of configurations.
    n = 40
    omega, lam = Q(1, n), Q(1, 8)
    rows = [(Q(a, n), Q(b, n), 1-Q(a+b, n))
            for a in range(n+1) for b in range(n+1-a)]
    checked = 0
    for first in rows:
        c, r, e = first
        if e >= r + lam:
            continue
        for second in rows:
            d, s, f = second
            if abs(e-f) > omega or abs(c-d) > omega or abs(r-s) > omega:
                continue
            assert 1-f > (1-lam)/2 - omega > Q(1, 3)
            assert abs(c/(1-e) - d/(1-f)) <= 6*omega
            checked += 1
    return checked


def parameters():
    for k in (2, 10, 10**5):
        sigma = Q(1, (1000*k)**81)
        omega, u = sigma**300, sigma**65
        for threshold, stock, inverse, lam in (
            ((1000*k)**12*sigma**34, sigma**34, sigma**24, sigma**4),
            (sigma**56, sigma**200, sigma**24, sigma**4),
            (sigma**180, sigma**200, sigma**100, sigma**72)
        ):
            assert (1-lam)/2 - omega > Q(1, 3)
            assert threshold/3 - 6*u*omega >= threshold/4
            assert k**3*(sigma+2*(inverse+u+20*stock)) < Q(1, 4)
            assert 20*k*stock < threshold/(6400*10**6*(k+1)**5)


def menus():
    """Center the actual indicator functions, not independent grant errors."""
    rng = Random(20261212)
    F, outside = 32, Q(2)
    masks = [tuple([0]*4+[1]*6+[2]*6+[3]*16),  # the three visible grants and the rest
             tuple([0]*8+[1]*6+[2]*6+[3]*12),
             tuple([0]*32), tuple([3]*32), tuple([2]*31+[0]),
             tuple([1]*16+[2]*16), tuple([3]*28+[2]*2+[1]*2)]
    count = 0
    for m in (1, 3, 5, 9, 25):
        for trial in range(10):
            menu = []
            for h in range(m):
                base = list(masks[(h+trial) % len(masks)])
                rng.shuffle(base)
                menu.append(base)
            D = 3*m
            terms = []
            for labels in menu:
                for a, b in combinations(range(3), 2):
                    g = [int(l == a) - int(l == b) for l in labels]
                    p, q = labels.count(a), labels.count(b)
                    # f_j - mean(f_j) in integral units of 1/F.
                    centered = [F*z-(p-q) for z in g]
                    assert sum(centered) == 0
                    slope = Q(sum(x*y for x, y in zip(g, centered)), 8*D*F)
                    assert slope == (p+q-Q((p-q)**2, F))/(8*D)
                    if p+q >= outside/2 and max(p, q) < Q(3*F, 4):
                        assert slope >= outside/(64*D)
                    terms.append(centered)
            for _ in range(100):
                mult = [rng.randrange(-100, 101) for _ in terms]
                unit = 8*D*100*F
                weights = [unit+sum(x*term[h] for x, term in zip(mult, terms))
                           for h in range(F)]
                assert sum(weights) == unit*F
                assert all(3*unit <= 4*z <= 5*unit for z in weights)
                margins = []
                for labels in menu:
                    vals = [unit*outside, 0, 0, 0]
                    for l, w in zip(labels, weights):
                        vals[l] += w
                    first, second, _ = sorted(vals[:3], reverse=True)
                    margins.append(Q(first-second, unit))
                if min(margins) > outside/(128*D**2):
                    count += len(margins)
                    break
            else:
                raise AssertionError("fixed seed gave no example")
    return count


if __name__ == "__main__":
    for k, ratio in product((12, 16, 25, 100), (10**3, 10**6, 10**18)):
        mixed_example(k, Q(ratio), Q(1, 20), Q(1))
    parameters()
    print(f"12 mixed instances, {shares()} share pairs, {menus()} partitions passed.")
