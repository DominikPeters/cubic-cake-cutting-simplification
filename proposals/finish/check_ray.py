"""Exact rational checks of the ordered trimming lemma and completion test."""
from fractions import Fraction as F
from random import Random


def value(pair, t):
    a, b = pair
    return a + t*(b-a)


def score(pair):
    return pair[1] - pair[0]


def mass(atoms):
    return tuple(sum(vals, F(0)) for vals in zip(*atoms)) if atoms else (F(0), F(0))


def trim(atoms, t, goal):
    kept = []
    for a, b in atoms:
        cost = value((a, b), t)
        if cost <= goal:
            goal -= cost
            kept.append((a, b))
            continue
        if goal:
            kept.append((a*goal/cost, b*goal/cost))
            goal = F(0)
        break
    assert not goal
    return kept


def ordered(bundles, types, equal):
    current = {j: mass(P) for j, P in enumerate(bundles)}
    raw = current.copy()
    awards = []
    steps = 0
    for t in types:
        u = min(value(P, t) for P in current.values())
        for j in current:
            if value(current[j], t) != u:
                bundles[j] = trim(bundles[j], t, u)
                current[j] = mass(bundles[j])
                steps += 1
            assert value(current[j], t) == u
        j = min(current, key=lambda j: score(current[j]))
        awards.append(current.pop(j))
    assert steps <= len(types)*(len(types)-1)//2
    for i, t in enumerate(types):
        v = value(awards[i], t)
        assert v == max(value(P, t) for P in awards)
        if equal:
            assert v >= min(value(P, t) for P in raw.values())
    return awards, steps


def ray(rng, k, q, tiny, singular, require_bound=False):
    N = k*q
    z = [rng.randint(-4, 4) for _ in range(N)]
    mean = F(sum(z), N)
    dev = [F(x) - mean for x in z]
    if not any(dev):
        return 0, 0
    fac = -1/min(dev) if singular else F(1, 32*10**tiny)
    cells = sorted([(F(1,N), (1+fac*x)/N) for x in dev], key=score)
    out = mass(cells[:q])
    m = k-1
    bins = [[] for _ in range(m)]
    totals = [F(0)]*m
    for s in range(q, N, m):
        for j, C in zip(sorted(range(m), key=lambda j: totals[j]), reversed(cells[s:s+m])):
            totals[j] += score(C)
            a, b = C
            # Hidden local variation can be much larger than cell differences.
            fraction = F(rng.randrange(9), 8) if singular else F(rng.randrange(3,6),8)
            bins[j].extend(((a/2, b*fraction), (a/2, b*(1-fraction))))
    ts = sorted([F(rng.randint(1, 3 if singular else 4),4) for _ in range(m-1)] + [F(1)])
    d = min(totals)
    D = sum(totals)-m*d
    assert max(totals)-d <= score(cells[-1])-score(cells[0])
    awards, steps = ordered(bins, ts, True)
    Y = tuple(1-out[z]-sum(a[z] for a in awards) for z in range(2))
    assert 0 <= Y[1] <= D and 0 <= Y[0] <= 4*D
    final = (out[0]+Y[0], out[1]+Y[1])
    assert final[0] >= max(P[0] for P in awards)
    g = ts[0]
    maxz = max(abs(x) for x in dev)
    L2 = N*maxz**2/sum(x*x for x in dev)
    guaranteed = q >= 8*L2*k*(1+4*(1-g)/g)
    ok = D+(1-g)*Y[0]/g <= d-score(out)
    assert not guaranteed or ok
    assert not require_bound or guaranteed
    if ok:
        for t, a in zip(ts, awards):
            assert value(a, t) >= value(final, t)
    return int(ok), steps


def run():
    rng = Random(8247)
    for _ in range(300):
        m = rng.randint(2, 10)
        ts = sorted(F(rng.randrange(5), 4) for i in range(m))
        bundles = [[(F(rng.randrange(10)), F(rng.randrange(10)))
                    for j in range(4)] for i in range(m)]
        ordered(bundles, ts, False)
    count = hits = trims = 0
    for k in range(3, 10):
        for q in (1, 2, 5, 12, 20, 40, 100):
            for tiny in (0, 25):
                for singular in (True, False):
                    hit, steps = ray(rng, k, q, tiny, singular)
                    count += 1
                    hits += hit
                    trims += steps
    for singular in (True, False):
        hit, steps = ray(rng, 3, 2500, 30, singular, require_bound=True)
        assert hit
        hits += hit
        trims += steps
        count += 1
    assert 0 < hits < count and trims > 0
    print("300 ordered trims, ray instances, certificates, internal cuts", count, hits, trims)


if __name__ == "__main__":
    run()
