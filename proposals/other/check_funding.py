"""Exact local checks for funding.md. No RW solver or market simulation."""
from fractions import Fraction as F
from itertools import product
from random import Random


def alignment():
    """Pair physical and linear terms, including adverse reference nulls."""
    gen = Random(124609)
    cases = nulls = linear = 0
    # A term is (reference mass, actual mass, scalar coefficient).
    for cr, ci, favorable in product((0, 3, 7), (0, 2, 9), (False, True)):
        for _ in range(200):
            def group():
                return [(F(gen.randrange(10)), F(gen.randrange(10)), F(0))
                        for _ in range(gen.randrange(1, 6))]

            left, right = group(), group()
            a = F(gen.randrange(1, 5), 64)
            (left if favorable else right).insert(0, (a*cr, a*ci, a))
            if sum(x for x, _, _ in left) < sum(x for x, _, _ in right):
                continue
            gap = sum(y for _, y, _ in right) - sum(y for _, y, _ in left)
            if gap <= 0:
                continue
            pairs = []
            zero = (F(0),)*3
            for term in right:
                if not term[0]:
                    pairs.append((zero, term))
                    nulls += 1
            l = [v for v in left if v[0]]
            r = [v for v in right if v[0]]
            while r:
                width = min(l[0][0], r[0][0])

                def take(group):
                    t = group.pop(0)
                    part = tuple(z * width / t[0] for z in t)
                    if width != t[0]:
                        group.insert(0, tuple(z-w for z, w in zip(t, part)))
                    return part

                pairs.append((take(l), take(r)))
            assert sum(v[1]-u[1] for u, v in pairs) >= gap
            assert len(pairs) <= len(left) + len(right)
            assert max(v[1]-u[1] for u, v in pairs) * len(pairs) >= gap
            for p, q in pairs:
                assert p[0] == q[0]
                for m, v, beta in (p, q):
                    if beta:
                        linear += 1
                        assert 0 < beta <= a and m == beta*cr and v == beta*ci
                # Any common physical spare preserves one half or better.
                spare = F(gen.randrange(10)) if p[0] else F(0)
                assert 2*max(abs(p[1]-spare), abs(q[1]-spare)) >= abs(p[1]-q[1])
            cases += 1
    return cases, nulls, linear


def funding():
    # Use relaxed constants to hit the boundaries with short fractions.
    k, K = 4, 1024
    chi, u = F(1, 1048576), F(1, 4096)
    omega = chi/(12*u)
    assert 2*K*chi < F(1, 100)
    paid = zero = both = threshold = 0
    gen = Random(463)
    for c, alpha, sign, dev, scale in product(
            (0, F(1, 8), F(1, 2), F(3, 4), 1),
            (0, u/2, u), (-1, 1), (-omega, F(0), omega), (1, 2)):
        # In unspent units c is the reference C share and x is the
        # attacker's C share. Other rows lie in their common interval.
        x = c + dev
        if not 0 <= x <= 1:
            continue
        z = sign*(1-x)/K/scale
        if abs(z) < chi*x or not z:
            continue
        assert abs(z) >= chi/3
        threshold += 1
        # Include zero reference scalar with positive incoming value.
        # If scalar wins, its spare vanishes when reference length is 0.
        if c == 0 and alpha:
            assert alpha*x < chi/3
            zero += 1
            continue
        if alpha*x < z and alpha:
            continue  # a spare would need negative value
        cshares = [F(c), x, (c+x)/2, x]
        errors = [F(0), z] + [F(gen.randrange(0, 5), -4*K) for _ in range(2)]
        # Each actual signed exchange has score p_i = z_i - alpha*C_i/U_i.
        phys = [d-alpha*b for d, b in zip(errors, cshares)]
        assert abs(phys[1]-phys[0]) >= chi/4
        assert max(map(abs, phys)) <= F(1, K)+u
        for i, j in product(range(k), repeat=2):
            assert abs((phys[i]-phys[j])-(errors[i]-errors[j])) <= alpha*omega
            both += 1
        paid += 1
    assert zero and paid and threshold
    return threshold, paid, zero, both


def entrance():
    tested = 0
    for cr, ci, alpha, spare in product(range(5), range(5), (F(1, 8), F(1, 64)), range(5)):
        # If a scalar is chosen against a spare, its reference mass equals that spare's.
        m = alpha*cr
        gap = abs(alpha*ci-spare)
        assert 2*max(abs(ci-cr), abs(spare-m)) >= gap
        tested += 1
    return tested


if __name__ == "__main__":
    print("opposed lists, adverse reference nulls, scalar fragments", *alignment())
    print("funded inequalities, feasible arrays, empty exclusions, pair scores", *funding())
    print("untouched entrance comparisons", entrance())
