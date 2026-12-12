"""Rational and finite checks for ballots.md. No third-party dependencies.

These are local interface tests. There is no assumption that every extremal
combination occurs in a single physical execution of the protocol.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product


def thresholds():
    """Test unfavorable error endpoints of the two calls and both exits."""
    count = 0
    for k in (2, 3, 8, 40, 10**4, 10**12):
        n = 1000*k
        a0 = F(1, n**8)
        for r, gap, tau in product(
            (F(1), F(1, 2), F(1, n**8), F(1, n**150)),
            (F(1), F(1, n**2), F(1, n**127)),
            (F(1), F(1, n**90)),
        ):
            alpha = r/n**12
            h = alpha*gap/(100*k)
            rho = h/n
            eps = rho*gap*tau/(100*n**8)
            assert 0 < eps < rho < alpha < r/2-rho
            assert (k+1)*2*eps/(rho-eps) < gap/8
            assert 2*eps/(rho-eps) <= a0
            assert 2*eps <= tau*F(3, 8)*(rho-eps)
            for si in (r, (1+r)/2, F(1)):
                main = si/2-eps
                pool = si/2-alpha-rho-eps
                assert pool >= si/3
                assert a0*si+alpha+3*eps <= 3*a0*main
                assert pool/k-a0*si-4*eps > 2*(rho+eps)
                for m in (1, k):
                    diff = (alpha-eps)*gap/(12*m) - 2*alpha*gap/(96*m)
                    assert diff > h > 2*eps+2*(rho+eps)
                    count += 1
    return count


def complete_market():
    """The winner's own award is compared to every award in this call."""
    cases = 0
    sharp = 0
    for p in range(1, 7):
        for awards in product(range(5), repeat=p):
            total = sum(awards)
            if not total:
                continue
            # By reindexing the complete graph the observer always wins award 0.
            eps = max(awards) - awards[0]
            assert p*(awards[0]+eps) >= total
            # A sharper version drops epsilon on the actual winner.
            assert p*awards[0]+(p-1)*eps >= total
            if eps and p*awards[0]+(p-1)*eps == total:
                sharp += 1
            cases += 1
    # In a sparse comparison graph the same deduction would be false.
    # An unobserved grant can carry all the value of the new stock.
    partial_awards = [0, 0, 1]
    assert max(partial_awards[:2]) == partial_awards[0] == 0
    assert 3*partial_awards[0] < sum(partial_awards)
    assert sharp
    return cases


@lru_cache(None)
def chains(hi, lo, batch):
    """Explore both holder choices and bound all future charges per label."""
    if hi == 0 or lo == 0:
        return 0, 0
    a, b = min(hi, batch), min(lo, batch)
    rounds = excess = 0
    for next_hi, next_lo, removed in ((hi-a, lo, a), (hi, lo-b, b)):
        if next_hi*next_lo:
            assert removed == batch
        steps, overhead = chains(next_hi, next_lo, batch)
        rounds = max(rounds, 1+steps)
        # Number selected minus twice the number of actual closures.
        excess = max(excess, a+b-2*removed+overhead)
    assert rounds <= 1 + (hi+lo)//batch
    assert excess <= 2*batch
    return rounds, excess


def scheduling():
    count = 0
    for k in range(2, 67):
        for batch in range(1, k+1):
            for hi in range(k+1):
                chains(hi, k-hi, batch)
                count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    print("Ballot and reserve inequalities", thresholds())
    print("Complete-market award rows", complete_market())
    print("Mixed-label sizes, batches and sign splits", scheduling())
