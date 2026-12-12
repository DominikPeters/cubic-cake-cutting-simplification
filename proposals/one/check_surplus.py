"""Rational physical checks for the extra-grant construction in surplus.md."""

from collections import Counter
from fractions import Fraction as Q
from random import Random

from check_adaptive import mass, take

counts = Counter()


def divide(piece, row, n, late):
    size = mass(piece, row)/n
    result = []
    for _ in range(n-1):
        grant, piece = take(piece, row, size, late)
        result.append(grant)
    result.append(piece)
    assert all(mass(g, row) == size for g in result)
    return result


def check(pool, a, k, outside, h, late, unrelated):
    b = h+outside
    if unrelated:
        assert a == 2 and k >= 18
        half = divide(pool, 0, 2, late)
        sign = [mass(half[0], r)-b for r in (1, 2)]
        if sign[0]*sign[1] <= 0:
            awards = half if sign[0] >= 0 >= sign[1] else half[::-1]
            rest = []
            counts["distinct"] += 1
        else:
            best = 0 if sign[0] > 0 else 1
            rest = half[1-best]
            awards = divide(half[best], 1, 2, late)
            if mass(awards[0], 2) > mass(awards[1], 2):
                awards.reverse()
            counts["cut and choose"] += 1
    else:
        pieces = sorted(divide(pool, 1, 2*a-1, late), key=mass)
        awards, rest = pieces[:a], sum(pieces[a:], [])
        counts["common pair" if a == 2 else "larger group"] += 1

    extras = divide(rest, 0, k-a, late)
    readers = [1, 2] if unrelated else [1]*a
    cheapest = min(extras, key=lambda p: sum(mass(p, r) for r in set(readers)))
    increment = mass(cheapest)
    assert all(mass(piece) == increment for piece in extras)
    # Moved cake is neither duplicated nor discarded, including null parts.
    for row in (0, 1, 2):
        assert sum(mass(p, row) for p in awards+extras) == mass(pool, row)
    # All original exterior favorites are preserved. Every visible grant
    # at X is bounded in the measure of the exterior reader r.
    assert max(map(mass, awards)) <= b <= b+increment
    assert h+increment+outside == b+increment
    # Each actual outside row independently checks every other offer.
    for grant, row in zip(awards, readers):
        own = mass(grant, row)
        assert own == max(mass(g, row) for g in awards)
        assert own >= outside+mass(cheapest, row)
    if a == 2 and not unrelated:
        # In the lower-bound regime all density ratios on P are in [0,2].
        if all(c[1] <= 2*c[0] for c in pool):
            counts["bounded density"] += 1
            assert increment > 0  # the fixed exterior has actually changed


def order_examples():
    rng = Random(51122)
    checked = 0
    for size in (18, 20, 32, 64):
        for s in range(1, size-15):
            for _ in range(8):
                available = list(range(size))
                perm = list(range(size))
                values = []
                for i in range(s):
                    scores = [rng.randrange(12) for _ in range(size)]
                    values.append(scores)
                    pick = max(range(i, size), key=lambda j: scores[perm[j]])
                    perm[i], perm[pick] = perm[pick], perm[i]
                outside = [[rng.randrange(100) for _ in available] for _ in (1, 2)]
                cost = [sum(row[j] for row in outside) for j in available]
                cheap = min(range(s, size), key=lambda j: cost[perm[j]])
                perm[s], perm[cheap] = perm[cheap], perm[s]
                assert sorted(perm) == available
                assert sum(i != j for i, j in enumerate(perm)) <= 2*s+2
                assert cost[perm[s]]*(size-s) <= sum(cost)
                for i, v in enumerate(values):
                    assert v[perm[i]] == max(v[g] for g in perm[i:])
                assert Q(1, 1)/(3-Q(4, 18))+Q(2, size-s) < Q(1, 2)
                checked += 1
    print(checked, "ordered exterior choices passed")


def examples():
    rng = Random(307)
    for unrelated, a, k in ((False, 2, 12), (True, 2, 18), (False, 3, 30),
                             (False, 6, 60), (True, 2, 60)):
        for j in range(64):
            F, outside, delta = Q(2*k)+Q(1, 1000), Q(1), Q(1, 100)
            h = (F-(a+2)*outside+delta)/k
            b = h+outside
            size = 10
            def vector():
                v = [rng.choice([0, 0, 0, 1, 5, 13, 100]) for _ in range(size)]
                if not sum(v):
                    v = [1]*size
                return [a*b*Q(i, sum(v)) for i in v]
            mu, v = vector(), vector()
            if j % 4 == 0:
                mu = [a*b/size]*size
                v = [a*b*Q(i, 10) for i in (2,0,2,0,1,1,1,2,1,0)]
            if j % 4 == 1:
                v = mu
            w = vector() if unrelated else v
            pool = list(zip(mu, v, w))
            for late in (False, True):
                check(pool, a, k, outside, h, late, unrelated)
    assert min(counts.values()) > 0 and len(counts) == 5
    for k in range(18, 101):
        assert 1/(3-Q(4, k))+Q(2, k-2) < Q(1, 2)
    print("Surplus transfers passed", dict(counts))


if __name__ == "__main__":
    examples()
    order_examples()
