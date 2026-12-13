"""Exact small graph checks for the marked certificate proposal (no cake solver)."""
from functools import cache
from itertools import permutations
from math import isqrt


def subsets(edges):
    mask = edges
    while True:
        yield mask
        if not mask:
            break
        mask = (mask - 1) & edges


def bits(mask):
    while mask:
        yield mask & -mask
        mask &= mask - 1


def incidence(k):
    rows = [sum(1 << (i * k + j) for j in range(k)) for i in range(k)]
    cols = [sum(1 << (i * k + j) for i in range(k)) for j in range(k)]
    return rows, cols


@cache
def matchings(k):
    return tuple(sum(1 << (i * k + j) for i, j in enumerate(p)) for p in permutations(range(k)))


def components(k, mask):
    """Return the component IDs at all vertices, plus whether mask is a forest."""
    parts = list(range(2 * k))
    forest = True
    for edge in bits(mask):
        i, j = divmod(edge.bit_length() - 1, k)
        a, b = parts[i], parts[k + j]
        if a == b:
            forest = False
        else:
            parts = [a if x == b else x for x in parts]
    return parts, forest


def covered(k, mask):
    if len(set(components(k, mask)[0])) > 1:
        return False
    union = 0
    for m in matchings(k):
        if not m & ~mask:
            union |= m
    return union == mask


def exhaustive(k, d, t):
    # Use a common K=4, with reduced degree thresholds to exercise the transitions.
    K, L = 4, 3
    rows, cols = incidence(k)
    graphs = [g for g in range(1 << (k * k)) if covered(k, g)]
    masks = {m: components(k, m) for m in range(1 << (k * k))}
    total, bad, heavy, samples = {}, {}, {}, {}
    pairs = forests = signs = 0

    def eligible(g, threshold):
        return g & sum(c for c in cols if (c & g).bit_count() >= threshold)

    for g in graphs:
        heavy[g] = eligible(g, d)
        total[g] = bad[g] = 0
        # Enumerate each union together with all feasible forest markings.
        samples[g] = {}
        for union in graphs:
            if union & ~g:
                continue
            for f in subsets(union & heavy[g]):
                a = union ^ f
                if not masks[f][1] or a.bit_count() > 3 * k - 2:
                    continue
                forests += 1
                if a not in samples[g]:
                    outside = g ^ a  # Includes the marked edges.
                    read = outside & eligible(g, t)
                    # Common all-blank denominator suppressed at fixed k.
                    q = (K * t + outside.bit_count()) ** (K * L)
                    for col, row in zip(cols, rows):
                        q *= (t + (outside & col).bit_count()) ** L
                        q *= (t + (read & row).bit_count()) ** L
                    samples[g][a] = q
                value = (2 * K) ** (3 * f.bit_count()) * samples[g][a]
                total[g] += value
                if any(masks[f | x][1] for x in bits(heavy[g] & ~f)):
                    bad[g] += value
        assert total[g] > 0
        assert bad[g] * 2 * K**2 <= total[g]

    for g in graphs:
        sub = [h for h in graphs if not h & ~g]
        for h in sub:
            pairs += 1
            v = (g ^ h).bit_count()
            # All deletions pay via the common slots, even in the smallest graphs.
            b = K * t + g.bit_count()
            assert total[g] * b ** (K * L * v) >= total[h] * (b + 1) ** (K * L * v)
            if total[h] * isqrt(K) >= total[g]:
                parts, _ = masks[heavy[h]]
                for edge in bits(heavy[g]):
                    i, j = divmod(edge.bit_length() - 1, k)
                    assert parts[i] == parts[k + j]
                for row in rows:
                    if (heavy[g] & row).bit_count() == 1:
                        assert heavy[g] & row & h
            if v == 1:
                # Independently exercise both insertion rules at the actual threshold.
                edge = g ^ h
                col = next(c for c in cols if c & edge)
                row = next(r for r in rows if r & edge)
                s = (col & g).bit_count()
                if s >= t:
                    s = (row & eligible(g, t)).bit_count()
                for a in samples[h]:
                    assert samples[g][a] * s ** L >= samples[h][a] * (s + 1) ** L
            for other in sub:
                if other >= h or any(not m & ~(h & other) for m in matchings(k)):
                    continue
                assert total[h] + total[other] <= total[g]
                signs += 1
    return pairs, forests, signs


def cycle(k, width):
    return sum(1 << (i * k + j) for i in range(width) for j in {i, (i + 1) % width})


def at_cap():
    k = 5
    a = cycle(k, k) | (1 << 2) | (1 << 3) | (1 << 4)
    assert a.bit_count() == 3 * k - 2 and covered(k, a)
    f = 1 << (k + 4)
    for x in (1 << (k + 3), 1 << (k + 1)):
        # A new mark may come from outside the union or from an unmarked edge.
        assert not f & a and components(k, f | x)[1]
        assert covered(k, (a & ~x) | (f | x))
        assert (a & ~x).bit_count() <= 3 * k - 2


def bridge():
    # Two successive uncovered graphs before a five-pair child in the same band.
    K, k, c = 8, 7, 5
    assert K // 2 < c < k <= K
    full = (1 << (k * k)) - 1
    child = cycle(k, c) | (1 << 2) | (1 << 3)
    departed = sum(1 << (i * k + i) for i in range(c, k))
    anchor = cycle(k, k) | departed
    inner = sum(1 << (i * k + j) for i in range(c) for j in range(c))
    # Include a one-way arc from the child to a departing pair in each failed graph.
    first = inner | departed | (1 << c) | (1 << (c + 1))
    second = first ^ (1 << (c + 1)) ^ (1 << (k * k - 1))
    assert not covered(k, first)
    assert not any(m & (1 << c) and not m & ~(second | departed) for m in matchings(k))
    last = full
    for g in (first, second, child):
        assert not g & ~last
        assert covered(k, g | anchor)
        assert ((last | anchor) ^ (g | anchor)).bit_count() >= (last ^ g).bit_count() - 4 * K
        last = g
    # Expand by the two directed trees through the contracted child in the anchor.
    extension = anchor & ~inner
    assert extension.bit_count() <= 3 * (k - c)
    images = set()
    for a in subsets(child):
        # Embed connected, matching-covered c by c subgraphs with stride k.
        local = sum(1 << (i * c + j) for i in range(c) for j in range(c)
                    if a & (1 << (i * k + j)))
        if not covered(c, local):
            continue
        image = a | extension
        assert not image & ~(child | anchor)
        assert covered(k, image) and image & inner == a
        assert not (child & ~a) & image
        assert image not in images
        images.add(image)
    assert len(images) > 1
    return len(images)


def scales():
    # Large powers permit literal use of D=1024 and H=ceil(log2 L).
    for power in range(400, 1421, 10):
        K, L = 1 << power, power + 1
        H = (L - 1).bit_length()
        t = K
        j = 1
        while t >= 1024:
            assert (K // t) == (1 << (j - 1)) ** 10
            t //= 1024
            j += 1
        assert j > H + 1 and 1 <= t < 1024
        assert 2 ** H >= L
        d = K // 1024 ** H
        assert (4 * K) ** 2 * K < (d * (d - 2 * (d // 1000))) ** 2
        assert 500 * K * d - H * K >= K * d


if __name__ == "__main__":
    data = [exhaustive(k, d, t) for k in (2, 3) for d, t in ((1, 2), (2, 3), (3, 4))]
    at_cap()
    scales()
    pairs, forests, signs = map(sum, zip(*data))
    print(f"{pairs} inclusions, {forests} marked subgraphs, {signs} pairs of disjoint matching families")
    print(f"Marks at the cap, {bridge()} child extensions across uncovered states and 103 scale checks passed")
