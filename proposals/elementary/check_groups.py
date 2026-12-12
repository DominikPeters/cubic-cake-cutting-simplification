"""Exact interval simulation for groups.md.

Use an ordered list of actual intervals of the original piece throughout.
For each step check the physical cover, comparisons, and claimed dominance.
Run ordered rounds both with one supplied arrow and inside the full solver.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import chain
from random import Random

from check_favorites import Cake

stats = Counter()


class Trial:
    def __init__(self, rows, sizes, late, one_arrow=False):
        self.cake = Cake([tuple(row)+(0, 0) for row in rows])
        self.late = late
        self.n = sum(sizes)
        self.types = [g for g in range(3) for _ in range(sizes[g])]
        self.people = [[i for i in range(self.n) if self.types[i] == g]
                       for g in range(3)]
        self.given = [[] for _ in range(self.n)]
        self.all = [self.cake.whole]
        # To test one arrow B -> A alone, supply safe old awards.
        # Only B sees different old values. Its own and C's old awards are
        # worth the entire cake to B. It sees zeros at all A awards.
        self.old = [[self.val(g, self.all) if one_arrow and g == 2 and self.types[i] != 1
                     else Q(0) for i in range(self.n)] for g in range(3)]

    def val(self, g, part):
        return sum((self.cake.value(g, z) for z in part), Q(0))

    def split(self, g, part, goal):
        assert 0 <= goal <= self.val(g, part)
        if goal == self.val(g, part):
            return part[:], []
        if not goal:
            return [], part[:]
        for j, (lo, hi) in enumerate(part):
            mass = self.cake.value(g, (lo, hi))
            if mass < goal:
                goal -= mass
                continue
            x = self.cake.cut(g, (lo, hi), goal, self.late[g], stats)
            return part[:j]+[(lo, x)], ([(x, hi)] if x < hi else [])+part[j+1:]
        raise AssertionError("target not attained")

    def equal(self, g, part, n):
        q = self.val(g, part)/n
        cups = []
        for _ in range(n-1):
            cut, part = self.split(g, part, q)
            cups.append(cut)
        cups.append(part)
        assert all(self.val(g, x) == q for x in cups)
        return cups

    def partial(self, R, triple):
        c, a, b = triple
        na, nb = len(self.people[a]), len(self.people[b])
        cups = sorted(self.equal(c, R, self.n), key=lambda x: -self.val(a, x))
        ranks = [self.val(a, x) for x in cups]
        labels = range(self.n)

        def cap(t):
            return [self.split(a, p, ranks[t-1])[0] if j < t else p
                    for j, p in enumerate(cups)]

        def choose(t):
            offers = cap(t)
            picks = sorted(labels, key=lambda j: -self.val(b, offers[j]))[:nb]
            return t-sum(j < t for j in picks), offers, picks

        low, high = na, na+nb
        while True:
            t = (low+high)//2
            f, offers, picks = choose(t)
            if f == na:
                beta = min(self.val(b, offers[j]) for j in picks)
                design = [(b, beta) if j in picks else
                          (a, ranks[t-1]) if j < t else (c, None) for j in labels]
                split = {}
                for j, (g, target) in enumerate(design):
                    if g == b:
                        split[j] = self.split(b, offers[j], target)[0]
                    else:
                        split[j] = offers[j]
                stats["exact count"] += 1
                break
            if f < na:
                low = t
            else:
                high = t
            if low == high:
                raise AssertionError("endpoint sign")
            if high-low > 1:
                continue
            for t in (low, high):
                if choose(t)[0] == na:
                    low = high = t
                    break
            else:
                t = low
                f0, hi, _ = choose(t)
                f1, lo, _ = choose(t+1)
                assert f0 < na < f1
                r = t-na
                out = sorted(range(t, self.n), key=lambda j: -self.val(b, cups[j]))
                beta = self.val(b, cups[out[nb-r-1]])
                marks = {}
                for j in range(t):
                    if self.val(b, hi[j]) >= beta:
                        if self.val(b, lo[j]) == beta:
                            marks[j] = lo[j]
                            stats["low equality"] += 1
                        else:
                            marks[j] = self.split(b, hi[j], beta)[0]
                order = sorted(marks, key=lambda j: self.val(a, marks[j]))
                assert len(order) > r
                alpha = self.val(a, marks[order[r]])
                assert ranks[t] <= alpha <= ranks[t-1]
                design, split = [], {}
                for j in labels:
                    if j in order[:r]:
                        g, split[j] = b, marks[j]
                    elif j < t:
                        g = a
                        split[j] = self.split(a, marks.get(j, hi[j]), alpha)[0]
                    elif j in out[:nb-r]:
                        g = b
                        split[j] = self.split(b, cups[j], beta)[0]
                    else:
                        g, split[j] = c, cups[j]
                    design.append((g, None))
                stats["jump"] += 1
                stats["positive inside demand"] += r > 0
                break

        pieces = {g: [] for g in triple}
        for j, (g, _) in enumerate(design):
            prefix = split[j]
            whole = cups[j]
            # Subtract the actual prefix, retaining any null subintervals.
            rest = whole[len(prefix):]
            if prefix:
                assert prefix[:-1] == whole[:len(prefix)-1]
                x, y = whole[len(prefix)-1]
                assert prefix[-1][0] == x and prefix[-1][1] <= y
                if prefix[-1][1] < y:
                    rest = [(prefix[-1][1], y)]+rest
            pieces[g].append((prefix, rest))
        for g in triple:
            assert len(pieces[g]) == len(self.people[g])
            best = max(self.val(g, award) for h in triple for award, _ in pieces[h])
            assert all(self.val(g, award) == best for award, _ in pieces[g])
        assert all(not rest for _, rest in pieces[c])
        return pieces

    def ordered(self, R, groups):
        """One round of the two-type or directed cycle procedure."""
        c = groups[0]
        n = sum(len(self.people[g]) for g in groups)
        cups = self.equal(c, R, n)
        pieces = {}
        for g in groups[1:]:
            cups.sort(key=lambda x: -self.val(g, x))
            take = len(self.people[g])
            target = self.val(g, cups[take-1])
            pieces[g] = [self.split(g, p, target) for p in cups[:take]]
            cups = cups[take:]
        pieces[c] = [(p, []) for p in cups]
        return pieces

    def record(self, pieces, selected=None, observer=None, pos=0):
        rest = []
        for g, pairs in pieces.items():
            assert len(pairs) == len(self.people[g])
            if g == selected and pos < len(pairs):
                w = max(range(len(pairs)), key=lambda j: self.val(observer, pairs[j][1]))
                pairs[pos], pairs[w] = pairs[w], pairs[pos]
            for i, (award, scrap) in zip(self.people[g], pairs):
                self.given[i].extend(award)
                rest.extend(scrap)
        return rest

    def score(self, g, i):
        return self.old[g][i]+self.val(g, self.given[i])

    def safe(self):
        for g, readers in enumerate(self.people):
            highest = max(self.score(g, j) for j in range(self.n))
            assert all(self.score(g, i) == highest for i in readers)

    def arrow(self, c, g, R):
        return (min(self.score(c, i) for i in self.people[c]) >=
                max(self.score(c, j) for j in self.people[g])+self.val(c, R))

    def single(self, R, g):
        for i, grant in zip(self.people[g], self.equal(g, R, len(self.people[g]))):
            self.given[i].extend(grant)

    def two(self, R, g, h):
        c, a = sorted((g, h), key=lambda t: -len(self.people[t]))
        na = len(self.people[a])
        before = [self.val(c, pieces) for pieces in self.given]
        for j in range(na+(na-1).bit_length()):
            if not self.val(c, R):
                break
            R = self.record(self.ordered(R, (c, a)), a, c, j)
        delta = [self.val(c, pieces)-base for base, pieces in zip(before, self.given)]
        assert (min(delta[i] for i in self.people[c]) >=
                max(delta[j] for j in self.people[a])+self.val(c, R))
        self.single(R, a)
        stats["two groups"] += 1

    def after_arrow(self, R, triple):
        c, a, b = triple
        m, na, nb = [len(self.people[g]) for g in triple]
        k = self.n
        assert self.arrow(b, a, R)
        ticks = Counter()
        for _ in range(k+6*k*(k-1).bit_length()):
            if self.arrow(c, a, R):
                self.single(R, a)
                stats["C finishes"] += 1
                return
            if self.arrow(a, b, R):
                last, group = self.earn(R, triple, True)
                self.single(last, group)
                stats["mutual"] += 1
                return
            parts = self.ordered(R, triple)
            U = list(chain.from_iterable(rest for _, rest in parts[a]))
            W = list(chain.from_iterable(rest for _, rest in parts[b]))
            if (m+nb)*self.val(c, U) > self.val(c, W):
                g, h = c, a
                stats["C event"] += 1
            elif na*self.val(a, W) > self.val(a, U):
                g, h = a, b
                stats["A event"] += 1
            else:
                self.record(parts)
                self.single(U, a)
                self.two(W, c, b)
                stats["two piles"] += 1
                stats["nonempty piles"] += bool(U and W)
                return
            r = ticks[g]
            prev = self.val(g, R)
            R = self.record(parts, h, g, r)
            assert self.val(g, R)*(2*k+1) <= 2*k*prev
            if r < len(self.people[h]):
                diff = min(self.score(g, i) for i in self.people[g])-self.score(g, self.people[h][r])
                assert diff*k*k >= self.val(g, R)
            ticks[g] += 1
            self.safe()
        raise AssertionError("ordered count")

    def earn(self, R, triple, ordered):
        c, a, b = triple
        k = self.n
        extra = (k if ordered else 2)*(k-1).bit_length()
        hits = Counter()
        for _ in range(k+extra):
            for g in (a, b):
                if self.arrow(c, g, R):
                    return R, g
            pieces = self.ordered(R, triple) if ordered else self.partial(R, triple)
            g = max((a, b), key=lambda h: max(self.val(c, scrap)
                                              for _, scrap in pieces[h]))
            R = self.record(pieces, g, c, hits[g])
            self.safe()
            hits[g] += 1
            stats["mutual follow-up" if ordered else "first stage"] += 1
        raise AssertionError("largest-loss count")

    def solve(self):
        b = max(range(3), key=lambda g: len(self.people[g]))
        R, a = self.earn(self.all, (b, (b+1) % 3, (b+2) % 3), False)
        c = 3-a-b
        self.after_arrow(R, (c, a, b))

    def verify(self):
        self.safe()
        x = Q(0)
        for start, end in sorted(chain.from_iterable(self.given)):
            assert x == start <= end
            x = end
        assert x == self.all[0][1]
        stats["full comparisons"] += self.n**2


def main():
    # Six-person jump in groups.md. The cap of five is produced by a B mark.
    jump = Trial([(1, 10, 12), (1, 8, 1), (1, 2, 0), (1, 1, 7),
                  (1, 1, 6), (1, 0, 0)], (2, 2, 2), (False,)*3)
    parts = jump.partial(jump.all, (0, 1, 2))
    assert stats["jump"] == 1
    assert [jump.val(1, piece) for piece, _ in parts[1]] == [5, 5]
    assert [jump.val(2, piece) for piece, _ in parts[2]] == [6, 6]
    assert [piece for piece, _ in parts[0]] == [[(2, 3)], [(5, 6)]]
    rng = Random(231007)
    for it in range(560):
        sizes = tuple(rng.randint(1, 4) for _ in range(3))
        k = sum(sizes)
        masses = [(1, rng.randint(0, 5), rng.randint(0, 5)) for _ in range(k)]
        trial = Trial(masses, sizes, (True, False, True))
        trial.partial(trial.all, (0, 1, 2))
    # Hand-made case with two nonempty piles. A's top two whole values
    # are 20 and 10. U has almost no cutter mass and high A mass.
    special = [(99, 10, 0), (1, 10, 0), (100, 10, 0), (100, 1, 2),
               (100, 0, 1), (100, 0, 0)]
    trial = Trial(special, (1, 2, 2), (False,)*3, True)
    trial.after_arrow(trial.all, (0, 1, 2))
    trial.verify()
    stats["supplied arrow"] += 1
    for it in range(140):
        sizes = tuple(rng.randint(1, 3) for _ in range(3))
        rows = [tuple(rng.choice((0, 0, 1, 2, 4, 20)) for _ in range(3))
                for _ in range(rng.randrange(5, 16))]
        if it % 10 == 0:
            rows = [(1, 1+Q(y, 2**50), 1+Q(z, 2**50)) for x, y, z in rows]
        if it % 19 == 0:
            rows = [(0, y, z) for x, y, z in rows]
        for late in ((False,)*3, (True,)*3):
            for one_arrow in (False, True):
                trial = Trial(rows, sizes, late, one_arrow)
                if one_arrow:
                    trial.after_arrow(trial.all, (0, 1, 2))
                else:
                    trial.solve()
                trial.verify()
                stats["supplied arrow" if one_arrow else "fresh cakes"] += 1
    for case in ("mutual follow-up", "jump", "positive inside demand", "low equality", "C event", "A event",
                 "nonempty piles", "two groups", "early plateau", "late plateau"):
        assert stats[case], (case, stats)
    print("Three types passed", dict(sorted(stats.items())))


if __name__ == "__main__":
    main()
