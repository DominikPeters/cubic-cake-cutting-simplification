"""Finite carrier, movement and precision checks for withdrawal.md."""

from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from random import Random


def carriers():
    # A pair touches at most two carriers. Test the strongest case in
    # which each comparison touches exactly two. Adding more avoided
    # carriers only helps.
    candidate = list(combinations(range(4), 2))
    checked = 0
    for m in (1, 2, 3):
        for blocked in combinations_with_replacement(candidate, 6*m):
            available = [sum(set(chosen).isdisjoint(x) for x in blocked)
                         for chosen in candidate]
            assert max(available) >= m
            checked += 1
    return checked


def release():
    states = switches = shifts = 0
    rng = Random(5112)
    for k in range(1, 9):
        labels = range(k)
        dest = k-1
        T, V, J, spare = list(range(k)), list(range(k, 2*k)), list(range(2*k, 3*k)), 3*k
        for exception in product([0,1], repeat=k):
            bad = {j for j in labels if exception[j]}
            assigned = [J[j] if j in bad else T[j] for j in labels]
            # Whole carriers start at d, except regular grants sent out.
            all_sites = set(T+V+[J[j] for j in bad]+[spare])
            owner = {piece: dest for piece in all_sites}
            for j, piece in enumerate(assigned):
                owner[piece] = j
            for fail in range(k-1):
                new = owner.copy()
                if fail in bad:
                    new[assigned[fail]] = dest
                    new[spare] = fail
                    assert new[J[fail]] == dest
                else:
                    for j in labels:
                        if j not in bad:
                            new[T[j]] = dest
                            new[V[j]] = j
                    assert all(new[x] == dest for x in T)
                    assert [new[x] for x in V if new[x] != dest] == [
                        j for j in range(k-1) if j not in bad]
                assert sorted(new.values()) == sorted(owner.values())
                for c in (0, 1):
                    # Use common integer units where q=1 for this comparison.
                    # Checks allow arbitrary costs on unrelated labels.
                    for i in (dest, fail):
                        audience = {j for j in labels if rng.randrange(2)} | {i}
                        values = {p: rng.randrange(10**6) for p in all_sites}
                        for j in labels:
                            if j in audience or dest in audience:
                                values[T[j]] = 50 + c * rng.randrange(-4, 5)
                                values[V[j]] = 50 + c * rng.randrange(-4, 5)
                        for p in [spare]+[J[j] for j in bad]:
                            values[p] = 50 + c * rng.randrange(-1, 2)
                        def worth(x, j):
                            return sum(values[p] for p in all_sites if x[p]==j)
                        delta = [worth(new,j)-worth(owner,j) for j in audience]
                        assert max(delta)-min(delta) <= (4 if fail in bad else 16*k)*c
                        switches += 1
            # Success is the same consecutive shift on grant order.
            for mass in (0, 1, 19):
                moved = [Q(j*mass,k) for j in range(k+1)]
                assert all(moved[j+1]-moved[j]==Q(mass,k) for j in labels)
                shifts += 1
            states += 1
    return states, switches, shifts


def bounds():
    # Divide each inequality by its right hand monomial and use
    # k <= N, sigma=N^-B. All ratios decrease in N and B.
    N, B = 1000, 81
    assert 46*20*N < N**(19*B)     # 2(30+16k)q < epsilon p/10
    assert 3*N**4 < N**(60*B)      # raw + 2raw/eta < G
    assert 2*10**4*N < N**3        # 10000 k F < 1/2
    assert 2*10**4*N**2 < N**3*10**6   # 10000 k F < 1/(2k) via k=N/1000
    for m in range(1, 1001):
        assert 20*m+1-4>=6*m
        assert 40*m-20*m-4>=6*m
        assert 2000*m+50>20*m+80*m+12*m+4
        assert 4000*m+100>20*m+80*m+12*m+4+200*m+200*m+100*m
    return 1000


if __name__ == '__main__':
    print(carriers(), 'multisets of blocked carrier pairs')
    print(release(), 'release states, audience tests, shifts')
    print(bounds(), 'panel sizes')
