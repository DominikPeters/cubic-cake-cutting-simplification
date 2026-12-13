"""Exact fixtures for the equal-grant trimming proposal. Standard library only."""
from fractions import Fraction as F


def example(k, uneven=False):
    t = F(1, 100*k**2)
    r = F(1, 100*k)
    gap = t*r/2
    rows = [[F(1, k)]*k] + [[(1-gap)/k + (j == 0)*gap for j in range(k)]
                            for _ in range(k-1)]
    # Use constant densities on a prefix of length r/k and the rest of each grant.
    trims = [[r/k * (2 if uneven and i in (1, 2) and j else 1)
              for j in range(k)] for i in range(k)]
    requests = [2*(max(row)-min(row))/(t*k) for row in rows]
    for row, prefix, request in zip(rows, trims, requests):
        assert sum(row) == 1
        assert all(request <= x < y for x, y in zip(prefix, row))
    for j in range(k):
        assert any(trims[i][j] == requests[i] > 0 for i in range(k))
    remainder = [[a-b for a,b in zip(row, prefix)] for row,prefix in zip(rows,trims)]
    if uneven:
        for i in (1, 2):
            assert remainder[i][0] - max(remainder[i][1:]) > t*sum(trims[i])
        return
    assert all(sum(prefix) == r for prefix in trims)
    price = [F(0)] + [t/2]*(k-1)
    assert sum(price) < F(1,4)
    tail = t/400
    common = (1-tail-sum(price))/k
    paid = [x+common for x in price]
    assert sum(paid)+tail == 1 and tail < F(1,k)
    for i,row in enumerate(remainder):
        new = [x+r*y for x,y in zip(row,paid)]
        assert all(max(new)-x == (gap if i == j == 0 else 0)
                   for j,x in enumerate(new))
    # Put the last payment boundary inside the last trimmed prefix.
    assert (k-1)*r/k < r*sum(paid) < r


def path(k):
    missing = [set() for _ in range(k)]
    counts = [0]*k
    for offset in range(k//4):
        for cutter in range(k):
            hot = (cutter + offset) % k
            assert hot not in missing[cutter]
            assert k-counts[hot]-1 >= 2
            missing[cutter].add(hot)
            counts[hot] += 1
            assert k-max(max(map(len, missing)), max(counts)) > k/2
            assert k*k-sum(counts) >= 3*k*k//4
    return sum(counts)


def replay(k):
    """Construct a fixed profile, then read the full sequence back from its CDFs."""
    from bisect import bisect_left

    t = F(1, (1000*k)**40)
    r, tail = F(1, 100*k), t/400
    gap = t*r/2
    rounds = k*(k//4)
    # Only the last trim contains a further subdivision. Every nested interval
    # has mass equal to its length for all rows at the time of subdivision.
    cells = []
    start, size = F(0), F(1)
    for step in range(rounds):
        cutter = step % k
        hot = (cutter + step//k) % k
        for j in range(k):
            left = start + size*j/k
            mid = left + size*r/k
            end = left + size/k
            prefix_end = mid if j < k-1 else mid-size*r*tail
            cells.append((left, prefix_end, [prefix_end-left]*k))
            masses = [size*((1-r)/k + (i != cutter)*gap*((j == hot)-F(1,k)))
                      for i in range(k)]
            cells.append((mid, end, masses))
        start, size = prefix_end, size*r*tail
    cells.append((start, start+size, [size]*k))
    ends = [F(0)]
    sums = [[F(0)] for _ in range(k)]
    for left, right, masses in sorted(cells):
        assert ends[-1] == left < right and min(masses) > 0
        ends.append(right)
        for row, mass in zip(sums, masses):
            row.append(row[-1]+mass)
    assert ends[-1] == 1 and all(row[-1] == 1 for row in sums)

    def mark(grid, values, x):
        j = bisect_left(grid, x)
        if grid[j] == x:
            return values[j]
        return values[j-1]+(values[j]-values[j-1])*(x-grid[j-1])/(grid[j]-grid[j-1])

    def value(i, left, right):
        return mark(ends, sums[i], right)-mark(ends, sums[i], left)

    def cut(i, left, mass):
        return mark(sums[i], ends, mass+mark(ends, sums[i], left))

    # A second cutter at the root avoids the whole nested construction.
    bounds = [cut(1, F(0), F(j,k)) for j in range(k+1)]
    assert bounds[-2] < F(k-1,k)
    for i in range(1, k):
        assert all(value(i,a,b) == F(1,k) for a,b in zip(bounds, bounds[1:]))

    start, end = F(0), F(1)
    for step in range(rounds):
        cutter = step % k
        hot = (cutter+step//k) % k
        total = value(cutter, start, end)
        bounds = [cut(cutter, start, total*j/k) for j in range(k+1)]
        raw = [[value(i, a, b) for a,b in zip(bounds, bounds[1:])] for i in range(k)]
        demands = [2*(max(row)-min(row))/(k*t) for row in raw]
        trims = [max(cut(i, left, demand) for i,demand in enumerate(demands))
                 for left in bounds[:-1]]
        lengths = [b-a for a,b in zip(bounds, trims)]
        assert all(x == total*r/k for x in lengths)
        # Price pass in the concatenation of the trims.
        common = (1-tail-(k-1)*t/2)/k
        pos = F(0)
        payments = []
        for j in range(k):
            goal = pos + total*r*(common+(j != hot)*t/2)
            grant = [F(0)]*k
            offset = F(0)
            for a, length in zip(bounds, lengths):
                lo, hi = max(0, pos-offset), min(length, goal-offset)
                if hi > lo:
                    for i in range(k):
                        grant[i] += value(i, a+lo, a+hi)
                offset += length
            payments.append(grant)
            pos = goal
        for i,row in enumerate(raw):
            paid = [x-value(i,bounds[j],trims[j])+payments[j][i] for j,x in enumerate(row)]
            for j,x in enumerate(paid):
                assert max(paid)-x == total*gap*(i == cutter and j == hot)
        start, end = trims[-1]-(total*r-pos), trims[-1]
        assert all(value(i,start,end) == total*r*tail for i in range(k))
    return rounds


if __name__ == "__main__":
    for k in range(4, 33):
        example(k)
        example(k, uneven=True)
    print("Balanced and uneven trims at sizes 4 through 32 passed.")
    print("Dense graph paths", {k: path(k) for k in (4, 8, 16, 32, 64, 128)})
    print("Fixed profiles replayed", {k: replay(k) for k in (4, 8)})
