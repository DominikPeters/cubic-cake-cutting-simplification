"""Arithmetic and graph checks for the forced scalar history in failed.md."""
from fractions import Fraction as F
from itertools import combinations
from random import Random


def matching_without_dent(rows, labels, dent):
    owner = {}

    def insert(i, seen):
        for j in labels:
            if j != dent[i] and j not in seen:
                seen.add(j)
                if j not in owner or insert(owner[j], seen):
                    owner[j] = i
                    return True
        return False

    assert all(insert(i, set()) for i in rows)
    assert set(owner) == set(labels)
    assert all(j != dent[i] for j, i in owner.items())


def check_completion(k):
    # Dent i belongs to the next indexed label, cycling at k-1.
    labels = set(range(k))
    dent = {0: -1, **{i: i % (k-1) + 1 for i in range(1, k)}}
    assert all(dent[i] != i for i in labels)
    count = 0
    for exceptional in range(1, k):
        for favorite in labels:
            matching_without_dent(labels - {exceptional},
                                  labels - {favorite}, dent)
            count += 1
    return count


def check_split(k, group, t, beta):
    A = sorted(set(range(k)) - group)
    nonanchor = A[1:]
    a = len(A)
    w = t*beta/(4*a)
    M = (1-w)/k
    assert len(nonanchor) >= 2 and M > (k-1)*t
    X = [[F(0) for _ in range(k)] for _ in range(k)]
    for i in group:
        for j in A:
            X[i][j] = t/a
    for i, j in zip(nonanchor, nonanchor[1:] + nonanchor[:1]):
        X[i][j] = t
    assert all(sum(X[i]) == t for i in range(1, k))
    topups = [M-sum(X[i][j] for i in range(k)) for j in range(k)]
    assert all(x > 0 for x in topups)
    assert sum(topups) + w == 1-(k-1)*t
    for i in range(k):
        assert X[i][i] == 0
        for j in range(k):
            gain = beta * X[i][j]
            assert gain >= 0
            if i in group and j in A:
                assert gain == 4*w
    for s in [F(1, 16), F(1, 4096*k), F(1, k**40)]:
        e = s*w/16
        assert 2*e <= s*(w-e)
        assert 4*w-2*e > w+e
    # If a cut exposed the one disturbed cell, exchange that buyer with
    # any indexed buyer in A. The cell is now used intact.
    for i in group:
        new = (group - {i}) | {nonanchor[0]}
        assert i not in new and len(new) == len(group)
    return len(group)


def scalar_checks(k):
    t = beta = F(1, k**4)
    d = t*beta
    T = (k-1)*t
    assert T/2-(T-d)/(2*(1-d)) > d/4
    assert 1/F(k)-d-T >= F(1, 2*k)
    assert F(1, 1000)/(2*k) > 2*d
    eo = F(1, k**25)
    ef = eo / (100*k*k)
    for sign in [-1, 1]:
        for excess in [-ef/4, ef/4]:
            assert abs(excess + sign*d/2) > eo
    count = 0
    for b in range(1, min(4, k//2)+1):
        selected = list(combinations(range(1, k), b))
        for group in selected[:6] + selected[-6:]:
            check_split(k, set(group), t, beta)
            count += 1
    return count


def check_donors(k, rng):
    # Test the counting argument on synthetic matrices satisfying the
    # numerical pair bound. Entries of x use beta times the physical mass.
    ids = list(range(k))
    rng.shuffle(ids)
    b = rng.randint(1, k//2)
    L, R = set(ids[:b]), set(ids[b:])
    rng.shuffle(ids)
    top = set(ids[:k//2])
    bottom = set(ids[k//2:])
    length = dict(zip(ids, sorted((rng.randrange(100) for _ in ids),
                                   reverse=True)))
    w = rng.randrange(1, 20)
    X = [[0]*k] + [[rng.randrange(1000) for j in ids] for i in ids[1:]]
    selected = [[] for _ in ids]
    for i in L:
        for j in R:
            if i not in top and j not in top:
                continue
            d = abs(length[i]-length[j])
            if i and (not j or X[i][j] >= X[j][i]):
                source, dest = i, j
            else:
                source, dest = j, i
            assert source != 0
            X[source][dest] = max(X[source][dest], (d+w+7)//8)
            selected[dest].append((X[source][dest], d, i, j))
    records = set()
    kept = 0
    for dest, entries in enumerate(selected):
        ranking = sorted(range(1, k), key=lambda h: -X[h][dest])
        outside = bottom - {0} - set(ranking[:k//4])
        for rank, (value, d, i, j) in enumerate(sorted(entries, reverse=True)[:k//4]):
            donor = ranking[rank]
            x = X[donor][dest]
            assert x >= value and 8*x >= w+d
            kept += 1
            for h in outside - {i, j}:
                assert length[h] <= length[dest]+d
                assert X[h][dest] <= x
                assert d + X[h][dest] + w <= 9*x
                assert 9*1000 < k**4
                rec = (donor, dest, h)
                assert rec not in records
                records.add(rec)
    total = sum(map(len, selected))
    assert 2*total >= k//2*b
    assert (k-1)*kept >= (k//4)*total
    assert len(records) >= kept*(len(bottom)-k//4-3)
    return len(records)


def main():
    rng = Random(20261212)
    favorite = sum(check_completion(k) for k in range(6, 27))
    splits = sum(scalar_checks(k) for k in range(12, 25))
    claims = sum(check_donors(k, rng) for k in range(20, 70) for _ in range(8))
    print(f"OK: {favorite} arbitrary favorites, {splits} splits, {claims} "
          "distinct donor-destination-observer triples in the counting checks")


if __name__ == "__main__":
    main()
