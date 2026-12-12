"""Physical tests of adaptive.md with exact measures and interval cuts.

A cell gives all reader masses on a common interval with constant densities.
An ordered piece is a list of cells. Distinct readers can have different
null stretches, across which the simulated cut oracle returns either end.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

cases = Counter()


def mass(piece, reader=0):
    return sum((cell[reader] for cell in piece), Q(0))


def cut(piece, reader, target, late=False):
    # Return physical position as (cell, fraction), including adjacent plateaus.
    if target == 0:
        h = 0
    else:
        for j, cell in enumerate(piece):
            if target < cell[reader]:
                return j, target/cell[reader]
            target -= cell[reader]
            if target == 0:
                h = j+1
                break
        else:
            raise AssertionError("excess target")
    while late and h < len(piece) and piece[h][reader] == 0:
        h += 1
        cases["late plateau"] += 1
    return h, Q(0)


def split(piece, pos):
    j, f = pos
    if f == 0:
        return piece[:j], piece[j:]
    a, b = [[value*scale for value in piece[j]] for scale in (f, 1-f)]
    return piece[:j]+[a], [b]+piece[j+1:]


def take(piece, reader, target, late=False):
    first, rest = split(piece, cut(piece, reader, target, late))
    assert mass(first, reader) == target
    return first, rest


def favorites(grants, bias):
    result = []
    for s in (1, 2):
        scores = [mass(part, s) for part in grants]
        scores[2] += bias
        result.append([l for l in range(3) if scores[l] == max(scores)])
    return result


def pair(pool, light, b, bias, late):
    A, D = take(pool, 0, b, late)
    grants = [A, D, light]
    initial = favorites(grants, bias)
    choice = next(((l, r) for l, r in product(*initial) if l != r), None)
    if choice is None:
        assert initial[0] == initial[1] and len(initial[0]) == 1
        source = initial[0][0]
        if source != 2:
            dest = 1-source
            cases["ordinary transfer"] += 1
        else:
            dest = max((0, 1), key=lambda j: mass(grants[j], 1))
            assert mass(grants[dest], 1) > bias
            cases["light transfer"] += 1
        third = 3-source-dest
        marks = []
        for s in (1, 2):
            scores = [mass(part, s) for part in grants]
            scores[2] += bias
            t = min((scores[source]-scores[dest])/2, scores[source]-scores[third])
            assert t > 0
            if t <= mass(grants[source], s):
                marks.append((cut(grants[source], s, t, late == (s == 1)), s))
            else:
                cases["infeasible second mark"] += 1
                assert source == 2 and s == 2
        pos, winner = min(marks)
        moved, grants[source] = split(grants[source], pos)
        grants[dest] += moved
        updated = favorites(grants, bias)
        assert all(source in row for row in updated)
        choice = [source, source]
        choice[winner-1] = next(j for j in updated[winner-1] if j != source)
    else:
        cases["initial distinct favorites"] += 1
    assert choice[0] != choice[1]
    assert all(l in fav for l, fav in zip(choice, favorites(grants, bias)))
    need_r = 2 in choice
    visible = (next(j for j in (0, 1) if j not in choice) if need_r
               else min((0, 1), key=lambda j: mass(grants[j])))
    return grants[:2], grants[2], visible, need_r


def common(pool, light, a, bias, late):
    m = mass(pool, 1)/a
    assert m > bias
    t = bias + mass(light, 1)
    grants = []
    for _ in range(a-1):
        grant, pool = take(pool, 1, m, late)
        grants.append(grant)
    grants.append(pool)
    if m >= t:
        cases["common regular"] += 1
        visible = min(range(a), key=lambda j: mass(grants[j]))
        assert all(mass(g, 1) == m for g in grants)
        return grants, light, visible, False
    cases["common light"] += 1
    visible = max(range(a), key=lambda j: mass(grants[j]))
    delta = (t-m)/a
    for j in range(a):
        if j != visible:
            extra, light = take(light, 1, delta, late)
            grants[j] += extra
            assert mass(grants[j], 1) == m+delta
    assert mass(light, 1) + bias == m+delta > mass(grants[visible], 1)
    return grants, light, visible, True


def scenario(a, rows, late, synchronized=False):
    k = len(rows[0])
    F, bias, delta, tau = Q(10*k), Q(2), Q(1, 8), Q(1, 16)
    h = (F-(a+2)*bias+delta)/k
    b = h+bias
    # Reference cells have equal length. Each can start or end with
    # a stretch invisible to either outside reader.
    cells = []
    for j in range(k):
        each = [F*row[j]/sum(row) for row in rows]
        if synchronized:
            # Keep all equal-reference cell totals unchanged. Put
            # cell 3's entire mass where the initial light grant lands.
            if j == 2:
                cells.append([[Q(5), Q(0), Q(0)], [Q(5), *each]])
            else:
                cells.append([[Q(10), *each]])
        else:
            cells.append([[Q(5), each[0], Q(0)], [Q(5), Q(0), each[1]]])
    start = max(range(k), key=lambda j: sum(rows[0][(j+i) % k] for i in range(a)))
    if start+a > k:
        cases["wrapped run"] += 1
    ordered = sum(cells[start:]+cells[:start], [])
    pool, rest = take(ordered, 0, a*b, late)
    assert mass(pool, 1) >= a*F/k
    light, exterior = take(rest, 0, h-delta, late)
    assert mass(exterior) == (k-a-4)*h+h+2*b
    if a == 2:
        regular, light, visible, needs_r = pair(pool, light, b, bias, late)
    else:
        regular, light, visible, needs_r = common(pool, light, a, bias, late)
    assert sum((mass(g) for g in regular), mass(light)) == a*b+h-delta
    for s in (0, 1, 2):
        assert sum((mass(g, s) for g in regular), mass(light, s)+mass(exterior, s)) == F

    # Check actual comparisons at i, r, j, i', and group Y.
    lx, first = mass(light), mass(regular[visible])
    if needs_r:
        assert first >= b
        cases["r inside"] += 1
    else:
        assert first <= b and lx == h-delta
        cases["r outside"] += 1
    assert (h if needs_r else lx+delta) == max(h, lx+delta, h-delta+tau)
    assert (first if needs_r else b) == max(h, lx, first, b)
    assert h >= lx
    assert h+bias == b
    cases["complete instances"] += 1


def examples():
    rng = Random(413)
    for a in (2, 3, 7):
        k = a+9
        equal = [1]*k
        for late in (False, True):
            scenario(a, (equal, equal), late)
            for _ in range(240):
                def row():
                    z = [rng.choice([0, 0, 0, 1, 2, 5, 100]) for _ in range(k)]
                    return z if sum(z) else equal
                first = row()
                scenario(a, (first, row() if a == 2 else first), late)
    # Try small concentrated valuations with both plateau choices.
    for i, j, late in product(range(11), range(11), (False, True)):
        scenario(2, ([int(t == i) for t in range(11)],
                     [int(t == j) for t in range(11)]), late)

    for late in (True, False):
        for k in range(11, 25):
            scenario(2, ([1]*k, [1]*k), late, synchronized=True)
    assert cases["light transfer"] >= 28
    # Deliberately make the second light target infeasible. Its value
    # of L and of both alternatives can vanish while the fixed offset
    # still makes L a strict favorite. The first mark must still work.
    pool = [[Q(12), Q(11), Q(0)], [Q(12), Q(9), Q(0)]]
    light = [[Q(9), Q(16), Q(0)]]
    pair(pool, light, Q(12), Q(2), False)

    for category in ("ordinary transfer", "light transfer", "initial distinct favorites",
                     "infeasible second mark", "late plateau", "wrapped run", "r inside",
                     "r outside", "common regular", "common light"):
        assert cases[category], category
    print("Adaptive release passed", dict(sorted(cases.items())))


if __name__ == "__main__":
    examples()
