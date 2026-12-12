"""Integer checks for free.md. No simulation of the transcendence argument."""
from itertools import combinations, permutations
from random import Random


def overlay(masses, chosen, unit, rng):
    """Each first-grid cell has A value unit and a given integer B value.

    Intersect with B cells of size unit. All A value may sit in one atom.
    """
    atoms = []
    total = 0
    for i, val in enumerate(masses):
        bparts = []
        left = val
        while left:
            part = min(left, unit - total % unit)
            left -= part
            total += part
            bparts.append(part)
        if i in chosen:
            if not bparts:
                bparts = [0]
            if rng.randrange(2):
                a = [0] * len(bparts)
                a[rng.randrange(len(a))] = unit
            else:
                bounds = sorted([rng.randrange(unit + 1) for _ in bparts[1:]])
                a = [x-y for x, y in zip(bounds+[unit], [0]+bounds)]
            atoms.extend(zip(a, bparts))
    assert total == len(masses) * unit
    return atoms


def exercise(m, r, masses, unit, rng):
    k = m+r
    n = len(masses)
    assert n % k == 0 and sum(masses) == unit*n and unit % r == 0
    q = n//k
    t = r*q - 2*m
    surplus = sum(max(x-unit, 0) for x in masses)
    assert t*2 >= r*q and surplus*t >= 4*m*n*unit
    ranking = sorted(range(n), key=lambda i: -masses[i])
    chosen = set(ranking[:t])
    a = unit*t
    b = sum(masses[i] for i in chosen)
    assert (b-a)*n >= surplus*t and b % r == 0
    y = b//r
    p = unit*(q+2)
    low = [masses[i] for i in ranking[t:]]
    awards = [sum(low[j::m]) for j in range(m)]
    assert max(awards)-min(awards) <= low[0]
    assert max(awards) <= y
    assert (m*y-sum(awards))*t >= n*unit*m

    positive, negative, ordered = [], [], []
    for u, v in overlay(masses, chosen, unit, rng):
        assert 0 <= u <= unit and 0 <= v <= unit
        (positive if u*b >= v*a else negative).append((u, v))
    running = 0
    while positive or negative:
        pool = positive if running <= 0 and positive else negative
        u, v = pool.pop()
        ordered.append((u, v))
        running += u*b-v*a
        assert abs(running) <= unit*b
    assert running == 0

    # An atom can be crossed by at most one cut. Put its A value entirely
    # on either side to allow even a large plateau in a positive B piece.
    assert y > unit
    for left_gets_all in (False, True):
        u0 = v0 = cuts = 0
        cumulative = [0]
        for u, v in ordered:
            if cuts < r-1 and v0+v >= y*(cuts+1):
                target = y*(cuts+1)
                assert v0 < target
                value = u0 + (u if left_gets_all or v0+v == target else 0)
                assert abs(value*b-target*a) <= 2*unit*b
                cumulative.append(value)
                cuts += 1
            u0 += u
            v0 += v
        assert u0 == a and v0 == b and cuts == r-1
        cumulative.append(a)
        lengths = [j-i for i, j in zip(cumulative, cumulative[1:])]
        assert min(lengths) >= 0 and max(lengths) <= p
        assert sum(lengths)+p*m == n*unit
        assert sum(awards)+r*y == n*unit
    return len(ordered)


def grids():
    rng = Random(2230)
    count = atoms = 0
    for r in range(2, 11):
        for m in (r, r+1, 2*r, 3*r):
            for q in (16, 30, 45, 90):
                n = (m+r)*q
                unit = 20*r
                for kind in range(6):
                    masses = [0]*n
                    if kind <= 1:
                        # A single atom of extreme B concentration.
                        masses[0] = n*unit
                    elif kind == 2:
                        # Repeated high and zero rows.
                        for i in range(n):
                            masses[i//2] += unit
                    elif kind == 3:
                        # Positive and negative deviations each have ties.
                        for i in range(n):
                            masses[i] = unit + (unit//2 if i % 2 else -unit//2)
                        if n%2:
                            masses[-1] = unit
                    else:
                        for _ in range(n*2):
                            masses[rng.randrange(n)] += unit//2
                    rng.shuffle(masses)
                    d = sum(max(x-unit, 0) for x in masses)
                    if d*(r*q-2*m) < 4*m*n*unit:
                        continue
                    atoms += exercise(m, r, masses, unit, rng)
                    count += 1
    return count, atoms


def scale_free():
    """Adversarial placement of all the trim in a single first group award."""
    rng = Random(356)
    count = 0
    for m in range(1, 12):
        for r in range(1, 13):
            k = m+r
            q = 48*(r+1)
            n = k*q
            for unit in (100, 10**80):
                b = [0]*n
                for i in range(n//2):
                    b[i] = rng.randrange(1, 10)
                    b[n-1-i] = -b[i]
                # Equal A weights 'unit' and B weights 'unit+b_i'.
                b.sort()
                d = sum(max(x, 0) for x in b)
                spread = b[-1]-b[0]
                assert d >= max(m, r)*(r+1)*spread
                first = [sum(b[j:m*q:m]) for j in range(m)]
                second = [sum(b[m*q+j::r]) for j in range(r)]
                assert max(first)-min(first) <= spread
                assert max(second)-min(second) <= spread
                # All common A contributions cancel before trimming.
                assert (m*sum(second)-r*sum(first))*max(m, r) >= d*m*r
                loss = sum(second)-r*min(second)
                assert loss <= (r-1)*spread
                assert min(second) >= max(first)+loss
                # Worst affine comparison for g>=1/2 with A(Y)<=2*loss.
                if d >= max(m,r)*((r+1)*spread+2*loss):
                    assert min(second) >= max(first)+loss+2*loss
                count += 1
    return count


def seams():
    count = 0
    for m, r in ((2, 2), (3, 2), (3, 3), (4, 3), (4, 4)):
        k = m+r
        # Allow repeated pieces, arbitrary permutations and equal-award
        # seams. Enumerate possible sets of additional later boundaries.
        for word in (tuple(range(k)), tuple(range(k))*2,
                     tuple(range(k))+tuple(range(k-1, -1, -1))):
            pairs = list(zip(word, word[1:]))
            for x, (i, j) in enumerate(pairs):
                if (i < m) == (j < m):
                    continue
                same = [s for s, (u, v) in enumerate(pairs) if (u < m) == (v < m)]
                for size in range(r-1):
                    for later in combinations(same, size):
                        for adjacent in (i, j):
                            group = set(range(m) if adjacent < m else range(m, k))
                            component = {adjacent}
                            for _ in group:
                                for s in later:
                                    u, v = pairs[s]
                                    if u in component or v in component:
                                        component.update((u, v))
                            assert component < group
                            coeff = [(len(group)-len(component) if h in component
                                      else -len(component) if h in group else 0)
                                     for h in word]
                            assert coeff[x] != coeff[x+1]
                            assert all(coeff[s] == coeff[s+1] for s in later)
                            count += 1
    # For simple words enumerate *all* times of first introduction.
    for word in permutations(range(5)):
        pairs = list(zip(word, word[1:]))
        for times in permutations(range(4)):
            x = max((i for i,(a,b) in enumerate(pairs) if (a < 3) != (b < 3)),
                    key=times.__getitem__)
            assert all((a < 3) == (b < 3) for i,(a,b) in enumerate(pairs)
                       if times[i] > times[x])
            count += 1
    return count


if __name__ == "__main__":
    print("grids, atoms", *grids())
    print("component checks", seams())
    print("scale-free checks", scale_free())
