"""Local finite checks on the experimental deterministic cubic protocol.

Run with Python 3.10 or later, without optimization. These tests check specific
claims in B.2, C.2, C.4 and C.6. They do not simulate full cake allocations.
"""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import floor, isqrt
from random import Random


def graph_checks(n):
    """All labeled connected, matching-covered graphs up to order n+n.

    Bits are indexed by n*label+row. A matching is a tuple of holders.
    In a balanced graph with >1 row, connected and matching-covered
    implies minimum degree at least two. Use that to restrict enumeration.
    """
    vertices = range(n)
    columns = [s for s in range(1 << n) if s.bit_count() >= 2]
    readers = {s: [i for i in vertices if s & (1 << i)] for s in columns}
    matchings = {p: sum(1 << (n*j+i) for j, i in enumerate(p))
                 for p in permutations(vertices)}
    graphs = {}
    for masks in product(columns, repeat=n):
        if any(sum((c >> i) & 1 for c in masks) < 2 for i in vertices):
            continue
        seen = 1
        for _ in vertices:
            for col in masks:
                if col & seen:
                    seen |= col
        if seen != (1 << n)-1:
            continue
        graph = sum(s << (n*j) for j, s in enumerate(masks))
        allowed = [p for p, mask in matchings.items() if graph & mask == mask]
        covered = 0
        for p in allowed:
            covered |= matchings[p]
        if covered == graph:
            graphs[graph] = masks, allowed

    additions = triple_tests = sign_tests = 0
    for graph, (masks, allowed) in graphs.items():
        # Every edge retained by truncating closures can be added back.
        for pos in range(n*n):
            bit = 1 << pos
            if not graph & bit:
                assert (graph | bit) in graphs
                additions += 1

        triples = {t for t in combinations(vertices, 3)
                   if masks[t[0]] & masks[t[1]] & masks[t[2]]}
        for score in product(range(2), repeat=n):
            if min(score) == max(score):
                continue
            values = [sorted(score[i] for i in readers[mask]) for mask in masks]
            wide = {j for j, v in enumerate(values) if v[0] < v[-1]}
            assert wide
            median = [v[(len(v)-1)//2] for v in values]
            # The last-level signs need two matchings differing on one label,
            # and another label where the difference runs in the other direction.
            j0 = min(wide)
            p0 = next(p for p in allowed if score[p[j0]] == 1)
            q0 = next(p for p in allowed if score[p[j0]] == 0)
            h0 = next(h for h in vertices if score[p0[h]] < score[q0[h]])
            assert h0 != j0
            values_at_pair = [score[m[j0]]-score[m[h0]] for m in allowed]
            for y in values_at_pair:
                # Compute the two actual losses with zero background.
                plus, minus = max(values_at_pair)-y, y-min(values_at_pair)
                assert plus + minus >= 2 and max(plus, minus) >= 1
            sign_tests += 1
            for t in triples:
                # Only one label of the triple needs nonzero range.
                if not any(j in wide for j in t):
                    continue
                assert any(score[p[j]] - score[p[h]] > median[j] - median[h]
                           for j, h in permutations(t, 2) for p in allowed)
                triple_tests += 1
    return len(graphs), additions, sign_tests, triple_tests


def checks_on_prices(seed=124):
    """Exact rational tests with known nonnegative slacks as deficits."""
    rng = Random(seed)
    checked = funded = 0
    for k in range(2, 15):
        edges = list(product(range(k), repeat=2))
        cycles = [((i,j), (i,l), (p,l), (p,j))
                  for i,p in combinations(range(k), 2)
                  for j,l in combinations(range(k), 2)]
        for _ in range(8):
            # Diagonal is a zero-deficit assignment. Numerical units have a
            # smaller radix and precision than a protocol run for convenience.
            q = Fraction(1, rng.choice((3, 10, 1000)))
            L = Fraction(rng.randrange(1, 9), 2)
            x = {(i,j): Fraction(0 if i == j else rng.randrange(61), 23)
                 for i,j in edges}
            def mag(c):
                a,b,d,e = c
                return abs(x[a]-x[b]+x[d]-x[e])
            free = set(edges)
            chosen = []
            for c in sorted(cycles, key=mag, reverse=True):
                if free.issuperset(c):
                    free.difference_update(c)
                    chosen.append(c)
                    if len(chosen) == k:
                        break
            beta = mag(chosen[-1]) if len(chosen) == k else 0
            b = min(2*beta, q)
            if b:
                assert all(max(x[e] for e in c) >= b/4 for c in chosen)
                assert len(set().union(*map(set, chosen))) == 4*k
                funded += 1
            stored = set()
            for i,l in sorted(free):
                v = x[i,l]
                if v == 0 or v >= L:
                    continue
                path = next(((i,j,p,l) for j,p in edges
                             if {(i,j),(p,j),(p,l)} <= stored), None)
                if path is None:
                    stored.add((i,l))
                    continue
                i,j,p,l = path
                u = x[i,j] - x[p,j] + x[p,l]
                z = max(0, u-beta)
                if z:
                    assert beta/2 < L
                correction = floor((v-z)/q)
                estimate = z + correction*q
                assert 0 <= estimate <= v and v-estimate <= b
                radix = isqrt(1000*k-1)+1
                reconstructed = z
                place = 1
                while correction:
                    correction, digit = divmod(correction, radix)
                    term = digit*place*q
                    assert 0 <= term <= L
                    reconstructed += term
                    place *= radix
                assert reconstructed == estimate
                checked += 1
            assert all(not stored.issuperset(c) for c in cycles)
    return checked, funded


def schedule_checks(max_readers=40):
    """All reachable positive sorted counts and partner ratios up to a limit."""
    todo = [(a,b,Fraction(1)) for a in range(1, max_readers+1)
            for b in range(a, max_readers-a+1)]
    seen = set()
    transitions = 0
    while todo:
        a,b,z = state = todo.pop()
        if state in seen:
            continue
        seen.add(state)
        fan = floor(z)
        assert 1 <= z <= Fraction(b,a)
        for x in range(1, a+1):
            # Each of the x survivors forces loss of all her assigned partners.
            for y in range(1, b-x*fan+1):
                aa,bb = sorted((x,y))
                zz = min(2*z, Fraction(bb,aa))
                assert aa*floor(zz) <= 3*(a+b-x-y)
                assert 8*(aa+bb)*bb/zz <= 7*(a+b)*b/z
                transitions += 1
                todo.append((aa,bb,zz))
    return len(seen), transitions


def dyadic_checks():
    """Reference halves have equal mass and arbitrary true masses."""
    def take(v, m):
        if m == 0 or m == len(v):
            return sum(v) if m else 0
        h = len(v)//2
        a,b = sorted((v[:h],v[h:]), key=sum)
        if m <= h:
            return take(a, m)
        return sum(a) + take(b, m-h)
    count = 0
    for n in (2,4,8):
        for v in product(range(3), repeat=n):
            for m in range(n+1):
                assert n*take(v,m) <= m*sum(v)
                count += 1
    return count


def rank_example(r):
    """Enumerate certificates in the dense core with one optional shortcut."""
    # Row u and label j have index 0. The final rows are x,y, labels b,c.
    n = r+4
    w,x,y,z = range(r,n)
    f,b,c,d = range(r,n)
    core = [(i,j) for i in range(r) for j in range(r)]
    path = [(0,f),(w,f),(w,b),(x,b),(x,c),(y,c),(y,d),(z,d),(z,0)]
    edges = core + path + [(x,0)]
    shortcut = 1 << (len(edges)-1)
    masks = []
    for p in permutations(range(n)):
        if all(e in edges for e in enumerate(p)):
            masks.append(sum(1 << edges.index(e) for e in enumerate(p)))
    # All other edges lie in an optimal zero-weight matching without the shortcut.
    covered = 0
    for mask in masks:
        if not mask & shortcut:
            covered |= mask
    assert covered == shortcut-1
    counts = [0,0]
    for graph in range(1 << len(edges)):
        if not 2*n <= graph.bit_count() <= 3*n-2:
            continue
        contained = [mask for mask in masks if mask & graph == mask]
        covered = 0
        for mask in contained:
            covered |= mask
        if not contained or covered != graph:
            continue
        seen_rows, seen_labels = {0}, set()
        for _ in range(n):
            for idx,(i,j) in enumerate(edges):
                if (graph >> idx) & 1 and (i in seen_rows or j in seen_labels):
                    seen_rows.add(i)
                    seen_labels.add(j)
        if len(seen_rows) == len(seen_labels) == n:
            counts[bool(graph & shortcut)] += len(contained)
    assert 3*counts[0] >= sum(counts)
    return counts[0], sum(counts)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for these checks.")
    print("k  graphs  single-edge restorations  signs  median triples")
    for k in (2,3,4):
        print(k, *graph_checks(k), flush=True)
    print("Reconstructed entries and funded price instances", *checks_on_prices())
    print("Schedule states and transitions", *schedule_checks())
    print("Dyadic target tests", dyadic_checks())
    for r in (2,3):
        print("Core size, surviving and total certificates", r, *rank_example(r))
