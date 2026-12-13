"""Exhaustive small directed cuts, including isolated vertices and boundary comparisons."""
from fractions import Fraction as Q
from itertools import permutations, product


def cuts(k):
    vertices = set(range(k))
    arcs = [(i, j) for i in vertices for j in vertices if i != j]
    count = 0
    for bits in product((0, 1), repeat=len(arcs)):
        graph = {e for e, b in zip(arcs, bits) if b}
        reach = graph | {(i, i) for i in vertices}
        for h in vertices:
            reach |= {(i, j) for i in vertices for j in vertices
                      if (i, h) in reach and (h, j) in reach}
        comps = {frozenset(j for j in vertices
                           if (i, j) in reach and (j, i) in reach) for i in vertices}
        b = k//3
        if max(map(len, comps)) > k-2*b:
            continue
        order = next(p for p in permutations(comps)
                     if not any((i, j) in graph for t, c in enumerate(p)
                                for i in c for d in p[:t] for j in d))
        group = set()
        for c in order:
            group |= c
            if len(group) >= b:
                break
        assert b <= len(group) <= k-b
        assert not any(i not in group and j in group for i, j in graph)
        count += 1
    return count


def gift_bounds():
    count = 0
    for k, tau, ey, eb in product([2, 3, 7, 10**3, 10**30],
                                 [Q(1), Q(1, 2), Q(1, 10**40)], [-1, 1], [-1, 1]):
        s, r = tau**2/(4096*k), tau/(1024*k)
        y, b = tau/8+ey*r/4, r+eb*r/4
        a = 1-y-b
        assert y/k-s > b
        assert a+y <= 1
        assert s+y < tau*a and s < tau*b
        count += 1
    return count


if __name__ == '__main__':
    assert __debug__
    print(cuts(3)+cuts(4), 'graphs meeting the sufficient bound,',
          gift_bounds(), 'extremal gift and reserve combinations')
