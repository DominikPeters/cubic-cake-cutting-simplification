"""Exact interval simulation of the two-round switch in favorites.md.

Rows in each cell are mu, Alice, Ben, and two independent observers.
Only rational arithmetic is used. Intervals have unit coordinate length.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random


class Cake:
    def __init__(self, rows):
        self.rows = rows
        self.whole = (Q(0), Q(len(rows)))
        self.pref = [[Q(0)] * 5]
        for cell in rows:
            self.pref.append([a+b for a, b in zip(self.pref[-1], cell)])

    def value_at(self, r, x):
        j = int(x)
        if x == j:
            return self.pref[j][r]
        return self.pref[j][r] + (x-j)*self.rows[j][r]

    def value(self, r, interval):
        lo, hi = interval
        return self.value_at(r, hi) - self.value_at(r, lo)

    def cut(self, r, interval, target, late, counts):
        """One legal prefix cut, moving to either end of a plateau."""
        lo, hi = interval
        assert 0 <= target <= self.value(r, interval)
        if target == 0:
            counts["zero target"] += 1
            return lo
        x = lo
        while x < hi and target:
            j = int(x)
            stop = min(hi, Q(j+1))
            amount = (stop-x)*self.rows[j][r]
            if target < amount:
                return x+target/self.rows[j][r]
            x = stop
            target -= amount
        assert not target
        if x < hi and not self.rows[int(x)][r]:
            counts["late plateau" if late else "early plateau"] += 1
            if late:
                while x < hi and not self.rows[int(x)][r]:
                    x = min(hi, Q(int(x)+1))
        return x


def settle(cake, n, late, counts):
    """IDs 0,1 for Alice and Ben. The remaining labels belong to mu readers."""
    def value(person, item):
        return cake.value((person+1) if person < 2 else 0, item)

    def assign(full, two):
        # Realize the chosen pieces by at most two transpositions.
        order = list(range(n))
        for pos, index in enumerate(two):
            other = order.index(index)
            order[pos], order[other] = order[other], order[pos]
        assert tuple(order[:2]) == tuple(two)
        assert sorted(order) == list(range(n))
        assert sum(t != i for i, t in enumerate(order)) <= 4
        return [full[i] for i in order]

    def best(scores, skip=None):
        return max((i for i in range(n) if i != skip), key=scores.__getitem__)

    def cut_choose(remaining):
        a, b = remaining
        split = cake.cut(1, remaining, Q(value(0, remaining), 2), late[1], counts)
        parts = [(a, split), (split, b)]
        if value(1, parts[0]) > value(1, parts[1]):
            parts.reverse()
        return parts + [(b, b)]*(n-2)

    remaining = cake.whole
    grants = []
    rounds = []
    for _ in range(2):
        c = cake.value(0, remaining)
        if not c:
            counts["null cutter"] += 1
            grants.append(cut_choose(remaining))
            break
        lo, hi = remaining
        ends = [lo] + [cake.cut(0, remaining, Q(j, n)*c, late[0], counts)
                       for j in range(1, n)] + [hi]
        whole = list(zip(ends[:-1], ends[1:]))
        assert all(cake.value(0, item) == Q(c, n) for item in whole)
        scores = [[value(p, item) for item in whole] for p in (0, 1)]
        fav = [[i for i in range(n) if row[i] == max(row)] for row in scores]
        pair = next(((a, b) for a, b in product(*fav) if a != b), None)
        if pair:
            grants.append(assign(whole, pair))
            counts["distinct favorites"] += 1
            break
        assert fav[0] == fav[1] and len(fav[0]) == 1
        top = fav[0][0]
        second = [best(row, top) for row in scores]
        marks = [cake.cut(p+1, whole[top], scores[p][second[p]],
                          late[p+1], counts) for p in (0, 1)]
        if marks[0] == marks[1]:
            counts["same mark"] += 1
        trimmer = max((0, 1), key=marks.__getitem__)
        owner = 1-trimmer
        x, y = whole[top]
        end = marks[trimmer]
        remaining = (end, y)
        whole[top] = (x, end)
        assert value(trimmer, whole[top]) == scores[trimmer][second[trimmer]]
        gap = value(owner, whole[top])-scores[owner][second[owner]]
        assert gap >= 0
        pair = second.copy()
        pair[owner] = top
        grants.append(assign(whole, pair))
        pair = second.copy()
        pair[trimmer] = top
        rounds.append((owner, gap, assign(whole, pair)))
    else:
        if rounds[0][0] == rounds[1][0]:
            j = min(range(2), key=lambda h: rounds[h][1])
            grants[j] = rounds[j][2]
            counts["switch " + str(j+1)] += 1
            if rounds[j][1]:
                counts["positive switch gap"] += 1
        else:
            counts["opposite trim owners"] += 1
        # Both outsiders are now dominated by the cutters in mu units.
        total = [sum(cake.value(0, one[j]) for one in grants) for j in range(n)]
        assert max(total[:2])+cake.value(0, remaining) <= min(total[2:])
        grants.append(cut_choose(remaining))

    # Move the cheapest entire mu bundle to a prescribed label.
    def observer(j):
        return sum(cake.value(r, one[j]) for one in grants for r in (3, 4))
    cheap = min(range(2, n), key=observer)
    for one in grants:
        one[2], one[cheap] = one[cheap], one[2]
    assert (n-2)*observer(2) <= sum(cake.pref[-1][3:])

    # Exact cover, including null intervals.
    last = Q(0)
    for x, y in sorted(piece for one in grants for piece in one if piece[1] > piece[0]):
        assert x == last
        last = y
    assert last == cake.whole[1]

    # All comparisons, including both outsiders against every mu grant.
    for p in (0, 1, 2):
        totals = [sum(value(p, one[j]) for one in grants) for j in range(n)]
        if p == 2:
            assert len(set(totals[2:])) == 1
        assert totals[p] == max(totals), (p, totals, cake.rows, grants)
    counts["complete"] += 1
    return grants


def example():
    masses = [(8,6,6), (1,4,1), (1,2,2), (2,1,1), (2,3,0),
              (2,0,0), (16,4,6), (16,2,1), (16,0,0)]
    cake = Cake([row+(0, 0) for row in masses])
    counts = Counter()
    grants = settle(cake, 4, (False,)*3, counts)
    assert counts["switch 2"] == 1
    # Merely giving Alice Ben's old alternative would cause envy.
    a = lambda interval: cake.value(1, interval)
    assert a((0, 1))+a((3, 4)) == 7 < a((6, 7))+a((1, 2)) == 8
    assert a((0, 1))+a((4, 5)) == 9
    assert [row[:2] for row in grants] == [
        [(0, 1), (6, 7)], [(4, 5), (1, 2)], [(2, Q(5, 2)), (Q(5, 2), 3)]]


def cases():
    rng = Random(26061)
    counts = Counter()
    # Enumerate binary densities on a four-interval equal cutter grid.
    for bits in product(range(2), repeat=8):
        rows = [(1, bits[2*i], bits[2*i+1], i, 3-i) for i in range(4)]
        for late in product((False, True), repeat=3):
            settle(Cake(rows), 4, late, counts)

    # Place concentrated tastes in small regions. Include singular parts,
    # null measures, common outsider tastes and extremely small differences.
    for case in range(720):
        n = rng.choice((3, 4, 5, 7, 11, 19))
        length = rng.randrange(3, 28)
        hot = rng.randrange(length)
        rows = []
        for j in range(length):
            a, b, mu = [rng.choice((0, 0, 1, 2, 5)) for _ in range(3)]
            if j == hot:
                a += 100
                b += 100
            if case % 11 == 0:
                mu = 0
            if case % 9 == 0:
                b = a
            if case % 13 == 0:
                a = mu+Q(a, 2**80)
                b = mu+Q(b, 2**80)
            rows.append((mu, a, b, rng.randrange(17), rng.randrange(17)))
        for late in ((False, False, True), (True, True, False)):
            settle(Cake(rows), n, late, counts)
    for key in ("switch 1", "switch 2", "same mark", "null cutter", "positive switch gap",
                "opposite trim owners", "late plateau", "early plateau", "zero target"):
        assert counts[key], key
    print("Two rounds passed", dict(sorted(counts.items())))


if __name__ == "__main__":
    example()
    cases()
