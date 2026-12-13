"""Check the pivot, triple and two-sign inequalities on four-pair graphs."""
from itertools import permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "two-child"))
from check_placement import data  # noqa: E402

K = 4
LABELS = range(K)
PERMS = list(permutations(LABELS))


def span(values):
    return max(values) - min(values)


def triples():
    graphs = cases = dirty = 0
    profiles = [z for z in product(range(3), repeat=K) if min(z) == 0 and max(z)]
    for edges, ps, _, _ in data(K):
        graphs += 1
        for z in profiles:
            ranges = [span([z[p[j]] for p in ps]) for j in LABELS]
            h = max(LABELS, key=ranges.__getitem__)
            assert K * ranges[h] >= span(z)
            j, f, q = other = [j for j in LABELS if j != h]
            if not edges[j] & edges[f] & edges[q]:
                continue
            bound = max(span([z[p[i]] - z[p[h]] for p in ps]) for i in other)
            assert all(ranges[i] <= 4*K*bound for i in other)
            assert ranges[h] <= (4*K+1)*bound
            cases += 1
            if all(edges[i] != (1 << K)-1 for i in other):
                dirty += 1
    assert graphs == 6785 and dirty
    return graphs, cases, dirty


def signs():
    # The entrance is complete. Its exact optimal matching face is the chosen
    # covered subgraph G0. Allow missing base incidences back in either order.
    tested = common = revived = narrow = 0
    for edges, ps, _, _ in data(K):
        for z in ((0, 0, 1, 2), (0, 2, 3, 11), (0, 1, 10, 25)):
            widths = [span([z[p[j]] for p in ps]) for j in LABELS]
            h = max(LABELS, key=widths.__getitem__)
            a = {p: -sum(3 for j in LABELS if not (edges[j] >> p[j]) & 1) for p in PERMS}
            for j in LABELS:
                if j == h:
                    continue
                y = {p: z[p[j]] - z[p[h]] for p in PERMS}
                base = [y[p] for p in ps]
                keep = {}
                for sign in (1, -1):
                    scores = {p: a[p] + sign*y[p] + ((p[j]+p[h]+sign) % 3 - 1) for p in PERMS}
                    best = max(scores.values())
                    keep[sign] = [p for p in PERMS if best-scores[p] <= K]
                    revived += int(any(a[p] < 0 for p in keep[sign]))
                tested += 1
                plus = {p[h]: p for p in keep[1]}
                minus = {p[h]: p for p in keep[-1]}
                for reader in plus.keys() & minus.keys():
                    common += 1
                    top, bottom = y[plus[reader]], y[minus[reader]]
                    # Lambda=rho=1, base deficit is zero in this example.
                    assert max(base) <= top + K + 2
                    assert min(base) >= bottom - K - 2
                    holders = [{p[j] for p in keep[sign]} for sign in (1, -1)]
                    if any(len(rows) <= K//2 for rows in holders):
                        continue
                    delta = max(span([z[i] for i in rows]) for rows in holders)
                    assert abs(top-bottom) <= 2*delta
                    assert span(base) <= 2*delta + 4*K + 4
                    narrow += 1
    assert revived and narrow
    return tested, revived, common, narrow


def constants():
    for k in (*range(2, 513), 10**6, 10**100):
        delta = 2*k*(2*k+4)
        bound = 2*delta + 4*k + 4
        g = 1600*10**6*(k+1)**5
        assert k*(4*k+1)*bound < g


if __name__ == "__main__":
    constants()
    print("Covered bases, pivot triples, triples with every partner missing an edge", triples())
    print("Sign pairs, orders reviving edges, common pivot readers, majority comparisons", signs())
