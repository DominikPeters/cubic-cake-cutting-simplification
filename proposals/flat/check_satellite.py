"""Check the supports and the certificate replacement in satellite.md."""

from itertools import permutations, product


def graph(s, t, c):
    core = range(c)
    large = range(c, c + s)
    blocks = [large, range(c + s, c + s + t), range(c + s + t, c + s + 2 * t)]
    edges = set(product(core, repeat=2))
    for block in blocks:
        edges.update(product(block, repeat=2))
        edges.update((0, j) for j in block)
        edges.add((block[-1], 0))
    return edges, large, set(large[:s // 2])


def force_all(keep, k):
    """Check connectedness and force each incidence by augmenting paths."""
    neighbors = [[] for _ in range(k)]
    for i, j in keep:
        neighbors[i].append(j)
    seen = {0}
    while True:
        labels = {j for i in seen for j in neighbors[i]}
        readers = {i for i, j in keep if j in labels}
        if seen == readers:
            break
        seen = readers
    assert len(seen) == len(labels) == k

    def augment(i, visited):
        for j in neighbors[i]:
            if j in visited:
                continue
            visited.add(j)
            if j not in owner or augment(owner[j], visited):
                owner[j] = i
                return True
        return False

    for row, label in keep:
        owner = {}
        assert all(augment(i, {label}) for i in range(k) if i != row)


def check_path(keep, block, high, plus, minus):
    """Row and label 0 are the two distinct outside endpoints."""
    exit_row = block[-1]
    low = set(block) - high - {exit_row}
    free = iter(sorted(set(block) - {plus, minus}))
    labels = [next(free)]
    rows = []
    for label, color in [(plus, high), (minus, low)]:
        if label in block:
            rows.extend(sorted(color)[:2])
            labels.extend((label, next(free)))
    labels.extend(free)
    rows.extend(sorted(set(block) - set(rows) - {exit_row}))
    rows.append(exit_row)
    assert sorted(rows) == sorted(labels) == list(block)
    path = [0]
    for j, i in zip(labels, rows):
        path.extend((j, i))
    path.append(0)
    for active in (False, True):
        matched = []
        for pos, (x, y) in enumerate(zip(path, path[1:]), 1):
            i, j = (x, y) if pos % 2 else (y, x)
            assert (i, j) in keep
            if pos % 2 == active:
                matched.append((i, j))
                arc = (("label", j), ("row", i))
            else:
                arc = (("row", i), ("label", j))
            start, end = (("row", x), ("label", y)) if pos % 2 else (("label", x), ("row", y))
            assert arc == ((end, start) if active else (start, end))
        expected = ([0] if active else []) + list(block)
        assert sorted(i for i, j in matched) == sorted(j for i, j in matched) == expected


def check(s, t, c):
    edges, block, high = graph(s, t, c)
    k = c + s + 2 * t
    assert len(edges) == c * c + s * s + s + 1 + 2 * (t * t + t + 1)
    seen = set()
    for plus, minus in permutations(range(k), 2):
        weight = {(i, j): (i in high) * ((j == plus) - (j == minus)) for i, j in edges}
        maxima = [-1] * k
        for (i, j), w in weight.items():
            maxima[j] = max(maxima[j], w)
        keep = frozenset((i, j) for (i, j), w in weight.items() if w == maxima[j])
        assert len(edges - keep) == (s // 2 + 1) * (plus in block) + s // 2 * (minus in block)
        assert all(j in block for _, j in edges - keep)
        if keep not in seen:
            force_all(keep, k)
            seen.add(keep)
        check_path(keep, block, high, plus, minus)
    assert edges in seen and len(seen) == 1 + 2 * s + s * (s - 1)
    print(f"Block size {s}: {len(seen)} successors, {sum(map(len, seen))} "
          f"forced edges and {2 * k * (k - 1)} oriented path checks")


if __name__ == "__main__":
    for size in (8, 10, 12):
        check(size, size // 4, 5)
