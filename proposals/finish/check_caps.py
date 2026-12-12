"""Finite rational checks of caps.md. No asymptotic conclusion rests on testing."""
from fractions import Fraction as F
from itertools import product
from random import Random

rng = Random(90641)


def balance(m, v, w):
    order = sorted(range(len(v)), key=v.__getitem__, reverse=True)
    sv, sw = [0]*m, [0]*m
    for t in range(0, len(v), m):
        batch = sorted(order[t:t+m], key=w.__getitem__, reverse=True)
        for j, c in zip(sorted(range(m), key=sw.__getitem__), batch):
            sv[j] += v[c]
            sw[j] += w[c]
    for totals, values in ((sv, v), (sw, w)):
        assert sum(totals) == sum(values)
        assert max(totals) - min(totals) <= max(values)
        assert max(totals)*m <= sum(values)+m*max(values)


def balanced_cases():
    count = 0
    for m in (2, 3):
        for data in product(range(2), repeat=4*m):
            balance(m, data[:2*m], data[2*m:])
            count += 1
    for _ in range(1000):
        m = rng.randrange(2, 40)
        q = rng.randrange(1, 65)
        balance(m, [rng.randrange(40) for _ in range(q*m)],
                [rng.randrange(40) for _ in range(q*m)])
        count += 1
    return count


def initial(n):
    out = [(F(0), F(0))]
    for i in range(1, n+1):
        x = F(i, n)
        d = -F(min(i, n-i), 4*n)
        if i < n:
            d += F(1, 4*n*8**i)
        out.append((x, x+d))
    return out, F(1, 4*n*8**(n-1))


def profiles():
    count = 0
    for k in range(6, 55):
        for q in (8, 16):
            n = k*q
            m = k-2
            knots, h0 = initial(n)
            assert len(knots) == n+1 and knots[-1] == (1, 1)
            for t, ((x, y), (u, v)) in enumerate(zip(knots, knots[1:])):
                assert abs((v-y)*n-(F(3, 4) if t < n//2 else F(5, 4))) <= F(1, 32)
                assert (u-x)-2*abs((v-y)-(u-x)) >= 16*h0
                assert ((y-x)/h0).denominator == 1
            for e in (F(0), F(1, 8*k), h0**2):
                for eta in (F(0), F(1, 8*k), h0**2):
                    b = (1+eta)*(1+e)/(1-e)-1
                    assert b*(k-1) < F(1, 2)
                    assert 2*(1+e)/(64*m) <= F(1, 8*k)
                    count += 1
                if e:
                    assert 1 + e > 1 + e/2 + (1-e)*e/4
                    assert F(3, 4)*F(25, 32)+F(1, 4)*F(41, 32)+F(3, 8)*e < 1
                    margin = e/(4*k*m)
                    delta = e/(8*k*m*m)
                    assert m*delta < margin
    return count


def insert(a, b, coord, u, h):
    """Insert a prescribed distance u in coordinate x=0 or y=1."""
    v = b[coord]-a[coord]-u
    assert min(u, v) > 0
    left, right = a[1]-a[0], b[1]-b[0]
    if left == right or min(u, v) <= 32*h:
        d = left if u < v else right
    else:
        pos, neg = (3, 1) if coord else (2, 2)
        low = max(left-(u-16*h)/neg, right-(v-16*h)/pos)
        high = min(left+(u-16*h)/pos, right+(v-16*h)/neg)
        assert high-low > 10*h
        z = (low+high)//(2*h)
        d = (z + (z % 2 == 0))*h
        assert low <= d <= high
        assert ((d/h) % 2) == 1
    x = a[coord]+u - coord*d
    point = x, x+d
    assert point[coord] == a[coord]+u
    for (x0,y0), (x1,y1) in ((a, point), (point,b)):
        assert F(1, 2)*(x1-x0) < y1-y0 < F(3, 2)*(x1-x0)
        if y1-x1 != y0-x0:
            assert x1-x0 >= 2*abs((y1-x1)-(y0-x0))+16*h
        elif left != right:
            assert x1-x0 <= 32*h
    return point


def adapt():
    count = 0
    for n in (6, 48):
        for trial in range(20):
            knots, h0 = initial(n)
            old = {(y-x) for x, y in knots}
            h = h0
            for step in range(60):
                h /= 64
                i = rng.randrange(len(knots)-1)
                a, b = knots[i], knots[i+1]
                coord = rng.randrange(2)
                length = b[coord]-a[coord]
                u = rng.choice((length*F(rng.randrange(1, 100), 100),
                                min(length/3, 32*h), length-min(length/3, 33*h)))
                x, y = insert(a, b, coord, u, h)
                d = y-x
                if d in old:
                    assert d in (a[1]-a[0], b[1]-b[0])
                else:
                    assert all((c*d/h) % 64 != 0 for c in (-2, -1, 1, 2))
                    old.add(d)
                knots.insert(i+1, (x, y))
                count += 1
            flat = sum(b[0]-a[0] for a,b in zip(knots, knots[1:])
                       if b[1]-b[0] == a[1]-a[0])
            assert flat < 32*h0/63
    return count


def modular():
    """Exhaust sign assignments including flats on a tiny public grid."""
    count = 0
    for n in (4, 6):
        knots, h = initial(n)
        for i in range(3):
            c = i % 2
            j = i+1
            a, b = knots[j], knots[j+1]
            h /= 64
            u = 32*h if i == 1 else (b[c]-a[c])/2
            knots.insert(j+1, insert(a, b, c, u, h))
        delta = [int(((b[1]-b[0])-(a[1]-a[0]))/h)
                 for a,b in zip(knots, knots[1:])]
        for signs in product(range(-1, 2), repeat=len(delta)):
            value = sum(v*t for v,t in zip(delta, signs))
            if value == 0:
                assert len({t for v,t in zip(delta, signs) if v}) == 1
            count += 1
    return count


if __name__ == "__main__":
    print({"balance":balanced_cases(), "profiles":profiles(),
           "adaptive insertions":adapt(), "sign assignments":modular()})
