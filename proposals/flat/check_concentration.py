"""Replay the two hidden changes in concentration.md using exact rationals."""

from fractions import Fraction as F
from random import Random


def check(k, q, seed):
    rng = Random(seed)
    gap = F(1, k**20)
    delta = gap / (k * 2**(2*q + 9))
    u = delta / gap
    end = k + u
    windows = [(F(1, 8), F(3, 8)), (F(5, 8), F(7, 8))]
    transcript = []

    def resolve(x, y):
        for i, (a, b) in enumerate(windows):
            left = a, min(x, b)
            right = max(y, a), b
            windows[i] = max((left, right), key=lambda p: p[1] - p[0])
            assert windows[i][1] > windows[i][0]

    def offset(x):
        assert all(x <= a or x >= b for a, b in windows)
        return delta if windows[0][1] <= x <= windows[1][0] else F(0)

    def probe(number):
        # Include queries trying to bisect the remaining uncertainty.
        a, b = windows[number % 2]
        return (a + b) / 2 if rng.randrange(4) else end * rng.randrange(33) / 32

    for step in range(q):
        high = bool(rng.randrange(3))
        x = F(0) if step % 2 else probe(step)
        resolve(x, x)
        start = x + high * offset(x)
        if step % 3:
            w = max(start, probe(step + 1))
            if high:
                resolve(w - delta, w)
                y = w - offset(w)
            else:
                y = w
                resolve(y, y)
            t = w - start
        else:
            y = max(x, probe(step + 1))
            resolve(y, y)
            t = y + high * offset(y) - start
        assert 0 <= x <= y <= end
        transcript.append((high, x, y, t))

    # Color both intervals with many new endpoints after the last query.
    changes = []
    destinations = []
    for sign, (a, b) in zip((1, -1), windows):
        assert b - a > 2*k*delta
        width = 2*delta / 7
        left = 2*delta
        dest = rng.randrange(k)
        destinations.append(dest)
        for i in range(7):
            x = a + (b-a) * i / 7
            # The j-th of k subintervals of this cell goes to j.
            x += dest * (b-a) / (7*k)
            assert x + width < a + (b-a) * (i*k + dest + 1) / (7*k)
            changes.append((x, x+width, F(sign, 2), dest))
            left -= width
        assert left == 0

    def cumulative(x):
        return x + sum(rate * max(0, min(x, b) - a)
                       for a, b, rate, _ in changes)

    assert cumulative(end) == end
    assert cumulative(F(1, 2)) == F(1, 2) + delta
    assert all(cumulative(j) == j for j in range(k+1))
    for high, x, y, t in transcript:
        actual = cumulative(y) - cumulative(x) if high else y - x
        assert actual == t

    p, m = destinations
    for j in range(k):
        diff = sum(rate*(b-a) for a, b, rate, dest in changes if dest == j)
        assert diff / u == gap * ((j == p) - (j == m))
    return p == m


if __name__ == "__main__":
    checks = [check(k, q, seed) for k in (8, 16, 32) for q in (0, 8, 64, 128)
              for seed in range(8)]
    assert any(checks) and not all(checks)
    print(f"{len(checks)} exact replays, {sum(checks)} with both changes on one label")
