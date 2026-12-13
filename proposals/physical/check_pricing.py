"""Exact arithmetic tests for pricing.md. No RW oracle is simulated."""

from fractions import Fraction as F
from itertools import permutations, product


def tied_back(k):
    # Columns f,d,e,c, followed by pure labels. Rows H,H,B,L, then dummies.
    n = 1000 * k
    u = F(1, 16 * n**12)
    tail = 8 * u / (100 * k * n)
    y = 1 - 16 * u - tail
    a = (y + 4 * u * (k - 2)) / k
    arms = [(9, 7), (9, 7), (8, 8), (7, 9)] + [(9, 7)] * (k - 4)
    adjacency = [(0, 1, 2), (0, 1, 2), (1, 2), (0, 1, 3)] + [
        (j,) for j in range(4, k)
    ]
    initial = [0, 2, 1, 3] + list(range(4, k))
    winner = list(range(k))
    for assignment in (initial, winner):
        assert sorted(assignment) == winner
        assert all(j in adjacency[i] for i, j in enumerate(assignment))
    grants = []
    for i, pair in enumerate(arms):
        post = max(pair) * u
        if i in (0, 1):
            row = [a, a] + [a - 4 * u] * (k - 2)
        else:
            c = (y + 2 * post) / k
            row = [c - post, c - post] + [c] * (k - 2)
        assert min(row) > 0 and sum(row) == y
        added = [post, post] + [F(0)] * (k - 2)
        numerical = [x + z for x, z in zip(row, added)]
        assert numerical[winner[i]] == max(numerical)
        assert numerical[winner[i]] >= max(added) + y / (2 * k)
        assert max(added) - added[initial[i]] <= 3 * F(1, n**8) * y
        grants.append(row)
    for flip in (0, 1):
        for i in (0, 1):
            actual = grants[i].copy()
            for j in (0, 1):
                actual[j] += u * arms[i][j ^ flip]
            assert actual[flip] - max(actual[:flip] + actual[flip + 1 :]) == 2 * u
            assert 2 * u > 2 * tail


def monotone_correction():
    """Exhaustive comparison with the pairwise order criterion, including ties."""
    total = feasible = 0
    for r in product((1, 2, 3), repeat=4):
        for d in product((-1, 0, 1), repeat=4):
            order_ok = all(
                (r[i] - r[j]) * (d[i] - d[j]) >= 0
                for i in range(4) for j in range(i)
            )
            weight = sum(x * y for x, y in zip(r, d))
            best = max(sum(x * y for x, y in zip(r, perm)) for perm in permutations(d))
            assert (weight == best) == order_ok
            if order_ok:
                order = sorted(range(4), key=lambda i: (d[i], r[i]))
                phi = [0] * 4
                for i, j in zip(order, order[1:]):
                    phi[j] = phi[i] + r[i] * (d[j] - d[i])
                assert all(
                    r[i] * (d[i] - d[j]) - phi[i] + phi[j] >= 0
                    for i in range(4) for j in range(4)
                )
                feasible += 1
            total += 1
    return total, feasible


def prefix_reversal(base):
    """Use two symmetry classes to check an arbitrarily large market exactly."""
    k = base**100
    a = F(1, 10**5 * base)
    b = base**25
    s = a / (10**4 * b**2)
    p = a / (10**6 * b * base**50)
    cap = s * b + 3 * p
    t = 1 - 4 * a
    d0 = s / (8 * a)
    d = [d0 - p / 4, d0 - p / 2]
    sizes = [k // 2 - 1, k // 2 + 1]
    assert p < d0 and max(d) + p < cap and cap + p < a
    assert 1 / (3 * a) < b
    assert s * (1 / (3 * a * k) + (s / (3 * a) + p) / (24 * a**2)) < p / 8

    def prefix(index, target, ceil):
        # Divide [0,t+d] and [t+d,1] into P-cells plus a final remainder.
        pivot = t + d[index]
        start, end = (F(0), pivot) if target < pivot else (pivot, F(1))
        whole = start + ((target - start) // p) * p
        return min(end, whole + p) if ceil and whole < target else whole

    kept = [prefix(i, t + cap, True) for i in range(2)]
    for _ in range(3):
        total = sum(n * (1 - q) for n, q in zip(sizes, kept))
        r = [n / total for n in sizes]
        assert total >= 3 * k * a and max(r) < b
        new = [prefix(i, t + s * r[i], False) for i in range(2)]
        assert all(new[i] <= kept[i] for i in range(2))
        if new == kept:
            break
        kept = new
    else:
        raise AssertionError("prefixes failed to stabilize")
    assert [q - t for q in kept] == d
    assert all(abs(s * r[i] - d0) < p / 8 for i in (0, 1))
    assert r[0] < r[1] and d[0] > d[1]
    loss = p / (10 * k)
    gain = (r[1] - r[0]) * (d[0] - d[1]) - r[0] * loss
    assert gain == (p / 2 - sizes[0] * loss) / total > 0


if __name__ == "__main__":
    for k in range(4, 53):
        tied_back(k)
    tests, supported = monotone_correction()
    for parameter in (4, 6, 8, 10, 20, 100, 1000):
        prefix_reversal(parameter)
    print(f"49 tied-back markets, {tests} order tests ({supported} supported), 7 prefix reversals")
