"""Finite checks of the direct trial graph test. Run with Python 3.10+."""

from itertools import permutations
from math import prod


def partitions(n):
    """Restricted growth strings, one per unordered partition."""
    if n == 1:
        yield (0,)
        return
    for prefix in partitions(n - 1):
        for last in range(max(prefix) + 2):
            yield prefix + (last,)


def subsets(edges):
    mask = edges
    while True:
        yield mask
        if not mask:
            return
        mask = (mask - 1) & edges


def column_masks(k):
    # Rows occupy successive bits within each column.
    return [((1 << k) - 1) << (k * j) for j in range(k)]


def components(k, edges):
    names = list(range(2 * k))
    for j in range(k):
        for i in range(k):
            if edges & (1 << (j * k + i)):
                old, new = names[i], names[k + j]
                names = [new if name == old else name for name in names]
    return names


def connected(k, edges):
    return len(set(components(k, edges)[:k])) == 1


def heavy_info(k, edges, d):
    heavy = sum(c & edges for c in column_masks(k) if (c & edges).bit_count() >= d)
    return heavy, 2 * k - len(set(components(k, heavy)))


def partition_costs(k, b):
    for p in partitions(2 * k):
        parts = 1 + max(p)
        cut = sum(
            1 << (k * j + i)
            for i in range(k) for j in range(k) if p[i] != p[k + j]
        )
        yield b * (2 * k - parts), -parts, cut


def best(costs, edges):
    return min((fee + (cut & edges).bit_count(), neg_parts, cut & edges)
               for fee, neg_parts, cut in costs)


def check_partitions(k=3):
    graphs = range(1 << (k * k))
    pairs = demotions = preserved = 0
    for b in (1, 2, 3):
        costs = list(partition_costs(k, b))
        assert len(costs) == 203
        opt = [best(costs, graph) for graph in graphs]
        for graph in graphs:
            before, _, monitored = opt[graph]
            for _, negative_parts, cut in costs:
                crossing = cut & graph
                if negative_parts == -2 and crossing.bit_count() <= b:
                    assert not crossing & ~monitored
            for after in subsets(graph):
                loss = graph ^ after
                drop = before - opt[after][0]
                assert (monitored & loss).bit_count() <= drop <= loss.bit_count()
                pairs += bool(loss)
        for d in (2, 3):
            info = [heavy_info(k, graph, d) for graph in graphs]
            for graph in graphs:
                heavy, rank = info[graph]
                cost, _, monitored = opt[graph]
                passes = connected(k, heavy | monitored)
                for after in subsets(graph):
                    kept, new_rank = info[after]
                    assert new_rank <= rank and not kept & ~heavy
                    if heavy & after & ~kept:
                        assert new_rank < rank
                        demotions += (graph ^ after).bit_count() == 1
                    if passes and opt[after][0] == cost and new_rank == rank:
                        assert connected(k, kept | (monitored & after))
                        preserved += after != graph
    assert pairs == 3 * (3 ** (k * k) - len(graphs))
    assert demotions and preserved
    print(f"Partition checks: {pairs} strict pairs, {demotions} single-edge "
          f"demotions, {preserved} surviving connections")


def check_signs(k=3):
    """Use exact matching weights on the entrance, allowing edges to return."""
    columns = column_masks(k)
    mats = [sum(1 << (j * k + i) for j, i in enumerate(p)) for p in permutations(range(k))]
    covered = {0}
    for mat in mats:
        covered.update([g | mat for g in covered])
    covered = {g for g in covered if connected(k, g)}
    comparisons = halvings = 0
    for graph in covered:
        available = [m for m in mats if not m & ~graph]
        degree = [(c & graph).bit_count() for c in columns]
        for base in covered:
            if base & ~graph:
                continue
            for colors in range(1, (1 << k) - 1):
                high = sum(colors << (k * j) for j in range(k))
                # Every matching in the base has weight 0. An edge outside
                # costs 1, less than the signed gain of 2. Pivot is constant.
                for column in columns:
                    keep = base & column & high
                    reject = base & column & ~high
                    if not keep or not reject:
                        continue
                    for color in (high, ~high):
                        weights = {
                            m: 2 * (m & column & color).bit_count() - (m & ~base).bit_count()
                            for m in available
                        }
                        optimum = max(weights.values())
                        assert optimum == 2
                        assert all(w < optimum for m, w in weights.items()
                                   if m & column & ~color)
                        comparisons += 1
                        if (graph & column & color).bit_count() * 2 > (graph & column).bit_count():
                            continue
                        # Keep even the edges which might return elsewhere.
                        successor = graph & ~(column & ~color)
                        for d in range(2, k + 2):
                            if (graph & column).bit_count() >= d:
                                continue
                            for q in range(sum(a < d for a in degree), k + 1):
                                new = [max(1, (c & successor).bit_count()) for c in columns]
                                assert 2 * prod(sorted(new)[:q]) <= prod(sorted(degree)[:q])
                                halvings += 1
    assert comparisons and halvings
    print(f"Sign checks: {comparisons} exclusions, {halvings} order-statistic bounds")


def check_required(k):
    """Construct covered graphs as connected unions of perfect matchings."""
    covered = {0}
    for p in permutations(range(k)):
        mat = sum(1 << (j * k + i) for j, i in enumerate(p))
        covered.update([g | mat for g in covered])
    covered = {g for g in covered if connected(k, g)}
    bits = [1 << i for i in range(k * k)]
    required = {}
    for graph in covered:
        # The upper ideal property needs checking only on one-edge additions.
        assert all((graph | bit) in covered for bit in bits if not bit & graph)
        required[graph] = sum(bit for bit in bits if graph & bit and (graph ^ bit) not in covered)
        for vertex in range(2 * k):
            star = sum(bit for pos, bit in enumerate(bits)
                       if vertex in (pos % k, k + pos // k)) & graph
            if star.bit_count() == 2:
                assert not star & ~required[graph]
    cases = gains = 0
    for d in range(2, k + 1):
        info = {g: heavy_info(k, g, d) for g in covered}
        for graph in covered:
            heavy, rank = info[graph]
            forced = required[graph]
            if not connected(k, heavy | forced):
                continue
            gains += not connected(k, heavy)
            # All covered subgraphs, omitting only subsets of unforced edges.
            for mask in subsets(graph ^ forced):
                base = forced | mask
                if base in covered and info[base][1] == rank:
                    assert connected(k, info[base][0] | forced)
                    cases += 1
    assert cases and gains
    print(f"Required edges at k={k}: {len(covered)} covered graphs, "
          f"{gains} extra passing cases, {cases} surviving connections")


def check_direct_costs():
    """Check the direct-first constants at the endpoints of each level."""
    from math import isqrt

    D = 1024
    cases = 0
    for exponent in (192, 256, 512, 1024):
        K = 1 << exponent
        L = exponent + 1
        for j in range(1, (L - 1).bit_length() + 1):
            z = D ** (j - 1)
            d = K // (D * z)
            assert d >= 2000 and z * z <= K
            # w_j >= 1/z and w_j * floor(d/1000)/d >= 1/(4096z)
            assert 1 << (j - 1) <= z
            assert 4096 * z * (d // 1000) >= d * (1 << (j - 1))
            for k in (K // 2 + 1, K):
                lo = 500 * K * K // (D * z) + 1
                hi = min(k * k, 500 * K * K // z)
                for e in {lo, hi, K * K // L, K * K // L + 1}:
                    if not lo <= e <= hi:
                        continue
                    m = min(k, (K + z - 1) // z, 2 * (isqrt(e - 1) + 1))
                    delta = (e + k - 1) // k
                    assert min(delta, m) >= 500 * d
                    assert min((m + 1) // 2, delta) // 18 >= d // 1000
                    assert z * (e + k * m + K * isqrt(K)) <= 503 * K * K
                    if e * L <= K * K:
                        assert L <= 4096 * z
                    cases += 1
    print(f"Direct-first level and cost bounds: {cases} cases")


def check_corner():
    for k in (5, 8, 16):
        x, y, anchor, *others = column_masks(k)
        ordinary = sum(others) | anchor
        u = sum(1 << (j * k) for j in range(k))
        graph = (ordinary & ~u) | 0b011 | (0b101 << k)
        for extra in (anchor & u, 0):
            g = graph | extra
            heavy, _ = heavy_info(k, g, k - 1)
            assert connected(k, heavy) == bool(extra)
            small_cuts = (x | y) & g
            assert all((c & g).bit_count() == 2 for c in (x, y))
            assert connected(k, heavy | small_cuts)
    print("Corner covered before and after losing the anchor edge")


if __name__ == "__main__":
    check_partitions()
    check_signs()
    check_required(3)
    check_required(4)
    check_direct_costs()
    check_corner()
