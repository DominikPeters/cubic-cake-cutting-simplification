"""Finite tests for global.md. Run with Python 3.10+ and assertions enabled."""
from collections import Counter
from dataclasses import dataclass
from random import Random

stats = Counter()


def mask(rows):
    return sum(1 << i for i in rows)


def bits(value):
    while value:
        low = value & -value
        yield low.bit_length() - 1
        value -= low


@dataclass
class Block:
    rows: list
    arrivals: list
    departures: list
    free: list


def verify_connected(graph, owners):
    """Every diagonal is present and its contraction is strongly connected."""
    k = len(graph)
    assert sorted(owners) == list(range(k))
    by_owner = [0] * k
    for j, readers in enumerate(graph):
        assert (readers >> owners[j]) & 1
        by_owner[owners[j]] = readers
    for forward in (True, False):
        reached = 1
        while True:
            before = reached
            for i, readers in enumerate(by_owner):
                if forward and readers & reached:
                    reached |= 1 << i
                if not forward and reached >> i & 1:
                    reached |= readers
            if before == reached:
                break
        assert reached == (1 << k) - 1
    stats['connected'] += 1


def verify_payment(old, new, positive=None, negative=None, high=0):
    """Use u=40*K^20 so g=40. Multiply row readings by K to stay integral."""
    k = len(old)
    g, tail = 40, 1
    u = g * k**20
    signed = positive is not None
    maxima = [0] * k
    delta = [[0] * k for _ in range(k)]
    for j in range(k):
        assert new[j] and new[j] | old[j] == old[j]
        for i in range(k):
            if signed:
                delta[i][j] = g * (high >> i & 1) * ((j == positive) - (j == negative))
            else:
                delta[i][j] = -g * ((old[j] ^ new[j]) >> i & 1)
        maxima[j] = max(delta[i][j] for i in bits(old[j]))
    highest = max(maxima)
    prices = [highest - c for c in maxima]
    assert 4 * sum(prices) < u
    grants = [u - tail - sum(prices) + k * p for p in prices]
    assert min(grants) > 0 and sum(grants) + k * tail == k * u
    # Grants use units scaled by k. The value transferable at an uncovered
    # boundary exceeds everything a rival can receive from any later tail.
    assert min(grants) >= u // 2 > u // 8 > k * tail
    for i in range(k):
        total = sum(delta[i])
        reading = [u - total + k * c for c in delta[i]]
        assert min(reading) > 0 and sum(reading) == k * u
        if signed and i < k // 2:
            free_core = [j for j in range(k - 1)
                         if new[j] == (1 << (k // 2)) - 1 and j != i]
            pairs = free_core[::2]
            assert all(a + 1 < b for a, b in zip(pairs, pairs[1:]))
            assert 2 * len(pairs) >= len(free_core) >= k // 3
            stats['disjoint pairs'] += len(pairs)
        tied = u - total + u - tail - sum(prices) + k * highest
        for j in range(k):
            if old[j] >> i & 1:
                gap = tied - reading[j] - grants[j]
                assert gap == (0 if new[j] >> i & 1 else k * g)
                stats['payment comparisons'] += 1
    stats['payments'] += 1


def pay_batches(old, goal, owners, detailed):
    """Use actual individual edge chunks on the small instances."""
    k = len(old)
    assert all(a | b == a for a, b in zip(old, goal))
    deleted = sum((a ^ b).bit_count() for a, b in zip(old, goal))
    assert deleted >= k
    count = (deleted + k - 1) // k
    q, r = divmod(deleted, count)
    assert k // 2 <= q <= k and q + bool(r) <= k
    stats['bulk batches'] += count
    if detailed:
        pending = iter([(j, i) for j in range(k) for i in bits(old[j] ^ goal[j])])
        state = old.copy()
        for index in range(count):
            previous = state.copy()
            for _ in range(q + (index < r)):
                j, i = next(pending)
                state[j] ^= 1 << i
            verify_connected(state, owners)
            verify_payment(previous, state)
        assert state == goal
    return deleted


def play(h, b, policy, seed=9321, detailed=False):
    rng = Random(seed)
    assert h & (h - 1) == 0 and h >= 32
    k, m = 2 * b * h, h.bit_length() - 1
    all_rows = (1 << k) - 1
    core = list(range(k // 2))
    graph = [0] * k
    owners = list(range(k))
    blocks = []
    for i in core:
        graph[i] = mask(core)
    for t in range(b):
        first = k // 2 + t * h
        rows = list(range(first, first + h))
        graph[2 * t] = mask([2 * t, first + 1])
        graph[first] = mask([first, 2 * t + 1])
        readers = mask(rows)
        for j in rows[1:]:
            graph[j] = readers
        blocks.append(Block(rows, [first], [first + 1], rows[1:]))
    verify_connected(graph, owners)
    pay_batches([all_rows] * k, graph, owners, detailed)
    s = h
    while s >= (16 if detailed else 16 * (m + 1)):
        if any(s < 4 * len(f.arrivals) + 4 for f in blocks):
            break
        level = 0
        children = []
        goal = graph.copy()
        for f in blocks:
            assert len(f.rows) == s and len(f.arrivals) == len(f.departures)
            fixed = f.arrivals + f.departures
            assert len(set(fixed)) == len(fixed)
            fresh = sorted(set(f.rows) - set(fixed))
            rng.shuffle(fresh)
            left, right = fixed + fresh[s // 2:], fresh[:s // 2]
            a, z = mask(left), mask(right)
            assert len(left) == len(right) == s // 2
            held = [[], []]
            clean = set(f.free)
            for _ in range(s // 8):
                mixed = [j for j, readers in enumerate(graph) if readers & z and readers & ~z]
                assert set(mixed) == clean
                assert all(graph[j] == a | z for j in mixed)
                assert sum(v.bit_count() for v in graph) >= k * k // 5
                if policy == 'opposed':
                    sides = [0, 1]
                elif policy == 'single':
                    sides = [rng.randrange(2)]
                elif policy == 'random':
                    sides = [rng.randrange(2) for _ in range(rng.randint(1, 2))]
                else:
                    sides = [int(policy), int(policy)]
                previous = graph.copy()
                picked = rng.sample(mixed, len(sides))
                for side, j in zip(sides, picked):
                    clean.remove(j)
                    held[side].append(j)
                    graph[j] = (a, z)[side]
                    goal[j] = graph[j]
                if detailed and (len(picked) == 1 or sides == [0, 1]):
                    neutral = k // 2 - 1
                    pos, neg = (picked[0], neutral) if sides == [1] else (neutral, picked[0])
                    if len(picked) == 2:
                        pos, neg = picked[1], picked[0]
                    verify_payment(previous, graph, pos, neg, z)
                level += 1
            # Build a connected matching-covered subgraph contained in every prefix.
            labels = sorted(clean)
            rng.shuffle(labels)
            x, y = labels.pop(), labels.pop()
            ia, oa = left[-2:]
            ib, ob = right[-2:]
            owners[x], owners[y] = ia, ib
            goal[x], goal[y] = mask([ia, ob]), mask([ib, oa])
            need = len(left) - len(f.arrivals) - 1 - len(held[0])
            assert 0 <= need <= len(labels)
            children.extend([
                Block(left, f.arrivals + [ia], f.departures + [oa], held[0] + labels[:need]),
                Block(right, [ib], [ob], held[1] + labels[need:])
            ])
            for child in children[-2:]:
                available = sorted(set(child.rows) - set(child.arrivals))
                assert len(available) == len(child.free)
                readers = mask(child.rows)
                for j, i in zip(child.free, available):
                    goal[j], owners[j] = readers, i
        assert level == k // 16
        verify_connected(goal, owners)
        verify_connected(graph, owners)
        loss = pay_batches(graph, goal, owners, detailed)
        assert loss <= k * s // 2
        if not detailed:
            assert 64 * loss >= 11 * k * s
        stats['levels'] += 1
        stats['restriction rounds'] += level
        blocks, graph, s = children, goal, s // 2


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    for policy in ['single', 'opposed', '0', '1', 'random']:
        for h, b in [(32, 1), (32, 2)]:
            play(h, b, policy, detailed=True)
        for h, b in [(256, 3), (512, 2), (1024, 1)]:
            play(h, b, policy)
    print(dict(stats))
