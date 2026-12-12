"""Finite exact arithmetic checks for exact.md, run with Python 3.10+."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def movement():
    checked = 0
    for m in range(1, 49):
        k, heavy = 8*m, 4*m
        delta, share = F(1, k**8), F(1, k)
        h, l, ell = share+delta, share-delta, share+delta/3
        t, lam, lp = h-ell, share/ell, share/l
        optimum = heavy*t
        assert optimum == k*delta/3 == 2*m*(ell-l)
        assert heavy*h+4*m*l == 1
        assert lam*(heavy*h+2*m*l)+lp*2*m*l == 1
        assert max(lam*h-share,h-l) == 2*delta
        for s in (F(0), F(1, k**2), F(1, k), F(1, 8), F(1)):
            excess = s*optimum
            a = excess/(2*k)
            assert heavy*(t+a)+6*m*a <= optimum+excess
            assert h-t-a == l-3*a+2*(t+a) == ell-a >= l+3*a
            if s == 1:
                assert F(2, 100)*(t+a) <= lam*a
            for x, y in product((-1, 1), repeat=2):
                # Include both directions of every transfer error.
                paid = lam*(t+a+x*a)
                peer = lam*(t+a+y*a)
                own = lp*l + lam*3*a
                assert lam*h-paid <= own
                assert lam*(l-3*a)+paid+peer <= own
                checked += 1
            if s > F(1, 2):
                continue
            # u counts paired readers holding heavy awards after permutations.
            for u in range(2*m + 1):
                for direction in (-1, 0, 1, 2):
                    length = ell + direction*excess/heavy
                    assert length-l >= delta
                    arrivals = (2*m+u)*(length-l)
                    assert arrivals >= optimum-excess/2+u*delta
                    if arrivals <= optimum+excess:
                        free = optimum+excess-arrivals
                        assert u*delta + 2*free <= F(9, 2)*excess
                        assert m*lam*(12*excess/heavy) + F(9, 2)*excess <= 8*excess
                    checked += 1

    # A concrete 8-award edit. Every zero-cost relabeling is allowed.
    k, unit, delta = 8, F(1, 8), F(1, 8**8)
    h, l = unit+delta, unit-delta
    t = 2*delta/3
    original = [h]*4+[l]*4
    lengths = [h-t]*6+[l]*2
    for uniform in combinations(range(8), 6):
        u = sum(j not in uniform for j in range(4))
        lower = sum((lengths[0]-original[j] for j in uniform if j>=4), F(0))
        assert lower == (2+u)*2*t
        checked += 1
    return checked


def hidden():
    checked = 0
    for power in range(4, 161):
        k = 2**power
        d = k//8
        depth = power//4
        sigma = F(1, 2**depth)
        r0 = F(2, 3*(k**7+1))
        # Worst conditional mass even at the deepest location.
        z = d*2**depth*2*r0
        assert z*z < r0/4
        assert F(3, 4)*r0 - z*z > r0/2
        assert sigma**2 >= F(1, 2**(power//2))
        checked += 1
    for size in range(1, 80):
        for count in range(size+1):
            z = F(count, size)
            tilted = [1+z-(i<count) for i in range(size)]
            assert sum(tilted)==size and min(tilted)>=0 and max(tilted)<=2
            assert sum(tilted[:count])/size == z*z
            checked += 1
    return checked

def stratify(rate, eta, seed):
    random = Random(seed)
    k = 3
    q = int(64*(2*k-1).bit_length()/eta**2)
    assert q*eta**2 >= 64*(2*k-1).bit_length()
    scale = eta/8
    span = 1
    while span*rate*eta < 4:
        span *= 2
    assert span <= 4096
    weights = {(i, sign):F(1) for i in range(k) for sign in (-1, 1)}
    final_error = [F(0)]*k
    planned_error = [F(0)]*k
    moves = 0
    for j in range(q):
        # One stratum with span equal length cells. Each row density is
        # constant per cell and can vanish. Sums are in cell units.
        pref = [[0] for _ in range(k)]
        for n in range(span):
            values = [int(2*n>=span)*2, random.randrange(3), (n+j)%3]
            for i in range(k):
                pref[i].append(pref[i][-1]+values[i])
        initial = [F(row[-1],2*span) for row in pref]
        expected = [rate*row[-1] for row in pref]
        coefficient = [
            weights[i,1]/(1+scale*initial[i])-weights[i,-1]/(1-scale*initial[i])
            for i in range(k)
        ]

        def masses(a,b):
            return [row[b]-row[a] for row in pref]

        lo, hi = 0, span
        z = rate
        fixed, fixed_length = [F(0)]*k, F(0)
        while hi-lo>1 and 0<z<1:
            mid=(lo+hi)//2
            halves=[(lo,mid),(mid,hi)]
            choices=[]
            take_both = 2*z > 1
            next_z = 2*z-int(take_both)
            for which in (0,1):
                start,end = halves[which]
                keep = masses(*halves[1-which]) if take_both else [0]*k
                base = [x+y for x,y in zip(fixed,keep)]
                estimate = [x+next_z*y for x,y in zip(base,masses(start,end))]
                # The omitted factor is common and strictly positive.
                score = sum(x*y for x,y in zip(estimate, coefficient))
                choices.append((score,start,end,base,estimate))
            assert [x+y for x,y in zip(choices[0][-1],choices[1][-1])] == [2*x for x in expected]
            _, lo, hi, fixed, expected = min(choices)
            if take_both:
                fixed_length += hi-lo
            z = next_z
            assert fixed_length+z*(hi-lo)==span*rate
            moves += 1
        # A dyadic target can finish early. Otherwise the terminal
        # reference prefix lies in one constant-density cell.
        assert hi-lo==1 or z in (0,1)
        actual = [x+z*y for x,y in zip(fixed,masses(lo,hi))]
        for i, row in enumerate(pref):
            frac = expected[i]/(2*rate*span)
            assert 0<=frac<=1
            for sign in (-1,1):
                weights[i,sign] *= (1+sign*scale*frac)/(1+sign*scale*initial[i])
            planned_error[i] += expected[i]-rate*row[-1]
            final_error[i] += actual[i]-rate*row[-1]
        assert sum(weights.values()) <= 2*k
    assert max(map(abs,planned_error)) <= q*span*eta*rate/2
    assert max(map(abs,final_error)) <= q*span*eta*rate
    return moves



def directions():
    count = 0
    for k in range(3, 15):
        # Zero reference plus k−1 pairwise orthogonal balanced sign rows.
        degree = (k-1).bit_length()
        period = 1 << degree
        cells = [t for t in range(period) for _ in range(k)]
        n, q = len(cells), period
        z = [[(1 if (i & t).bit_count() % 2 == 0 else -1) if i else 0
              for t in cells] for i in range(k)]
        table = []
        for t in range(n):
            avg = F(sum(row[t] for row in z), k)
            col = [(1+(row[t]-avg)/2)/k for row in z]
            assert sum(col)==1 and min(col)>=0 and max(col)<=F(2,k)
            table.append(col)
        for j in range(k):
            assert sum(t[j] for t in table)==q
        for i in range(1,k):
            for j in range(k):
                if i==j:
                    continue
                margin = sum(z[i][t]*(table[t][i]-table[t][j]) for t in range(n))
                assert margin == F(q,2)
                count += 1
        # Equal-size subsets of finite dyadic powers have distinct scores.
        assert len({sum(1 << i for i in xs) for xs in combinations(range(k),2)}) == k*(k-1)//2
    # One column in any cycle has two opposite increments. Check both
    # signs of the factors, including unequal endpoint probabilities.
    for x,y in product(range(1,10), repeat=2):
        a,b = F(x,10),F(y,10)
        lo,hi = -min(a,1-b),min(1-a,b)
        for s,t in product((F(0),F(1,9),F(4,7)), repeat=2):
            for sign in (-1,1):
                def value(d):
                    return (1+sign*s*(a+d))*(1+sign*t*(b-d))
                assert hi*value(lo)-lo*value(hi) <= (hi-lo)*value(0)
                count += 1
    return count


if __name__ == "__main__":
    counts = dict(movement=movement(), hidden=hidden(), directions=directions())
    counts["orientations"] = sum(stratify(rate, eta, seed)
        for seed, (rate, eta) in enumerate([
            (F(1,7), F(1)), (F(3,8), F(1)), (F(15,17), F(1)), (F(2,5), F(1,2))
        ]))
    print(counts)
