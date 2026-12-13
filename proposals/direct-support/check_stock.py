"""Exact local checks for stock.md. Run with python3 proposals/direct-support/check_stock.py."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


Q, ETA, DELTA = F(1, 16), F(1, 128), F(1, 4096)
ZERO = F(0)


def threshold(z, c, g):
    k = len(c)
    alpha = g / (30 * (k + 1))
    beta = g / (240 * k * (k + 1))
    for t in range(k + 1):
        a = g / 8 + t * g / (8 * k)
        if all(abs(x - a * y) >= alpha * y for x, y in zip(z, c)):
            break
    else:
        raise AssertionError((z, c, g))
    bits = tuple(x > a * y for x, y in zip(z, c))
    neutral = tuple(abs(x) <= beta * y for x, y in zip(z, c))
    assert not any(b and n for b, n in zip(bits, neutral))
    if all(c) and max(x - g * y for x, y in zip(z, c)) >= 0:
        assert any(bits) and not bits[0]
    return bits, neutral


def panel(k, m, count, flats, amplitude):
    # All readings store deviations from F=1. The support of nonzero
    # deviations stays below half the original panel, so every median is 0.
    size = 1000 * m + 100
    zero = (ZERO,) * k
    signal = (ZERO, amplitude) + (ZERO,) * (k - 2) if k > 1 else zero
    assert 0 <= count < size // 2 and (k > 1 or count == 0)
    kinds = [1] * count + [0] * (size - count)
    rows = (zero, signal)
    readings = [rows[j] for j in kinds]

    def mark(x, flat):
        return flat + abs(x) / Q * (1 - flat) if x else ZERO

    def latest(vector):
        return max((mark(x, p), i) for i, (x, p) in enumerate(zip(vector, flats)))

    templates = [latest(row) for row in rows]
    marks = [templates[j] for j in kinds]
    order = sorted(range(size), key=lambda h: marks[h][0])
    endpoint = marks[order[size - 20 * m - 1]][0]
    c = [max(ZERO, (endpoint - p) / (1 - p)) for p in flats]
    assert max(c) <= 4 * DELTA / Q
    late = {h for h in order if marks[h][0] > endpoint}
    first = [h for h in order if marks[h][0] >= endpoint][:m]
    assert len(late) <= 20 * m and len(first) == m
    for h in first:
        i = marks[h][1]
        assert abs(readings[h][i]) >= Q * c[i]

    # Run greedy matching in batches of identical value vectors.
    groups = [[], []]
    for h, j in enumerate(kinds):
        groups[j].append(h)
    matches = []
    for i, j in combinations(range(len(rows)), 2):
        if any(a != b and abs(a - b) >= ETA * y
               for a, b, y in zip(rows[i], rows[j], c)):
            while groups[i] and groups[j]:
                matches.append((groups[i].pop(), groups[j].pop()))
    if len(matches) >= 40 * m:
        g = ETA
        pairs = [(u, v) for u, v in matches if u not in late and v not in late][:m]
        usable = set(range(size)) - late - {h for pair in pairs for h in pair}
    else:
        g = Q
        usable = set(range(size)) - late - set(first) - {h for p in matches for h in p}
        pairs = []
        for u in first:
            # Zero is on the opposite weak side of every witnessing median.
            v = next(h for h in usable if readings[h] == zero)
            usable.remove(v)
            pairs.append((u, v))
        assert len(usable) >= 898 * m + 100
    assert len(pairs) == m and len({h for pair in pairs for h in pair}) == 2 * m
    for row, other in combinations([rows[j] for j in {kinds[h] for h in usable}], 2):
        diameter = 2 * Q if g == ETA else ETA
        assert all(abs(x - y) <= diameter * b for x, y, b in zip(row, other, c))
    for u, v in pairs:
        z = [x - y for x, y in zip(readings[u], readings[v])]
        if min(z) < 0:
            z = [-x for x in z]
        assert any(x >= g * y for x, y in zip(z, c))
        bits, neutral = threshold(z, c, g)
        if endpoint == 0:
            assert all(neutral) and not any(bits)
        if k == 1:
            assert sum(z) == 0 and (0 + 1) % k == 0
    return ('empty' if not endpoint else 'partial' if not all(c) else 'positive',
            'fine' if g == Q else 'comparable')



def inverse_gap_check():
    """Check both signs, both image halves, and gaps close to the allowed limit."""
    delta = F(1, 1024)
    left = F(1, 4)
    count = 0
    for length, (e0, e1), n in product(
            (3 * delta + delta / 100, 8 * delta, F(1, 4)),
            ((ZERO, delta), (delta, ZERO)), range(1, 100)):
        right = left + length
        lower, upper = left + e0, right + e1
        y = lower + (upper - lower) * F(n, 100)
        if 2 * y <= lower + upper:
            x = y - e0
            remaining = right - x
        else:
            x = y - e1
            remaining = x - left
        assert left < x < right and remaining >= (length - delta) / 2 > delta
        count += 1
    return count


def main():
    totals = Counter()
    totals[panel(1, 1, 0, (ZERO,), ZERO)] += 1
    for k in (2, 3, 5):
        for m in {1, k}:
            for t, amp in product((0, 20, 21, 39, 40, 60), (DELTA, -DELTA)):
                for flat in (ZERO, F(1, 8)):
                    totals[panel(k, m, t * m, (flat,) + (ZERO,) * (k - 1), amp)] += 1
    assert set(totals) == {('empty', 'fine')} | set(
        product(('positive', 'partial'), ('fine', 'comparable')))
    print('Panel checks', sum(totals.values()), dict(totals))
    trials = 0
    for g in (Q, ETA):
        grid = (ZERO, -g, g / 8, g * 3 / 16, g / 4, g)
        for tails in product(grid, repeat=3):
            for c in product((ZERO, F(1)), repeat=4):
                threshold((ZERO,) + tails, c, g)
                trials += 1
    print('Threshold checks', trials)
    print('Inverse gap checks', inverse_gap_check())


if __name__ == '__main__':
    main()
