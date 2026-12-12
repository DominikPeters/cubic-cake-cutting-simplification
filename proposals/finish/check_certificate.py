"""Exercise the suffix and pretest arguments with exact piecewise-linear profiles."""

from fractions import Fraction as F
from itertools import product
from random import Random


def values(densities, endpoint):
    return sum(d * max(0, min(1, endpoint-j)) for j, d in enumerate(densities))


def mark(ds, amount, late):
    assert 0 <= amount <= sum(ds)
    ends = []
    start = 0
    for j, d in enumerate(ds):
        if start <= amount <= start + d:
            if d:
                ends.append(j+F(amount-start, d))
            else:
                ends.extend((j, j+1))
        start += d
    return max(ends) if late else min(ends)


def triple(rows, late, return_awards=False):
    # A piece is (original label, amount removed in length).
    def score(i, piece):
        j, x = piece
        ds = rows[i][j]
        return sum(ds) - values(ds, x)

    def favorite(i, options):
        return max(options, key=lambda o:score(i, o))

    def bid(i, j, outside):
        d = rows[i][j]
        amount = sum(d) - score(i, outside)
        if amount < 0:
            return None
        if amount == 0:
            return (j, 0)
        return (j, len(d) if amount == sum(d) else mark(d, amount, late))

    pieces = [(j, 0) for j in range(3)]
    a, b = (favorite(i, pieces) for i in range(2))
    if a == b:
        alternatives = [o for o in pieces if o != a]
        for i in range(2):
            y = favorite(i, alternatives)
            if score(i, y) == score(i, a):
                if not i:
                    a = y
                else:
                    b = y
                break
    if a == b:
        alternatives = [o for o in pieces if o != a]
        other = [favorite(i, alternatives) for i in range(2)]
        marks = [bid(i, a[0], other[i]) for i in range(2)]
        h = int(marks[1][1] > marks[0][1])
        other[h] = marks[h]
        a, b = other
    z = next(o for o in pieces if o[0] != a[0] and o[0] != b[0])
    provisional = [a, b, z]
    for i in range(2):
        assert score(i, provisional[i]) == max(score(i, o) for o in provisional)
    if score(2, z) == max(score(2, o) for o in provisional):
        answer = provisional
        kind = "unused"
    else:
        offers = []
        for j in (a[0], b[0]):
            bids = {i: bid(i, j, z) for i in range(3)}
            offers.append(sorted(((option[1], i, option) for i, option in bids.items()
                                  if option is not None), reverse=True))
        x, y = offers
        assert x and y
        answer = [z, z, z]
        if x[0][1] != y[0][1]:
            kind = "different"
            for o in offers:
                answer[o[0][1]] = o[0][2]
        else:
            h = x[0][1]
            if len(x) == 1 or len(y) == 1:
                kind = "missing"
                if len(y) == 1:
                    x, y = y, x
                assert len(y) > 1
                answer[h] = (x[0][2][0], 0)
                answer[y[1][1]] = y[1][2]
            else:
                kind = "second"
                if score(h, y[1][2]) > score(h, x[1][2]):
                    x, y = y, x
                answer[h] = x[1][2]
                answer[y[1][1]] = y[1][2]
    assert sorted(j for j, _ in answer) == [0, 1, 2]
    assert z in answer
    for i, option in enumerate(answer):
        assert score(i, option) == max(score(i, o) for o in answer)
        baseline = min(score(i, o) for o in pieces)
        assert score(i, option) >= baseline
        j, x = option
        if baseline > 0:
            ds = rows[i][j]
            prefix = mark(ds, sum(ds)-baseline+min(F(baseline, 2), F(1, 10)), not late)
            assert x <= prefix
    return answer if return_awards else kind


def check_caps():
    # Check all marks for all minimum ties on a three-interval grid,
    # including a gap that other readers may value.
    n = 0
    for ds in product(range(4), repeat=3):
        for minimum in range(1, sum(ds)+1):
            allowance = sum(ds)-minimum
            envelope = mark(ds, allowance+F(1, 100), False)
            assert mark(ds, allowance, True) <= envelope
            n += 1
    assert mark((1, 0, 1), 1, False) < mark((1, 0, 1), 1, True)
    return n



def whole_divisions():
    """Independent local behavior inside the same apparent grid direction."""
    rng = Random(2670)
    count = 0
    for scale in (F(1), F(1, 10**30)):
        for rep in range(50):
            # Two disjoint triple groups. Award 6 is the cutter's. All
            # provisional awards have length two. Each observer's order
            # of the two hidden half-densities is chosen independently.
            tables = []
            for i in range(6):
                row = []
                for j in range(7):
                    difference = (12 if i < 3 else 13)
                    if j == 6:
                        difference = -35
                    elif i//3 != j//3:
                        difference = -10
                    elif i//3 == j//3:
                        difference += (j % 3)*F(1, 10)
                    amount = 100+scale*difference
                    a = F(rng.randint(40, 60), 100)*amount
                    row.append((a, amount-a))
                tables.append(row)
            tables.append([(F(1), F(1)) for _ in range(7)])
            limits = [min(sum(tables[i][j]) for j in range(3*(i//3), 3*(i//3)+3))
                      for i in range(6)]
            cap = [max(mark(tables[i][j],sum(tables[i][j])-limits[i]+scale/100,
                            late=False) for i in range(3*(j//3), 3*(j//3)+3)) for j in range(6)]
            for i in range(6):
                assert sum(tables[i][6])+sum(values(tables[i][j],cap[j])
                                            for j in range(6)) < limits[i]
                assert all(sum(tables[i][j])<limits[i] for j in range(6) if i//3 != j//3)
            actual = []
            for offset in (0, 3):
                local = [row[offset:offset+3] for row in tables[offset:offset+3]]
                actual.extend((j+offset,x) for j,x in triple(local, rep%2, True))
            assert all(x <= cap[j] for j,x in actual)
            for i, row in enumerate(tables):
                awards = [sum(row[j])-values(row[j],x) for j,x in actual]
                awards.append(sum(row[6])+sum(values(row[j],x) for j,x in actual))
                assert sum(awards)==sum(map(sum,row))
                assert awards[i]==max(awards)
            count += 1
    return count

def check_cost():
    count = 0
    for k in range(3, 600):
        group = 1
        while (group+1)**4 * (2*k).bit_length() <= k**2:
            group += 1
        num, tail = divmod(k, group)
        assert (num*group**5+tail**5)*(2*k).bit_length() <= k**3
        count += 1
    return count


if __name__ == "__main__":
    counts = {s:0 for s in ("unused", "different", "missing", "second")}
    for entries in product(range(3), repeat=9):
        table = [[(entries[3*i+j],) for j in range(3)] for i in range(3)]
        counts[triple(table, False)] += 1
    rng = Random(5801)
    for trial in range(3500):
        table = [[tuple(rng.randint(0, 3) for _ in range(4)) for _ in range(3)]
                 for _ in range(3)]
        for late in (False, True):
            counts[triple(table, late)] += 1
    assert all(counts.values())
    print("complete divisions", whole_divisions())
    print(counts, "prefix cases", check_caps(), "budget tests", check_cost())
