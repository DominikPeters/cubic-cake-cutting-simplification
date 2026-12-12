"""The missing-reader construction in ordered.md, using actual suballocations."""
from collections import Counter
from fractions import Fraction as Q
from itertools import chain, product
from random import Random

from check_favorites import Cake
from check_groups import Trial

counts = Counter()


def dependence(columns):
    rows = [list(map(Q, coord)) for coord in zip(*columns)]
    pivots = []
    for c in range(len(columns)):
        r = len(pivots)
        lead = next((t for t in range(r, len(rows)) if rows[t][c]), None)
        if lead is None:
            continue
        rows[lead], rows[r] = rows[r], rows[lead]
        rows[r] = [v/rows[r][c] for v in rows[r]]
        for j in range(len(rows)):
            if j != r:
                rows[j] = [u-rows[j][c]*v for u, v in zip(rows[j], rows[r])]
        pivots.append(c)
    free = next(c for c in range(len(columns)) if c not in pivots)
    d = [Q(0)]*len(columns)
    d[free] = Q(1)
    for r, c in enumerate(pivots):
        d[c] = -rows[r][free]
    return d


def small_part(rows, t):
    """Refine fractional intervals and preserve all four target readings."""
    cake = Cake([tuple(row)+(0,) for row in rows])
    mass = lambda span: [cake.value(g, span) for g in range(4)]
    active = [(cake.whole, t)]
    final = [[], []]
    loss = Q(4)
    while loss > t/2:
        new = []
        for span, coeff in active:
            cuts = set(span)
            for g, v in enumerate(mass(span)):
                if v:
                    cuts.add(cake.cut(g, span, v/2, g % 2, counts))
            ends = sorted(cuts)
            new.extend([((x, y), coeff) for x, y in zip(ends, ends[1:])])
        active = new
        while len(active) > 4:
            items = active[:5]
            d = dependence([mass(z) for z, _ in items])
            step = min(((1-w) if v > 0 else -w)/v
                       for (_, w), v in zip(items, d) if v)
            active = active[5:]
            for (z, w), v in zip(items, d):
                w += step*v
                assert 0 <= w <= 1
                if w == 0 or w == 1:
                    final[int(w)].append(z)
                else:
                    active.append((z, w))
        loss /= 2
    final[0].extend(z for z, _ in active)
    x = Q(0)
    for lo, hi in sorted(chain(*final)):
        assert lo == x
        x = hi
    assert x == cake.whole[1]
    for g, total in enumerate(mass(cake.whole)):
        assert t*total/2 <= sum(cake.value(g, z) for z in final[1]) <= t*total

    def cells(parts):
        out = []
        for lo, hi in parts:
            while lo < hi:
                end = min(hi, Q(int(lo)+1))
                out.append(mass((lo, end)))
                lo = end
        return out
    counts["small cuts"] += 1
    return cells(final[0]), cells(final[1])


def suballocation(rows, who, multiplicity, people, totals):
    """Divide among at most three types, then return copies to real people."""
    indices = sorted(who)
    assert 1 <= len(indices) <= 3
    owners = [p for g in indices for p, h in enumerate(people)
              if g == h for _ in range(multiplicity[g])]
    sizes = [sum(people[p] == g for p in owners) for g in indices]
    sizes += [0]*(3-len(indices))
    projected = [tuple(row[g] for g in indices)+(0,)*(3-len(indices)) for row in rows]
    sub = Trial(projected, sizes, (True, False, True))
    if len(indices) == 1:
        sub.single(sub.all, 0)
    elif len(indices) == 2:
        sub.two(sub.all, 0, 1)
    else:
        sub.solve()
    sub.verify()
    source = Cake([tuple(row)+(0,) for row in rows])
    for p, parts in zip(owners, sub.given):
        for g in range(4):
            totals[g][p] += sum(source.value(g, z) for z in parts)
    counts[str(len(indices))+" types"] += 1


def test(piles, sizes):
    people = [g for g, n in enumerate(sizes) for _ in range(n)]
    k = len(people)
    w = [[sum(row[g] for row in pile) for pile in piles] for g in range(4)]
    total = [sum(row) for row in w]
    normalized = [[Q(x, t) for x in row] for row, t in zip(w, total)]
    scale = 1000*k*k
    delta = Q(1, 4)
    eta = delta/scale**13
    assert all(min(column) < eta for column in zip(*normalized))
    for _ in range(13):
        if not any(delta/scale <= x < delta for row in normalized for x in row):
            break
        delta /= scale
    else:
        raise AssertionError("no gap")
    t, E = delta/(8*k), 3*delta/scale
    assert (1-t)*delta/k > t+E and t*(1-E)/(6*k) > E
    guests = [{g for g, row in enumerate(normalized) if row[j] >= delta} for j in range(3)]
    first = next(j for j in range(3) if guests[j])
    for j in range(3):
        if not guests[j]:
            piles[first] += piles[j]
            counts["merged piles"] += 1
    invited = [{j for j in range(3) if g in guests[j]} for g in range(4)]
    copies = [4-len(s) for s in invited]
    for u, v in product(invited, repeat=2):
        counts["strict inclusion"] += u < v
        counts["incomparable"] += bool(u-v and v-u)
    totals = [[Q(0)]*k for _ in range(4)]
    for j, who in enumerate(guests):
        if not who:
            continue
        bulk, tail = small_part(piles[j], t)
        suballocation(bulk, who, [1]*4, people, totals)
        suballocation(tail, who, copies, people, totals)
    for g, vals in enumerate(totals):
        assert sum(vals) == total[g]
    for p, g in enumerate(people):
        assert totals[g][p] == max(totals[g])
        counts["comparisons"] += k
    counts["cases"] += 1


def repeated_rounds(a):
    """Nested physical example with a distinct largest-trim recipient each round.

    Types A, B, D, C are 0,1,2,3. There are a members of A and one of each
    other type. The original C grid already meets the four balance bounds.
    """
    k = a+3
    rho = Q(1, 4)
    rows = [(Q(1),)*4]
    for _ in range(a):
        scale = rho/sum(row[3] for row in rows)
        rows = ([(1, Q(6, 5), Q(11, 10), 1-rho)]
                + [tuple(x*scale for x in row) for row in rows]
                + [(1, Q(11, 10), Q(21, 20), 1)]*(a-1)
                + [(Q(3, 4), 1, 1, 1)]*3)
    cake = Cake([row+(0,) for row in rows])
    R = cake.whole
    people = [0]*a+[1, 2, 3]
    old = [[cake.value(g, R) if g in (1, 2) and people[j] >= g else Q(0)
            for j in range(k)] for g in range(4)]
    awards = [[] for _ in people]

    def score(g, j):
        return old[g][j]+sum(cake.value(g, part) for part in awards[j])

    def safe():
        for j, g in enumerate(people):
            assert score(g, j) == max(score(g, h) for h in range(k))

    for recipient in range(a):
        q = cake.value(3, R)/k
        ends = [R[0]]+[cake.cut(3, R, j*q, False, counts) for j in range(1, k)]+[R[1]]
        whole = list(zip(ends[:-1], ends[1:]))
        for g in range(4):
            assert min(cake.value(g, x) for x in whole)*2*k >= cake.value(g, R)
        assert sorted(whole, key=lambda x: -cake.value(0, x)) == whole
        target = cake.value(0, whole[a-1])
        assert all(cake.value(0, z) == target for z in whole[1:a])
        x = cake.cut(0, whole[0], target, False, counts)
        next_R = (x, whole[0][1])
        assert cake.value(3, next_R) == rho*q
        for g in range(4):
            assert cake.value(g, next_R)*2*k <= (2*k-1)*cake.value(g, R)
        whole[0] = (whole[0][0], x)
        whole[recipient], whole[0] = whole[0], whole[recipient]
        for j, p in enumerate(whole):
            awards[j].append(p)
        R = next_R
        safe()
        # The cutter can afford today's entire residue for exactly those
        # A members who have received a selected trim so far.
        for j in range(a):
            assert (score(3, k-1) >= score(3, j)+cake.value(3, R)) == (j <= recipient)
        counts["ordered rounds"] += 1
    share = cake.value(0, R)/a
    ends = [R[0]]+[cake.cut(0, R, j*share, False, counts) for j in range(1, a)]+[R[1]]
    for j in range(a):
        awards[j].append((ends[j], ends[j+1]))
    safe()
    last = Q(0)
    for x, y in sorted(chain(*awards)):
        assert x == last
        last = y
    assert last == cake.whole[1]
    counts["ordered completions"] += 1


def main():
    for a in range(2, 11):
        repeated_rounds(a)
    rng = Random(160202)
    masks = [(1, 1, 2, 2), (1, 1, 2, 4), (1, 3, 5, 6), (1, 3, 6, 7)]
    for _ in range(12):
        while True:
            pattern = tuple(rng.randrange(1, 8) for g in range(4))
            if not (pattern[0] & pattern[1] & pattern[2] & pattern[3]):
                masks.append(pattern)
                break
    for pattern in masks:
        piles = []
        for j in range(3):
            pile = []
            for _ in range(2):
                pile.append([rng.randrange(8, 13) if mask & (1 << j)
                             else Q(rng.randrange(3), 10**120) for mask in pattern])
            piles.append(pile)
        test(piles, [rng.randrange(1, 3) for _ in range(4)])
    for key in ("merged piles", "strict inclusion", "incomparable", "3 types", "1 types"):
        assert counts[key]
    print("Missing-reader lemma passed", dict(sorted(counts.items())))


if __name__ == "__main__":
    main()
