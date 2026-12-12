"""Check the staged graph, the endpoint count and an optimistic table."""
from itertools import permutations


def check_graph(k, d, m, leaves):
    """Scaled instance. Keep the selection ratio 100 and enough spare rows."""
    r = k // 4
    assert k == 4 * r and r >= 100 * d and d >= 5 and m * leaves < 2 * r
    graph = {}
    after = {}
    light = []
    for start in (0, 2 * r):
        for col in range(start, start + r):
            graph[col] = after[col] = set(range(start, start + 2 * r))
        for col in range(start + r, start + 2 * r):
            light.append(col)
            graph[col] = {col, 2 * r - start} | set(range(start, start + d - 3))
            after[col] = {col, start, 2 * r - start}
            assert len(graph[col]) == d - 1
    for col in light[:m * leaves]:
        after[col].add((col // (2 * r)) * 2 * r + 1)

    def verify(g):
        # Contract the diagonal. Row and label with index j become one vertex.
        assert all(j in edges for j, edges in g.items())
        reverse = [set() for _ in range(k)]
        for col, rows in g.items():
            for row in rows:
                reverse[row].add(col)
        for direction in (g, reverse):
            seen, todo = {0}, [0]
            while todo:
                for i in direction[todo.pop()]:
                    if i not in seen:
                        seen.add(i)
                        todo.append(i)
            assert len(seen) == k
        assert all({i // (2 * r) for i in g[col]} == {0, 1} for col in light)

    verify(graph)
    assert all(after[j] <= graph[j] for j in graph)
    first = sum(len(graph[j]) - len(after[j]) for j in graph)
    assert first == 2 * r * (d - 4) - m * leaves >= k
    for t in range(leaves):
        verify(after)
        for col in light[t * m:(t + 1) * m]:
            after[col].remove((col // (2 * r)) * 2 * r + 1)
    verify(after)
    return first


def check_sizes():
    for power in range(128, 2049, 64):
        k = 2**power
        h = power.bit_length()  # ceil(log2(power+1))
        m = (k + 1024**h - 1) // (1024**h)
        leaves = 2**(h - 1)
        d = k // 1024
        assert (power + 1) <= 2 * leaves < 2 * (power + 1)
        assert leaves * m < k // 2
        assert k // 4 >= 100 * d and k // 1024**h > 4
        # At most two representative rows, discard one end label per pass.
        endpoint_needs = (k // 2 - 1) * (d - 3) * leaves
        assert endpoint_needs * 8192 >= k**2 * leaves


def check_assignment():
    def optimum(y):
        # Units of half a discrepancy. The calibrated increase is 1.
        values = [[0, -2 + y + 1, -20 + (2 - y)], [0, 0, -20], [-20, -20, 0]]
        return max(permutations(range(3)), key=lambda p: sum(values[i][j] for i, j in enumerate(p)))
    assert optimum(0) == (0, 1, 2)
    assert optimum(2) == (1, 0, 2)


if __name__ == "__main__":
    print("First deletions", check_graph(3200, 8, 7, 8))
    check_sizes()
    check_assignment()
    print("Size inequalities and assignment checks passed")
