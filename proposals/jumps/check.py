"""Exact and scaled checks for the variable-depth cubic schedule."""
from fractions import Fraction
from itertools import product
from math import isqrt
from random import Random


def indices(U):
    """Generate the exponents up to cap U without constructing K."""
    assert U >= 8
    a = [0, 8]
    while a[-1] < U:
        j = a[-1]
        assert j % 2 == 0
        a.append(U if j // 2 >= U.bit_length() else min(U, 1 << (j // 2)))
    return a


def parameters():
    count = 0
    for U in list(range(8, 300)) + [512, 1000, 4096, 16000]:
        a = indices(U)
        assert a[-1] == U
        assert indices(300) == [0, 8, 16, 256, 300]
        x = [1 << t for t in a]
        assert all(c >= 2 * b and c % b == 0 for b, c in zip(x, x[1:]))
        bound = 2 + sum(Fraction(1 + v, 1 << u) for u, v in zip(a, a[1:]))
        assert bound < 12
        for j in range(len(a) - 1):
            for ell in range(j + 1, len(a)):
                b = x[ell] // x[j]
                assert Fraction(b, x[ell]) == Fraction(1, x[j])
                count += 1
    # Compare all legal child indices by dynamic programming, allowing each
    # layout to choose its worst jump independently. Units are K squared.
    for U in (8, 9, 16, 17, 255, 256, 257, 1024):
        x = [1 << t for t in indices(U)]
        work, nodes = {}, {}
        for j in reversed(range(len(x))):
            children = [(x[ell] // x[j], ell) for ell in range(j + 1, len(x))]
            work[j] = (Fraction((j + 2)**4, x[j]**4)
                       + 2 * max((b * work[ell] for b, ell in children), default=0))
            nodes[j] = 1 + 2 * max((b * nodes[ell] for b, ell in children), default=0)
            assert work[j] * x[j] <= 32
            assert nodes[j] <= 2 * x[-1]**2
    return count


def density():
    checks = 0
    for power in range(500, 4001, 25):
        K, L = 1 << power, power + 1
        x = [1 << a for a in indices((L - 1).bit_length())]
        u = [K // t**4 for t in x]
        d = u[1:] + [1]
        assert L <= x[-1] < 2 * L and u[-1] * x[-1]**4 == K
        assert 8*isqrt(K)**3 <= u[-1]**2
        for k in (K // 2 + 1, 3 * K // 4, K):
            # Every possible level change and its immediate vicinity.
            for e in {k, k*k, *(500*K*t + h for t in d for h in (-1, 0, 1))}:
                if not k <= e <= k*k:
                    continue
                j = next((i for i in range(len(x) - 1) if e > 500*K*d[i]), len(x)-1)
                m = min(k, u[j])
                assert e <= 500*K*u[j]
                if j < len(x)-1:
                    p = e // (500*K)
                    assert d[j] <= p <= m
                    assert e - k*p >= k*100*p
                    assert 2*K < p*d[j]
                    assert (8*K)**2*K < d[j]**4
                    assert 1002*K*p >= K*d[j]+e
                else:
                    assert min(m*K, e*K//k) * 1500 >= K+e
                checks += 1
        # The satellite construction starts at zero and skips to the terminal.
        s = 8 * max(h for h in range(1, L + 1) if h**3 <= L)
        t = s // 4
        a = (K // 2 - s) // t
        c = K - s - a*t
        assert c*c > 500*K*d[0] and c >= 100*d[0] and s+1 < u[-1]
    return checks


def audience():
    # Reduce the factor 100 to 1 here so both tests are active on small graphs.
    # A public label seen by a reader with many private neighbors distinguishes them.
    labels = [{0, 1}, {0, 1}, {0, 2}, {2, 3}]
    groups = [0, 0, 1, 1]
    public = [len({groups[i] for i in col}) > 1 for col in labels]
    high = [j for j, col in enumerate(labels) if len(col) >= 2]
    assert sum(public[j] and 0 in labels[j] for j in high) <= 2
    assert sum(0 in labels[j] for j in high) > 2

    rng = Random(881)
    checked = 0
    for n in range(4, 20):
        for _ in range(100):
            groups = [rng.randrange(3) for i in range(n)]
            labels = [{i for i in range(n) if rng.randrange(n) < j} for j in range(n)]
            public = [len({groups[i] for i in col}) > 1 for col in labels]
            u = rng.randrange(1, n)
            active = {i for j, col in enumerate(labels) if public[j] and len(col) >= u for i in col}
            if any(sum(i in col and len(col) >= u for col in labels) > u for i in active):
                continue
            assert sum(len(col) for j, col in enumerate(labels) if public[j]) <= 2*n*u
            sub = [{i for i in col if rng.randrange(3)} for col in labels]
            for j, col in enumerate(sub):
                if not public[j] or len(col) < u:
                    continue
                for i in col:
                    assert sum(i in h and len(h) >= u for h in sub) <= u
                    checked += 1
    assert checked
    return checked


def guards():
    # Values are integer units with tolerance 1/8. Construct a witness chain
    # with arbitrary replacement times and no excess lead at any deletion.
    checked = 0
    for tails in product(range(6), repeat=6):
        if any(y > x for x, y in zip(tails, tails[1:])):
            continue
        for swaps in product((0, 1), repeat=4):
            T, s = tails[0], tails[-1]
            witness = 15*T
            rival = 0
            for j, (x, y) in enumerate(zip(tails, tails[1:])):
                rival += 8*(x-y)
                if j < len(swaps) and swaps[j]:
                    witness += 15*y
            final = witness - s
            assert final-rival >= 7*(T+s) >= 14*s
            checked += 1
    return checked


if __name__ == "__main__":
    assert indices(1 << 128) == [0, 8, 16, 256, 1 << 128]
    print(f"{parameters()} jump identities, {density()} density boundaries, "
          f"{audience()} eligible public incidences, {guards()} witness chains")
