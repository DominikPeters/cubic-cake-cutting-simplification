"""Integer checks for simultaneous swaps with one witness per coordinate."""

from itertools import permutations, product
from math import comb
from random import Random


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def check_matrix(matrix, base):
    """Rows are the changes of a witness difference, in units of k*s_*."""
    r = len(matrix)
    radius = r * (r + 1)
    assert all(abs(matrix[i][i]) > 4 * radius for i in range(r))
    columns = list(zip(*matrix))
    for coeffs in product(range(1, r + 2), repeat=r):
        effect = [dot(coeffs, column) for column in columns]
        if all(abs(x) > 2 * radius for x in effect):
            break
    else:
        raise AssertionError("no simultaneous scalar projection")
    survivors = []
    for bits in product((0, 1), repeat=r):
        values = [b + dot(row, bits) for b, row in zip(base, matrix)]
        if max(map(abs, values)) <= 1:
            assert abs(dot(coeffs, values)) <= radius
            mask = sum(1 << j for j in range(r) if bits[j] == (effect[j] > 0))
            assert all((mask & earlier) not in (mask, earlier) for earlier in survivors)
            survivors.append(mask)
    assert len(survivors) <= comb(r, r // 2)
    return len(survivors)


def check_counts():
    rng = Random(24680)
    cases = 0
    for r in range(1, 10):
        step = 4 * r * (r + 1) + 1
        # Every witness sees the same change. The middle layer survives.
        assert check_matrix([[step] * r] * r, [-step * (r // 2)] * r) == comb(r, r // 2)
        # Every witness sees only its own swap.
        diagonal = [[step * (i == j) for j in range(r)] for i in range(r)]
        assert check_matrix(diagonal, [0] * r) == 1
        cases += 2
        for _ in range(20):
            matrix = [[rng.randrange(-2 * step, 2 * step + 1) for j in range(r)]
                      for i in range(r)]
            for j in range(r):
                matrix[j][j] = rng.choice((-step, step))
            target = [rng.randrange(2) for _ in range(r)]
            base = [rng.randrange(-1, 2) - dot(row, target) for row in matrix]
            assert check_matrix(matrix, base) >= 1
            cases += 1
    print(f"Scalar projections and antichains: {cases} matrices")


def check_spacing():
    for k in range(2, 65):
        y = [2 * k * k * i + i * i for i in range(k)]
        assert len({y[a] - y[b] for a, b in permutations(range(k), 2)}) == k * (k - 1)
    print("Distinct ordered differences through 64 readers")


if __name__ == "__main__":
    check_counts()
    check_spacing()
