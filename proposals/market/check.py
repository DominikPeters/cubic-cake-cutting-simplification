"""Exact local checks for the sorted market loop. No oracle simulation."""

from fractions import Fraction as F
from itertools import product
from math import ceil
from random import Random

A = F(1, 1024)


def suffixes():
    # Enumerate unequal prices and arbitrary contributions to W, including zeros.
    count = 0
    for n in range(2, 6):
        for prices in product((1, 3), repeat=n):
            price = sum(prices)
            for values in product((0, 1, 4), repeat=n):
                total = sum(values)
                order = sorted(range(n), key=lambda j: F(values[j], prices[j]))
                tail = mass = 0
                for j in order:  # from the inexpensive end in W per price
                    tail += prices[j]
                    mass += values[j]
                    assert mass * price <= tail * total
                    count += 1
    return count


def dynamics():
    rng = Random(2301)
    checks = 0
    for k, b in product((2, 7, 32, 127), (F(1, 2), 1, 7, 23)):
        rounds = (ceil(b) + 1) * (2*k - 1).bit_length() + 2
        # Check the algebra also at zero and the limiting case R + L' = 7a B.
        for seed in (F(0), F(1, 4), F(1)):
            bank, pending = F(k), F(0)
            for t in range(rounds):
                psi = bank + 2*pending
                reserved = (2*A if seed else 0)*bank
                share = F(rng.randrange(5), 4) if seed == F(1, 4) else seed
                leftover = share*(7*A*bank-reserved)
                paid = bank - reserved - leftover
                new_bank, new_pending = pending + reserved, leftover
                assert paid + new_bank + new_pending == bank + pending
                assert 2*(new_bank + 2*new_pending) <= psi
                bank, pending = new_bank, new_pending
                checks += 1
            assert (1+A/20)*bank + pending <= F(1, k**ceil(b))
    return checks


def witness():
    # k = h^6 gives H = h^2. A stack of width g is represented implicitly
    # by cells of price P and a final remainder. The square roots are exact.
    checks = 0
    for h in (2, 4, 8, 32, 64, 96):
        k, H = h**6, h*h
        P, s = F(1, 10**12*H**2), A/(1000*h)
        gamma = A/(10**6*k**10)
        cap = ceil(2*k/(A*H))
        assert P <= s and (6*A+P)/(1-P) <= 7*A
        assert 2000*k*H*P**2/A**2 < A/1000
        assert A/1000 + 2*gamma*P*k/A < A/500
        # The expense proof only needs an aggregate bound on the ratios.
        roots = [F(3, 2), F(h), F(h)+F(1, 2), F(h+1)] + [F(2)]*28
        assert len(roots) <= k
        rows = []
        for i, root in enumerate(roots):
            r = root**2-1
            q = A*(i % 3)/43
            g = 1 + (i % 3 - 1)*P
            target = 1 - 4*A + q
            ideal = target - s/min(root, h)
            grant = ideal if root > h else (ideal // P)*P
            y = target - grant
            credit = A/100 - (y + s*s/y)
            assert s/h <= y <= 2*s and 0 <= credit <= A/100
            assert A+P <= g-grant <= 6*A
            assert grant == ideal or (root <= h and grant <= ideal < grant+P)
            deficit = 0 if root > h else root**3 * P**2/s
            rows.append((r, q, grant, credit, deficit, grant % P != 0))
        assert A*sum(row[0] for row in rows) <= len(rows)
        assert sum(row[-1] for row in rows) <= cap
        assert sum(row[4] for row in rows) <= A/1000
        assert any(row[-1] for row in rows) and not all(row[-1] for row in rows)
        for r, q, grant, credit, deficit, _ in rows:
            for _, other_q, other_grant, other_credit, _, _ in rows:
                # The initial priced inequalities and all stack bounds are tight.
                advantage = r*(other_q-q+grant-other_grant) + credit-other_credit
                assert advantage + deficit >= 0
                checks += 1
    return checks


if __name__ == "__main__":
    print(f"Sorted tails {suffixes()}, bank transitions {dynamics()}, "
          f"supported comparisons {witness()}")
