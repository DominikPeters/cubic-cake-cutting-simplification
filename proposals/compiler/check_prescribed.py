"""Local exact arithmetic for prescribed.md. Python 3.10+, no external packages.

Small tables exercise the support and reserve calculations independently of
the large-population trigger. Separate abstract histories test the charge.
These examples do not generate physical cake-cutting executions.
"""
from fractions import Fraction as F
from itertools import permutations
from random import Random


def support(values, graph):
    """Sparse maximum assignment and least nonnegative additive prices."""
    rows = range(len(graph))
    match = max((m for m in permutations(rows)
                 if all(m[i] in graph[i] for i in rows)),
                key=lambda m: sum(values[i][m[i]] for i in rows))
    prices = [F(0)] * len(rows)
    for _ in rows:
        for i in rows:
            j = match[i]
            prices[j] = max(prices[j], max(values[i][q]-values[i][j]+prices[q]
                                           for q in graph[i]))
    assert min(prices) == 0
    assert all(values[i][match[i]] + prices[match[i]] >= values[i][q]+prices[q]
               for i in rows for q in graph[i])
    return match, prices


def errors(m, tol, rng):
    v = [tol * rng.randrange(-4, 5) / 4 for _ in range(m//2)]
    z = v + [-t for t in v] + [F(0)] * (m % 2)
    rng.shuffle(z)
    return z


def instance(k, p, rng):
    pos, labels = range(p), range(k)
    full = [set(pos) for _ in pos]
    edges = [{i} | {j for j in pos if rng.randrange(3)} for i in pos]
    t = rng.randrange(2, p+1)
    fine = set(rng.sample(list(pos), t))
    lam = F(1, (1000*k)**4)
    floor = F(1, 2)
    gamma = lam**15/(1000*k)**3
    eta, delta = gamma*lam**10, gamma*lam**15
    g, d = eta*lam**3, 2*lam*eta
    tol = [delta if i in fine else eta for i in pos]
    q = [F(1, 2)+rng.randrange(-1, 2)*d/10 for _ in pos]
    # At least floor(t/2) on either side of 1/2. Width exactly d.
    for j, i in enumerate(sorted(fine)):
        q[i] = F(1, 2)+(F(1, 2)+j-t//2)*d

    eps = F(1, (1000*k)**8)
    mass = [F(rng.randrange(2, 5), 4) for _ in pos]
    effective = [[F(4) + (rng.randrange(-5, 2)*eps if i != j else 0)
                  for j in labels] for i in pos]
    init, prices = support(effective, edges)
    assert sum(prices) <= k*k*eps
    prices += [F(0)]*(k-p)
    W, base, families = [], [], [[], []]
    for i in pos:
        z = mass[i]*(1-sum(prices)-F(p, 8*k))-gamma-2*p*lam
        assert z > 0
        # A row of post-refund scores followed by the common preparation.
        initial = [(effective[i][j]+prices[j]+F(int(j<p), 8*k))*mass[i]+z/k
                   for j in labels]
        assert all(initial[init[i]] >= initial[j] for j in edges[i])
        assert all(initial[init[i]]-initial[j] >= floor/(9*k) for j in range(p, k))
        y = errors(1+k+2*p, tol[i], rng)
        W.append(gamma+y[0])
        base.append([initial[j] + y[1+j] for j in labels])
        for f in range(2):
            target = lam*(1+(1-2*f)*(q[i]-F(1, 2))/4)
            families[f].append([target+y[1+k+f*p+j] for j in pos])
    scale = [gamma/u for u in W]

    signs = []
    assigned, charges, nets = [], [], []
    for vals in families:
        scaled = [[scale[i]*t for t in vals[i]] for i in pos]
        m, a = support(scaled, full)
        h = [max(a)-v for v in a]
        assert max(h) <= 4*eta
        assigned.append(m)
        charges.append(h)
        nets.append([scaled[i][m[i]]-h[m[i]] for i in pos])
    dif = [a-b for a, b in zip(*nets)]
    pts = sorted([-g, g]+[x for x in dif if -g < x < g])
    left, right = max(zip(pts, pts[1:]), key=lambda pair: pair[1]-pair[0])
    shift = (left+right)/2
    charges[0] = [a+shift for a in charges[0]]
    signs = [int(x < shift) for x in dif]
    assert min(signs.count(0), signs.count(1)) >= t//2
    selected = [(f, assigned[f][i]) for i, f in enumerate(signs)]
    unused = [(f, j) for f in range(2) for j in pos if (f, j) not in selected]
    assert len(unused) == p
    for i in pos:
        common = sum(families[f][i][j] for f, j in unused)/k
        assert common >= tol[i]
        err = errors(k, tol[i], rng)
        base[i] = [(base[i][j]+common+err[j])*scale[i] for j in labels]
        assert all(base[i][j]-base[i][init[i]] <= 8*eta for j in edges[i])

    final, additive = support(base, edges)
    combined = [F(0)]*k
    for i, (f, j) in enumerate(selected):
        combined[final[i]] = additive[final[i]]-charges[f][j]
    low = min(combined[:p])
    combined[:p] = [x-low for x in combined[:p]]
    assert max(combined) <= (8*k+6)*eta
    assert sum(combined)/gamma <= F(1, 4)
    holders = {j:i for i, j in enumerate(final)}
    opposite = 0
    for i in pos:
        scores = base[i][:]
        for j, l in holders.items():
            f, a = selected[l]
            scores[j] += scale[i]*families[f][i][a]
        for j in edges[i] | set(range(p, k)):
            physical = (scores[final[i]]-scores[j])/gamma
            supported = physical+(combined[final[i]]-combined[j])/gamma
            assert physical >= -(8*k+6)*lam**10 and supported >= 0
            if j >= p or signs[i] != signs[holders[j]]:
                assert supported >= 4*lam**15
                opposite += 1
    return opposite, int(init != final)


def histories(rng):
    results = [0, 0, 0]
    longest = 0
    for _ in range(8000):
        k = rng.randrange(100, 10**6)
        # Test charging at arbitrary lower cutoffs. Exact exponent is immaterial.
        high = rng.randrange(k//10, k+1)
        null = rng.choice((0, 1, rng.randrange(k)))
        p = k-null
        largest = p-rng.randrange(min(p, 5))
        if largest == k:
            largest -= 1
        b = 8*(k-largest+1)
        triggers = []
        total = 0
        designated = 0
        while True:
            # One peak count per attempt. A failed class test can take the
            # ordinary count over budget but never more than double it.
            if b < p and rng.randrange(4):
                peak = rng.randrange(b+1, min(2*b, p)+1)
            else:
                peak = rng.randrange(max(1, designated), min(p, b)+1)
            if peak+designated >= high:
                total += high
            else:
                total += peak+designated
                if peak <= b:
                    if not designated:
                        minority = k-max(null, largest)
                        results[int(null>=largest)] += 1
                        break
                    smaller = rng.randrange(designated//2, p//2+1)
                    largest = p-smaller
                    b = 8*(k-largest+1)
                    designated = 0
                    continue
                if triggers:
                    assert peak > 2*triggers[-1]
                triggers.append(peak)
                designated = peak
                b = 2*peak
                if b < high:
                    continue
            minority = max(1, high//4)
            results[2] += 1
            break
        assert total <= 64*minority
        longest = max(longest, len(triggers))
    assert min(results) > 0 and longest >= 4
    return results, longest


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    rng = Random(8533741)
    examples = [instance(k, p, rng) for k in range(3, 7)
                for p in range(2, k+1) for _ in range(12)]
    print("Offer examples, cross comparisons, rematches", len(examples),
          sum(u for u, _ in examples), sum(v for _, v in examples))
    print("Budget histories (positive, null largest, high), maximum overruns", *histories(rng))
