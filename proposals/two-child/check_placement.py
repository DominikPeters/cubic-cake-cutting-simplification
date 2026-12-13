"""Exact integer checks for the unshifted fallback, new posting, and pivot proof."""
from itertools import permutations, product, combinations
from random import Random


def data(n):
    # Columns are labels. A matching gives a holder for each column.
    perms = list(permutations(range(n)))
    masks = [sum(1 << (n*j + i) for j, i in enumerate(p)) for p in perms]
    for edges in product([m for m in range(1 << n) if m.bit_count() >= 2], repeat=n):
        if any(sum((m >> i) & 1 for m in edges) < 2 for i in range(n)):
            continue
        connected = 1
        for _ in range(n):
            for col in edges:
                if col & connected:
                    connected |= col
        if connected != (1 << n)-1:
            continue
        g = sum(m << (n*j) for j, m in enumerate(edges))
        matched = [p for p, mask in zip(perms, masks) if g & mask == mask]
        covered = 0
        for p in matched:
            for j, i in enumerate(p):
                covered |= 1 << (n*j+i)
        if g == covered:
            yield edges, matched, masks, g


def pivot():
    graphs = inserts = star = triples = 0
    n = 4
    choices = list(range(n))
    readers = {m: tuple(i for i in choices if m >> i & 1) for m in range(1 << n)}
    for edges, matched, masks, g in data(n):
        graphs += 1
        # A matching through the missing incidence uses no other added edge.
        missing = {m & ~g for m in masks}
        for pos in range(n*n):
            bit = 1 << pos
            if not bit & g:
                assert bit in missing
                inserts += 1
        adj = [t for t in combinations(choices, 3) if edges[t[0]] & edges[t[1]] & edges[t[2]]]
        # Translation and reversal preserve every tested range. Remove symmetries.
        for z in product(range(3), repeat=n):
            if min(z) or not max(z) or z > tuple(max(z)-x for x in z):
                continue
            ranges = []
            for m in edges:
                scores = [z[i] for i in readers[m]]
                ranges.append(max(scores)-min(scores))
            osc = {}
            for j, h in combinations(choices, 2):
                y = [z[p[j]]-z[p[h]] for p in matched]
                osc[j,h] = osc[h,j] = max(y)-min(y)
            for t in adj:
                L = max(osc[j,h] for j,h in combinations(t, 2))
                assert max(ranges[j] for j in t) <= 2*n*L
                triples += 1
            # Terminal estimate. Every possible fixed pivot admits a wide partner.
            for h in choices:
                assert 2*n*max(osc[j,h] for j in choices if j != h) >= max(z)-min(z)
                star += 1
    assert graphs == 6785 and inserts == 34432
    print(f"Covered 4x4 graphs {graphs}, insertions {inserts}, three-column tests {triples}, pivot tests {star}")


def delayed_post():
    rng = Random(3107)
    n = 4
    rows = range(n)
    allowed = [(es, ps) for es, ps, _, _ in data(n) if any(m != 15 for m in es)]
    cases = assignments = wrong = switched = spoiled = 0
    for _ in range(4000):
        es, ps = rng.choice(allowed)
        backs = [j for j in rows if es[j] != 15]
        # Values in a common integer unit. The fixed part can absorb either sign.
        fixed = [[rng.randint(-20, 20) for _ in rows] for _ in rows]
        pairs = []
        alpha, beta = 32, 1
        m = rng.randrange(1,5)
        for _ in range(m):
            back = rng.choice(backs)
            strong = rng.choice([i for i in rows if not es[back] >> i & 1])
            front = rng.choice([j for j in rows if es[j] >> strong & 1])
            z = [rng.randint(-1, 1) if es[back] >> i & 1 else rng.choice([-10**8, 0, 512])
                 for i in rows]
            z[strong] = rng.choice([512, 10**8])
            a = rng.randint(64,128)
            assert min(abs(x-a) for x in z) >= alpha and m*beta <= alpha//8
            pairs.append((front,back,z,a))

        def realize(shift=False, holder=None):
            t = [col[:] for col in fixed]
            for j,l,z,a in pairs:
                threshold = a if shift else 0
                for i in rows:
                    if holder is None:
                        t[j][i] += max(0,z[i]-threshold)
                        t[l][i] += min(0,z[i])
                    elif z[holder[j]] > threshold:
                        t[j][i] += z[i]
                    else:
                        t[l][i] += z[i]
            return t

        def weight(t,p):
            return sum(t[j][p[j]] for j in rows)

        def peaks(t):
            return [max(t[j][i] for j in rows if es[j] >> i & 1) for i in rows]

        old, new = realize(), realize(True)
        p0 = max(ps,key=lambda p: weight(old,p))
        pa = max(ps,key=lambda p: weight(new,p))
        saved = realize(False,p0)
        actual = realize(True,pa)
        for j,i in enumerate(p0):
            assert peaks(saved)[i] - saved[j][i] <= peaks(old)[i] - old[j][i] + m*beta
        W = max(weight(actual,p) for p in ps)
        S0 = sum(peaks(old))-weight(old,p0)
        assert sum(peaks(actual))-W <= S0+n*m*beta+sum(a for _,_,_,a in pairs)
        for p in ps:
            assignments += 1
            if any((z[p[j]] > a) != (z[pa[j]] > a) for j,_,z,a in pairs):
                wrong += 1
                assert W-weight(actual,p) >= alpha-m*beta
        cases += 1
        switched += p0 != pa
        spoiled += sum(peaks(actual))-weight(actual,p0) > 10**6
    assert wrong and switched and spoiled
    print(f"Delayed posts {cases}, matchings {assignments}, wrong-bit matchings {wrong}, changed winners {switched}")
    print(f"Old matching can fail after reorientation by more than a million units in {spoiled} cases")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    pivot()
    delayed_post()
