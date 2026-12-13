"""Exact local examples for the two-child handoff. See handoff.md.

These are tests of the accounting identities under the stated interfaces.
They do not generate a whole protocol execution or assume a positive density.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def spread(values):
    return max(values) - min(values)


def outcome(plateau, scale, third_row, cut):
    # Four readers. In the discarded layout the second of four consecutive
    # grants has a positive left part, a plateau and a positive right part.
    # The attainer sees (1023, 0, 1), the second reader (1021, 1, 2).
    # plateau gives the fraction of the middle interval in the suffix Q.
    k = 4
    theta, d = F(1, 100), F(1, 400)
    x = [F(2)] * k
    q = [F(1), 2 + plateau, F(1), F(1)]
    c = [F(4)] * k
    assert 1021 + (1 - plateau) + q[1] == 1024
    # E has two cells with distinct inherited densities. Readers 0 and 1
    # are named representatives. A nonrepresentative can be null on E.
    held = [(scale/2, scale), (scale, 2*scale/3)] * 2
    if third_row != "positive":
        held[2] = (F(0), F(0))
    if third_row == "null on union":
        x[2] = q[2] = c[2] = F(0)
    old = (F(1, 2), F(3, 4))
    s = [old[0]*a + old[1]*b for a, b in held]
    gap = [old[0]*held[i][0]/s[i] for i in (0, 1)]
    assert gap == [F(1, 4), F(1, 2)]
    union = [a+b+z for a, b, z in zip(x, q, c)]
    assert q[0] == x[0]/2 > 0 and abs(q[1]-x[1]/2) > theta*union[1]

    # Pooling on the source slot can change the first child's grants.
    # The old E stays out of the pool. First and second child may assign
    # different labels to a reader. Check the worst surviving comparison.
    t = F(1, 1024)
    for i, val in enumerate(s):
        first = sum(held[i]) + 1
        second = val
        lead = (2-t)*first - (first-second) - t*second
        assert lead >= (2-2*t)*second >= -2*t*second

    # The two hosts are intact in the source. The suffix lies in the
    # other payment host, never in E. Recompute values in the source.
    indices = [i for i in range(k) if union[i] > 0]
    a = min(x[i]/union[i] for i in indices)
    b = min(q[i]/union[i] for i in indices)
    delta = 1-a-b
    assert delta >= theta/2
    assert all(a*union[i] <= x[i] and b*union[i] <= q[i] for i in range(k))
    u = [val + delta*z for val, z in zip(s, union)]
    if not all(u):
        assert third_row == "null on union" and u[2] == 0
        return "null"
    screens = [[delta*v/total for v, total in zip(row, u)]
               for row in (union, x, q)]
    if max(map(spread, screens)) >= d*theta/8:
        # The old mean on E alone need no longer be the reported mean.
        assert any(old[0]*held[i][0]/u[i] != gap[i] for i in (0, 1))
        return "fresh refund indicator"

    # Revert all provisional swaps and refunds before touching C.
    assert all(val > 0 and z <= val for val, z in zip(s, union))
    assert all(z < d for z in screens[0])
    # Four grants on C. The reference has mass one on the first grant,
    # with a zero-density plateau right at its end. Row 1 can see more.
    grants = [[F(1)]*k for _ in range(k)]
    grants[1][0] += cut
    grants[1][1] -= cut
    assert list(map(sum, grants)) == c
    tol = F(1, 10**14)
    totals = [val+z for val, z in zip(s, c)]
    for i, j in product(range(k), repeat=2):
        if abs(grants[i][j]-c[i]/k) <= tol*totals[i]:
            continue
        grant_means = [row[j]/z for row, z in zip(grants, totals)]
        calibration_means = [v/z for v, z in zip(c, totals)]
        assert max(spread(grant_means), spread(calibration_means)) > tol/2
        return "fresh grant indicator"
    # No provisional refund survives. Inherited rates, physical cell
    # endpoints and both witnessed means survive exactly.
    assert [old[0]*held[i][0]/s[i] for i in (0, 1)] == gap
    return "inherited indicator"


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    positions = [F(i, 8) for i in range(9)]
    sizes = [F(1), F(1000), F(10**9)]
    modes = ["positive", "null on E", "null on union"]
    cases = Counter(outcome(*args) for args in product(positions, sizes, modes, positions))
    assert set(cases) == {"null", "fresh refund indicator", "fresh grant indicator",
                          "inherited indicator"}
    print("Source handoff examples", sum(cases.values()), dict(cases))
