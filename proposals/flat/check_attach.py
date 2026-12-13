"""Exact arithmetic for the successive median example and attachment bounds."""
from fractions import Fraction as F
from itertools import permutations
from random import Random

rng = Random(241)


def local_profile(k):
    # Use larger t than the manuscript for compact test numerators.
    t = F(1, 100*k)
    delta, rho, eta, lam, mu = (t**a for a in (80,60,70,8,4))
    h = k//2
    m = (k+2)//3
    labels = range(k)
    cell = F(1,k)
    starts = 3*delta/rho
    mass = [[cell+delta*((j==h)-(i==j)) for j in labels] for i in labels]
    assert all(sum(row) == 1 for row in mass)
    endpoints = set()

    # Read each actual mark on the positive two-density cells.
    def cut(i, target):
        for j, v in enumerate(mass[i]):
            if target <= v:
                if target <= starts:
                    return j*cell+target
                return j*cell+starts+(target-starts)*(cell-starts)/(v-starts)
            target -= v
        raise AssertionError("unreachable cut")

    for b in range(1,k):
        marks = sorted(cut(i,b*cell) for i in labels)
        assert marks[(k-1)//2] == b*cell
        endpoints.update(marks)
    d = [[max(row)-x for x in row] for row in mass]
    full = sorted((x for row in d for x in row), reverse=True)
    r = full[m-1]/rho
    assert r == 2*delta/rho < starts
    assert all(x <= rho*r for x in full)
    for j in labels:
        endpoints.update(j*cell+x/rho for x in set(full))
        endpoints.update([j*cell+mu*r, j*cell+lam*r])

    U = k*lam*r
    price = [delta/U if j != h else F(0) for j in labels]
    assert sum(price) < F(1,4) and delta/U > eta
    tail = eta/40
    base = (1-tail-sum(price))/k
    consumed = F(0)
    for x in price:
        consumed += U*(x+base)
        pos = min(k-1,consumed//(lam*r))
        endpoints.add(pos*cell + (consumed-pos*lam*r))
    end = (k-1)*cell+lam*r
    start = end-U*tail
    assert start in endpoints and end in endpoints
    assert not any(start < x < end for x in endpoints)
    assert consumed == U*(1-tail)
    for i,row in enumerate(mass):
        final = [x-lam*r+U*(base+price[j]) for j,x in enumerate(row)]
        assert all(max(final)-x == delta*(i==j) for j,x in enumerate(final))
        assert delta > 2*U*tail
        # Same provisional partition on the graph missing the diagonal.
        visible = [x+price[j]*U for j,x in enumerate(row) if j != i]
        assert len(set(visible)) == 1
        if i != h:
            assert all(row[h] > x for j,x in enumerate(row) if j not in (i,h))
    # Cyclic disjoint matchings. At step s each fresh loss i is visible
    # at the old label i+s, and its holder is i-1 modulo k.
    open_sets = [set(labels) for _ in labels]
    for s in range(k-1):
        for i in labels:
            target = (i+s)%k
            assert target in open_sets[i] and target in open_sets[(i-1)%k]
        for i in labels:
            open_sets[i].remove((i+s)%k)
    assert all(len(row)==1 for row in open_sets)


def visible(k):
    perms = list(permutations(range(k)))
    for _ in range(40):
        H = [set(range(k)) for _ in range(k)]
        for perm in rng.sample(perms, (k-1)//2):
            for i,j in enumerate(perm):
                if rng.randrange(4):
                    H[i].discard(j)
        deg = min(min(map(len,H)), min(sum(j in row for row in H) for j in range(k)))
        rate = F(deg,k)
        assert rate > F(1,2)
        losses = [(i,h) for i in range(k) for h in range(k)
                  if i != h and rng.randrange(3)==0]
        best = max(sum(M[h] in H[i] for i,h in losses)
                   for M in perms if all(j in H[i] for i,j in enumerate(M)))
        assert best >= len(losses)*(2*rate-1)**2/rate


if __name__ == "__main__":
    for k in range(4,27):
        local_profile(k)
    for k in range(3,8):
        visible(k)
    print("23 nested profile sizes and 200 weighted attachment bounds passed.")
