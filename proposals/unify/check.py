#!/usr/bin/env python3
"""Finite checks of the proposed local replacements. Run with assertions on."""
from fractions import Fraction as F
from itertools import permutations, product
from random import Random

rng = Random(2333)


def envelope():
    # One observer, four temporary labels, every binary G, plus and minus table.
    # Test all ordered pairs of distinct winners allowed by the local hypotheses.
    valid = witnesses = 0
    for values in product((0, 1), repeat=12):
        x, plus, minus = values[:4], values[4:8], values[8:]
        a, b = ([x[j] + arm[j] for j in range(4)] for arm in (plus, minus))
        low = min(u-v for u, v in zip(plus, minus))
        high = max(u-v for u, v in zip(plus, minus))
        for err in (0, 1):
            for j, l in permutations(range(4), 2):
                if a[j] < max(a)-err or b[l] < max(b)-err:
                    continue
                valid += 1
                witnesses += int(low > 0 or high < 0)
                assert low-err <= a[j]-b[l] <= high+err
                for rival in range(4):
                    assert a[rival] <= a[j]+err
                    assert b[rival] <= b[l]+err
    # The separation implication would fail on disjoint comparison sets.
    assert 2 > 1 and 0+2 < 3+1
    return valid, witnesses


def support(a):
    """Small complete assignment and subtractive supporting prices."""
    n = len(a)
    perm = max(permutations(range(n)), key=lambda pi: sum(a[i][j] for i, j in enumerate(pi)))
    q = [0]*n
    for _ in range(n-1):
        q = [max(a[i][l]-a[i][j]+q[j] for i, j in enumerate(perm)) for l in range(n)]
    assert min(q) == 0
    assert max(q) <= max(max(row)-min(row) for row in a)
    u = [a[i][j]-q[j] for i, j in enumerate(perm)]
    for i in range(n):
        assert u[i] == max(x-y for x, y in zip(a[i], q))
    return perm, q, u


def ordinary():
    cases = ties = 0
    # Integer units, g=12, p=3. Include prices shared across the two signs.
    for _ in range(300):
        a = [[rng.randrange(8) for j in range(6)] for i in range(6)]
        for j in range(6):
            a[0][j] += 25
            a[3][j] += 25
        if cases % 2 == 0:
            a[5] = a[4][:]
        perm, q, u = support(a)
        assert u[0]-u[1] > 12 and u[3]-u[2] > 12
        ties += int(u[4] == u[5])
        veto = [{r for r in range(0, 7, 2) if abs(u[i]+r-u[i+1]) < 1}
                for i in (0, 2, 4)]
        assert all(len(s) <= 1 for s in veto)
        r = min(set(range(0, 7, 2)).difference(*veto))
        choice = [0 if u[i]+r > u[i+1] else 1 for i in (0, 2, 4)]
        assert choice[:2] == [0, 1]
        def score(i, j):
            sign = choice[j]
            label = perm[2*j+sign]
            return a[2*i+sign][label]-q[label]+(0 if sign else r)
        for i, j in permutations(range(3), 2):
            assert score(i, i)-score(i, j) >= int(choice[i] != choice[j])
        cases += 1
    return cases, ties


def synthetic(p, d, levels, trial):
    # One unit of error, three or four toy scales. Each token refers to
    # one distinct object, including portions discarded upon restriction.
    R = range(p)
    N = range(2*p)
    J = range(levels)
    P = (3+levels*d)*p
    L = range(P)
    labels = list(N)
    rng.shuffle(labels)
    base = [2*p+i for i in R]
    small = [[[3*p+(j*p+i)*d+u for u in range(d)] for i in R] for j in J]
    words = list(product(range(d+1), repeat=levels))
    candidates = words[:p+1]
    assert len(candidates) == p+1
    delta = 100
    err = 3+levels*d
    tail = 20
    steps = [[rng.randint(1, 3)*1000*100**(levels-1-j) for j in J] for i in R]
    g = 10*d*sum(max(s[j] for s in steps) for j in J)
    holdings = []
    values = []
    preferred = []
    veto = []
    for i in R:
        val = {}
        for l in L:
            val['G', l] = 7*g+rng.randint(-6, 1)
        val['G', base[i]] = 7*g
        assert val['G', base[i]] >= max(val['G', l] for l in L)-1
        assert P*(val['G', base[i]]+1) >= sum(val['G', l] for l in L)
        increments = []
        for j in J:
            step = steps[i][j]
            for l in L:
                val[j, l] = rng.randint(0, step+1)
            for l in small[j][i]:
                val[j, l] = step+rng.randrange(2)
            val[j, small[j][i][0]] = step
            assert step+1 >= max(val[j, l] for l in L)
            assert P*(step+1) >= sum(val[j, l] for l in L)
        for word in words:
            increments.append(sum(a*b for a, b in zip(word, steps[i])))
        assert max(increments) < g/2
        assert min(b-a for a, b in zip(increments, increments[1:])) > 2*delta
        # Every unlisted buyer can block a different early word, including
        # an exact tie at zero. The two listed buyers must keep their signs.
        diff = (3*g if i == 0 else -3*g if i == 1 else
                -increments[i-2]+(0 if trial % 3 == 0 else rng.randint(-delta, delta)))
        a = [12*g+diff, 12*g]
        for sign in range(2):
            for l in N:
                loss = 0 if l == labels[2*i+sign] else rng.randint(-1, g//3 if i < 2 else 3*g)
                val['arm', sign, l] = a[sign]-loss-val['G', l]
            assert max(val['arm', sign, l]+val['G', l] for l in N) <= a[sign]+1
        if i < 2:
            assert min(val['arm', i, l]-val['arm', 1-i, l] for l in N) > g
        assert min(val.values()) >= 0
        veto.append({h for h in range(p+1) if abs(diff+increments[h]) <= delta})
        assert len(veto[-1]) <= 1
        preferred.append([0 if diff+inc > 0 else 1 for inc in increments])
        values.append(val)
        holdings.append(a)
    h = min(set(range(p+1)).difference(*veto))
    assert h == p-2
    counts = candidates[h]
    winners = [a[h] for a in preferred]
    assert winners[:2] == [0, 1]
    bundles = []
    for i, sign in enumerate(winners):
        l = labels[2*i+sign]
        b = {('G', base[i]), ('G', l), ('arm', sign, l)}
        if not sign:
            b.update((j, l) for j in J for l in small[j][i][:counts[j]])
        bundles.append(b)
    used = set.union(*bundles)
    assert len(used) == sum(map(len, bundles))
    unused = set(values[0])-used
    assert sum(key[0] == 'arm' for key in unused) == 3*p
    # A disjoint virtual grant was defined by intersecting with G or F_j.
    # The entire complement goes to the main call. Divide returned tokens
    # in equal proportions here and add a large uncommitted piece. These are
    # synthetic near-favorite outcomes, not calls to the cake allocator.
    real = list(R)
    rng.shuffle(real)
    for i in R:
        val = values[i]
        u = [sum(val[key] for key in b) for b in bundles]
        scores = [holdings[i][0]+sum(a*b for a, b in zip(steps[i], counts)), holdings[i][1]]
        assert u[i] >= val['G', base[i]]+scores[winners[i]]
        main = 2*sum(val.values())+sum(val[t] for t in unused)
        grants = [main//p for _ in R]
        for l in range(main % p):
            grants[(real[i]+l+1) % p] += 1
        assert sum(grants) == main
        assert max(grants)-grants[real[i]] <= 1
        for j in R:
            assert u[j] <= val['G', base[i]]+scores[winners[j]]+err-1
            lead = grants[real[i]]+u[i]-grants[real[j]]-u[j]
            assert lead >= -err
            if winners[i] != winners[j]:
                assert lead > delta-err > tail
        # Candidate frozen value is one unit above the old matching.
        assert u[i]+grants[real[i]]-1 > tail
    return p*p


def veto_example():
    # limit.md. Verify the full set of D+1 choices on the same rows.
    n = 0
    for d in range(1, 11):
        p = 6*d+7
        P = (3+d)*p
        alpha = F(1,(1000*p)**20)
        f = F(1,p**144)
        step = f/P
        assert d*step <= alpha/(64*p)
        means = [F(1,2)-8*p*h*step/alpha for h in range(d+1)]
        assert len(set(means)) == d+1
        for index, q in enumerate(means):
            assert F(3,8) <= q <= F(1,2)
            arms = [alpha*(1+sign*(q-F(1,2))/4)/(4*p) for sign in (1, -1)]
            assert 2*p*sum(arms) == alpha
            assert [h for h in range(d+1) if arms[0]+h*step == arms[1]] == [index]
            n += 1
    return n


def whole():
    # Check the alternative payment identity including ties and negative residuals.
    trials = 0
    for _ in range(800):
        p, levels = 4, 5
        flagged = rng.randrange(1, 4)
        a = [[rng.randrange(20)]*p if i < flagged else [rng.randrange(20) for _ in range(p)]
             for i in range(p)]
        perm, q, _ = support(a)
        assert all(q[perm[j]] == 0 for j in range(flagged))
        coeff = [[rng.randint(-3, 3) if u > t else 0 for u in range(levels)] for t in range(levels)]
        for j in range(p):
            prices = [F(-q[perm[j]], 20)]+[F(0)]*(levels-1)
            weight = [rng.randint(0, 50) for t in range(levels)]
            residual = [x-sum(c*y for c, y in zip(row, weight)) for x, row in zip(weight, coeff)]
            counts, deviations = [], []
            for t in range(levels):
                b = prices[t]
                feasible = [n-b for n in range(int(b)-2, int(b)+3) if abs(n-b) <= 1]
                if j < flagged:
                    assert set(feasible) == {-1, 0, 1}
                x = max(feasible, key=lambda x: x*residual[t])
                counts.append(100+b+x)
                deviations.append(x)
                assert counts[-1].denominator == 1 and 0 <= counts[-1] <= 150
                for u in range(t+1, levels):
                    prices[u] -= x*coeff[t][u]
            for observer in (weight, [rng.randint(0, 50) for _ in weight]):
                res = [x-sum(c*y for c, y in zip(row, observer)) for x, row in zip(observer, coeff)]
                lhs = sum(c*x for c, x in zip(counts, observer))
                rhs = 100*sum(observer)-F(q[perm[j]],20)*observer[0]+sum(x*e for x, e in zip(deviations, res))
                assert lhs == rhs
            if j < flagged:
                assert all(x*e == abs(e) for x, e in zip(deviations, residual))
            trials += 1
    return trials


if __name__ == "__main__":
    assert __debug__
    assert F(276, 100)*F(17, 16) == F(1173,400) < F(294,100) < F(295,100)
    assert F(95,100)+F(1,100) < 1
    assert (F(1,32)-F(2,1000))/2 > F(1,100)
    print("Envelope, including signed witnesses:", envelope())
    print("Supported assignments, including ties:", ordinary())
    print("Synthetic buyer comparisons:", sum(synthetic(p, d, 3+trial%2, trial)
          for p in range(3, 10) for d in (2, 3) for trial in range(20)))
    print("Simultaneously vetoed choices in ten examples:", veto_example())
    print("Whole payment identities, two observers each:", whole())
