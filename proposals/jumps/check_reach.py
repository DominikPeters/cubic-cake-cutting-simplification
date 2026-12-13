"""Finite graph tests for the direct route through dense components."""
from functools import lru_cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "two-child"))
from check_placement import data  # noqa: E402


def bits(m):
    while m:
        x = m & -m
        yield x
        m -= x


def mixed(rows, red):
    return bool(rows & red and rows & ~red)


@lru_cache(maxsize=16000)
def rounds(graph, d, limit):
    """Reader bit masks by label. Return the sets before and parts after each round."""
    parts = [1 << i for i in range(len(graph))]
    history = []
    for _ in range(limit):
        reached = []
        for col in graph:
            seen = 0
            for x in bits(col):
                seen |= parts[x.bit_length()-1]
            reached.append(seen)
        old = parts.copy()
        # Activity is frozen for this round, even though unions are performed in order.
        for col, seen in zip(graph, reached):
            if seen.bit_count() < d:
                continue
            joined = 0
            for x in bits(col):
                joined |= parts[x.bit_length()-1]
            for x in bits(joined):
                parts[x.bit_length()-1] = joined
        history.append((tuple(reached), tuple(parts)))
        if old == parts:
            # Even a fixed partition can have different reachable sets from the prior round.
            history.extend([history[-1]] * (limit - len(history)))
            break
    return tuple(history)


def exhaustive():
    n = 4
    all_rows = (1 << n)-1
    graphs = same = tests = light = 0
    for g, _, _, _ in data(n):
        graphs += 1
        # Every threshold at which a nontrivial join can occur.
        for d in range(2, n+1):
            hist = rounds(g, d, n)
            if hist[-1][1][0] != all_rows:
                continue
            bases = [hist]
            for j, col in enumerate(g):
                for x in bits(col):
                    smaller = g[:j] + (col ^ x,) + g[j+1:]
                    new = rounds(smaller, d, n)
                    for (old_set, old_part), (new_set, new_part) in zip(hist, new):
                        assert all(not b & ~a for a, b in zip(old_set, new_set))
                        assert all(not b & ~a for a, b in zip(old_part, new_part))
                    bases.append(new)
            for red in range(1, 1 << (n-1)):  # Identify complementary colorings.
                h = next(i for i, (_, part) in enumerate(hist) if any(mixed(p, red) for p in part))
                seen, part = hist[h]
                eligible = set()
                for base in bases:
                    if base[h][1] != part:
                        continue
                    same += 1
                    # Round one sets are exactly the direct incidence masks.
                    candidates = {j for j, col in enumerate(base[0][0])
                                  if mixed(col, red) and base[h][0][j].bit_count() >= d}
                    assert candidates
                    eligible.update(candidates)
                for f in eligible:
                    # Delete only the target color at f. All other missing base
                    # edges are free to return in this maximal signed successor.
                    z = seen[f].bit_count()
                    remove = red if 2*(seen[f] & red).bit_count() >= z else ~red
                    successor = g[:f] + (g[f] & ~remove,) + g[f+1:]
                    new = rounds(successor, d, n)[h][0][f].bit_count()
                    assert z >= d and 2*new <= z
                    for a in range(successor[f].bit_count()+1):
                        assert 4*(d+new-a) <= 3*(d+z-a)
                    tests += 1
                    light += g[f].bit_count() < d
        # Limit the cache across different frozen entrances.
        rounds.cache_clear()
    assert graphs == 6785 and light
    return graphs, same, tests, light


def satellites():
    k, size, d = 128, 8, 32
    core = k//2
    mask = (1 << core)-1
    graph = [mask] * core
    for v in range(core, k, size):
        block = ((1 << size)-1) << v
        graph.extend([block | 1] * size)
        graph[0] |= 1 << v
    graph = tuple(graph)
    first, second = rounds(graph, d, 2)
    assert first[1][0].bit_count() < k and second[1][0].bit_count() == k
    red = ((1 << (size//2))-1) << (core+1)
    f = core
    assert not any(mixed(p, red) for p in first[1])
    assert all(mixed(graph[j], red) for j in range(f, f+size))
    assert graph[f].bit_count() < d
    after = graph[:f] + (graph[f] & red,) + graph[f+1:]
    z = second[0][f].bit_count()
    new = rounds(after, d, 2)[1][0][f].bit_count()
    assert z == core + (k-core)//size + size-1 and new == size//2
    assert z - new >= core
    return z, new


def chain():
    k, size, d = 256, 4, 32
    core = k//2
    mask = (1 << core)-1
    g = [mask] * core
    for v in range(core, k, size):
        g.extend([((1 << size)-1) << v] * size)
        g[v] |= 1 << (v-1)
        g[v-1] |= 1 << v
    # Diagonal and both directions across each boundary guarantee coverage.
    hist = rounds(tuple(g), d, k)
    first = next(h for h, (_, part) in enumerate(hist, 1) if part[0].bit_count() == k)
    assert first > 16
    return first


if __name__ == "__main__":
    print("Graphs, equal-partition cases, color exclusions, light-label cases", exhaustive())
    print("Satellite access before/after, rounds down the chain", satellites(), chain())
