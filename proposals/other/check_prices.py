"""Exact tests for postings with arbitrary quotients and signed comparisons."""

from itertools import product
from random import Random


def price_terms(row, label, incoming, model):
    """Return the positive part as (whole copies, signed incoming and model prefixes)."""
    if row <= label:
        return 0, []
    q1, r1 = divmod(row, incoming)
    q2, r2 = divmod(label, incoming)
    return q1 - q2, [(r1, model[r1]), (-r2, -model[r2])]


def check_prices():
    # Prefix models include atoms of the discrete grid that carry no model mass.
    # Scale each cell to a continuous piece of uniform density to realize the tests.
    incoming = 7
    enormous = 10**300
    quotients = [-enormous, -3, -1, 0, 1, 3, 4, 5, enormous, enormous + 1]
    potentials = [q * incoming + r for q in quotients for r in range(incoming)]
    models = [
        [0, 0, 0, 0, 0, 0, 0, 7],
        [0, 9, 9, 9, 9, 9, 9, 9],
        [0, 0, 1, 2, 3, 4, 4, 5],
        list(range(incoming + 1)),
    ]
    count = 0
    for model, row, label in product(models, potentials, potentials):
        c, terms = price_terms(row, label, incoming, model)
        actual = c * incoming + sum(v for v, _ in terms)
        converted = c * model[-1] + sum(m for _, m in terms)
        assert actual == max(0, row - label)
        assert actual > 0 or converted == 0
        assert converted >= 0
        count += 1
    return count


def check_comparisons(trials=50000):
    rng = Random(39184)
    huge = 10**300
    opposed = with_probe = huge_pairs = 0
    for trial in range(trials):
        v = rng.randint(1, 50)
        m = rng.randint(1, 50)
        model = [0] + sorted(rng.randint(0, m) for _ in range(v - 1)) + [m]
        b = rng.randint(0, v)
        coefficient = 0
        terms = []
        restored = posted = 0
        large = []
        for sign in (-1, 1):
            q = huge if trial % 3 == 0 else rng.choice([-huge, -1, 0, 1, 4, 5, huge])
            row = q * v + rng.randrange(v)
            label = rng.choice((0, 0, rng.randint(-5, 5) * v + rng.randrange(v)))
            y = max(0, row - label)
            # Either a fitted posting with bounded residual or a direct exception.
            if rng.randrange(2):
                x = y + rng.randint(0, b)
            else:
                x = y
                row, label = x, 0
            q, parts = price_terms(row, label, v, model)
            large.append(q >= huge // 2)
            coefficient += sign * q
            terms.extend((sign * a, sign * z) for a, z in parts)
            restored += sign * x
            posted += sign * y
        assert restored >= posted - b
        assert posted == coefficient * v + sum(a for a, _ in terms)
        for _ in range(rng.randrange(12)):
            a, z = sorted(rng.choices(range(v + 1), k=2))
            sign = rng.choice((-1, 1))
            terms.append((sign * (z - a), sign * (model[z] - model[a])))
        probe = rng.randrange(2)
        if probe:
            terms.append((-rng.randint(0, 2 * v), -rng.randint(0, m)))
        if coefficient * m + sum(z for _, z in terms) >= 0 > coefficient * v + sum(a for a, _ in terms):
            opposed += 1
            with_probe += probe
            huge_pairs += all(large)
            assert -len(terms) <= coefficient < (1 + probe) * len(terms)
            assert abs(coefficient) + len(terms) <= 3 * len(terms)
    assert opposed and with_probe and huge_pairs
    return opposed, with_probe, huge_pairs


def check_funded_witnesses():
    """Each positive fit on the four-pair parity example forces many paid slacks."""
    # Full 8x8 table from the pricing note. 16 disjoint squares have alternating
    # sum 2. Seven exceptions miss at least one square, bounding b below by 1.
    # Zero potentials attain b=1. Check nonnegative slacks of the form x+r+c
    # after arbitrary column changes and dual corrections.
    gen = Random(942)
    trials = 1024
    k = 8
    for _ in range(trials):
        columns = [gen.randrange(-20, 21) for _ in range(k)]
        slack = []
        for i in range(k):
            row = [((i - j) % 2) + columns[j] for j in range(k)]
            floor = min(row)
            slack.extend(x - floor for x in row)
        assert sum(x >= 1 for x in slack) >= k
        # Integer cross multiplication for the early and funded threshold tests.
        for account, chi_den in [(4, 2), (3 * 10**120, 10**120)]:
            assert 3 * chi_den >= account
            assert sum(x * (6400000000 * chi_den * (k + 1)**5 * k) >= account
                       for x in slack) >= k
    return trials


if __name__ == "__main__":
    print(check_prices(), "exact postings verified")
    n, p, h = check_comparisons()
    print(n, "opposed lists verified, including", p, "with probe and", h, "with large pairs")
    print(check_funded_witnesses(), "price-funded raw-support tables verified")
