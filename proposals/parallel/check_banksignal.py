"""Finite arithmetic and small combinatorial tests for banksignal.md."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from random import Random


def dist(x, y):
    return max(abs(a-b) for a, b in zip(x, y))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def grid_test(points, pairs, xi):
    D = len(points[0])
    M = len(pairs)
    assert all(dist(points[i], points[h]) >= xi for i, h in pairs)
    missed = 0
    first = None
    for u in product(range(M+1), repeat=D):
        vals = [dot(u, p) for p in points]
        if any(abs(vals[i]-vals[h]) < xi/2 for i, h in pairs):
            missed += 1
        elif first is None:
            first = [v / (M*D) for v in vals]
    assert missed <= M*(M+1)**(D-1)
    assert first is not None and min(first) >= 0 and max(first) <= 1
    assert all(abs(first[i]-first[h]) >= xi/(2*M*D) for i, h in pairs)


def threshold(values, count, gap):
    assert count >= 1
    r = (count+1)//2
    s = sorted(values)
    assert s[-r]-s[r-1] >= gap
    widest = max(s[i]-s[i-1] for i in range(r, len(s)-r+1))
    assert widest >= gap/(len(s)-1)


def row(shares, ratios):
    return tuple(shares), tuple(a*x for a, x in zip(shares, ratios))


def view(data, x):
    masses, qms = data
    return [(sum(qms)-qms[x])/(1-masses[x])] + [
        y[j]/(1-masses[x])
        for y in (masses, qms) for j in range(len(masses)) if j != x]


def broad_pair(i, h):
    L = len(i[0])
    gap = abs(sum(i[1])-sum(h[1]))
    if gap == 0:
        return 0
    diffs = [dist(view(i, x), view(h, x)) for x in range(L)]
    assert sum(d <= gap/40 for d in diffs) <= 1
    for x, y in combinations(range(L), 2):
        z = next(j for j in range(L) if j not in (x, y))
        theta = []
        for R in (i, h):
            mass, qms = R
            quotient = (mass[z]/(1-mass[x]))/(mass[z]/(1-mass[y]))
            theta.append(quotient)
            assert quotient <= 2
            numerator = view(R, x)[0] + quotient*qms[x]/(1-mass[y])
            denominator = 1 + quotient*mass[x]/(1-mass[y])
            assert numerator/denominator == sum(qms)
        e = max(diffs[x], diffs[y])
        assert abs(theta[0]-theta[1]) <= 15*e
        assert gap <= 35*e
    return 1


def examples():
    rows = []
    targets = [F(45, 100), F(1, 2), F(55, 100)]
    for v in [(3, 3, 4), (4, 3, 3)]:
        a = [F(x, 10) for x in v]
        q = sum((1-x)*y for x,y in zip(a, targets))/2
        qms = [q-(1-x)*y for x, y in zip(a, targets)]
        assert all(0 < t < x for x, t in zip(a, qms))
        R = (a, qms)
        assert [view(R, x)[0] for x in range(3)] == targets
        rows.append(R)
    assert abs(sum(rows[0][1])-sum(rows[1][1])) == F(1, 200)
    assert broad_pair(*rows)
    pair = [row((m, 1-m), [F(1), F(0)]) for m in (F(2,5), F(3,5))]
    for x in range(2):
        assert view(pair[0], x) == view(pair[1], x)


def main():
    rng = Random(20261213)
    examples()
    grids = broad = narrow = cuts = utility = 0
    for _ in range(75):
        D = rng.randrange(1, 5)
        points = [tuple(F(rng.randrange(7), 6) for j in range(D))
                  for i in range(5)]
        pairs = [(i,h) for i,h in combinations(range(5), 2)
                 if dist(points[i], points[h]) >= F(1,3)]
        if pairs:
            grid_test(points, pairs[:3], F(1, 3))
            grids += 1
    for M in range(1, 5):
        for values in product(range(4), repeat=2*M):
            if all(abs(values[j]-values[j+M]) >= 2 for j in range(M)):
                threshold([F(x) for x in values] + [F(3,2)]*3, M, F(2))
                cuts += 1
    for L, vectors in [(3, [(24, 36, 40), (30, 30, 40), (32, 34, 34)]),
                       (4, [(24, 24, 24, 28), (25, 25, 25, 25)])]:
        weights = [tuple(F(a,100) for a in x) for v in vectors for x in permutations(v)]
        for _ in range(700):
            i, h = [row(rng.choice(weights), [F(rng.randrange(21),20)
                                             for j in range(L)]) for _ in range(2)]
            broad += broad_pair(i, h)
    for L in (2,3,4):
        for _ in range(750):
            rows = []
            for r in range(2):
                err = F(rng.randint(-5,5), 1000)
                mass = [F(1,L)+err, F(1,L)-err] + [F(1,L)]*(L-2)
                rows.append(row(mass, [F(rng.randrange(21),20) for j in range(L)]))
            lo, hi = sorted(rows, key=lambda R:sum(R[1]))
            gap = sum(hi[1])-sum(lo[1])
            if gap >= F(1,25):
                assert max(view(hi,x)[0]-view(lo,x)[0] for x in range(L)) >= gap/2
                narrow += 1
    for _ in range(2000):
        X, Y, U, V = [tuple(F(rng.randint(1,50),50) for j in range(3))
                      for i in range(4)]
        m, n, a, b = map(max, [X,Y,U,V])
        omega, R = abs(m/n-a/b), max(m/n, a/b)
        assert dist(X+Y, U+V) >= min(n,b)*omega/(1+R)
        utility += 1
    for p in range(2, 250):
        for gap in [F(1, p**4), F(1,3), F(1)]:
            alpha = F(1, p*p)
            error = alpha*gap/32
            assert 2*error/(alpha-error) < gap/8
            assert gap/(8*p)-2*gap/(64*p) >= gap/(16*p)
    print(f"OK: {grids} grids, {cuts} thresholds, {broad} broad pairs, "
          f"{narrow} calibrated pairs, {utility} utility comparisons")


if __name__ == "__main__":
    main()
