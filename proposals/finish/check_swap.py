"""Exact arithmetic for the two-piece settlement, including nontrivial rematches."""

from fractions import Fraction as F
from itertools import permutations
from random import Random


def support(rows, group):
    def value(order):
        return sum(rows[i][j] for i, j in zip(group, order))
    winner = dict(zip(group, max(permutations(group), key=value)))
    price = {j: F(0) for j in group}
    for _ in range(len(group) - 1):
        old = price.copy()
        for i, j in winner.items():
            price[j] = max(rows[i][h] + old[h] - rows[i][j] for h in group)
    for i, j in winner.items():
        assert rows[i][j] + price[j] == max(rows[i][h] + price[h] for h in group)
    return winner, price


def trial(m, r, z, rng, common=False):
    k = m + r
    A, B = tuple(range(m)), tuple(range(m, k))
    q, p = A[0], B[0]
    gamma = 1-z
    error = gamma**2 / (10000*k**3)
    rows = []
    # The large common base ensures that the recorded packets can be
    # physically removed. Every off-packet entry can be realized on a
    # separate interval with its own density in each reader.
    for i in range(k):
        pattern = i if not common else int(i in B)
        group = A if i in A else B
        favorite = group[(group.index(i)+1) % len(group)]
        row = [F(5) + F((pattern*j + j) % 11, 50*k)*error for j in range(k)]
        if not common and rng.randrange(2):
            row[favorite] += error/(2*k)
        rows.append(row)
    assert sum(max(row) - row[i] for i, row in enumerate(rows)) <= error
    ma, u = support(rows, A)
    mb, v = support(rows, B)
    matching = {**ma, **mb}
    assert max(list(u.values())+list(v.values())) <= error
    lam = (1+z)/2
    s = gamma/(r+m*lam)
    t = lam*s
    left = {j: t+u[j]+z*(j == q) for j in A}
    left[p] = 1 - sum(left.values())
    assert left[p] == r*s - sum(u.values()) and min(left.values()) > 0

    # Real P values in B include a nonzero physical error at the exceptional
    # label. Test both signs of this error. Deviations cancel in every row.
    delta = rng.choice((-1, 1))*error
    read_p = {}
    for i in B:
        actual = left.copy()
        actual[p] += delta
        actual[q] -= delta
        if not common and m >= 3:
            perturb = rng.choice((-1, 0, 1))*error
            actual[1] += perturb
            actual[2] -= perturb
        assert sum(actual.values()) == 1 and min(actual.values()) >= 0
        read_p[i] = actual
    x = read_p[p][p]
    sp = (x-sum(v.values()))/r
    assert abs(sp-s) <= (k+1)*error/r
    right = {j: sp+v[j] for j in B if j != p}
    right[p] = 1 - sum(right.values())
    assert min(right.values()) > 0
    read_q = {}
    for i in A:
        actual = {j: z*right[j] for j in B}
        for j in B[1:]:
            perturb = z*error*(1 if common else rng.choice((-1, 1)))
            actual[j] += perturb
            actual[p] -= perturb
        assert sum(actual.values()) == z and min(actual.values()) >= 0
        read_q[i] = actual

    for i, row in enumerate(rows):
        new = row.copy()
        new[p] -= 1
        new[q] -= z if i in A else 1
        assert min(new) >= 0
        for j, amount in (left if i in A else read_p[i]).items():
            new[j] += amount
        for j, amount in (read_q[i] if i in A else right).items():
            new[j] += amount
        assert sum(new) == sum(row)
        own = new[matching[i]]
        assert own == max(new)
        opposite = B if i in A else A
        assert own - max(new[j] for j in opposite) > gamma**2/(4*k)
        for j in A if i in A else B:
            assert new[j] - row[j] == (t+u[j] if i in A else sp+v[j])
    # With two B labels the required common increment changes with delta.
    if r >= 2:
        assert sp != (left[p]-sum(v.values()))/r
    return int(any(i != j for i, j in matching.items()))


def packet_scales():
    count = 0
    for k in range(4, 55):
        for scale in (2, 10, 100, 400):
            rho = F(1, k*10**scale)
            delta = rho/(10**6*k**4)
            assert rho < F(1, 4*k)
            assert k*delta/rho <= F(1, 40000*k**3)
            for a, b in ((rho, F(1,k)+delta), (rho/2, F(1,k)-delta)):
                prefix_density = rho/a
                remainder_density = (b-rho)/(F(1,k)-a)
                assert prefix_density in (1, 2) and remainder_density > 0
                assert a*prefix_density+(F(1,k)-a)*remainder_density == b
            count += 1
    return count


if __name__ == "__main__":
    rng = Random(27189)
    cases = changed = 0
    for m in range(1, 6):
        for r in range(1, 6):
            for z in (F(0), F(1, 100), F(1, 2), F(9, 10), 1-F(1, 10**8)):
                for i in range(6):
                    changed += trial(m, r, z, rng, common=i < 2)
                    cases += 1
    assert changed > 0
    print(cases, "two-piece payments,", changed, "rematchings,",
          packet_scales(), "relative-scale fixtures")
