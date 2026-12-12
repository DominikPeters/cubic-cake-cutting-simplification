"""Finite rational checks of the local payment arguments in sliver.md."""
from fractions import Fraction as F
from itertools import permutations
from random import Random


def witness(rng):
    count = 0
    for n in range(2, 7):
        for _ in range(50):
            table = [[rng.randrange(11) for _ in range(n)] for _ in range(n)]
            table[0] = [5] * n
            match = max(permutations(range(n)), key=lambda m: sum(
                table[i][m[i]] for i in range(n)))
            pay = [0] * n
            for __ in range(n-1):
                pay = [max(table[i][match[j]] + pay[j] - table[i][match[i]]
                           for j in range(n)) for i in range(n)]
            peak = max(pay)
            assert min(pay) == 0 and peak <= 10
            for i in range(n):
                own = table[i][match[i]] + pay[i]
                assert own == max(table[i][match[j]] + pay[j] for j in range(n))
                assert own >= min(table[i]) + peak
            pay.append(peak)
            leftover = F(1) - F(sum(pay), 10 * (n+1))
            shares = [F(t, 10 * (n+1)) + leftover/(n+1) for t in pay]
            assert sum(shares) == 1 and min(shares) >= 0 and max(shares) == shares[-1]
            count += 1
    return count


def promote(rng):
    moves = count = 0
    for k in range(2, 19):
        for _ in range(80):
            # Values per tiny interval, including zero readings and plateaus.
            pieces = [list(range(j*10, j*10+10)) for j in range(k)]
            mu = {i: int(i % 10 < 7) if i < 10 else int(i % 10 < rng.randrange(8))
                  for i in range(10*k)}
            nu = {i: rng.randrange(101) for i in range(10*k)}
            for i in range(10):
                nu[i] = 0
            value = lambda j: sum(nu[i] for i in pieces[j])
            amounts = lambda: [sum(mu[i] for i in p) for p in pieces]
            target = amounts()
            seen = set()
            while True:
                rival = next((j for j in range(1, k) if value(j) > value(0)), None)
                if rival is None:
                    break
                assert rival not in seen
                seen.add(rival)
                before = value(0)
                end = 0
                while sum(mu[i] for i in pieces[0][:end]) < target[rival]:
                    end += 1
                if target[rival] == target[0]:
                    end = len(pieces[0])
                pieces[0], pieces[rival] = (pieces[rival]+pieces[0][end:],
                                             pieces[0][:end])
                assert amounts() == target and value(0) > before
                assert all(value(j) < value(0) for j in seen)
                moves += 1
            assert len(seen) < k and sorted(sum(pieces, [])) == list(range(10*k))
            count += 1
    return count, moves


def last_cuts(rng):
    count = 0
    for k in range(2, 16):
        for _ in range(24):
            a = [rng.randrange(11) for i in range(k-1)] + [10]
            f = [F(x, sum(a)) for x in a]
            cells = list(range(2*sum(a)))
            mu = [i % 2 for i in cells]
            nu = [[rng.randrange(21) for i in cells] for __ in range(2)]
            for j, x in enumerate(a):
                p = cells[2*sum(a[:j]):2*sum(a[:j+1])]
                assert sum(mu[t] for t in p) == f[j]*sum(mu)
                for row in nu:
                    assert abs(sum(row[t] for t in p) - f[j]*sum(row)) <= sum(row)
            count += 1
    return count


def transcript():
    for m in range(1, 10):
        a, h = F(1, 4), F(1)
        for s in range(m):
            c = 2**(m+1-s)
            gap = a/(m+2)
            b = min(h/(2**(s+2)*c), gap/(2**s*c))
            assert b*2**s*c <= gap and b*2**s*c <= h/4
            N = (2*c+1)**(m+1)
            h2 = min(h/4, b/(2**(s+3)*N))
            assert 2*h2*N < b/2**s
            h = h2
        eta = min(h, a)/(2**(m+4)*(m+1))
        M = 2**(m+1)*(m+1)*eta
        assert 2*a-M > (m+1)*a/(m+2) and max(2*M, eta) < h
    return m


if __name__ == "__main__":
    rng = Random(3571)
    print("witness tables", witness(rng), "layouts and swaps", promote(rng),
          "final cells", last_cuts(rng), "transcript limits", transcript())
