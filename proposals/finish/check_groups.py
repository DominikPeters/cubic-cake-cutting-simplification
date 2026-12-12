"""Finite rational tests for the many-group construction.

The grid fixtures compress runs of identical cells. Cuts are on constant-density
pieces. Other files exercise the underlying lemmas with hidden variation.
"""

from fractions import Fraction as F
from itertools import product
from random import Random


def total(bundle, i):
    return sum((row[i] for row in bundle), F(0))


def take(bundle, i, want):
    kept = []
    rest = list(bundle)
    while want:
        row = rest.pop(0)
        if row[i] <= want:
            kept.append(row)
            want -= row[i]
        else:
            rate = want/row[i]
            kept.append(tuple(rate*x for x in row))
            rest.insert(0, tuple((1-rate)*x for x in row))
            want = F(0)
    return kept, rest


def example(sizes, scale):
    """Orthogonal directions realized by all sign vectors with equal counts."""
    m = sizes[0]
    k, d = sum(sizes), len(sizes)-1
    q = 2*k*2**d
    while q < max(96*(d+1), 256*k):
        q *= 2
    n = k*q
    signs = [(0,)+v for v in product((-1, 1), repeat=d)]
    groups = [list(range(sum(sizes[:h]), sum(sizes[:h+1]))) for h in range(d+1)]
    tag = [g for g, group in enumerate(groups) for _ in group]
    assert all(sum(a[h]*a[g] for a in signs) == (len(signs) if h == g else 0)
               for g in range(1, d+1) for h in range(d+1))
    r = [F(0)]*m + [scale*F(1+j, len(group)) for group in groups[1:]
                     for j in range(len(group))]
    Rsum = sum(r[i] for grp in groups[1:] if len(grp) > 1 for i in grp)
    assert 16*4*Rsum <= m*q*min(r[m:])
    # Start at the fractional target with integral numbers of each pattern,
    # then exchange one unit of the all-high and all-low patterns. Sorting
    # now has a genuine nonzero rounding cost.
    pools = []
    for g, group in enumerate(groups):
        counts = {}
        for v in signs:
            average = F(sum(v[h]*sizes[h] for h in range(d+1)), k)
            amount = F(q, len(signs))*(1+(v[g]-average)/2)
            assert amount.denominator == 1
            counts[v] = int(amount)*len(group)
        assert sum(counts.values()) == len(group)*q
        pools.append(counts)
    for g in range(1, d+1):
        pools[g][signs[-1]] -= 1
        pools[0][signs[-1]] += 1
        pools[0][signs[0]] -= 1
        pools[g][signs[0]] += 1
    assert all(sum(P[v] for P in pools) == n//len(signs) for v in signs)
    initial = [[] for _ in range(k)]
    for g, group in enumerate(groups):
        pos = 0
        for v in sorted(signs, key=lambda x:(x[g], x)):
            cnt = pools[g][v]
            assert cnt >= 0
            for j, who in enumerate(group):
                copies = cnt//len(group)+int((j-pos) % len(group) < cnt % len(group))
                if copies:
                    initial[who].append(tuple(F(copies, n)*(1+r[i]*v[tag[i]])
                                              for i in range(k)))
            pos += cnt
        assert pos == q*len(group)
    for j, bundle in enumerate(initial):
        assert total(bundle, 0) == F(1, k)
        for i in range(m, k):
            targets = [total(initial[h], i) for h in groups[tag[i]]]
            assert max(targets) - min(targets) <= 2*r[i]/n
            if tag[i] != tag[j]:
                assert min(targets) - total(bundle, i) >= r[i]/(8*k)

    awards = list(initial)
    scraps, cuts = [], 0
    for group in groups[1:]:
        if len(group) == 1:
            continue
        if len(group) == 2:
            i, h = group
            a, b = sorted(group, key=lambda j: total(initial[j], i))
            kept, rest = take(initial[b], i, total(initial[a], i))
            scraps.extend(rest)
            cuts += bool(rest)
            awards[i], awards[h] = sorted((kept, initial[a]), key=lambda x:total(x, h))
        else:
            candidates = [initial[j] for j in group]
            for i in group:
                level = min(total(P, i) for P in candidates)
                for j, P in enumerate(candidates):
                    candidates[j], rest = take(P, i, level)
                    cuts += bool(rest)
                    scraps.extend(rest)
                chosen = min(range(len(candidates)), key=lambda j:
                             total(candidates[j], group[-1])-total(candidates[j], 0))
                awards[i] = candidates.pop(chosen)
    share = total(scraps, 0)/m
    for i in range(m):
        gift, scraps = take(scraps, 0, share)
        awards[i] = awards[i]+gift
    assert not scraps
    for i in range(k):
        scores = [total(P, i) for P in awards]
        assert sum(scores) == 1
        assert scores[i] == max(scores)
    return n, cuts


def check_pairs():
    # Two nonproportional readers on arbitrary atoms. The second reader
    # need only see the uncut award beside the trimmed award.
    rng = Random(419)
    count = 0
    for _ in range(500):
        pieces = [[(F(rng.randint(0, 15)), F(rng.randint(0, 15)))
                   for _ in range(rng.randint(1, 5))] for j in range(2)]
        x, y = sorted(pieces, key=lambda P: total(P, 0))
        z, trash = take(y, 0, total(x, 0))
        a, b = sorted((x, z), key=lambda P: total(P, 1))
        assert total(a, 0) == total(b, 0) == total(x, 0)
        assert total(b, 1) >= max(total(a, 1), total(x, 1))
        assert total(trash, 1) >= 0
        count += 1
    return count


def check_bounds():
    for L in range(1, 10):
        for g in (F(1), F(1, 5), F(1, 1000)):
            b = g/(16*L)
            for mult, target, exponent in ((64, b/2, 4096), (32, b, 1024)):
                theta = g/(mult*L**3)
                assert 2*L*theta <= 1
                assert theta*target - L*L*theta**2 == g**2/(exponent*L**4)
            assert g/(2*L)-4*b-2*g/(16*L) == g/(8*L)


if __name__ == "__main__":
    check_bounds()
    grids = [example(sizes, scale) for sizes in
             ((1, 3), (2, 2, 2), (1, 2, 3, 1), (4, 2, 3, 2, 4), (3, 1, 2, 3, 2, 1))
             for scale in (F(1, 4), F(1, 10**30))]
    assert sum(y for _, y in grids) > 0
    print(len(grids), "group grids,", sum(n for n, _ in grids), "cells,",
          sum(y for _, y in grids), "trims,", check_pairs(), "unrelated pairs")
