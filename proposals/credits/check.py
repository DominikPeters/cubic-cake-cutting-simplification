#!/usr/bin/env python3
"""Exact local checks of the credit, separation and repricing arguments."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import comb
from random import Random

rng = Random(783)


def scales(D, lam, a):
    theta = Q(1, 8*D)
    r = lam*(1-4*theta)
    xs = [a*r**h for h in range(D)]
    intervals = [((1-theta)*lam*x, (1+theta)*x) for x in xs]
    assert all(u < v for (_, u), (v, _) in zip(intervals[1:], intervals))
    assert xs[-1] >= a*lam**(D-1)/2
    return xs, intervals


def adaptive(D, m, physical, mode):
    # Fill a tree of potential ties almost completely. A buyer's response
    # is fixed ahead of time per stage, including endpoint responses.
    p = D**m-1
    lam = Q(1, 8*p) if physical else Q(1)
    theta = Q(1, 8*D)
    factors = []
    deficits = [Q(-1), Q(1)]
    for i in range(p):
        values = []
        for _ in range(m):
            value = (lam, Q(1), lam+(1-lam)*Q(rng.randrange(11), 10))[mode%3]
            values.append(value)
        factors.append(values)
    for i, word in zip(range(2, p), product(range(D), repeat=m)):
        a = Q(1, 100)
        d = 0
        for j, h in enumerate(reversed(word)):
            x = scales(D, lam, a)[0][h]
            d += factors[i][j]*x
            a = theta*lam*x/8
        deficits.append(d)
    if mode >= 3:
        xs, intervals = scales(D, lam, Q(1,100))
        for i in range(2, p):
            deficits[i] = rng.choice([Q(0), deficits[i], *rng.choice(intervals)])
    active = set(range(p))
    a = Q(1, 100)
    before = deficits[:]
    gains = [Q(0)]*p
    for j in range(m):
        xs, intervals = scales(D, lam, a)
        hits = [{i for i, d in enumerate(deficits) if lo <= d <= hi}
                for lo, hi in intervals]
        assert set.union(*hits) <= active
        assert sum(map(len, hits)) == len(set.union(*hits))
        pos = min(range(D), key=lambda h: len(hits[h]))
        assert D*len(hits[pos]) <= len(active)
        if mode < 3:
            assert len(hits[pos]) == len(active - {0, 1})//D
        active = hits[pos]
        x = xs[pos]
        a = theta*lam*x/8
        for i, d in enumerate(deficits):
            amount = factors[i][j]*x
            assert lam*x <= amount <= x
            if i not in active:
                assert d < lam*x-8*a or d > x+8*a
            gains[i] += amount
            deficits[i] -= amount
            if i not in active:
                assert abs(deficits[i]) > 8*a
    assert not active
    assert a >= Q(1,100)*(lam**D/(128*D))**m
    assert min(map(abs, deficits)) > 8*a
    assert deficits[0] < 0 < deficits[1]
    assert all(Q(0) < u < Q(1,50) for u in gains)
    assert all(d == h-u for d, h, u in zip(deficits, before, gains))
    return p


def amount(p, C, stocks, M, guard):
    # Normalize d_* to one. One row is uniform, all others can realize
    # the same top value at their own award and the uniform witness's.
    R = Q(p, 2*C)
    grid = [Q(1)]
    while grid[-1] > guard/(4*M):
        grid.append(grid[-1]/R)
    possibilities = {sum(xs, Q(0)) for xs in
                     combinations_with_replacement([Q(0)]+grid, M)}
    assert len(possibilities) <= comb(M+len(grid), len(grid))
    total = truncated = uniform = 0
    for z in stocks:
        lo, hi = z*p/C, z*p
        if z > 1 or z < grid[-1]:
            x = z
        else:
            x = min(t for t in grid if t >= z)
            truncated += x
        assert z <= x <= R*z
        for f in (lo, hi, (lo+hi)/2):
            rest = (f-2*x)/(p-2)
            assert 0 <= rest <= x and rest*(p-2)+2*x == f
        total += x
        uniform += lo/p
    if total <= 1:
        assert truncated in possibilities and 0 <= total-truncated <= guard/4
    # A single realized blocker suffices to test the connectedness proof.
    return total, min(truncated, 1), uniform


def obstruction():
    # For small p, the blocker is the one corresponding to the retained
    # sum. This tests the guard inference, not the asymptotic row count.
    tests = 0
    p, C, M, delta = 7, 2, 3, Q(1, 50)
    for masses in product([Q(0), Q(1, 10**6), Q(1, 7), Q(1, 3), Q(2)], repeat=M):
        X, blocker, uniform = amount(p, C, masses, M, delta)
        for signs in product([False, True], repeat=p):
            d = [-1, blocker, 1, Q(1,3), Q(-1,7), Q(1,5), Q(1,4)]
            connected = [set() for _ in d]
            for i in range(p):
                # All minus scores are 0. Only maxima matter. At the other
                # awards use the lower stock mass p*z/C in each chosen call.
                def val(j):
                    if not signs[j]:
                        return Q(0)
                    bonus = uniform if i == 0 else X if j in (0, i) else (p*uniform-2*X)/(p-2)
                    return bonus-d[i]
                vals = [val(j) for j in range(p)]
                best = max(vals)
                for j in range(p):
                    if best-vals[j] < delta:
                        connected[i].add(j)
                        connected[j].add(i)
            reached = {0}
            for _ in range(p):
                reached |= set.union(*(connected[i] for i in reached))
            assert len(reached) == p
            tests += 1
    return tests


def repricing():
    # Exact squares avoid approximation in this proof check. Verify the
    # sign of every column correction against every tested observer.
    b, a = 8, Q(1, 100)
    s = a/(1000*b)
    P = s/256
    terms = []
    for j in range(3, 40):
        z = Q(j, 2)
        r = z*z-1
        t = s/z
        for physical_error in (0, P/3, P):
            y = s/b if z > b else t+physical_error
            assert s/b <= y <= 2*s
            F = y+s*s/y
            credit = a/100-F
            q = Q(rng.randrange(51), 1000)*a
            x = 1-4*a+q-y
            assert 0 <= q <= a/20 and 0 <= credit <= a/100
            assert 1+P-6*a <= x <= 1-P-(a+P)
            loss = (1+r)*(y-t)**2/y
            assert loss == (1+r)*y+s*s/y-2*s*z
            if z <= b:
                assert loss <= (1+r)*b*P*P/s
            terms.append((r, q, y, x, credit, loss if z <= b else Q(0)))
    checks = 0
    for r, q, y, x, credit, slack in terms:
        for _, qh, yh, xh, credit_h, _ in terms:
            # Worst case at equality in both the old support and stack cap.
            lead = r*(qh-q+x-xh)+credit-credit_h
            assert lead == (1+r)*(yh-y)+s*s/yh-s*s/y
            assert lead >= -slack
            checks += 1
    return checks


def extreme():
    for k in range(3, 101):
        a = Q(1, 10**5)
        u1, uj = 2*a/k, 2*a*(k-1)/k
        assert a * Q(2,k) == u1
        assert a + (1-Q(2,k))*a == uj
        assert uj == (k-1)*u1
        assert a/u1*Q(2,k) == 1
        assert a/uj+(1-Q(2,k))*a/uj == 1
        assert 1/u1 > k


def exponents():
    assert 1+Q(1,3)-Q(138,100)+Q(3,100) == -Q(1,60)
    assert Q(2,3)+Q(1,100) < Q(69,100)
    for rate, m, stop in [(269,4,95), (276,6,95), (276,5,97)]:
        assert Q(rate,100)+Q(1,m) < 2+Q(stop,100)
        assert stop+1 < 100
    for k in range(2, 401):
        for m in range(1, 7):
            D = next(i for i in range(2, k+2) if i**m > k)
            assert k < D**m <= 2**m * (k+1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Checks require assertions.")
    exponents()
    extreme()
    print("Buyers in adaptive runs:", sum(adaptive(D, m, physical, mode)
          for D, m in [(2,4), (3,4), (4,4), (2,6), (3,5)]
          for physical in (False, True) for mode in range(6)))
    print("Whole-award connectivity cases:", obstruction())
    print("Exact pricing inequalities:", repricing())
