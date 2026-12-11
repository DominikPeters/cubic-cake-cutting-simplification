"""Finite instances of the obstruction in global.md."""


def check(t):
    core = range(t)
    rows = set(range(t, 6*t))
    labels = rows.copy()
    connectors = set(range(2*t, 6*t))
    high = set(range(2*t, 4*t))
    portals = set(range(t, 2*t))
    local = [set(range(2*t+4*j, 2*t+4*j+4)) for j in core]
    graph = {(i, j) for i in core for j in core}
    graph.update((t+j, b) for j in core for b in local[j] | {j})
    graph.update((0, c) for c in portals)
    graph.update((x, b) for x in connectors for b in labels)

    def cover(edges):
        vertices = range(6*t)
        adj = [[] for i in vertices]
        for i, j in edges:
            adj[i].append(j)
        owner = {}

        def augment(i, seen):
            for j in adj[i]:
                if j in seen:
                    continue
                seen.add(j)
                if j not in owner or augment(owner[j], seen):
                    owner[j] = i
                    return True
            return False

        assert all(augment(i, set()) for i in vertices)
        for reverse in (False, True):
            arcs = [[] for i in vertices]
            for i, j in edges:
                a, b = (owner[j], i) if reverse else (i, owner[j])
                arcs[a].append(b)
            found = {0}
            queue = [0]
            for i in queue:
                for j in arcs[i]:
                    if j not in found:
                        found.add(j)
                        queue.append(j)
            assert len(found) == 6*t

    def construct(pos, neg, last, active, edges):
        available = labels - {pos, neg}
        left = connectors.copy()
        remaining = rows.copy()
        columns = labels.copy()
        if active is not None:
            ca = min(portals & available)
            ba = min(local[active] & available)
            x = max(left)
            assert {(0, ca), (x, ca), (x, ba),
                    (t+active, ba), (t+active, active)} <= edges
            available -= {ca, ba}
            left.remove(x)
            remaining -= {x, t+active}
            columns -= {ca, ba}
        first = min(portals & available)
        available.remove(first)
        reserve = {}
        for j in core:
            if j != active:
                reserve[j] = sorted(local[j] & available)[:2-int(j == last)]
                available -= set(reserve[j])
        if pos is None:
            pos = available.pop()
        if neg is None:
            neg = available.pop()
        hh = sorted(high & left)[:2]
        ll = sorted(left - high)[:2]
        path = [0, first, hh[0], pos, hh[1], available.pop(), ll[0], neg, ll[1]]
        left -= set(hh + ll)
        for j in core:
            if j != active and j != last:
                a, b = reserve[j]
                path += [a, t+j, b, left.pop()]
        while left:
            path += [available.pop(), left.pop()]
        path += [reserve[last][0], t+last, last]
        assert not available and len(path) == 2*len(columns)+2
        assert set(path[2::2]) == remaining and set(path[1:-1:2]) == columns
        for i, (a, b) in enumerate(zip(path, path[1:])):
            assert ((b, a) if i % 2 else (a, b)) in edges

    count = 0
    for pos in [None, *labels]:
        for neg in [None, *labels]:
            if pos == neg and pos is not None:
                continue
            edges = {(i, j) for i, j in graph
                     if (j != pos or i in high) and (j != neg or i not in high)}
            cover(edges)
            for last in core:
                for active in [None, *core]:
                    if active != last:
                        construct(pos, neg, last, active, edges)
            count += 1
    print(t, count, count*t*t)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    print("Group size, survivors, paths")
    for size in [4, 5, 6, 8]:
        check(size)
