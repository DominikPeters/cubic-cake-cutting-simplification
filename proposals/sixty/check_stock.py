"""Exact local checks for stock.md. Run with Python 3.10+ and assertions.

The projection examples quantify over all real backgrounds of two-row
fixtures. The larger permutation tests use finite synthetic tables. No
oracle, global schedule or full valuation family is simulated.
"""

from itertools import permutations, product


def eliminate(system):
    """Eliminate x[0] from rows (coefficients, RHS, strict) by cross multiplying."""
    out = {(a[1:], b, s) for a, b, s in system if a[0] == 0}
    pos = [row for row in system if row[0][0] > 0]
    neg = [row for row in system if row[0][0] < 0]
    for (p, b, s), (q, d, t) in product(pos, neg):
        coeff = tuple(p[0] * y - q[0] * x for x, y in zip(p[1:], q[1:]))
        out.add((coeff, p[0] * d - q[0] * b, s or t))
    return out


def feasible(system, n):
    for _ in range(n):
        system = eliminate(system)
    return all(0 < b or (b == 0 and not strict) for _, b, strict in system)


def bad_alternating_offsets(shift):
    """Project the negation of a sufficient 2-by-2 calibrated guarantee.

    Order variables as g_0,g_1,v_0,v_1,t. Matched modeled advantages sum
    to +/- (t+shift). The arbitrary column grants have cancelled. A bad
    matching has true gap sum < 10 using the very permutation posted for
    this orientation. If this never happens the competing matching loses
    at least 10. With all true gaps >= -2, normalized by 1000, support
    and the raise cost less than one quarter.
    """
    disjuncts = []
    for matching, bit0, bit1 in product((-1, 1), range(2), range(2)):
        eq = (1, 1, 0, 0, -matching)
        rows = [
            (eq, matching * shift, False),
            (tuple(-x for x in eq), -matching * shift, False),
            ((-1, 0, 0, 0, 0), 1, False),
            ((0, -1, 0, 0, 0), 1, False),
            ((0, 0, -1, 0, 0), 2, False),
            ((0, 0, 0, -1, 0), 2, False),
            ((0, 0, 1, 1, 0), 10, True),
        ]
        # g_i >= 40 implies v_i >= 40/2 - 1.
        for i, bit in enumerate((bit0, bit1)):
            coeff = [0] * 5
            coeff[2 * bit + i] = 1 if not bit else -1
            rows.append((tuple(coeff), 40 if not bit else -19, not bit))
        for _ in range(4):
            rows = eliminate(rows)
        disjuncts.append(rows)
    return disjuncts


def projection():
    """Probe both strict and closed boundaries of the quantified tests."""
    cases = 0
    for shift in (0, 1, 79, 80, 81, 300, 10**12):
        right, left = map(bad_alternating_offsets, (shift, -shift))
        overlaps = [feasible(a | b, 1) for a, b in product(right, left)]
        # A common bad t means neither orientation covers that background.
        assert any(overlaps) == (shift < 80)
        cases += len(overlaps)
    # A second example at funding. An arbitrary baseline difference t
    # and a normalized movement z at a single exceptional reader. Can
    # |t| and |t+z| both be strictly below the loss threshold 10?
    for sign, z_min in product((-1, 1), (0, 1, 19, 20, 21, 30)):
        rows = [
            ((1, 0), 10, True), ((-1, 0), 10, True),
            ((1, 1), 10, True), ((-1, -1), 10, True),
            ((0, -sign), -z_min, False), ((0, sign), 40, False),
        ]
        assert feasible(rows, 2) == (z_min < 20)
        cases += 1
    return cases


def common_second_site():
    """Every legal score sign narrowing, including collapses to zero."""
    count = 0
    for n in range(2, 7):
        for first in (-1, 1):
            for rest in product((-1, 0, 1), repeat=n-2):
                signs = (0, first) + rest + (0,)
                j = next(h for h in range(1, n) if signs[h+1] != first)
                # Choose j once before enumerating either converted table.
                # Universal validity in one slot implies simultaneous
                # validity in two independent slots with these raw signs.
                for mag in product((1, 2), *[(0, 1, 2)] * (n-2)):
                    z = (0,) + tuple(a*b for a, b in zip(signs[1:-1], mag)) + (0,)
                    initial = z[0] - z[1]
                    mate = z[j] - z[j+1]
                    assert mate * initial <= 0
                    assert abs(initial - mate) >= 1
                    count += 1
    return count


def assignments(edges):
    return [m for m in permutations(range(len(edges)))
            if all(j in edges[i] for i, j in enumerate(m))]


def success(edges, matchings, table, scale, kappa):
    """Numerical criterion for bounded genuine k with all labels public."""
    weights = {m: sum(table[i, j] for i, j in enumerate(m)) for m in matchings}
    optimum = max(weights.values())
    short = sum(max(table[i, j] for j in row) for i, row in enumerate(edges)) - optimum
    assert short >= 0
    losses = {(i, j): optimum - max(value for m, value in weights.items() if m[i] == j)
              for i, row in enumerate(edges) for j in row}
    return 4*len(edges)*(short+kappa) <= scale, losses


def penalty_tables(edges, matchings, penalties):
    for m in matchings:
        rivals = [(i, j) for i, row in enumerate(edges) for j in row if j != m[i]]
        for values in product(penalties, repeat=len(rivals)):
            table = {(i, j): 0 for i, j in enumerate(m)}
            table.update({ij: -v for ij, v in zip(rivals, values)})
            yield m, table


def neutral_test():
    """One large arm. One small back. Two more arms occupy the same label."""
    edges = ((0, 1), (0, 1, 2), (0, 1, 2))
    matchings = assignments(edges)
    count = changed = 0
    kappa = 200
    for high, tail in product((3000, 10**8), (-1, 0, 1)):
        z = (high, 0, tail)
        # Relative to a common background all arms except the first
        # have value zero. Two unused identical slots at label 1.
        posts = {(i, j): (max(z[i], 0) if j == 0 else min(z[i], 0) if j == 2 else 0)
                 for i, row in enumerate(edges) for j in row}
        for m, v in penalty_tables(edges, matchings, (0, 1, 499, 1001)):
            def physical(target):
                return {ij: val - posts[ij] + (z[ij[0]] if ij[1] == target else 0)
                        for ij, val in v.items()}

            # The weakly positive tail row may hold the front, too.
            old_target = 0 if z[m.index(0)] > 0 else 2
            old = physical(old_target)
            assert all(old[i,j] >= v[i,j] for i, j in enumerate(m))
            assert all(old[ij] <= v[ij] + 1 for ij in v)
            shifted = max(matchings, key=lambda a: sum(v[i,j] for i,j in enumerate(a))
                          - min(500, max(z[a.index(0)], 0)))
            target = 0 if shifted[0] == 0 else 2
            changed += old_target != target
            affordable, losses = success(edges, matchings, physical(target), 10**6, kappa)
            assert affordable
            wrong = [i for i in range(3) if (i == 0) != (target == 0)]
            assert min(losses[i, 0] for i in wrong) >= 499
            count += 1
    assert changed > 0
    return count, changed


def funded_test():
    """Two adjacent heavy sites and two pendant rows on small fixtures."""
    edges = ((0, 1, 2), (0, 1, 3), (0, 2), (1, 3))
    matchings = assignments(edges)
    count = needed = 0
    for p, q in product((-30, 0, 30), repeat=2):
        if p == q == 0:
            continue
        for m, base in penalty_tables(edges, matchings, (0, 1, 30)):
            swapped = dict(base)
            swapped[2, 0] -= p
            swapped[3, 1] += q
            full = []
            for table in (base, swapped):
                affordable, losses = success(edges, matchings, table, 10**6, 10)
                full.append(affordable and max(losses.values()) >= 10)
            assert any(full)
            needed += not full[0]
            count += 1
    assert needed > 0
    return count, needed


def precision():
    """Bound monomials using N >= 1000 and sigma <= N^(-81)."""
    def small(factor, n_power, sigma_power):
        assert sigma_power >= 0 and factor > 0
        gap = 81*sigma_power - n_power
        return gap >= 0 and factor < 1000**min(gap, 20)

    count = 0
    for s in range(69):
        # P/K <= epsilon lambda. Multiply by 4 to clear its denominator.
        assert small(4, 0, (23+s) - (11+s))
        assert small(8, 0, (32+s) - 1)
        assert all(small(c, 0, t-17) for c,t in ((3,23+s), (3,23+s), (90,34)))
        assert small(200, 3, 260-24-s)
        assert small(200, 4, 260-24-s)
        # kappa <= Lambda for all integers.
        assert small(6400000000, 5, 200-(33+s))
        count += 1
    for s,b in ((0, 34), (23,125), (68,125)):
        assert small(1, 12, b-33-s)
    assert small(4, 1, 46-23)
    assert small(12, 0, 72-66)
    assert small(1000, 1, 72-66)
    assert small(400, 0, 65-56)
    assert small(2, 1, 200-137)
    return count


if __name__ == "__main__":
    assert __debug__
    print("precision choices", precision())
    print("projected strict and weak systems", projection())
    print("converted-cycle tables", common_second_site())
    print("neutral tables and changed orientations", *neutral_test())
    print("funded tables and required swaps", *funded_test())
