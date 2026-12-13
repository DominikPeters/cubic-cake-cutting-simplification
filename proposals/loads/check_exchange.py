"""Check every signed order and forced matching in the sparse certificate example."""
from itertools import permutations, product


def graph():
    core = set(range(8))
    edges = set(product(core, repeat=2))
    for start in (8, 16):
        block = set(range(start, start + 8))
        edges.update((x, y) for x in core | block for y in block)
        edges.update((x, y) for x in range(start, start + 4) for y in core)
    return edges


def check_coverage(edges):
    rows = range(24)
    neighbors = [[y for y in rows if (x, y) in edges] for x in rows]
    seen = {0}
    for _ in rows:
        columns = {y for x in seen for y in neighbors[x]}
        seen.update(x for x, y in edges if y in columns)
    assert len(seen) == 24 and len(columns) == 24

    for i, j in edges:
        # Fix i at j and find a perfect matching on the remaining square.
        owner = {}

        def augment(x, visited):
            for y in neighbors[x]:
                if y != j and y not in visited:
                    visited.add(y)
                    if y not in owner or augment(owner[y], visited):
                        owner[y] = x
                        return True
            return False

        assert all(augment(x, set()) for x in rows if x != i)
        assert len(owner) == 23


def check():
    edges = graph()
    assert len(edges) == 8**2 + 20*16
    high = set(range(12, 16))
    affected = set(range(8, 16))
    for y in affected:
        assert sum(z == y for x, z in edges) == 16
    seen = set()
    orders = {}
    for plus, minus in permutations(range(24), 2):
        weight = {(x, y): (x in high) * ((y == plus) - (y == minus)) for x, y in edges}
        maximum = [max(w for (x, z), w in weight.items() if z == y) for y in range(24)]
        slack = {(x, y): maximum[y] - w for (x, y), w in weight.items()}
        assert set(slack.values()) <= {0, 1}
        keep = frozenset(edge for edge in edges if slack[edge] == 0)
        assert len(edges - keep) == 12*(plus in affected) + 4*(minus in affected)
        assert all(y in affected for x, y in edges - keep)
        if keep not in seen:
            check_coverage(keep)
            seen.add(keep)
        orders[plus, minus] = keep
    for pivot in range(24):
        partner = 0 if pivot in affected else 8
        common = orders[pivot, partner] & orders[partner, pivot]
        assert all(y != (pivot if pivot in affected else partner) for x, y in common)
    print("signed orders, distinct graphs, forced incidences", len(orders),
          len(seen), sum(map(len, seen)))


if __name__ == "__main__":
    check()
