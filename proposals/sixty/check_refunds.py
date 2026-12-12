"""Check the failed-withdrawal substitution with exact arithmetic.

Fixtures start at the withdrawal interface. Rounded colors are synthetic
piecewise-constant profiles satisfying the three-reader moment promises.
They can be arbitrarily inaccurate in every other row. No reachability of
the fixtures from a full trial or implementation of the moment solver is
assumed. Run with assertions enabled, using Python 3.10 or later.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random


def mark(cells, amount, right=False):
    """Cut a unit-cell profile, with an optional far end on interior plateaus."""
    assert 0 <= amount <= sum(cells)
    if not amount:
        return F(0)
    if amount == sum(cells):
        return F(len(cells))
    for j, mass in enumerate(cells):
        if amount < mass or (not right and amount == mass):
            return j + amount / mass
        amount -= mass
    raise AssertionError("mark missing")


def read(cells, position):
    """Prefix value at the chosen physical point."""
    whole = int(position)
    return sum(cells[:whole], F()) + (
        cells[whole] * (position - whole) if whole < len(cells) else F()
    )


def spread(values):
    return max(values) - min(values)


def test_case(k, w, failure, mode, right, rng, counts):
    # Larger than the actual powers, retaining all inequalities used here.
    s = F(1, 100)
    theta, p, d = s**6, s**14, s**22
    gamma = d * theta / 100
    assert p <= theta**2 / 10000 and d <= p / 4
    assert d/(p*theta) == s**2 and s**2 + gamma + d + d/p < F(1, 2)
    assert s**23 + k*s**46 + 30*s**34 < s*p
    assert gamma > s**325

    # Units are local and can all be scaled down together.
    a, f = 0, 1
    reserve = [F(1), F(1)]
    failed = [w, {0: F(), 1: w + 4*theta, 2: 4*w, 3: F(1)}[failure]]
    if failure == 3:
        reserve[f] = F()
    for i in range(2, k):
        reserve.append(F(rng.randrange(4)))
        failed.append(F(rng.randrange(4)))
    if k >= 4:
        reserve[-1] = failed[-1] = F()
    rows = range(k)
    D = [reserve[i] + failed[i] for i in rows]
    C = [F(rng.randrange(4)) for _ in rows]
    C[f] = F() if failure == 1 else abs(failed[f]-w*reserve[f])/(2*theta)
    C[a] = F(10**30) if mode == 2 else F()
    if k >= 4:
        C[-1] = F()
    assert failed[a] == w*reserve[a] > 0
    assert abs(failed[f]-w*reserve[f]) > theta*(C[f]+D[f])

    # One host with four internal unit cells. Its total is common to all.
    host = []
    for i in rows:
        x = p*D[i]
        if mode == 0:
            start = [x, F(), x]
        elif mode == 1:
            start = [x/2, x/2, F()] if i == 2 or k == 2 and i == 1 else [F(1), F(1), F()]
        elif mode == 2:
            start = [x, F(), x] if i == 0 else [2*x, F(1), x]
        else:
            start = [F(), x, F()] if i % 2 else [x, F(), x]
        host.append(start + [10 - sum(start)])
    marks = [mark(host[i], p*D[i], right) for i in rows]
    point = max(marks)
    u = marks.index(point)
    Z = [read(v, point) for v in host]
    assert Z[u] == p*D[u] > 0
    assert all(Z[i] >= p*D[i] for i in rows)
    counts["latest ties"] += marks.count(point) > 1
    counts["changed plateau value"] += any(
        read(v, point) != read(v, max(mark(host[i], p*D[i], not right) for i in rows))
        for v in host
    )
    counts["D zero, Z positive"] += any(not D[i] and Z[i] for i in rows)

    x, y = min(reserve[i]/D[i] for i in (a, f)), min(failed[i]/D[i] for i in (a, f))
    assert x+y <= 1-theta/2
    rates = [x+theta/16, y+theta/16, 2*p]
    h = 1-sum(rates)
    rates.append(h)
    assert h >= theta/4 and 2*p/(h-p) <= theta/100
    named = {a, f, u}
    counts["third rounded reader"] += len(named) == 3

    # Each of R,Q consists of four consecutive colors. Profiles differ
    # across rows. Each payout pool joins one cell from each component.
    colors = []
    for i in rows:
        blocks = []
        for mass in (reserve[i], failed[i]):
            if i in named:
                shift = p*rng.choice((-1, 0, 1))
                fractions = [rates[0]+shift, rates[1]-shift, rates[2]+shift, h-shift]
            elif i % 2:
                fractions = [F(1), F(), F(), F()]
            else:
                fractions = [F(rng.randrange(5)) for _ in range(4)]
                fractions[0] += 1
                fractions = [v/sum(fractions) for v in fractions]
            assert sum(fractions) == 1 and min(fractions) >= 0
            blocks.append([mass*v for v in fractions])
        colors.append(blocks)
    pools = [[[blocks[0][j], blocks[1][j]] for blocks in colors] for j in range(4)]
    HR = [cells[0] for cells in pools[-1]]
    H = [sum(cells) for cells in pools[-1]]
    for i in named:
        for j in range(4):
            assert abs(sum(pools[j][i])-rates[j]*D[i]) <= p*D[i]
        assert abs(HR[i]-h*reserve[i]) <= p*D[i]
    counts["sample zero, D positive"] += any(D[i] and not H[i] for i in rows)

    owners, payouts = [], []
    changes = [[F() for _ in rows] for _ in rows]
    for pool, target in zip(pools, (reserve, failed, Z)):
        feasible = [(mark(pool[i], target[i]), i) for i in rows
                    if D[i] and target[i] <= sum(pool[i])]
        position, b = min(feasible)
        counts["earliest ties"] += sum(v == position for v, i in feasible) > 1
        payout = [read(v, position) for v in pool]
        assert payout[b] == target[b] and D[b]
        for i in rows:
            assert payout[i] <= target[i]
            changes[i][b] += payout[i]-target[i]
        owners.append(b)
        payouts.append(payout)
    assert max(Counter(owners).values()) <= 2
    counts["two positions used"] += len(set(owners)) == 2
    for i in rows:
        assert changes[i][i] == 0 and max(changes[i]) == 0
        counts["comparisons"] += k-1

    B = [Z[i]+H[i] for i in rows]
    W = [C[i]+Z[i]+D[i]-sum(v[i] for v in payouts) for i in rows]
    assert all(C[i]+p*D[i] <= C[i]+B[i] <= W[i] for i in rows)
    strength = max(spread([v[i]/B[i] for i in rows if B[i]]) for v in (Z, HR))
    assert strength >= theta/16

    # A terminal tail, an arbitrary old tail and a dominant old tail.
    for E in ([F()]*k, [F(rng.randrange(8)) for _ in rows],
              [100*(1+W[i])/gamma for i in rows]):
        U = [E[i]+W[i] for i in rows]
        if not all(U):
            assert all(not (E[i]+C[i]+D[i]+Z[i]) for i in rows if not U[i])
            counts["mixed null"] += 1
            continue
        ranges = [spread([v[i]/U[i] for i in rows]) for v in (B, Z, HR, C)]
        if max(ranges) >= gamma:
            counts["measurement"] += 1
        else:
            assert all(B[i] < d*U[i] for i in rows)
            assert C[f] < s**2*U[f]
            for i in rows:
                assert C[i] < (s**2+gamma)*U[i]
                assert E[i] > U[i]/2 and C[i]+D[i] <= E[i]
            counts["restoration"] += 1
    counts["fixtures"] += 1


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    counts = Counter()
    rng = Random(4231)
    for k in range(2, 9):
        for j, failure, mode, right in product(range(1, k), range(4), range(4), (False, True)):
            test_case(k, F(j, k), failure, mode, right, rng, counts)
    assert min(counts.values()) > 0
    assert sum(counts[key] for key in ("measurement", "mixed null", "restoration")) == 3*counts["fixtures"]
    for key in sorted(counts):
        print(key, counts[key])


if __name__ == "__main__":
    main()
