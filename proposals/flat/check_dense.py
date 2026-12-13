"""Rational fixtures for dense.md, reserves.md and cover.md.

The grant coordinates use the common unit of the entrance residue.  On the
first part of each fixed piece everyone has unit density unless stated
otherwise.  Adjusting the densities on its complement realizes the totals.
The powers use a larger t than the manuscript to keep integers short.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations

counts = Counter()


def mth(hist, m):
    for amount in sorted(hist, reverse=True):
        m -= hist[amount]
        if m <= 0:
            return amount
    return 0


def allocation(k, errors):
    labels, q = range(k), k//128
    a,m = (k+127)//128, (k+31)//32
    n = 1000*k
    # Use integers.  One unit equals t^220 of a whole residue.
    total = n**220
    hot = k//2
    prices = [j*(total//(4*k*n)) for j in labels]
    size = [total//(2*k)+p for p in prices]
    assert total % (2*k) == 0 and max(prices)*n <= total
    old = [-p for p in prices]

    def sees(i,j):
        return (j-i)%k >= q

    # At most two negative errors in any fixed column, none at anchor 0.
    z = [((i+2*q)%k or 1) if errors else -1 for i in labels]
    for j in labels:
        signs = [-(j == z[i]) for i in labels if sees(i,0) and sees(i,j)]
        assert signs.count(0)*2 > len(signs)
    remain = total-sum(size)+int(errors)
    # Movable totals are remain/k + indicator(hot) - indicator(i).
    # Read cumulative differences at the proposed geometric boundaries.
    for b in range(1,k):
        signs = sorted((i < b)-(hot < b) for i in labels)
        assert signs[(k-1)//2] == 0
    assert min(size)-1+remain//k-1 > total//(2*k)
    assert 1 < total//n**200

    # Try the permutation moving each piece to the first open offset q.
    # Drop the common constants from each row before computing deficits.
    target = [(i+q)%k for i in labels]
    fav = target[hot]
    def score(i,j):
        fixed = old[j]+size[j]-(j == z[i])-total//(2*k)
        return fixed+(j == fav)-(j == target[i])

    deficits = []
    for i in labels:
        row = [score(i,j) if sees(i,j) else None for j in labels]
        top = max(x for x in row if x is not None)
        deficits.append([None if x is None else top-x for x in row])
    assert sum(sum(x == 0 for x in row)==1 and row[fav]==0
               for row in deficits) >= 2
    # Every common high/low pair fails the alignment test: at least k-d
    # rows would have to attain the same minimum at one label.
    d = 2*q+a-1
    mins = Counter()
    hist = []
    for row in deficits:
        freq = Counter(x for x in row if x is not None)
        hist.append(freq)
        assert max(freq) <= 3
        if max(freq) == 0:  # the hot premium may cancel this row's loss
            continue
        mins.update(j for j,x in enumerate(row) if x == max(freq))
    assert max(mins.values()) < k-d
    # Rulers are inside a common uniform prefix of each K, before the
    # constant-density complements. The mth eligible target can be read
    # from the deficit histogram, without expanding a list per host.
    rulers = []
    for b in labels:
        heights = Counter()
        for i,h in enumerate(hist):
            if sees(i,b):
                heights.update(h)
        rulers.append(mth(heights,m)*n**140)
    r = sorted(rulers)[(k+3)//4-1]
    assert 3*n**140 < min(size)-1 and min(rulers) >= 2*n**140
    assert all(max(row) <= r//n**140 for row in hist)
    y = r//n**4
    assert all(y*n**4 <= 2*x for x in rulers)
    # Everyone agrees on all first trims. Final requests deduct the
    # actual deficit, so final trims need not be identical across labels.
    t0 = y//n**4
    trims = [t0-min(x for x in col if x is not None) for col in zip(*deficits)]
    U = sum(trims)
    assert min(trims)>0 and 4*max(max(row) for row in hist)*n < U

    # Price in entrance units and pay. Offsets 4q give a matching of
    # zero slack. Every nonlost edge extends by minimum degree.
    price = [x-(j == fav) for j,x in enumerate(trims)]
    price = [x-min(price) for x in price]
    assert sum(price)*4 < U and U < n**200
    assert 2*(k-q-3) >= k+1
    tail = F(U,40*n**200)
    base = (U-sum(price)-tail)/k
    assert base > 0 and base*k+sum(price)+tail == U
    assert tail < min(trims) and 1 > 2*tail
    net = [p-x for p,x in zip(price,trims)]
    closed = 0
    for i in labels:
        winner = (i+4*q)%k
        assert sees(i,winner)
        lead = score(i,winner)+net[winner]
        for j in labels:
            if sees(i,j):
                gap = lead-score(i,j)-net[j]
                assert gap == (j == target[i])+(j == z[i])
                closed += (gap > 0)
    assert closed == k*(1+errors) >= a
    counts["paid layouts"] += 1
    counts["guarded comparisons"] += closed
    if q >= 2 and errors:
        missing_both(k, q, n, deficits, rulers, r, y)


def missing_both(k, q, n, deficits, rulers, r, y):
    # A different profile with identical provisional scores. Row 0 sees
    # neither label 0 nor 1, and values their initial prefixes at zero.
    # Row f sees four times the normal value on the first prefix of 1.
    # Compensate both changes before the first positive deficit mark.
    labels = range(k)
    f = k//2
    assert 4*y < n**140
    assert deficits[0][0] is deficits[0][1] is None
    X = [0]+[y]*(k-1)
    Y = X.copy()
    Y[f] = 4*y
    D = [x+y0 for x,y0 in zip(X,Y)]
    # The changed high row asks earlier. The two latest marks stay put.
    assert X[f] == y and Y[f] > (1+F(1,n**2))*X[f]
    targets = []
    for j,piece in enumerate((X,Y)):
        targets.append({i:F(piece[i]+deficits[i][j],D[i]) for i in labels
                        if D[i] and deficits[i][j] is not None})
    a,b = [min(row,key=row.get) for row in targets]
    assert a == f and a != b
    assert targets[0][a]+targets[1][b] < 1-F(1,n**12)
    # Synthetic exact moment colors. Prefix payments in proportion to D
    # in all positive rows attain the smallest targets. The uncovered row
    # has no positive allowance until we keep its extra interval.
    left = 1-targets[0][a]-targets[1][b]
    assert D[0] == 0 and max(v for v in deficits[0] if v is not None) > 0
    assert all(x == 0 or x*left >= F(x,n**32) for x in D)
    missed = [i for i in labels if deficits[i][1] is None]
    used = {0,1}
    held = {a,b}
    extras = []
    for i in missed:
        e,holder = next((e,h) for e in labels if e not in used
                        and deficits[i][e] is not None for h in labels
                        if h not in held and deficits[h][1] is not None
                        and deficits[h][e] is not None and rulers[e] <= r)
        used.add(e)
        held.add(holder)
        # Take a dyadic subinterval of an unchanged, uniform ruler.
        extra = F(rulers[e], 1 << ((n**80-1).bit_length()))
        assert F(rulers[e],2*n**80) <= extra <= F(rulers[e],n**80)
        assert (extra+deficits[holder][e])*n <= D[holder]*left
        assert max(x for x in deficits[i] if x is not None)*n <= extra
        extras.append(extra)
    assert len(extras) == q
    U = [x*left+sum(extras) for x in D]
    assert min(U)>0 and extras[0]/U[0]-extras[0]/U[f] > F(1,n**200)
    counts["null rows covered"] += 1


def corner(k):
    # corner.md, in units of the deficit. 0,1,2 are u,v,w and x,y,b.
    edges = {(0,0),(0,1),(0,2),(1,0),(2,1)}
    edges.update((i,j) for i in range(1,k) for j in range(2,k))
    assert k*k-len(edges) == 3*k-7
    value = {ij:-int(ij in ((1,0),(2,1))) for ij in edges}
    price = [1,1]+[0]*(k-2)
    slack = {(i,j):int(i==0)-a-price[j] for (i,j),a in value.items()}
    assert {ij:s for ij,s in slack.items() if s} == {(0,2):1}
    covered, optimal = set(), set()
    for perm in permutations(range(k)):
        matching = set(enumerate(perm))
        if not matching <= edges:
            continue
        covered.update(matching)
        assert sum(value[ij] for ij in matching) <= -1
        assert not (perm[1] >= 2 and perm[2] >= 2)
        if sum(value[ij] for ij in matching) == -1:
            optimal.update(matching)
    assert covered == edges and optimal == edges-{(0,2)}
    # Recut the movable half in reader v's units. v,w give that
    # half an extra delta. Others have unit density throughout it.
    delta = F(1,100*k)
    z = (F(1,2)-delta)/k
    lengths = [(z+(j<2)*delta)/(1+2*delta) for j in range(k)]
    assert min(lengths) > 0 and sum(lengths) == F(1,2)
    for i in range(k):
        density = 1+(i in (1,2))*2*delta
        scores = {j:value[i,j]*delta+density*lengths[j]
                  for j in range(k) if (i,j) in edges}
        assert all(scores[j] == max(scores.values())
                   for j in scores if (i,j) in optimal)
    counts["sparse corners"] += 1


def bounds():
    # Full exponents for each of the three repair inequalities.
    for k in (128,129,256,1000,10**6):
        t = F(1,(1000*k)**40)
        L,e,rho,g,eta = (t**a for a in (4,2,140,12,200))
        assert 1/(2+e)+F(1,2)+2*rho/L < 1-g
        assert 1/(1+2*L)+rho/L+L+rho < 1-g
        assert 1/(1+(1+4*e)*L)+rho/L+(1+e)*L < 1-g
        assert 4*e*L+rho/L < t*(L-rho/L)
        assert rho/(4*k*L**2)-3*eta > 100*eta/t
        assert t**24/32-2*k*(t**44+eta) > eta
        counts["power bounds"] += 1


if __name__ == "__main__":
    bounds()
    for k in range(4,9):
        corner(k)
    for k in (128,129,256,257):
        for errors in (False,True):
            allocation(k,errors)
    print(dict(counts))
