"""Exact rational fixtures for the one-base division in common.md.

We start at the rounding interface. Rows of the finite cell table describe
piecewise constant nonatomic measures, with small errors on the realized
colors. These fixtures exercise grant ownership, price signs, frozen labels
and reserve scaling. No claim about a full oracle history is made.
"""
from fractions import Fraction as F
from random import Random
from check_prescribed import support, errors


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def run(p, nulls, rng):
    k = p + nulls
    n = 1000 * (k + 2)
    rows, labels = range(p), range(k)
    full = [set(rows) for _ in rows]
    open_pos = [{i} | {j for j in rows if rng.randrange(3)} for i in rows]
    lam = F(1, n ** 2)
    beta = lam ** 15
    gamma = beta / n ** 3
    eta, delta = gamma * lam ** 10, gamma * lam ** 15
    g = eta * lam ** 3
    assert beta / (20*k) > 20*gamma
    t = rng.randrange(2, p+1)
    snapshot = set(rng.sample(list(rows), t))
    # The two original cells carry Q=1 and Q=0. Keep a genuine central
    # gap even if all the other means are near the same number.
    q = [F(1, 2) + rng.randint(-2, 2)*eta for i in rows]
    for r, i in enumerate(sorted(snapshot)):
        q[i] = F(1, 2) + (F(1, 2) + r - t//2)*2*lam*eta
    snapshot_means = sorted(q[i] for i in snapshot)
    center = (snapshot_means[t//2-1] + snapshot_means[t//2])/2
    rates = []
    for z in [F(1), F(0)]:
        f = [F((j if z else k-1-j) + 1, 8*k*k) for j in labels]
        top = (1-sum(f)-gamma-2*p*lam)/k
        assert top > 0
        rates.append([x+top for x in f])
    total = 1-gamma-2*p*lam
    assert all(sum(rate) == total for rate in rates)
    h = [[value/total for value in rate] for rate in rates]

    initial, w, y, stock = [], [], [], [[], []]
    for i in rows:
        mu = [q[i], 1-q[i]]
        target = [dot(mu, col) for col in zip(*rates)]
        # Sparse base graph with ties. A frozen label can have the
        # smallest allowed margin. All numbers are in U units.
        initial.append([2-target[j]-(beta/(20*k) if j >= p else
                         beta*4 if (i < p//2) != (j < p//2) else 0)
                        for j in labels])
        early = errors(2*p+2, (delta if i in snapshot else eta)/1000, rng)
        w.append(gamma+early[0])
        # Assign the tiny errors in cell 0. The errors conserve its mass.
        y.append([mu[0]*total+early[-1], mu[1]*total])
        for family in range(2):
            value = lam*(1+(1-2*family)*(q[i]-center)/4)
            stock[family].append([value + early[1+family*p+j] for j in rows])
        assert sum(y[-1])+w[i]+sum(sum(z[i]) for z in stock) == 1
        assert abs(w[i]-gamma) <= eta
        assert all(abs(dot(y[i], col)-target[j]) <= eta/10
                   for j, col in enumerate(zip(*h)))

    scale = [gamma/x for x in w]
    winners, subtract, opt = [], [], []
    for family in stock:
        values = [[scale[i]*x for x in family[i]] for i in rows]
        m, prices = support(values, full)
        cost = [max(prices)-v for v in prices]
        assert max(cost) <= 4*eta
        winners.append(m)
        subtract.append(cost)
        opt.append([values[i][m[i]] - cost[m[i]] for i in rows])
    differences = [a-b for a,b in zip(*opt)]
    boundaries = sorted([-g, g] + [x for x in differences if -g < x < g])
    left, right = max(zip(boundaries,boundaries[1:]), key=lambda u:u[1]-u[0])
    offset = (left+right)/2
    subtract[0] = [x+offset for x in subtract[0]]
    signs = [int(x < offset) for x in differences]
    assert min(map(lambda x:abs(x-offset), differences)) >= g/(p+1)
    assert min(signs.count(0),signs.count(1)) >= t//2
    taken = [(signs[i],winners[signs[i]][i]) for i in rows]
    unused = {(f,j) for f in range(2) for j in rows} - set(taken)
    assert len(unused) == p

    base = []
    for i in rows:
        ordinary = sum(stock[f][i][j] for f,j in unused)
        # The only remaining colors are the base labels. L is just
        # a new part of the measured cake with equal conditional rates.
        noise = errors(k, (delta if i in snapshot else eta)/1000, rng)
        mass = [dot(y[i], col)+ordinary/k+noise[j] for j,col in enumerate(zip(*h))]
        assert min(mass) >= 0
        assert sum(mass)+w[i]+sum(stock[f][i][j] for f,j in taken) == 1
        for j,col in enumerate(zip(*rates)):
            assert abs(mass[j]-dot([q[i],1-q[i]],col)-ordinary/k) <= eta
        base.append([(initial[i][j]+mass[j])*scale[i] for j in labels])
        assert all(base[-1][i] >= base[-1][j]-4*eta for j in open_pos[i])

    assigned, additive = support(base,open_pos)
    assert max(additive) <= 4*k*eta
    owner = {j:i for i,j in enumerate(assigned)}
    pi = [F(0)]*k
    for i,(f,j) in enumerate(taken):
        pi[assigned[i]] = additive[assigned[i]] - subtract[f][j]
    floor = min(pi[:p])
    pi[:p] = [x-floor for x in pi[:p]]
    assert min(pi) == 0 and sum(pi) <= gamma/4
    compared = 0
    for i in rows:
        true = base[i].copy()
        for j,l in owner.items():
            f,index = taken[l]
            true[j] += scale[i]*stock[f][i][index]
        for j in open_pos[i] | set(range(p,k)):
            raw = (true[assigned[i]]-true[j])/gamma
            supported = raw+(pi[assigned[i]]-pi[j])/gamma
            assert raw >= -(8*k+6)*lam**10 and supported >= 0
            if j >= p or signs[i] != signs[owner[j]]:
                assert supported >= 4*beta
                compared += 1
    return compared, int(any(assigned[i] != i for i in rows))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    rng = Random(120611)
    results = [run(p, n, rng) for p in range(2, 7) for n in range(3) for _ in range(16)]
    cross, changed = map(sum,zip(*results))
    assert changed and cross
    print("Combined offers and base, protected comparisons, rematches",
          len(results), cross, changed)
