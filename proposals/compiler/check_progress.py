"""Check the arbitrary-pivot inequality, including expensive pivot outliers.

The four-reader examples test algebraic implications, not the asymptotic cutoff.
Everything uses integer scales, including nonzero perturbations of both signs.
"""
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "two-child"))
from check_placement import data  # noqa: E402

K = 4
LABELS = range(K)
LAMBDA = 4
RHO = LAMBDA
R = 10**6 * (K+1)**4 * LAMBDA
G = 1600 * (K+1) * R


def holders(matches, h):
    return {m[h] for m in matches}


def graph(matches):
    return [holders(matches, h) for h in LABELS]


def connected(cols):
    component = {0}
    for _ in LABELS:
        for c in cols:
            if component & c:
                component |= c
    return len(component) == K


def spread(z, rows):
    scores = [z[i] for i in rows]
    return max(scores) - min(scores)


def survivor(ps, table):
    w = max(table.values())
    cols = graph([p for p in ps if w-table[p] < LAMBDA])
    matches = [p for p in ps if all(p[h] in cols[h] for h in LABELS)]
    assert matches and all(w-table[p] <= K*LAMBDA for p in matches)
    return cols, matches


def test_one(ps, h, z, count):
    # Make h expensive for the extreme fourth reader. Its incidence in the
    # entrance can survive the f,h exchange despite being absent from G0.
    cols = graph(ps)
    if 3 not in cols[h]:
        return
    flat = [f for f in LABELS if f != h and spread(z, cols[f]) < R]
    if not flat:
        return
    a = {p: -int(p[h] == 3)*G - (p[h] % 2) for p in ps}
    w = max(a.values())
    base, base_ps = survivor(ps, a)
    if not connected(base):
        return
    assert 3 not in base[h]
    count["wide pivot absent outlier"] += 1

    def signed(j, s):
        return {p: a[p]+s*(z[p[j]]-z[p[h]])+s*RHO*((p[j] % 3)-1)
                for p in ps}

    controls = set()
    for f in flat:
        pos, neg = (survivor(ps, signed(f, s))[0] for s in (1, -1))
        if 3 in pos[h] | neg[h]:
            count["outlier reappears"] += 1
        for x in pos[h] & neg[h]:
            controls.add(x)
            assert all(abs(z[p[h]]-z[x]) <= w-a[p]+R+K*LAMBDA+2*RHO
                       for p in ps)
            count["controls"] += 1
    if not controls:
        return
    assert spread(z, base[h]) < G/K
    # Gap at the fourth reader, others form the opposite color.
    assert min(z[3]-z[i] for i in LABELS if i != 3) >= G/K
    mixed = [j for j in LABELS if 3 in base[j] and len(base[j]) > 1]
    assert mixed and h not in mixed
    for j in mixed:
        for s in (1, -1):
            y = signed(j, s)
            high = [p for p in base_ps if (p[j] == 3) == (s == 1)]
            low = [p for p in ps if (p[j] == 3) != (s == 1)]
            assert min(y[p] for p in high) - max(y[p] for p in low) >= (
                G//K - 2*R - 4*K*LAMBDA - 6*RHO
            ) > K*LAMBDA
            count["whole opposing color"] += 1


def main():
    # Verify the slack in the inequalities for several population scales.
    for k in (*range(1, 513), 10**6, 10**100):
        r = 10**6 * (k+1)**4
        g = 1600*(k+1)*r
        delta = 2*k*(2*k+4)
        oscillation = 2*delta+4*k+4
        assert 4*k*oscillation < r
        assert 2*k*(2*r+4*k+4) < g
        assert k*(2*r+5*k+6) < g
    count = Counter()
    for _, ps, _, _ in data(K):
        count["graphs"] += 1
        for h in LABELS:
            for z in ((0, 0, 0, G), (0, R//4, R//2, G)):
                test_one(ps, h, z, count)
    assert count["graphs"] == 6785
    assert all(count[key] for key in ("controls", "outlier reappears",
                                      "whole opposing color"))
    print("Arbitrary-pivot examples", dict(count))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main()
