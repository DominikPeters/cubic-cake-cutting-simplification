"""Discrete exact prefix records with legal plateau choices on the spare."""
from fractions import Fraction as F
from itertools import product
from random import Random
from collections import Counter

rng = Random(517)
totals = Counter()


def check(spare, left, right, last):
    # Unit cells with integer reference weights zero or one.
    # Interior cuts of a positive block are the recorded unit boundaries.
    # A source entry is (reference mass, incoming value, numerical flag).
    b, v = map(sum, zip(*spare))
    prefix = [(0, 0)]
    for x,y in spare:
        a,c = prefix[-1]
        prefix.append((a+x,c+y))
    take = -1 if last else 0
    marks = {i:[z for j,z in prefix if j == i][take] for i in range(1,b)}
    marks[0] = 0
    marks[b] = v
    assert all(marks[i] <= marks[i+1] for i in range(b))

    def measure(p):
        return (p // b) * v + marks[p % b]

    def run(seq):
        p = 0
        diffs = []
        for length, value, numerical in seq:
            assert 0 <= length < 2*b
            if length == 0:
                diffs.append(value)
                totals["reference null"] += 1
                continue
            end = p + length
            count = 0
            while p < end:
                a = p % b
                d = min(end-p, b-a)
                other = marks[a+d] - marks[a]
                assert other == measure(p+d)-measure(p)
                # Uniform value on positive source cells, arbitrary on null terms.
                term = F(d * value, length)
                diffs.append(term - other)
                p += d
                count += 1
                totals["numerical" if numerical else "physical"] += 1
            assert count <= 3
            totals["three fragments"] += count == 3
        y = sum(t[1] for t in seq)
        assert sum(diffs) == y - measure(p)
        return p, y, diffs

    l,x,fav = run(left)
    r,y,adv = run(right)
    if l >= r and y > x:
        assert sum(adv) - sum(fav) >= y-x
        assert max(map(abs, fav+adv)) * len(fav+adv) >= y-x
        totals["opposed lists"] += 1


for nulls in product((0, 1), repeat=3):
    spare = [(0, 2), (1, 1), (0, nulls[0]), (1, 0), (0, nulls[1]),
             (1, 3), (0, nulls[2]), (1, 1), (0, 1)]
    for _ in range(600):
        pool = [(rng.randrange(8), rng.randrange(10), False) for _ in range(5)]
        # Reuse intervals within and across the lists, plus one numerical term.
        l = rng.choices(pool, k=rng.randrange(1, 8))
        r = rng.choices(pool, k=rng.randrange(1, 8))
        rng.choice([l, r]).append((rng.randrange(2), F(rng.randrange(3),10), True))
        for last in (False, True):
            check(spare, l, r, last)
assert min(totals.values()) > 0 and totals["three fragments"] > 0
print(dict(totals))
