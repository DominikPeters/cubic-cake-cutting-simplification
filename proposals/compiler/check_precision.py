"""Check nonnegative monomial bounds and the reference-held probe.

For N >= 1000, T >= 40, B >= T + 41, substitution at T=40, B=81
suffices only once the two slopes and the resulting exponent have
been checked. This file verifies a list of such bounds. The reduction
from the protocol to the bounds remains a mathematical argument.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product


@dataclass(frozen=True)
class Term:
    """A positive coefficient times N^p * sigma^s * tau0^t."""
    c: F = F(1)
    p: int = 0
    s: int = 0
    t: int = 0

    def __mul__(self, other):
        if not isinstance(other, Term):
            other = Term(F(other))
        return Term(self.c*other.c, self.p+other.p, self.s+other.s, self.t+other.t)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        assert isinstance(exponent, int)
        return Term(self.c**exponent, self.p*exponent, self.s*exponent, self.t*exponent)

    def __truediv__(self, other):
        if not isinstance(other, Term):
            other = Term(F(other))
        return self*other**(-1)

    def __rtruediv__(self, other):
        return self**(-1)*other

    def upper(self):
        assert self.c > 0 and self.s >= 0 and self.t + self.s >= 0, self
        power = self.p - 81*self.s - 40*self.t
        assert power <= 0, self
        return self.c / 1000**min(20, -power)


def sizes():
    tested = 0

    def below(rhs, *lhs):
        nonlocal tested
        assert lhs
        assert sum((x/rhs).upper() for x in lhs) < 1, (lhs, rhs)
        tested += 1

    N, s, tau = Term(p=1), Term(s=1), Term(t=1)
    k, F0, P, eps = N/1000, N**(-3), 1/s, s
    theta, rho, nu, d = s**6, s**6/4, s**12, s**22
    q, eta = s**34, s**125
    back, inner = s**46, s**65
    u = inner/N**6
    a, h = u/(16*k), u/N**8
    raw, cap, omega, grant = s**260, s**320, s**300, s**310
    tmin = tau/N
    below(tmin, 10**6*eps)
    below(eps/(100*k), theta)
    below(eps*rho, nu)
    below(theta/4, d)
    below(eps*rho/(1000*k**2), q)
    below(eps*rho, 20*q)
    below(F0*tmin/4, 100*P*raw/q)
    below(F0, raw, 2*raw/eta)
    below(a, h)
    below(h, s**66)
    below(eps, 20*eta, a)
    below(q/(240*k*(2*k)), back)
    below(eps*rho*s**4, k*back)
    below(back, 8*s**56)
    below(s**56/400, inner)
    below(h/1000, k*s**72, 8*k*P*s**110)
    below(a/(8*k), 12*s**72, 8*P*s**110)
    below(a/6, 8*P*s**110, 4*s**72)
    below(tmin, 16*eps)
    for g in (eta, q):
        beta = back*g/q
        kappa = beta/(4*k)
        below(g/(240*k*(2*k)), beta)
        below(Term()/4, 15*k*k*eps, k**3*back, k*k*q/4, k*kappa)
        below(kappa/k, cap)
    below(a/(8*k), cap)
    below(Term()/4, 15*k**3*eps, 4*k**4*q, k**2*a)
    for e, tax, trigger, move in (
        (s**4, s**(-24), N**12*q, q),
        (s**4, s**(-24), s**56, eta),
        (s**72, s**(-100), s**110, eta),
    ):
        lam = rho*e
        below(eps, e)
        below(eps*lam, P/tax)
        below(Term()/100, 2*tax*trigger)
        below(eps, 8*P*trigger)
        below(lam, omega)
        below(tax*trigger, omega)
        below(e*trigger/tax, omega)
        below(eps*lam/4, grant)
        below(F0/(100*k), 2*raw*tax, cap*tax)
        lower = trigger/(6_400_000_000*(2*k)**5)
        below(lower, 20*k*move)
        below(lower/k, cap)
        below(Term()/4, k**3*tau, 2*k**3/tax, 40*k**3*move, k**2*trigger)
        below(F0/(200*k*tax), s**325)
    below(cap/40, s**321)
    below(1/(2*P), s**321)
    below(tmin*s**321/10, s**323)
    for gap in (s**323, d*theta/8, omega, grant/2, a/8, raw/6, 2*raw/q):
        below(gap, s**325)
    below(rho*s**325/(1000*k*k), s**333)
    return tested


def probe():
    # C-normalized values. The holder sees exactly a. A rival's loss
    # can be unbounded, which only helps this matching.
    counts = [0, 0]
    a = F(1, 10**8)
    eps = F(1, 10**6)
    eta = a**2
    choices = (0, a/2, 9*a/10, a, 11*a/10, 2*a, F(1), F(10**20))
    for left, right, caller, shift in product(choices, choices, range(3), (-1, 0, 1)):
        values = [left, right]
        values.insert(caller, a)
        shares = [z/(1+z) for z in values]
        # Bound every change from the host relocation by 20 eta.
        for i, z in enumerate(values):
            for rival in set(range(3)) - {i}:
                loss = z*(int(i == caller) - int(rival == caller))
                total = 15*eps + shift*20*eta + loss
                assert total <= 16*eps*(1+z)
        fails = max(shares)-min(shares) > a/8
        counts[int(fails)] += 1
        if not fails:
            assert all(a/2 <= z <= 2*a for z in values)
    assert min(counts) > 0
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    print("Uniform monomial inequalities", sizes())
    print("Probe cases, pass and measure", *probe())
