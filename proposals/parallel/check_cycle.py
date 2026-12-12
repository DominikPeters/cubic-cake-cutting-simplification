"""Finite exact checks of the two-slot and cycle arguments, using integer ticks."""
from functools import lru_cache
from random import Random

rng = Random(11012031)


def maximum(V, penalty):
    n = len(V[0])

    @lru_cache(None)
    def visit(mask):
        i = mask.bit_count()
        if i == n:
            return 0, ()
        options = []
        for a in range(n):
            if mask & (1 << a):
                continue
            val, rest = visit(mask | (1 << a))
            options.append((val + V[i // 2][a] - penalty * ((a ^ i) & 1), (a,) + rest))
        return max(options)

    return visit(0)


def endpoint(V, G, lam, eta):
    n = len(G)
    P = [0] * n
    W = [[V[i // 2][a] - lam * ((a ^ i) & 1) for a in range(n)] for i in range(n)]
    for _ in range(n-1):
        for i, a in enumerate(G):
            for b in range(n):
                P[b] = max(P[b], P[a] + W[i][b] - W[i][a])
    # At pure optima, first move toward an extreme supporting price
    # to exercise the median translation even if the minimum prices fit.
    if eta is not None:
        for s in range(2):
            room=min(W[i][a]-P[a]-W[i][b]+P[b]
                     for i,a in enumerate(G) if a%2==s
                     for b in range(1-s,n,2))
            assert room>=0
            for a in range(s,n,2):
                P[a]+=room
    before = max(P)-min(P)
    if eta is not None:
        for s in range(2):
            x = min(P[s::2]) - min(P[1-s::2]) - (4*eta+lam)
            if x > 0:
                for j in range(s,n,2):
                    P[j] -= x
        assert max(P) - min(P) <= 8*eta+lam
    u = [max(w[a]-P[a] for a in range(n)) for w in W]
    assert all(u[i] == W[i][a]-P[a] for i,a in enumerate(G))
    price = [P[a]+P[b]+lam*int((a-b)%2==0) for a,b in zip(G[::2],G[1::2])]
    return u,price,before > max(P)-min(P)


def test_slots(p, seed, median):
    n = 2*p
    g = 8*(p+1)
    r = 1+seed%(p//2)
    means = [-100*g+i for i in range(r)]+[100*g+i for i in range(r)]
    means += [rng.choice([0,1,2,150*g,-150*g,rng.randrange(-50*g,50*g)])
              for _ in range(p-2*r)]
    c = sorted(means)[p//2] if median else rng.choice([-300*g, 0, 300*g])
    eta = 3
    V = []
    for i,m in enumerate(means):
        if i < 2*r or median:
            V.append([1000*g+(-1)**a*(m-c)+rng.randrange(-2*eta,2*eta+1)
                      for a in range(n)])
        elif seed % 3 == 0:
            V.append([1000*g]*n)
        else:
            V.append([rng.randrange(0,2000*g) for _ in range(n)])
    assert all(V[i][a]-V[i][b]-V[j][a]+V[j][b] > 2*g
               for i in range(r,2*r) for j in range(r)
               for a in range(0,n,2) for b in range(1,n,2))
    for left in range(g//2,g,4):
        right = left+4
        val,G = maximum(V,left+2)
        v0,_ = maximum(V,left)
        v1,_ = maximum(V,right)
        if 2*val == v0+v1:
            break
    else:
        raise AssertionError("no affine interval")
    assert sorted(G) == list(range(n))
    u0,h0,a = endpoint(V,G,left,eta if median else None)
    u1,h1,b = endpoint(V,G,right,eta if median else None)
    h = [x+y for x,y in zip(h0,h1)]   # Twice the midpoint price.
    if median:
        assert max(h)-min(h) <= 2*(16*eta+3*g)
    z = [u1[2*i]-u1[2*i+1]-u0[2*i]+u0[2*i+1] for i in range(p)]
    pairs = list(zip(G[::2],G[1::2]))
    plus = [i for i,(l,m) in enumerate(pairs) if l%2==m%2==0]
    minus = [i for i,(l,m) in enumerate(pairs) if l%2==m%2==1]
    assert len(plus)==len(minus)>=r
    assert set(range(r,2*r))<=set(plus) or set(range(r))<=set(minus)
    assert all(z[i]==4 for i in plus) and all(z[i]==-4 for i in minus)
    values=sorted(v for v in z if -4<=v<=4)
    gap,cut=max((b-a,a) for a,b in zip(values,values[1:]))
    assert (p-1)*gap>=8 and r<=sum(v<=cut for v in z)<=p-r
    for i in range(p):
        net=[2*(V[i][x]+V[i][y])-h[j] for j,(x,y) in enumerate(pairs)]
        for j in range(p):
            assert net[i]-net[j]>=abs(z[i]-z[j])
            if (z[i]<=cut)!=(z[j]<=cut):
                assert (net[i]-net[j])*(p+1)*(p-1)>=g
    return int(a or b), int(len(plus)*2<p)


def test_drift():
    count = 0
    for p in range(2,32):
        for _ in range(100):
            h = [rng.randrange(-2000,2000) for _ in range(p)]
            r = [rng.randrange(1,40) for _ in range(p)]
            loss = [rng.randrange(100) for _ in range(p)]
            drift = sum((r[i]-r[i-1])*h[i] for i in range(p))
            assert 2*abs(drift) <= (max(h)-min(h))*sum(abs(r[i]-r[i-1]) for i in range(p))
            raw = sum(r[i]*(loss[i]+h[i]-h[(i+1)%p]) for i in range(p))
            assert raw == sum(a*b for a,b in zip(r,loss))+drift
            count += 1
    for d in range(1,100):
        m=d
        H=2*100+d
        assert 100*(m+H)+(100+d)*(m-H)==0
    return count


def test_counts():
    p,r=20,2
    items = [2]*(p//4)+[0]*(p//4)+[1]*(p//2)
    # Test all listed type placements. Symmetry lets unlisted labels
    # take the residual multiset. Cash amounts are measured in thirds.
    trials=0
    from itertools import product
    for first in product(range(3), repeat=2*r):
        rest=items.copy()
        for x in first:
            rest.remove(x)
        assignment = list(first)+rest
        for _ in range(5):
            cash = [rng.randrange(0,2) for _ in range(p)]
            score = [[cash[j]+(1 if i<r else -1 if i<2*r else 0)*a
                      for j,a in enumerate(assignment)] for i in range(p)]
            assert all(max(row)-row[i] <= 3 for i,row in enumerate(score))
            for i,row in enumerate(score):
                assert any(row[i]-row[j]<12 for j in range(2*r,p))
                if i>=2*r:
                    assert all(row[i]-v<12 for v in row)
            trials+=1
    return trials


if __name__ == "__main__":
    results=[test_slots(p,seed,mode) for mode in (0,1)
             for p in range(2,7) for seed in range(14)]
    assert sum(x[0] for x in results)>0
    print(len(results),"assignments,",sum(x[0] for x in results),"median changes,",
          sum(x[1] for x in results),"with mixed bundles,",
          test_drift(),"cycle checks,",test_counts(),"prescribed-count tests")
