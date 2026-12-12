"""Exact local checks for exchange.md. No simulation of the full protocol."""

from fractions import Fraction
from itertools import permutations, product
from random import Random


def check_common_quota():
    # Hosts are ordered lists of (reference, reader) masses. Reference-null
    # cells may fall on either side of a cut. Enumerate all legal plateau
    # endpoints of a common spare, caching the same choice at repeated targets.
    grants_w = ((0, 7), (3, 2), (3, 1), (0, 0))
    grants_v = ((0, 0), (3, 1), (3, 4), (0, 5))
    for offset in range(8):
        actual_cuts = ((0, 0), (3, 1), (0, offset), (0, 7 - offset), (3, 2))
        marked = [0, 3, len(actual_cuts)]
        measures = {
            sum(a for a, _ in actual_cuts[:m]): sum(b for _, b in actual_cuts[:m])
            for m in marked
        }
        assert measures == {0: 0, 3: 1 + offset, 6: 10}
        for (target, w), (other_target, v) in zip(grants_w, grants_v):
            assert target == other_target
            d = max(abs(w - measures[target]), abs(v - measures[target]))
            assert abs(w - v) <= 2 * d
            assert target in measures
    for target, w, v in ((0, 11, 0), (6, 10, 10), (6, 0, 11)):
        s = measures[target]
        assert abs(w - v) <= 2 * max(abs(w - s), abs(v - s))

    # Both signs are measured against the actual copied base, which may
    # move matching scores by more than the assignment-loss threshold.
    rand = Random(316)
    for k in range(2, 6):
        for _ in range(10):
            w = [[rand.randrange(13) for _ in range(k)] for _ in range(k)]
            v = [[rand.randrange(13) for _ in range(k)] for _ in range(k)]
            s = [rand.randrange(13) for _ in range(k)]
            w[0] = v[0] = [5] * k
            s[0] = 5
            differences = [
                max(abs(x - s[i]) for q in (w[i], v[i]) for x in q)
                for i in range(k)
            ]
            assert differences[0] == 0
            for source, copied in ((w, v), (v, w)):
                z = [source[i][0] - s[i] for i in range(k)]
                assert z[0] == 0
                for i in range(k):
                    for j in range(k):
                        assert abs(w[i][j] - v[i][j]) <= 2 * differences[i]
                for holders in permutations(range(k)):
                    base = sum(copied[i][j] for j, i in enumerate(holders))
                    for sign in (-1, 1):
                        alt = sum(
                            copied[i][j] + sign * z[i] * ((j == 0) - (j == 1))
                            for j, i in enumerate(holders)
                        )
                        assert alt - base == sign * (z[holders[0]] - z[holders[1]])


def check_costs():
    for k in (1, 2, 3, 10000):
        sigma = Fraction(1, (1000 * k) ** 81)
        for exponent, stock in ((24, 34), (24, 200), (100, 200)):
            inv_kt, e0, u = sigma**exponent, sigma**stock, sigma**65
            loss = 6 * sigma + 4 * inv_kt + 4 * e0 + 2 * (inv_kt + u + 20 * e0)
            assert 4 * k**3 * loss < 1


def check_graph():
    # A compressed-size matching-covered witness, followed by a check
    # that its type multiplicities allow genuine dense parameters.
    k = 12
    r, i, j, extra = range(4)
    core = range(k - 4)
    heavy = list(range(k - 6))
    lx, ly = k - 6, k - 5
    bx, by = (k - 4, k - 3), (k - 2, k - 1)
    adj = [set(heavy) for _ in core] + [set(bx) | {lx} for _ in bx]
    adj += [set(by) | {ly} for _ in by]
    adj[r].update((lx, ly, bx[0], by[0]))
    adj[i].update((lx, ly))
    adj[j].add(ly)
    adj[extra].add(lx)
    assert max(sum(label in neighbors for neighbors in adj)
               for label in range(lx, k)) <= 5

    def matching(x_holder):
        owners = [v for v in core if v not in (x_holder, j)]
        owners += [x_holder, j, *bx, *by]
        assert sorted(owners) == list(range(k))
        assert all(label in adj[owner] for label, owner in enumerate(owners))
        return owners

    owners = matching(i)
    for start in range(k):
        seen = {start}
        for _ in range(k):
            seen |= {owners[label] for v in seen for label in adj[v]}
        assert len(seen) == k
    swapped = matching(extra)
    assert swapped[:2] == [r, i]
    swapped[:2] = [i, r]
    assert all(label in adj[owner] for label, owner in enumerate(swapped))
    for size in (2**14, 2**30, 2**100):
        d = size // 1024
        assert d > 6 and size - 6 >= 100 * d


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for n in range(total + 1):
        for rest in compositions(total - n, length - 1):
            yield (n, *rest)


def check_first_reader():
    # A small connected matching-covered survivor has the insertion property.
    k = 5
    survivor = [{j, (j + 1) % k} for j in range(k)]
    for h in range(k):
        for j in range(k):
            assert any(
                assignment[j] == h and all(
                    l in survivor[row] for row, l in enumerate(assignment) if row != j
                )
                for assignment in permutations(range(k))
            )
    # One physical example in exact units, with an adverse sign whose
    # size is below every slack threshold used here.
    delta, eps, account, x, tau = 10, 100_000, 200, 10**6, Fraction(1, 100)
    assert tau < Fraction(account, 1000)
    assert (x - delta) + 2 * delta - tau - (x + delta) == -tau
    # For L_X and L_Y at least two outside readers pay exactly x-eps.
    for slack in (0, tau / 2, tau):
        targets = [x + delta, x, x - eps + slack, x - eps + tau]
        p = min(targets)
        assert all(p <= t for t in targets)
        assert x - p >= eps - tau > 100 * account


def check_mixed():
    # Bins are L_X, L_Y, b_X, b_Y, f, h and everything else. Each b
    # is the label of an outside reader who cannot get its own L.
    # Units are fractions of each arm of size 1/n. The test admits
    # every array satisfying the two necessary outsider inequalities.
    n = 5
    partitions = list(compositions(n, 7))
    counts = []
    for tol in (0, 1, 2):
        feasible = 0
        maximum = 0
        for x, y in product(partitions, repeat=2):
            lost_x = n - x[0] + y[0] - y[2] + x[2]
            lost_y = n - y[1] + x[1] - x[3] + y[3]
            if max(lost_x, lost_y) > tol:
                continue
            feasible += 1
            total_heavy = x[4] + y[4] + x[5] + y[5]
            difference = y[4] - x[4] - y[5] + x[5]
            assert abs(difference) <= total_heavy <= 2 * tol
            maximum = max(maximum, abs(difference))
        assert maximum == 2 * tol
        counts.append(feasible)
    assert counts[0] > 0 and counts == sorted(counts)
    print(f"Mixed case checked {len(partitions) ** 2} arrays at each tolerance."
          f" Feasible counts {counts}.")


if __name__ == "__main__":
    check_common_quota()
    check_costs()
    check_graph()
    check_first_reader()
    check_mixed()
    print("Local quota, signed exchange, affordability and graph checks passed.")
