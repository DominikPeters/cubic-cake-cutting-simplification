#!/usr/bin/env python3
"""Local checks on cubic-pass30. Standard Python 3.10+ with assertions enabled.
Run in the same directory as cubic_simplicity.py and cubic-pass30.json.
These are local finite tests. No continuous protocol is machine certified.
"""
import json, runpy, sys
from pathlib import Path
from random import Random
from fractions import Fraction as Q
from itertools import product, permutations
if not __debug__:
    raise SystemExit("Run without the -O flag.")

def bookkeeping():
    here=Path(__file__).resolve().parent
    model=runpy.run_path(str(here/"cubic_simplicity.py"))
    changes=json.loads((here/"cubic-pass30.json").read_text(encoding="utf-8"),object_pairs_hook=model["distinct_keys"])
    r=model["assess"](changes)
    assert list(r["delta"].values())==[-15,-9,0,-2,-9]
    assert not r["eligible"] and not r["blocked"] and len(r["retired"])==53 and len(changes["add"])==18
    print("Ledger",r["delta"],"Net",-sum(r["delta"].values()),r["verdict"])

def prices():
    # Check the dual-to-prefix construction on a rational grid, including
    # negative potentials, integral boundaries, and clipped entries.
    count=0
    for w in range(1,10):
        for zi,zl in product(range(-14,15),repeat=2):
            for x in range(max(0,zi-zl),4*w+3):
                slack=x-zi+zl
                if x>=4*w:
                    q,a,b=4,0,0
                elif zi>=zl:
                    q,a,b=zi//w-zl//w,zi%w,zl%w
                else:
                    q,a,b=0,0,0
                y=q*w+a-b
                assert 0<=q<=4 and 0<=y<=min(x,4*w)
                assert 0<=min(x,4*w)-y<=slack
                for power in (1,2,3):
                    assert q*w**power+a**power-b**power>=0
                count+=1
    print("Dual-to-prefix arithmetic",count)

def proofs():
    # Stress the common share screen with exact rational values.
    cases=0
    for x,y,a,b in product(range(7),repeat=4):
        if x+y>6 or a+b>6: continue
        u,v,r,s=map(lambda t:Q(t,6),(x,y,a,b))
        gamma=max(abs(u-r),abs(v-s))
        if not gamma: continue
        delta=1-min(u,r)-min(v,s)
        assert delta>=gamma
        for z1,z2 in product([Q(i,6) for i in range(7)],repeat=2):
            d=Q(1,3)
            width=max(abs(z1-z2),abs(z1*u-z2*r),abs(z1*v-z2*s))
            if max(z1,z2)>=d: assert width>=d*gamma/4
            cases+=1
    print("Two-coordinate share cases",cases)
    for xi in (Q(1,2),Q(1,100),Q(1,10**8)):
        for g,a in product([Q(i,8) for i in range(-8,9)],range(-20,21)):
            t=(g-a+21+xi/2)/43
            assert 0<=t<=1
            for err in (-xi/172,xi/172):
                assert xi/4<=43*(t+err)-21-(g-a)<=3*xi/4
    print("Signed moment buffer and endpoint inequalities passed")

def posts():
    # Arbitrary table with one mixed front and a nearly neutral back.
    rng=Random(3157)
    n=4
    matches=list(permutations(range(n)))  # M[label] = owner
    for _ in range(5000):
        z=[-35,-20,27,0]
        rng.shuffle(z)
        c=10
        allowed=[M for M in matches if z[M[1]]==0]
        A=[[rng.randrange(-100,101) for _ in range(n)] for _ in range(n)]
        def base(M):
            return sum(A[M[j]][j] for j in range(n))
        opt=max(allowed,key=lambda M:base(M)+max(z[M[0]],c))
        pos=z[opt[0]]>c
        def true(M):
            return base(M)+(z[M[0]] if pos else z[M[1]])
        assert all(true(opt)-true(M)>=10 for M in allowed if (z[M[0]]>c)!=pos)
    print("Posted front tables",5000)

def graphs():
    n=3
    N=1<<(n*n)
    I=range(n)
    count=0
    for d in [1,2,3]:
        U,P=[],[]
        for mask in range(N):
            rows=[(mask>>(n*i))&7 for i in I]
            deg=[sum((r>>j)&1 for r in rows)for j in I]
            heavy=sum((x>=d)<<j for j,x in enumerate(deg))
            ht=[(r&heavy).bit_count() for r in rows]
            U.append(sum(min(x,d) for x in deg)+sum(min(x,d) for x in ht))
            P.append(sum(1<<(n*i+j) for i in I for j in I if (rows[i]>>j)&1 and (deg[j]<d or ht[i]<=d)))
        for prev in range(N):
            cur=prev
            while True:
                nxt=cur
                while True:
                    assert U[cur]-U[nxt]>=((cur^nxt)&P[prev]).bit_count()
                    count+=1
                    if not nxt:break
                    nxt=(nxt-1)&cur
                if not cur:break
                cur=(cur-1)&prev
    return count


def pivot():
    from itertools import permutations, combinations, product
    from collections import Counter
    from statistics import median
    from fractions import Fraction

    n=4
    stats=Counter()
    perms=list(permutations(range(n)))
    edges=[sum(1<<(j*n+v) for j,v in enumerate(M)) for M in perms]
    def readers(b,j):
        return [i for i in range(n) if b&(1<<(j*n+i))]
    for G in range(1<<(n*n)):
        ms=[p for p,e in enumerate(edges) if not e&~G]
        union=0
        for p in ms:
            union |= edges[p]
        if not ms or union!=G:continue
        S={0}
        readers0=[set(readers(G,j)) for j in range(n)]
        for _ in range(n):
            for nb in readers0:
                if nb&S:S.update(nb)
        if len(S)<n:continue
        stats["connected covered graphs"]+=1
        for j in range(n):
            for i in range(n):
                ij=1<<(j*n+i)
                assert any(e&ij and not e&~(G|ij) for e in edges)
                stats["insertions"]+=1
        trps={J for i in range(n) for J in combinations([j for j in range(n) if i in readers0[j]],3)}
        if not trps:continue
        for z in product(range(3),repeat=n):
            if len(set(z))==1:continue
            width={j:max(z[i] for i in readers0[j])-min(z[i] for i in readers0[j]) for j in range(n)}
            med=[int(2*median(z[i] for i in nb)) for nb in readers0]
            osc={}
            bad={h:set() for h in range(n)}
            for j,h in combinations(range(n),2):
                vec=[z[perms[p][j]]-z[perms[p][h]] for p in ms]
                osc[j,h]=max(vec)-min(vec)
                if max(abs(2*v-med[j]+med[h]) for v in vec)==0:
                    bad[h].add(j)
                    bad[j].add(h)
            for T in trps:
                L=max(osc[t] for t in combinations(T,2))
                assert max(width[j] for j in T)<=2*n*L
                stats["three-neighbor bounds"]+=1
                for h in range(n):
                    if all(j in bad[h] for j in T):
                        assert all(width[j]==0 for j in T)
                        stats["bad-pivot triples"]+=1
    print(dict(stats))



if __name__=="__main__":
    bookkeeping()
    prices()
    proofs()
    posts()
    print("Eligible deletion chains",graphs())
    pivot()
