"""Exact local errors for scalar.md and transfer.md. No query solver is assumed."""
from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(89753)


def rates(k, p, menu, d, q):
    gamma, lam = Q(1, 1000*k), Q(1, 100*k)
    z = [Q(1 + ((i%2)*2-1)*(d-Q(1, 2)), 100*k*k) for i in range(k)]
    first = ([gamma]+[lam*(1+s*(q-Q(3, 8))/4) for s in (1, -1) for _ in range(p)]
             if menu else [gamma]*min(k, 3))
    extra = (1-sum(first)-sum(z))/k
    return first+[a+extra for a in z]


def run(k, p, menu, e, fixed):
    def push(total, want):
        return min(total, max(0, want+(fixed or rng.choice([-1, 1]))*e))

    def split(m, r):
        assert min(r) >= 0 and sum(r) == 1
        out = []
        left, s = m, Q(1)
        for a in r[:-1]:
            x = push(left, left*a/s)
            out.append(x)
            left, s = left-x, s-a
        out.append(left)
        assert sum(out) == m and min(out) >= 0
        assert all(abs(x-m*a) <= len(r)*e for x, a in zip(out, r))
        return out

    d, q0, q1 = [Q(rng.randrange(17), 16) for _ in range(3)]
    b = push(1, d)
    c = push(1-b, (1-b)*q0)
    f = push(b, b*q1)
    ideal = rates(k, p, menu, d, (1-b)*q0 + b*q1)
    totals = [Q(0)]*len(ideal)
    for j, m in enumerate((1-b-c, c, b-f, f)):
        r = rates(k, p, menu, j//2, j%2)
        totals = [v+w for v, w in zip(totals, split(m, r))]
    assert sum(totals) == 1
    assert all(abs(v-w) <= (2+4*(3*k+1))*e for v, w in zip(totals, ideal))
    if menu:
        unused = rng.sample(range(1, 2*p+1), p)
        union = sum(totals[i] for i in unused)
        for j in unused:
            totals[j] = 0
        for i, x in enumerate(split(union, [Q(1, k)]*k)):
            totals[-k+i] += x
            assert abs(totals[-k+i]-ideal[-k+i]-union/k) <= (13*k+6)*e
        assert sum(totals) == 1
    return len(ideal)


def transfer():
    count = 0
    nu = Q(1, 2**21)
    for m, v, bit, depth, step in product((0, 1, 19), (0, 1, 37), (0, 1), range(10), range(3)):
        t = Q(1, 8**(depth+3))
        y = 2*t+nu*(step+1)/4
        assert (2*bit-2*t)*m - 2*bit*m + y*m >= 0
        assert 0 <= y*v-2*t*v <= nu*v
        count += 1
    return count


if __name__ == '__main__':
    assert __debug__
    rows = colors = 0
    for k in range(2, 14):
        for p, menu, error, direction in product(range(1, k+1), (True, False),
                                                   (Q(1, 10**5), Q(1, 10**12)), (-1, 0, 1)):
            colors += run(k, p, menu, error, direction)
            rows += 1
    print(rows, "scalar rows,", colors, "colors,", transfer(), "one-sided comparisons")
