"""Rational checks for skew.md. Use 0-based indices and smaller test exponents."""
from fractions import Fraction as F
from itertools import accumulate

from check_attach import local_profile


def first_payment(k, t):
    # Independent check of the original median, earlier marks and unmodified tail.
    local_profile(k)
    h, cell = k//2, F(1, k)
    d, x = t**80, t/100
    L = 2*t**8*d/t**60
    tail = k*L*t**70/40
    width = d/(10*k)
    base = L-((k-1)*d+tail)/k
    sizes = [base+d*(j != h) for j in range(k)]
    ends = list(accumulate(sizes))
    assert ends[-1] == k*L-tail

    # The change in cumulative value is a triangular bump at each boundary.
    bumps = []
    for b, pos in enumerate(ends[:-1], 1):
        amount = tail*x*(k-b)/(k-1)
        assert 0 < amount < width  # positive density on both halves
        assert pos == b*L+d*(F(b,k)-(b > h))-b*tail/k
        if b <= h:
            assert b*L+width < pos < b*L+d-width
        else:
            assert b*L-d+width < pos < b*L-width
        assert not bumps or bumps[-1][0]+2*width < pos
        assert pos+width < ends[-1]
        bumps.append((pos, amount))

    def cumulative(y):
        return y+sum(a*max(0, 1-abs(y-p)/width) for p,a in bumps)

    for j in range(k):
        # Cumulative voter marks inside the trim are at 0 or d.
        for y in (j*L, j*L+d, (j+1)*L):
            assert cumulative(y) == y
    paid = [cumulative(b)-cumulative(a) for a,b in zip([0]+ends, ends)]
    assert cumulative(k*L)-cumulative(ends[-1]) == tail
    assert all(abs(a-b) <= t*tail/10 for a,b in zip(paid, sizes))
    prices = [F(0)]+[k*x/(k-1)]*(k-1)
    assert max(prices) <= t
    old = []
    for i in range(k):
        payout = paid if i else sizes
        v = [(cell+d*((j == h)-(i == j))-L+payout[j])/tail for j in range(k)]
        assert max(v)-v[i] > 2
        assert len({a+prices[j] for j,a in enumerate(v) if i != j}) == 1
        old.append([a-max(v) for a in v])
    return prices, old


def second_payment(k, t, prices, old, priced, target):
    h, cell = k//2, F(1, k)
    labels, d = range(k), t**160
    p = prices if priced else [F(0)]*k
    sizes = [cell+y-sum(p)/k for y in p]
    cuts = [F(0)]
    # Cumulative excess at each geometric boundary. Density is 1 on
    # either side, with all discrepancies confined to the middle.
    excess = [[d*((b > h)-(i < b)) for b in range(k+1)] for i in labels]
    for b, value in enumerate(accumulate(sizes[:-1]), 1):
        marks = sorted(value-row[b] for row in excess)
        assert all(abs(y-b*cell) < cell/10 for y in marks)
        cuts.append(marks[(k-1)//2])
        assert cuts[-1] == value
    cuts.append(F(1))
    grants = [[cuts[j+1]-cuts[j]+row[j+1]-row[j] for j in labels] for row in excess]
    deficits = []
    for i,row in enumerate(grants):
        assert sum(row) == 1 and min(row) > cell/2
        virtual = [a-p[j] for j,a in enumerate(row)]
        deficits.extend(max(virtual)-a for a in virtual)
        if priced:
            open_table = {j:a+old[i][j] for j,a in enumerate(row) if j != i}
            assert len({a-d*(j == h) for j,a in open_table.items()}) == 1
            if i != h:
                assert all(open_table[h] > a for j,a in open_table.items() if j != h)
    rho, eta = target**60, target**70
    r = sorted(deficits, reverse=True)[(k+2)//3-1]/rho
    assert r == 2*d/rho and r+max(prices) < cell/10
    L = r*target**8
    tail = k*L*eta/40
    assert d > eta*k*L and tail < L
    payments = [L-((k-1)*d+tail)/k+d*(j != h) for j in labels]
    assert min(payments) > 0 and sum(payments)+tail == k*L
    fresh = [[a-L+payments[j] for j,a in enumerate(row)] for row in grants]
    for i,row in enumerate(fresh):
        virtual = [a-p[j] for j,a in enumerate(row)]
        assert all(max(virtual)-a == d*(i == j) for j,a in enumerate(virtual))
    if not priced:
        # No permutation can undo the common demand for label 0.
        for i in range(1,k):
            assert old[i][0]+min(fresh[i]) > t*tail+max(
                old[i][j] for j in range(1,k) if j != i)+max(fresh[i])
        return

    move = [0]+list(range(2,k))+[1]
    assert sorted(move) == list(labels)
    closed = set()
    for i,row in enumerate(fresh):
        winner = (i+1)%k
        assert move[winner] != i
        actual = {j:a+old[i][move[j]] for j,a in enumerate(row) if move[j] != i}
        for j,a in actual.items():
            lead = actual[winner]-a
            assert lead == d*(j == i)
            if lead >= (2-t)*tail:
                closed.add((i,move[j]))
    assert closed == {(i,move[i]) for i in range(1,k)}


if __name__ == "__main__":
    for k in range(4,21):
        t = F(1,100*k)
        p, old = first_payment(k,t)
        for target in (t,t**2):
            second_payment(k,t,p,old,False,target)
        second_payment(k,t,p,old,True,t)
    print("17 perturbed first payments and 51 second partitions passed.")
