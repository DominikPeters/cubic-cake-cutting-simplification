"""Exact reserve/plateau fixtures and symbolic upper bounds for settlement.md."""
from collections import Counter
from itertools import product, permutations
from random import Random
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "compiler"))
from check_precision import Term


def precision():
    tested = 0

    def below(rhs, *terms):
        nonlocal tested
        assert terms
        assert sum((x / rhs).upper() for x in terms) < 1, (terms, rhs)
        tested += 1

    N, s, tau = Term(p=1), Term(s=1), Term(t=1)
    k, F0, P, eps = N/1000, N**(-3), 1/s, s
    theta, xi, p, nu, d = s**6, s**70, s**14, s**12, s**100
    q, eta, back, inner = s**34, s**200, s**46, s**65
    u = inner/N**6
    a = u/(16*k)
    raw, slack, omega, grant = s**260, s**320, s**300, s**310
    gamma = d*theta/100
    chiD = s**180
    # Stock, repayment and setup. k+1 is bounded by 2k.
    below(tau/N, 10**6*eps)
    below(F0, raw, 2*raw/eta)
    below(F0, 3*raw)
    below(F0, raw, 4*raw/q)
    below(F0*tau/(4*N), 100*P*raw/q)
    below(theta**2/10000, p)
    below(p/4, d)
    below(gamma, s**325)
    below(Term()/4, d/(p*theta*xi), gamma, d, d/p)
    below(Term()/4, d/p, s**4)
    below(eps, P*s**24/p, k*back, 30*q, nu)
    below(eps, 2*k*back, 60*q, 4*grant)
    below(s**56/400, inner)
    below(back, 8*s**56)
    below(a, s**66)
    below(inner, u, 2*P*chiD)
    below(a/6, P*chiD, 24*s**76)
    below(a/8, k*2*s**72, k*P*chiD, k*24*s**76)
    below(a/(8*k), slack)
    below(Term()/4, 2*k**3*tau, 4*k**4*q)
    for g in (eta, q):
        beta = back*g/q
        margin = g/(60*k)
        below(margin/6, g*omega/4)
        below(margin/6, k*beta)
        below(margin/6, k*slack)
        below(beta/(4*k), slack)
        below(Term()/4, k**2*tau, k**3*beta, k**2*q/4)

    for lam, tax, chi, move in (
        (s**4, s**(-24), N**12*q, q),
        (s**4, s**(-24), s**56, eta),
        (s**72, s**(-100), chiD, eta)
    ):
        below(lam/4, tax*chi)
        below(tax*chi/3, omega)
        below(Term()/2, 2*lam, tax*chi)
        below(eps, P/tax, nu, 12*theta, 12*theta*xi/lam, 2*grant/lam)
        below(eps, k*back/s**4)
        below(chi/12, u*omega)
        below(chi/3, slack)
        below(F0/(100*k), 2*raw*tax, slack*tax)
        lower = chi/(6_400_000_000*(2*k)**5)
        below(lower, 20*k*move)
        below(lower/k, slack)
        below(Term()/4, k**3*tau, 2*k**3/tax, 2*k**3*u, 40*k**3*move)
        below(F0/(200*k*tax), s**325)
    below(slack/40, s**321)
    below(grant/2, s**325)
    return tested


def marks():
    # Work in tax-scaled integer units. A demand of zero uses only the start.
    # Each prefix tuple has plateaus and represents a nonatomic measure.
    records = [(0, 0, 1, 2, 3), (0, 1, 1, 2, 3), (0, 1, 2, 2, 3)]
    def replies(row, value):
        return [0] if not value else [j for j, v in enumerate(row) if v == value]
    count = Counter()
    for rows in product(records, repeat=2):
        for d0, d1, b0, b1, x0, x1 in product(range(3), repeat=6):
            ds, bs, xs = (d0,d1), (b0,b1), (x0,x1)
            demands = [max(t) for t in zip(ds,bs,xs)]
            for ends in product(*(replies(r,w) for r,w in zip(rows,demands))):
                first = ends.index(max(ends))
                for other in range(4):
                    z = [other, other]
                    z[first] = ds[first]
                    for ext in product(*(replies(r,w) for r,w in zip(rows,z))):
                        a = ext.index(max(ext)) if max(ext)>max(ends) else first
                        j = max(ends+ext)
                        assert rows[a][j] == max(z[a],bs[a],xs[a])
                        assert all(rows[i][j]>=max(demands[i],z[i]) for i in (0,1))
                        count["fixtures"] += 1
                        count["strict extensions"] += max(ext)>max(ends)
                        count["tied final ends"] += max(ext)==max(ends)
                        count["chosen below nonsigned"] += ds[first]<demands[first]
                        count["empty"] += j == 0
    return dict(count)


def neutral():
    """Test a common column deduction with unequal U shares and large outliers.

    Three buyers, common reference row zero, one front and one back.
    The back only has the neutral readers 0 and 1. The units are integer
    multiples of 1/1000. Share range at most 2/1000, threshold 100,
    separation 10 and back error 1 before multiplying by each share.
    """
    rng = Random(2217)
    covers = [m for m in permutations(range(3)) if m[1] < 2]
    checks = wrong = 0
    for low in (0, 500, 998):
        for shares in product(range(low, low+3), repeat=3):
            for near, value in product((-1, 0, 1), (-10**9, 90, 110, 10**9)):
                score = [0, near*shares[1], value*shares[2]]
                deduction = 100*shares[0]
                background = [[rng.randrange(-10**5, 10**5) for _ in shares] for _ in shares]
                def fixed(m):
                    return sum(background[j][i] for j,i in enumerate(m))
                def posted(m, a):
                    return fixed(m) + max(0, score[m[0]]-a) + min(0, score[m[1]])
                owner = max(covers, key=lambda m: posted(m, deduction))
                use_first = score[owner[0]] > deduction
                def physical(m):
                    return fixed(m) + score[m[0] if use_first else m[1]]
                optimum = max(map(physical, covers))
                assert optimum >= max(posted(m,0) for m in covers)-deduction
                assert physical(owner) >= posted(owner, deduction)
                for m in covers:
                    assert physical(m) <= posted(m,0) + 1000
                    if low and (score[m[0]] > 100*shares[m[0]]) != use_first:
                        # 10/3, after allowing 1 unit for the back, exceeds 10/6.
                        assert (optimum-physical(m))*6 > 10*1000
                        wrong += 1
                checks += 1
    assert wrong > 0
    return checks, wrong


if __name__ == "__main__":
    print(precision(), "symbolic bounds")
    print(marks())
    print(neutral(), "neutral tables and wrong-bit matchings")
