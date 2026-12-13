"""Exact finite checks of the load potential, placement budget and size bands."""
from itertools import product
from math import isqrt

UNIT = 10**12


def root10(n):
    """Floor of n^(1/10), without floating point."""
    lo, hi = 0, 1 << ((n.bit_length() + 9) // 10)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**10 <= n:
            lo = mid
        else:
            hi = mid
    assert lo**10 <= n < (lo + 1)**10
    return lo


def check_loads():
    # Use a population inside a band, not at its upper end.
    k, K = 3, 4
    edges = list(product(range(k), repeat=2))
    # Each summand is rounded down separately. For a maximizing assignment
    # the resulting error is strictly less than 2k+1 units.
    vertex = [root10(UNIT**10 * x // K) for x in range(k + 1)]
    pool = [root10(UNIT**10 * K**8 * x) for x in range(k*k + 1)]
    best = [-1] * (1 << len(edges))
    for owner in product(range(4), repeat=len(edges)):
        mask = b = 0
        loads = [0] * (2*k)
        for i, ((x, y), choice) in enumerate(zip(edges, owner)):
            if choice:
                mask |= 1 << i
                if choice == 3:
                    b += 1
                else:
                    loads[x if choice == 1 else k + y] += 1
        best[mask] = max(best[mask], pool[b] + sum(vertex[z] for z in loads))
    assert min(best) == 0 and max(best) <= 3*K*UNIT

    # Replace 100t by an independent small cutoff h so both sides of
    # the light-label / suppressed-reader argument are active at this size.
    local = {s: root10(UNIT**10 // (10**10 * K * s**9)) for s in range(1, k + 1)}
    shared = {e: root10(UNIT**10 * K**8 // (10**10 * e**9))
              for e in range(1, k*k + 1)}
    pairs = 0
    for graph in range(1, len(best)):
        e = graph.bit_count()
        present = [i for i in range(k*k) if graph >> i & 1]
        public = []
        for t in range(1, k + 1):
            light = {y for y in range(k) if sum(i % k == y for i in present) < t}
            heavy_degree = [sum(i // k == x and i % k not in light for i in present)
                            for x in range(k)]
            for h in range(1, k + 1):
                mask = sum(1 << i for i in present
                           if i % k in light or heavy_degree[i // k] < h)
                public.append((mask, local[max(t, h)]))
        removed = graph
        while removed:
            after = graph ^ removed
            # Worst possible rounding in the difference, hence a lower
            # bound on the true drop, checked against rounded-up marginals.
            drop = best[graph] - best[after] - (2*k + 1)
            assert drop >= removed.bit_count() * (shared[e] + 1)
            for mask, marginal in public:
                assert drop >= (removed & mask).bit_count() * (marginal + 1)
            pairs += 1
            removed = (removed - 1) & graph
    assert pairs == 3**(k*k) - 2**(k*k)
    return len(best), pairs, pairs*k*k


def check_rerouting():
    # A reader with one heavy neighbor owns 200 edges to degree-one labels.
    # At t=2 it cannot be treated as a low-degree reader.
    K, t = 256, 2
    loads = [200, 0]  # reader and one of its light neighbors
    value = lambda s: root10(UNIT**10 * s // K)
    gain = root10(UNIT**10 // (10**10 * K * (100*t)**9))
    assert value(201) - value(200) + 1 < gain
    before = sum(map(value, loads))
    loads[0] -= 1
    loads[1] += 1
    loads[0] += 1
    assert sum(map(value, loads)) - before - 2 > gain


def check_scales():
    D = 1024
    cases = changed = 0
    # Very large synthetic sizes make all dense floors positive.
    for exponent in (128, 129, 256, 511, 512, 1024):
        K = 1 << exponent
        L = exponent + 1
        H = (L - 1).bit_length()
        for k in (K//2 + 1, 3*K//4, K - 1, K):
            for j in range(1, H + 2):
                prev = K*K // D**(j-1)
                d = K // D**j
                assert d > 1000
                m0 = min(k, K // D**(j-1))
                if j <= H:
                    # Smallest genuine dense entry.
                    e = 500*K*d + 1
                    assert 2*(isqrt(e-1) + 1) >= m0
                if j > 1:
                    # Smallest live path from any earlier genuine entry.
                    e = 500*prev + 1 - H*K
                    assert e >= prev and 2*(isqrt(e-1) + 1) >= m0
                cases += 1
            limit = 500*K*K // D**H
            boundary = (m0//2)**2
            for e in (2*k, boundary-1, boundary, boundary+1, limit-1, limit):
                if e < 2*k:  # The formal cap boundary can be below minimum degree.
                    continue
                assert e <= limit <= k*k
                root = isqrt(e-1) + 1
                m = min(m0, 2*root)
                changed += m < m0
                assert 500*K*m >= e
                assert k*m <= 2*K*root and e <= K*root and k**3 <= 2*K*K*e
                assert e*L**10 <= 500*K*K
                cases += 1
    assert changed
    return cases, changed


def check_bands():
    count = 0
    for k in range(2, 512):
        K = 1 << (k - 1).bit_length()
        # A prescribed largest child c can have all remaining children as
        # singletons. Any other child of this band would need > K/2 members.
        for c in range(1, k):
            child_K = 1 << (c - 1).bit_length()
            assert (child_K == K) == (2*c > K)
            if child_K == K:
                assert k-c <= K//2
            else:
                assert 2*child_K <= K
            count += 1
    return count


if __name__ == "__main__":
    check_rerouting()
    print("graphs, proper subgraph pairs, local bounds", check_loads())
    print("scale checks, smaller stocks", check_scales())
    print("population transitions", check_bands())
