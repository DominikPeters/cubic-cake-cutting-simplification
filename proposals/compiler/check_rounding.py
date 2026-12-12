"""Exact checks for the list and failed-moment statistic in rounding.md.

Python 3.10+. Only local implications are tested, not entire protocol paths.
"""
from fractions import Fraction as F
from itertools import product
from random import Random


def limits(k):
    p0 = 1000*(k+2)
    l = F(1, p0**11)
    eta = l**25 / p0**3
    delta = l**5 * eta
    test = eta / (4*(8*(k+1))**2)
    fine = delta / (4*(8*(k+1))**2)
    d = eta / p0**9
    assert fine/test <= F(1, 100*k**2)
    assert test/(20*k**2) >= d > l*eta
    return l, eta, delta, test, fine, d


def insert(k, old, candidate, prior_errors, new_error, test, fine):
    assert len(old) == len(prior_errors) < k
    assert max(map(abs, prior_errors)) <= fine/4
    assert test < abs(new_error) <= 1
    threshold = test / (10*k**2)
    for j in range(k):
        coeff = F(j, 4*k**2)
        q = candidate + coeff*new_error
        if all(abs(q-z) > threshold for z in old):
            return [z+coeff*f for z, f in zip(old, prior_errors)] + [q], j
    raise AssertionError("no legal offset")


def growing():
    rng = Random(63321)
    count = gap_tests = last_offset = 0
    for k in range(2, 22):
        _, _, _, test, fine, d = limits(k)
        for sign in (-1, 1):
            # A sequence for which all earlier choices are obstructed.
            active = [F(1,2)]
            for r in range(1, k):
                active, j = insert(k, active, F(1,2), [0]*r,
                                   2*sign*test, test, fine)
                assert j == r
                count += 1
            assert j == k-1
            last_offset += 1
        # Allow large enough perturbations to stress drift, independent
        # of the much smaller ratio in the selected global parameters.
        fine = test/(100*k*k)
        for _ in range(9):
            active = [F(1,2)]
            for r in range(1, k):
                candidate = rng.choice(active) + rng.randint(-3,3)*test/k**2
                failures = [rng.choice([-1, 0, 1])*fine/4 for _ in active]
                fresh = rng.choice([-1, 1])*rng.randint(11, 100)*test/10
                active, _ = insert(k, active, candidate, failures,
                                   fresh, test, fine)
                assert min(active) >= F(1,4) and max(active) <= F(3,4)
                q = sorted(active)
                assert min(b-a for a,b in zip(q,q[1:])) >= test/(20*k*k)
                count += 1
                # Simulate extra agent means inside the sampled central gap.
                c = len(q)//2
                x,y = q[c-1],q[c]
                all_means = sorted(q+[x+(y-x)*rng.randrange(21)/20
                                      for _ in range(k-len(q))])
                gap, cut = max((b-a, (b+a)/2)
                               for a,b in zip(all_means,all_means[1:])
                               if x <= a < b <= y)
                assert gap >= d/(k+1)
                assert sum(z < cut for z in q) >= c
                assert sum(z > cut for z in q) >= c
                gap_tests += 1
    return count, last_offset, gap_tests


def rates():
    count = 0
    for n in range(2, 7):
        for values in product(range(3), repeat=n):
            for cut in range(1, n):
                total = sum(values)
                tail = sum(values[cut:])
                p = F(tail,total) if total else F(n-cut,n)
                for v in values[cut:]:
                    next_rate = F(v,tail) if tail else F(1,n-cut)
                    old_rate = F(v,total) if total else F(1,n)
                    assert p*next_rate == old_rate
                    count += 1
    return count


def menu():
    count = 0
    for k in (2, 3, 17, 100, 1234):
        l, eta, delta, test, fine, d = limits(k)
        for sign, res, x, y in product((-1,1), repeat=4):
            scale = 1/(1+res*l**10)
            # Mean exactly d/2 on the preferred side of the central cut.
            raw = scale*l*sign*d/4
            actual = raw + (x-y)*scale*delta
            assert abs(actual-raw) <= 4*delta
            assert sign*actual > l**3*eta
            count += 1
    return count


def many_cells():
    # This is a moment-interface example, with an already recorded
    # alternating fine partition. It is not a reachability claim.
    k = 13
    _, _, _, test, fine, _ = limits(k)
    m = 2*k*k
    moment = [F((-1)**j,2) for j in range(m)]
    row0 = [F(1,m)]*m
    row1 = [(1+z)/m for z in moment]
    a,b = (sum(z*w for z,w in zip(moment,row)) for row in (row0,row1))
    assert a == 0 and b == F(1,4) and sum(row1) == 1
    updated, j = insert(k,[F(1,2)],F(1,2),[a],b,test,fine)
    cells = [F(1,2)+F(j,4*k*k)*z for z in moment]
    assert j == 1 and sum(x!=y for x,y in zip(cells,cells[1:])) == m-1
    assert [sum(x*w for x,w in zip(cells,row)) for row in (row0,row1)] == updated
    return m-1


def localization():
    # Rank-restricted construction. Split each J_h into k equal labels,
    # then hide two label intervals in one cell of the uniform reader.
    # Both have exactly half that cell in the starting transcript.
    tests = 0
    for k in range(2, 65):
        for r in range(2, k+1):
            m = min(r-1, k//2)
            lam = F(1, 2*m)
            density_in = 1-lam+lam*m
            density_out = 1-lam
            assert density_in + (m-1)*density_out == m
            assert m+1 <= r and m >= F(r,3)
            assert (k-m)*m*(k-1)*12 >= k**2*r
            a = F(1, 2*k)
            tol = F(1, 1000*k*m)
            assert (a-2*tol/lam)/m >= F(1,3*k*m)
            # The perturbation preserves the queried sum on the
            # merged cell but breaks the target of the first label.
            mass = a/m
            assert F(3,4)*mass + F(5,4)*mass == 2*mass
            assert mass/4 > 2*tol
            tests += 1
    return tests


def determinant(a):
    # Positive definite matrices only, with every leading minor positive.
    b = [row[:] for row in a]
    value = F(1)
    for i, row in enumerate(b):
        assert row[i] > 0
        value *= row[i]
        for j in range(i+1, len(b)):
            factor = b[j][i]/row[i]
            for h in range(i, len(b)):
                b[j][h] -= factor*row[h]
    return value


def rank_growth():
    # Up to three consecutive innovations in a single collinear
    # direction, replicated in several orthogonal directions.
    trials = 0
    for rank, repeats in product(range(1,5), range(1,4)):
        size = rank*repeats
        k = size+1
        step = F(8*k**5)
        test = 1/(2*step**(repeats-1))
        fine = test/k**5
        keys = list(product(range(rank),range(repeats)))
        rows = [[2*test*step**(s-t) if i==j else F(0) for j,t in keys]
                for i,s in keys]
        mat = [[fine**2 if i==j else F(0) for j in range(size)]
               for i in range(size)]
        initial = det = determinant(mat)
        for j, x in enumerate(rows):
            assert max(x)<=1 and x[j]>test
            assert all(v[j]<=fine/4 for v in rows[:j])
            for i,h in product(range(size), repeat=2):
                mat[i][h] += x[i]*x[h]
            new = determinant(mat)
            assert new/det >= 1+(test/fine)**2/(k+1)
            det = new
            trials += 1
        assert det/initial <= (1+k**2/fine**2)**rank
    return trials

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    print("Insertions, last-offset examples, gap tests", *growing())
    print("Conditional rate tests", rates())
    print("Menu extremes", menu())
    print("Recorded interior breakpoints in oscillating example", many_cells())
    print("Rank-restricted localization tests", localization())
    print("Determinant increments", rank_growth())
