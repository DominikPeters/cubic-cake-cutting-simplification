"""Finite checks for split.md and exponent audits for suffix.md.

Rows, columns, prices, margins and exponents here use exact arithmetic.
These tests do not simulate the private cuts or prove the asymptotic claims.
"""

from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def choices(audience, values, signs, omega):
    """Return descendant constraints at each internal node."""
    if len({signs[i] for i in audience}) < 2:
        return []
    blocks = []
    for i in sorted(audience, key=values.__getitem__):
        if not blocks or values[i] - values[blocks[-1][-1]] >= omega:
            blocks.append([])
        blocks[-1].append(i)
    assert all(len({signs[i] for i in block}) == 1 for block in blocks)
    tests = []

    def bisect(parts):
        if len(parts) == 1:
            return
        mid = len(parts) // 2
        center = (values[parts[mid-1][-1]] + values[parts[mid][0]]) / 2
        constraints = {}
        for j, block in enumerate(parts):
            for i in block:
                constraints[i] = int(j >= mid)
                assert abs(values[i] - center) >= omega / 2
        tests.append((center, constraints))
        bisect(parts[:mid])
        bisect(parts[mid:])

    bisect(blocks)
    assert len(tests) == len(blocks) - 1
    return tests


def check_tree():
    count = 0
    for p in range(2, 9):
        gap = F(1, 2 * p)
        omega = gap / (4 * p)
        for signs in product((0, 1), repeat=p):
            # Include ties, short chains inside blocks, and repetitions of a sign.
            values = [F(0)]
            for i in range(1, p):
                step = gap if signs[i-1] != signs[i] or i % 3 == 0 else (i % 2)*omega/2
                values.append(values[-1] + step)
            for size in range(1, p + 1):
                for audience in combinations(range(p), size):
                    tests = choices(audience, values, signs, omega)
                    for i in audience:
                        assert sum(i in test for _, test in tests) <= (size-1).bit_length()
                    for i, j in combinations(audience, 2):
                        if signs[i] != signs[j]:
                            assert any(i in t and j in t and t[i] != t[j] for _, t in tests)
                    count += 1
    return count


def check_rematch():
    # The orders of the projection and the signs differ. Unconstrained arms
    # may have arbitrary values. Winners and main-label owners both change.
    rng = Random(345)
    signs = (1, 0, 0, 1, 0, 1, 0, 1)
    p = len(signs)
    values = [F(t, 90) for t in (0, 20, 20, 30, 40, 50, 60, 70)]
    omega = F(1, 9*4*p)
    winners = (1, 2, 0, 5, 3, 4, 7, 6)  # column to buyer
    label = [winners.index(i) for i in range(p)]
    near = [{j, winners[j], (j+3) % p, (j+5) % p} for j in range(p)]
    near[-1] = {6, 7}
    tests = [choices(near[j], values, signs, omega) for j in range(p)]
    m = sum(map(len, tests))
    scale = F(1, 10**6)
    error = omega * scale / (1000*m)
    lead = omega * scale / (5*m)
    tail = lead / 10
    arms = []
    posts = []
    x = []
    for i in range(p):
        row = []
        for j in range(p):
            entries = []
            for c, t in tests[j]:
                if i in t:
                    plus = scale * (1 + (values[i]-c)/2)/(2*m) + rng.choice((-error, error))
                else:
                    # Force a majority of unconstrained choices away from
                    # the projection, including exact indifference.
                    plus = scale * F(rng.choice((0, 1, 1, 2)), 2*m)
                pair = (scale/m - plus, plus)
                assert min(pair) >= 0
                if i in t:
                    assert pair[t[i]] - pair[1-t[i]] > lead
                entries.append(pair)
            row.append(entries)
        arms.append(row)
        x.append([F(int(i in near[j]), 2*p) for j in range(p)])
        posts.append([x[i][j] + sum(map(max, row[j])) for j in range(p)])
    # Local stock gives each actual owner the top post, up to error.
    # The old diagonal assignments are tied at x, prior to posting.
    local = []
    for i in range(p):
        assert max(x[i]) == x[i][i]
        correction = max(posts[i]) - posts[i][label[i]]
        local.append([scale + (correction+error if j == label[i] else 0) for j in range(p)])
    selected = [[int(v[1] > v[0]) for v in arms[winners[j]][j]] for j in range(p)]
    bonus = []
    for i in range(p):
        bonus.append([x[i][j] + local[i][j] + sum(
            v[t] for v, t in zip(arms[i][j], selected[j])) for j in range(p)])
        assert bonus[i][label[i]] == posts[i][label[i]] + local[i][label[i]]
        assert bonus[i][label[i]] >= max(bonus[i])
        # The first market paid into the original column. It suffices to
        # compare with that column after a permutation of the winners.
        assert bonus[i][label[i]] >= x[i][i] >= F(1, 2*p)
        for bank_mass in (F(1, 3), F(1, 2), F(2, 3)):
            # Check a worst-case frozen rival at the old entrance allowance.
            assert bank_mass * bonus[i][label[i]] >= F(1, 9*p)
            assert bank_mass * bonus[i][label[i]] - error - F(1, (1000*p)**10) > 2*tail
            for offer_mass in (bank_mass, 1-bank_mass):
                assert offer_mass*(1-scale-tail-2*error) >= F(1, 4)
    # A different permutation allocates the old main labels. Pick their main
    # table at the permitted error, then attach the bonus *by buyer*.
    main_label = [(i+2) % p for i in range(p)]
    for i in range(p):
        main = [F(1, 3*p) + (error if j != main_label[i] else 0) for j in range(p)]
        complete = [main[main_label[h]] + bonus[i][label[h]] for h in range(p)]
        for h in range(p):
            assert complete[i] >= complete[h]-3*error
            if signs[i] != signs[h]:
                assert complete[i] > complete[h]+2*tail
    return m


def check_exponents():
    # All values through the precision loop are powers of k, in units
    # of 1/10000. Strict inequalities absorb a fixed log or constant.
    b0, trigger, private = 9100, 9400, 9500
    grid, frontier, jump, growth, discount = 9000, 8800, 2400, 1600, 1
    assert 20000 + grid < 20000 + b0
    assert 10000 + private + max(trigger, private) < 20000 + b0
    assert trigger < private and private + 100 < 10000
    # A larger run on an earlier committed residue would exceed the
    # minimum guaranteed bill on a new residue.
    assert 20000 + private > 20000 + b0
    assert 10000 + max(10000 + frontier, 20000-growth) < 20000 + b0
    assert 27600 < 20000 + b0
    # E_t <= const k P^2 A_t (1+c_t+A_t)/a.
    inv_scale = 100 + 1100
    e_per_width = 10000 - 2*grid + inv_scale
    e_abs = e_per_width + 1100
    e_rel = e_per_width + 100
    assert e_abs + growth < -jump and -100-growth > -jump
    # Worst discounted growth occurs no later than n=200. The upper
    # envelope for n>=200 decreases strictly from that point.
    assert discount < 50
    bound = max(min(growth, 10000 - 50*n) + discount*n for n in range(201))
    assert bound <= 1800
    width_per_zeta = -(inv_scale + 100) - jump
    assert e_rel + 1800 <= -4800 < width_per_zeta == -3700
    assert 10000 - jump//2 == frontier
    for c in (100, 137, 1000, 20000, 1000000):
        l0 = 400*c
        cstar = c + (l0+9999)//10000 + 2
        d = 10000*(cstar+2)
        n = d + cstar + 50
        length = 10000*n
        assert F(length, 200) == 50*n
        assert 5*n > 2*(d+100001)+1 + cstar + 1
        assert 2*d+1+4 < 2*n
        assert 20 + F(c, 10) + 4 < F(c, 2)
        assert 2*c+4 < 10*(c+100)
        assert 12*n + 4*n + 3 < 18*n < 30*n
        assert 10*n > 9*n + 8
        assert 32*n + F(c, 10) < 40*n


if __name__ == "__main__":
    check_exponents()
    print("split checks passed for", check_tree(), "audiences and",
          check_rematch(), "choice pairs with two rematchings")
