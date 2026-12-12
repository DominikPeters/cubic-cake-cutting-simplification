"""Finite arithmetic checks for joint.md, using Python's rational arithmetic."""

from fractions import Fraction as F
from itertools import product


def budgets():
    # Two goods. A tie at either good allows arbitrary fractional shares.
    # Verify both price systems by constructing via the value-density ratios.
    checks = 0
    for x, y in product(range(1, 6), repeat=2):
        val = ((F(x), F(1)), (F(1), F(y)))
        # Buyer 0's relative first-good bid is at least buyer 1's.
        def solve(b0, b1):
            n = b0+b1
            lo, hi = F(1, y), F(x)
            ratio = min(hi, max(lo, b0/b1))
            price = (ratio*n/(1+ratio), n/(1+ratio))
            first = min(b0,price[0])
            spend = ((first,b0-first),(price[0]-first,b1-price[0]+first))
            u = [max(a/b for a,b in zip(row,price)) for row in val]
            for i,j in product(range(2),repeat=2):
                assert spend[i][j]>=0
                if spend[i][j]:
                    assert u[i]*price[j]==val[i][j]
            return price, u, spend
        cost, units, _ = solve(F(1),F(1))
        for h0, h1 in product(range(-5,6), repeat=2):
            balance = [1+F(h0,10),1+F(h1,10)]
            D = max(abs(b-1) for b in balance)
            prices,t,spend = solve(*balance)
            for i,j in [(0,1),(1,0)]:
                assert 1/(1+D) <= t[i]/units[i] <= 1/(1-D)
                assert prices[i]<=2*cost[i]
                own = t[i]*balance[i]
                rival = sum(v*f/p for v,f,p in zip(val[i],spend[j],prices))
                assert own-rival-units[i]*(balance[i]-balance[j]) >= -4*D*D*units[i]
                support = sum(val[i][g] for g in range(2) if spend[j][g])
                d = sum(1 for g in range(2) if spend[i][g] and spend[j][g])
                assert support-rival <= d*max(prices)*t[i]
                checks += 1
    return checks


def contraction():
    count = 0
    for k in [2,11,105]:
        N=1000*k
        for c in [0,1,4,11]:
            for G,tau in product([F(1),F(1,k**c)], repeat=2):
                alpha = G*tau*tau/N**30
                g = alpha*G/(100*k)
                w = g/N**4
                eps = w*tau*tau/N**4
                for l in range(3*c+25):
                    d = F(1,N**(10+l))+4*eps
                    assert 2*N**3*d<1
                    assert 4*N**6*d*d+2*eps <= F(1,N**(11+l))+4*eps
                    count+=1
                assert F(1,N**(35+3*c))+4*eps<alpha
                assert 16*N**6*alpha**2 < eps
                assert g/(N*N*(k+1))-3*eps>2*(w+eps)
                assert 8*eps < (w-eps)*tau
    return count


def simultaneous():
    count = 0
    for a,b in product(range(-10,11), repeat=2):
        h,k = F(a,20), F(b,20)
        for beta,r in product([F(1),F(1,8),F(1,1000)], [1,2]):
            err = max(r*beta*(1-k)-(h-k), (h-k)-r*beta*(1-h))
            assert err >= beta*beta/6
            count+=1
    return count


if __name__ == "__main__":
    print("market comparisons", budgets())
    print("correction scales", contraction())
    print("simultaneous price failures", simultaneous())
