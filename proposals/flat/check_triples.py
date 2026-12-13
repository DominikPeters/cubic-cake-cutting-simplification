"""Local rational checks for triples.md, including the permutation search."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from random import Random

rng = Random(92815)
counts = Counter()
t = F(1, 10**16)  # larger test tolerance than the protocol


def span(a):
    return max(a)-min(a)


def scaled(f, v):
    size = span(f)+span(v)
    return tuple(F(x, size) for x in f), tuple(F(x, size) for x in v)


def area(a, b):
    return (a[0]-a[2])*(b[1]-b[2])-(a[1]-a[2])*(b[0]-b[2])


def failures(h, i, pieces, positions):
    """Only the placement of the three named pieces matters."""
    a, b = ([f[j]+v[u] for j,u in zip(positions, pieces)] for f,v in (h,i))
    lo = max(0, 1-2*span(i[1]))
    return (abs(area(a,b)) > 4*t,
            any(a[x]-a[y] > 2*t and b[x]-b[y] < lo*(a[x]-a[y]-2*t)
                for x,y in permutations(range(3),2)))


def witness(h, i):
    v, w = h[1], i[1]
    indices = range(len(v))
    u, l = max(indices, key=v.__getitem__), min(indices, key=v.__getitem__)
    assert v[u]-v[l] >= F(1,20)
    c = (w[u]-w[l])/(v[u]-v[l])
    residual = [abs(y-w[l]-c*(x-v[l])) for x,y in zip(v,w)]
    j = max((j for j in indices if j not in (u,l)), key=residual.__getitem__)
    if w[u]-w[l] >= F(1,1000) and residual[j] <= (w[u]-w[l])*10**8*t:
        return None
    return (u,l,j)


def six_orders():
    for _ in range(50):
        k = 6
        v = [rng.randrange(-6,7) for _ in range(k)]
        v[0],v[1] = 7,-7
        f = [rng.randrange(-5,6) for _ in range(k)]
        h = scaled(f,v)
        # Reversing both parts is invisible to the signed area alone.
        cases = [
            scaled([-x for x in f], [-x for x in v]),
            scaled([0,0,0,0,0,10**6], v),
            scaled(f, [x+int(j==3) for j,x in enumerate(v)]),
            scaled(f, [0,0,0,0,1,0]),
        ]
        for i in cases:
            triple = witness(h,i)
            assert triple
            for slots in combinations(range(k),3):
                tests = [failures(h,i,triple,order) for order in permutations(slots)]
                assert any(a or b for a,b in tests)
                counts["six-order tests"] += 1
                counts["orientation essential"] += not any(a for a,b in tests)
        # Check necessity on genuinely aligned rows, with small errors.
        i = scaled([5*x+2+t*rng.randrange(2) for x in f], [5*x-9 for x in v])
        assert not witness(h,i)
        perm = rng.sample(range(k),k)
        a,b = ([f[j]+v[u] for u,j in enumerate(perm)] for f,v in (h,i))
        if not span(a):
            continue
        assert all(abs((x-min(a))/span(a)-(y-min(b))/span(b)) <= t
                   for x,y in zip(a,b))
        for tri in combinations(range(k),3):
            assert not any(failures(h,i,tri,[perm[u] for u in tri]))
            counts["necessary tests"] += 1


def select(k, events):
    """events contain a triple of piece indices and failing label injections."""
    def mean(fixed):
        free = set(range(k))-set(fixed.values())
        total = F(0)
        for tri, bad in events:
            indices = [u for u in tri if u not in fixed]
            hits = n = 0
            for values in permutations(free,len(indices)):
                choice = fixed | dict(zip(indices,values))
                hits += tuple(choice[x] for x in tri) in bad
                n += 1
            total += F(hits,n)
        return total

    fixed = {}
    start = last = mean(fixed)
    for u in range(k):
        best, j = max((mean(fixed | {u:j}), j)
                      for j in range(k) if j not in fixed.values())
        assert best >= last
        fixed[u] = j
        last = best
    result = sum(tuple(fixed[u] for u in tri) in bad for tri,bad in events)
    assert last == result and result >= start
    return start, result


def conditional():
    # Overlap the triples on one or two movable pieces. Force just one
    # bad ordering per visible set of labels, even when more might work.
    for k in (6,7,8):
        for _ in range(16):
            events = []
            for j in range(k//2):
                tri = (0, 1+j, k-1)
                hidden = {rng.randrange(k)}
                bad = {tuple(rng.sample(slots,3))
                       for slots in combinations(set(range(k))-hidden,3)}
                events.append((tri,bad))
            start,result = select(k,events)
            assert start == F(len(events)*(k-3),6*k) and result >= 1
            counts["conditional searches"] += 1


def constants():
    for k in list(range(128,1025)) + [10**6,10**12]:
        q,a,m,pairs = k//128,(k+127)//128,(k+31)//32,(k+4)//5
        d = 2*q+a-1
        assert k-2*(pairs-1)-d-q-a+1 > F(k,2)
        assert F(k-6*q,6*k)-F(d,pairs) >= F(1,24)
        assert F(k*(m-1), (k+3)//4-q) < F(k,6)
        assert F(k,16) > 2*q+2
        assert F(k,4)+F(k,6)+q+1 < F(k,2)
        assert 8*10**8*k < (1000*k)**40
        counts["counting bounds"] += 1


if __name__ == "__main__":
    constants()
    six_orders()
    conditional()
    assert counts["orientation essential"]
    print(dict(counts))
