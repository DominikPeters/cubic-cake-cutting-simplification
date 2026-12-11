"""Check interactions between reserve, settlement and the two-child count.

These are finite arithmetic tests, separate from the general proofs. Python 3.10+.
"""
from fractions import Fraction as F
from itertools import product
from random import Random


def schedule():
    # Each element records the consecutive leaf depths in an ordered full tree.
    families = [((0,),)]
    for _ in range(4):
        old = families[-1]
        families.append(((0,),) + tuple(tuple(j+1 for j in a+b) for a in old for b in old))
    for path in families[-1]:
        assert sum(F(1, 2**j) for j in path) == 1
    # Bound on non-retained attempted launches, for the most expensive full tree.
    for h in range(1, 33):
        assert sum(4**r for r in range(h+1)) < 2*4**h
        assert sum(F(4, 1024)**r for r in range(h+1)) < F(1024, 1020)
    return len(families[-1])


def slide():
    tests = 0
    for k in range(1, 8):
        for r in (0, 1, 17):
            c = 5
            theta = F(1, 10**4)
            for errors in product((-1, 0, 1), repeat=k-1):
                v = [0]
                for j, sign in enumerate(errors, 1):
                    target = F(r*j, k)
                    read = max(0, target+sign*theta*(r+c+target)/2)
                    if r == 0:
                        read = 0
                    assert abs(read-target) <= theta*(c+r+read)
                    v.append(read)
                v.append(r)
                debit = [y-x for x,y in zip(v, v[1:])]
                assert sum(debit) == r
                assert all(abs(z-F(r,k)) <= 6*theta*(r+c) for z in debit)
                tests += 1
    return tests


def movable():
    # Abstract parameters satisfying the reserve inequalities, with ratios
    # near both cases of the source test. Scaling each row is independent.
    rng = Random(778153)
    C3, tax = 4, 100
    chi = F(1,10**6)
    back = 40*chi
    e = F(1,1000)
    lam = e/4
    omega = tax*chi/4
    assert C3*tax*chi <= F(1,100) and back > 4*C3*chi and omega <= lam
    signed = direct = excluded = tested = 0
    for _ in range(12000):
        n = rng.randint(2,8)
        # Normalize the effective account to one per row, allow held refunds.
        s = [lam*F(rng.randrange(101),50) for _ in range(n)]
        held = [v*rng.randint(1,4) for v in s]
        centre = rng.choice([tax*chi, 3*tax*chi, 7*tax*chi, F(1,100), F(1,2), F(99,100)])
        R = [centre+omega*F(rng.randrange(101),100) for _ in range(n)]
        c = [1-y-z for y,z in zip(s,R)]
        assert min(c)>0 and max(R)-min(R)<=omega
        x = [r*F(rng.randrange(101),100*tax) for r in R]
        att = rng.randrange(n)
        if rng.randrange(2):
            z = R[att]/(tax*rng.randint(1,C3))
            from_signed = True
        else:
            z = x[att] = R[att]/tax
            from_signed = False
        B = [u+v+w for u,v,w in zip(held,c,R)]
        assert all(u<=v/tax for u,v in zip(x,B))
        witness = max(u/v for u,v in zip(x,c)) > back
        if z < chi*c[att]:
            assert all(u <= 4*C3*chi*v for u,v in zip(x,c)) and not witness
            excluded += 1
        if witness:
            assert z >= chi*c[att] and z >= chi*B[att]/3
            if from_signed:
                signed += 1
            else:
                assert x[att] >= chi*B[att]/3
                direct += 1
        tested += 1
    assert min(signed,direct,excluded)>0
    return tested, signed, direct, excluded


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    print("Retained schedule shapes", schedule())
    print("Boundary cases", slide())
    print("Reserve tests, witness with signed source, witness with head, unfunded without witness", *movable())
