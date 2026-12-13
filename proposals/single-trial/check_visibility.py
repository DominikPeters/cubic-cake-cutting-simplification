"""Exact finite checks for the fixed-exterior bound in visibility.md."""

from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from random import Random
from runpy import run_path

# Use the same insertion as the earlier one-share lower bound.
insert = run_path(str(Path(__file__).resolve().parents[1]/"finish"/"check_caps.py"))["insert"]
H0 = Q(1, 128)


def check_visibility():
    checked = 0
    # Work in units with b=1 and epsilon_0=1/8. The two B options
    # contain arbitrary supplements from L with zero outside value.
    for t in (Q(0), Q(1, 100), Q(1, 1000)):
        for a, z, d, extra in product(range(-3, 4), repeat=4):
            x = Q(1)+a*t
            y = Q(1)+z*t
            left = x + abs(d)*t
            right = 2-x + abs(extra)*t
            assert max(y, 2-y)-Q(1, 8) > t
            if max(left, right) > 1+t or abs(2*y-2) > t:
                continue
            assert abs(2*x-2) <= 2*t
            checked += 1
    return checked


def transcript(rng, n):
    points = [(Q(0), Q(0)), (Q(1, 2), Q(1, 2)+H0), (Q(1), Q(1))]
    h = H0
    for step in range(n):
        i = rng.randrange(len(points)-1)
        a, b = points[i], points[i+1]
        coord = step % 2
        length = b[coord]-a[coord]
        h /= 64
        u = rng.choice((length*Q(rng.randrange(1, 50), 50),
                        min(length/4, 32*h), length-min(length/4, 33*h)))
        points.insert(i+1, insert(a, b, coord, u, h))
    increments = [(u-x, v-y) for (x, y), (u, v) in zip(points, points[1:])]
    assert sum(x for x, y in increments if x == y) <= 32*H0/63
    return increments, h


def check_grid(increments, h):
    checked = 0
    for signs in product((-1, 1), repeat=len(increments)):
        diff = sum(s*(y-x) for s, (x, y) in zip(signs, increments))
        assert (diff/h).denominator == 1
        if not diff:
            assert len({s for s, (x, y) in zip(signs, increments) if x != y}) == 1
            assert abs(sum(s*x for s, (x, _) in zip(signs, increments))) >= 1-64*H0/63
        checked += 1
    return checked


def check_rounding(increments, h, rng):
    # Arbitrary unrecorded signs via their means on each transcript cell.
    u = v = mu = gap = loss = var = Q(0)
    for x, y in increments:
        w = y/x
        mean = Q(rng.randrange(-100, 101), 100)
        g = 1 if mean >= 0 else -1
        mu += x*mean
        gap += g*(y-x)
        var += x*(1-mean**2)
        loss += x*abs(g-mean)
        for sign in (-1, 1):
            part = x*(1+sign*mean)/2
            down, up = w-(sign-mean)/4, w+(sign-mean)/4
            assert 0 <= down <= 2 and 0 <= up <= 2
            u += sign*part*up
            v += sign*part*down
    e = max(abs(mu)/2, abs(u), abs(v))
    assert u-v == var/2
    assert loss <= var <= 4*e
    assert abs(gap) <= 5*e
    assert 5*e >= h


def check_window(increments, power):
    def value(t):
        out = Q(0)
        for dx, dy in increments:
            if t <= dx:
                return out + t*dy/dx
            out += dy
            t -= dx
        raise AssertionError("outside [0,1]")

    def imbalance(t):
        return 2*(value(t+Q(1, 2))-value(t))-1

    low, high = Q(0), Q(1, 2)
    target = Q(1, 2**power)
    assert imbalance(low)*imbalance(high) <= 0
    for _ in range(power+5):
        middle = (low+high)/2
        if abs(imbalance(middle)) <= target:
            return
        if imbalance(low)*imbalance(middle) <= 0:
            high = middle
        else:
            low = middle
    raise AssertionError("window bisection exceeded Lipschitz allowance")


if __name__ == "__main__":
    rng = Random(608)
    checks = 0
    for iteration in range(24):
        cells, unit = transcript(rng, 7)
        checks += check_grid(cells, unit)
        for _ in range(15):
            check_rounding(cells, unit, rng)
        cells, unit = transcript(rng, 24)
        for exponent in (10, 24, 40):
            check_window(cells, exponent)
    print(f"{check_visibility()} allocations, {checks} sign vectors, "
          "360 rounding checks and 72 window searches passed.")
