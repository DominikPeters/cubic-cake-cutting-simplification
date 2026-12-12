"""Finite rational checks for bank.md. No oracle simulation."""

from fractions import Fraction as F
from itertools import permutations, product


def support(h):
    n = len(h)
    who = max(permutations(range(n)), key=lambda m: sum(h[i][m[i]] for i in range(n)))
    price = [F(0)] * n
    for _ in range(n - 1):
        old = price[:]
        for i, j in enumerate(who):
            price[j] = max(price[j], max(h[i][v] + old[v] - h[i][j] for v in range(n)))
    for i, j in enumerate(who):
        assert h[i][j] + price[j] == max(a + b for a, b in zip(h[i], price))
    assert min(price) == 0
    return who, price


def clip(y, d):
    return min(max(y, -d), d)


def scalar():
    p, t, delta, gamma = F(1, 1000), F(4, 5), F(1, 37), F(1, 91)
    count = 0
    for c in (1, 11):
        for dz in (-F(1, 2), -delta, 0, delta, F(1, 2)):
            r = c + dz
            u, us = F(1, 5), F(1, 5) / r
            for d0, d1, q0, q1 in product(range(-4, 5), range(-4, 5), (-p, 0, p), (-p, 0, p)):
                if abs(dz) <= delta and abs(d0) > 2:
                    continue
                if abs(dz) > delta and d0 != (4 if dz > 0 else -4):
                    continue
                d, b = d0*p, d1*p
                grant = u * (t + q0 + d - gamma*p)
                rival = u * (t + q1 + b + gamma*p)
                credit = us * c * (b - d)
                diff = grant - rival + credit - u*(q0-q1)
                assert diff == us*(r-c)*(d-b) - 2*gamma*p*u
                assert diff >= -p*(8*delta*us + 2*gamma*u)
                count += 1
    return count


def ladder():
    n = 5
    a, p, gamma = F(1, 100), F(1, 10**11), F(1, 10**14)
    t = 1 - 4*a
    count = pairs = rematches = mixed = 0
    for sigma in (-1, 1):
        zeta = F(1, 5)
        c = 1 + sigma*zeta/2
        A = 2*zeta
        s = a/(10**4*A*(1+c+A))
        D = s*A + 3*p
        phi = lambda d: c*d + d*d/(2*s)
        dstar = lambda r: clip(s*(r-c), D)
        f = lambda r: (t+dstar(r))*r - phi(dstar(r))
        for off in (F(1, 2), 2, 100):
            ratios = [c-A-off*p/s, c-off*p/s, c, c+off*p/s, c+A+off*p/s]
            E = 5*n*p*p/s + 4*gamma*p*sum(ratios)
            H = 20*E
            for errors in product((-2, 0, 2), repeat=3):
                d = [-D] + [s*(r-c)+e*p for r, e in zip(ratios[1:4], errors)] + [D]
                for slack in (0, E/3):
                    g = [[r*(t+d[j]) + (-1 if i == j else 1)*gamma*p*r
                          - (slack if i != j else 0) for j in range(n)]
                         for i, r in enumerate(ratios)]
                    h = [[v-phi(d[j]) for j, v in enumerate(row)] for row in g]
                    who, pi = support(h)
                    assert max(pi) <= E
                    rematches += who != tuple(range(n))
                    q = [price-phi(x) for price, x in zip(pi, d)]
                    assert max(map(abs, q)) <= a/100
                    z = [max(x+y for x, y in zip(row, q)) for row in g]
                    for i, r in enumerate(ratios):
                        assert abs(z[i]-f(r)) <= 2*E
                        assert h[i][i] >= f(r)-9*p*p/(2*s)-gamma*p*r
                        for j in range(n):
                            err2 = (d[j]-dstar(r))**2
                            assert h[i][j] <= f(r)-err2/(2*s)+gamma*p*r
                            if z[i]-g[i][j]-q[j] <= H:
                                assert err2 <= 8*s*H
                            pairs += 1

                    for r0 in (c-zeta/4, c, c+zeta/4):
                        threshold = f(r0)
                        for j in range(n):
                            near = [i for i in range(n) if z[i]-g[i][j]-q[j] <= E]
                            assert near
                            if min(z[i] for i in near) <= threshold <= max(z[i] for i in near):
                                distance = max(0, abs(d[j]/s-(r0-c))-5*E)
                                assert distance**2 <= 100*n*p*p/(s*s)
                                assert threshold - q[j] >= zeta/8
                                mixed += 1
                            broad = [i for i in range(n) if z[i]-g[i][j]-q[j] <= H]
                            if min(ratios[i] for i in broad) <= r0 <= max(ratios[i] for i in broad):
                                assert (d[j]/s-(r0-c))**2 <= 8*H/s
                    count += 1
    assert mixed > 0 and rematches > 0
    return count, pairs, rematches, mixed


def candidates():
    # Width and candidate counts in the r-threshold variant.
    count = 0
    for k in (12, 25, 32, 50, 84, 127):
        n = 16*k
        for gap in (1, F(1, 3), F(1, 10**9)):
            points = [gap * F(2*i-n+1, 4*(n-1)) for i in range(n)]
            occupied = points[::16]
            allowed = [y for y in points if all(abs(x-y)>gap/(100*k) for x in occupied)]
            assert len(allowed) >= 15*k
            w = gap*F(3, k)
            use = [sum(abs(x-y)<=w for x in occupied) for y in allowed]
            assert sum(use) <= k*(1+4*n*w/gap)
            assert min(use)*len(use) <= k*(1+4*n*w/gap)
            count += len(allowed)
    return count


def coordinates():
    count = 0
    for x, y, z, w in product(range(1, 10), repeat=4):
        a, b = F(x), F(y)
        v, u = F(z), F(w)
        assert abs(a/v-b/u)*min(v, u) <= (1+max(a/v, b/u))*max(abs(a-b), abs(v-u))
        count += 1
    return count



def jumps():
    # An exact model of (5) with pre-existing column credits and losses.
    n = 5
    a, p, gamma = F(1, 100), F(1, 10**11), F(1, 10**14)
    t, lower = 1-4*a, F(1, 16)
    thresholds = [F(2)**z for z in range(-6, 7)]
    jump = {u:a/(10000*len(thresholds)*max(1,u)) for u in thresholds}
    count = mismatches = rematches = 0
    for c in (F(0), F(1, 3), F(1)):
        A = F(2, 5)
        s = a/(10000*A*(1+c+A))
        D = s*A+3*p
        phi = lambda d: c*d + d*d/(2*s)
        r = [lower/2, lower, F(1), F(3) if c else F(19), F(19)]
        E = 5*n*p*p/s + 4*gamma*p*sum(r)
        menus = [set(u for u in thresholds if u<x) for x in r]
        fees = [sum(u*jump[u] for u in menu) for menu in menus]
        spend = [sum(jump[u] for u in menu) for menu in menus]
        assert max(fees+spend) <= a/10000
        for seed in range(20):
            q = [F((seed+i)%7-3,60)*a for i in range(n)]
            y = [F((seed+3*i)%9+1,17) for i in range(n)]
            L = [[0 if i==j or (not c and i>=3 and j>=3) else F((seed*i+j)%6,11)*E
                   for j in range(n)] for i in range(n)]
            B = [[y[i]-q[j]-L[i][j] for j in range(n)] for i in range(n)]
            d = [clip(s*(x-c)+((seed+j)%5-2)*p, D) if abs(x-c)<=A
                 else (D if x>c else -D) for j,x in enumerate(r)]
            prices = [t+q[j]+d[j]+spend[j] for j in range(n)]
            leftover = [1-p-2*a-price-p for price in prices]
            assert min(leftover)>=a/2
            G = [[x*(prices[j]+(-1 if i==j else 1)*gamma*p)
                  for j in range(n)] for i,x in enumerate(r)]
            H = [[r[i]*B[i][j]+G[i][j]-phi(d[j])-fees[j]
                  for j in range(n)] for i in range(n)]
            M, pi = support(H)
            rematches += M!=tuple(range(n))
            assert max(pi)<=E
            qnew = [pi[j]-phi(d[j])-fees[j] for j in range(n)]
            assert max(map(abs,qnew))<=a/100
            for i,x in enumerate(r):
                best = max(x*B[i][j]+G[i][j]+qnew[j] for j in range(n))
                assert best == H[i][M[i]]+pi[M[i]]
                for j in range(n):
                    loss = best - (x*B[i][j]+G[i][j]+qnew[j])
                    mismatch = sum(jump[u]*abs(x-u) for u in menus[i]^menus[j])
                    penalty = (d[j]-clip(s*(x-c),D))**2/(2*s)
                    assert loss >= x*L[i][j]+penalty+mismatch-2*E
                    if x>8*r[M.index(j)] or r[M.index(j)]>8*x:
                        assert loss >= a*lower/(8*10000*len(thresholds))-2*E
                        mismatches += 1
                    count+=1
    assert mismatches and rematches
    return count, mismatches, rematches


if __name__ == "__main__":
    print("scalar comparisons", scalar())
    print("ladder examples, edges, rematches, mixed cases", *ladder())
    print("threshold candidates", candidates())
    print("coordinate tests", coordinates())
    print("jump edges, separated, rematches", *jumps())
