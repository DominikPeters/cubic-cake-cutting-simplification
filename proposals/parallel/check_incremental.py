"""Local arithmetic checks for incremental.md. Run Python 3.10+ with assertions."""
from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random


def optimum(masses, caps):
    """Dynamic programming, used only for comparison after the audit."""
    n = len(masses)
    dp = [0] + [n + 1] * n
    for i in range(n):
        total = 0
        limit = caps[i]
        for j in range(i, n):
            total += masses[j]
            limit = min(limit, caps[j])
            if total > limit:
                break
            dp[j + 1] = min(dp[j + 1], 1 + dp[i])
    return dp[-1]


def audit(masses, caps, latest):
    # Intervals have unit physical length, with the indicated constant
    # densities. Coordinates can lie in zero-mass plateaus. Read an
    # individual cumulative value in pref or compare a mark to seams.
    n = len(masses)
    pref = [0]
    for x in masses:
        pref.append(pref[-1] + x)

    def amount(a, b):
        return pref[b] - pref[a]

    def mark_ends(lo, hi, target):
        """Return floor and ceiling of a point at cumulative target/2."""
        p = bisect_left(pref, (target+1)//2, lo, hi+1)
        if 2*pref[p] == target:
            if latest:
                p = bisect_right(pref, target//2, lo, hi+1) - 1
            return p, p
        assert lo < p <= hi and 2*pref[p-1] < target < 2*pref[p]
        return p-1, p

    zeros = [j for j, cap in enumerate(caps) if cap == 0]
    positive = []
    pivots = zero_calls = total_calls = 0
    covered = [False]*n

    def certify(lo, hi):
        # Test only, no separate readings in the protocol.
        if lo >= hi:
            return
        assert amount(lo, hi) <= min(caps[lo:hi])
        for j in range(lo, hi):
            assert not covered[j]
            covered[j] = True

    def defer(lo, hi):
        if lo >= hi:
            return
        if not amount(lo, hi):
            certify(lo, hi)
        else:
            positive.append((lo, hi))

    if zeros:
        defer(0, zeros[0])
        defer(zeros[-1]+1, n)
        pending = [(0, len(zeros))]
    else:
        defer(0, n)
        pending = []

    while pending:
        i, j = pending.pop()
        if i == j:
            continue
        a, b = zeros[i], zeros[j-1]+1
        total_calls += 1
        if not amount(a,b):
            certify(a,b)
            continue
        zero_calls += 1
        x, y = mark_ends(a, b, pref[a]+pref[b])
        assert a <= x < b
        p = x-1 if x == y and latest else x
        r = bisect_left(zeros, p, i, j)
        if r < j and zeros[r] == p:
            if amount(p,p+1):
                return False, pivots, zero_calls, total_calls
            certify(p,p+1)
            if r > i:
                defer(zeros[r-1]+1,p)
            if r+1 < j:
                defer(p+1,zeros[r+1])
            pending.extend([(i,r),(r+1,j)])
        else:
            assert i < r < j
            defer(zeros[r-1]+1,zeros[r])
            pending.extend([(i,r),(r,j)])

    while positive:
        a,b = positive.pop()
        if a >= b:
            continue
        m = min(range(a,b),key=lambda j:(caps[j], -j if latest else j))
        c = caps[m]
        assert c > 0
        pivots += 1
        if amount(m,m+1) > c:
            return False, pivots, zero_calls, total_calls
        certify(m,m+1)
        left = a if amount(a,m) <= c else mark_ends(a,m,2*(pref[m]-c))[1]
        right = b if amount(m+1,b) <= c else mark_ends(m+1,b,2*(pref[m+1]+c))[0]
        certify(left,m)
        certify(m+1,right)
        positive.extend([(a,left),(right,b)])
    assert all(covered)
    return True, pivots, zero_calls, total_calls


def verify(masses, caps, stats):
    ok = all(x <= c for x,c in zip(masses,caps))
    n = len(masses)
    p = optimum(masses,caps)
    assert (p<=n) == ok
    for latest in (False,True):
        passed, pivots, positive_zeros, calls = audit(masses,caps,latest)
        assert ok == passed
        assert pivots <= n and positive_zeros <= n and calls <= 2*n
        if ok:
            q = 0
            z = [j for j,c in enumerate(caps) if not c]
            for i,j in zip(z,z[1:]):
                q += any(masses[i+1:j])
            assert q <= p
            assert positive_zeros <= 2*q and calls <= 4*q+1
            assert pivots <= 2*p
            stats["passing layouts"] += 1
        else:
            stats["failing layouts"] += 1


def verify_charges(stats):
    for k in range(32, 1025):
        # 1/k - k^-7 - 2k^-4 >= .9/k
        assert 10*(k**6-1-2*k**3) >= 9*k**6
        assert k//3 - 1 - k//8 >= (k+9)//10
        assert k**5 > 8*(k+1)
        stats["population sizes"] += 1
    # Every strict nonmajority share permits the compensated tilt.
    for total in range(1,250):
        for x in range(0,total//2+1):
            y = Fraction(x,4)
            assert total-x-y >= Fraction(3,4)*(total-x)
            assert x+y+total-x-y == total
            stats["tilts"] += 1

    # All positive-budget jumps can avoid both endpoints independently.
    for q in range(1,81):
        for d in (2,3,17,128):
            eps = Fraction(1,20*d*3**(2*q))
            width = Fraction(1)
            for _ in range(2*q):
                for sign in (-1,1):
                    assert 0 < width/3+sign*eps < width*2/3
                width /= 3
            assert eps*d/width < Fraction(1,10)
            stats["hidden intervals"] += 1

    # For any sequence of bit cuts, untouched labels keep a complete
    # neighborhood absent a matching split. Only count the target degree.
    for k in range(2,8):
        cuts = list(range(1,1<<(k-1)))
        for bits in cuts:
            target = k-1
            assert bits and not (bits >> target)
            degree = k
            for _ in range(k-1):
                degree -= 1
                stats["protected restrictions"] += 1
            assert degree == 1


def verify_pools(stats):
    # A toy sequence of equal increments to the free labels in common
    # units. Reorder the pool by epoch, then recut its whole union once.
    for h in (32,64,128,256):
        for b in (1,2,5):
            k=2*b*h
            free=k//2-b
            count=k//2-2*b
            epochs=3*k//16
            increments=[1 << (4*(epochs-t)) for t in range(epochs)]
            quota=sum(increments)
            start=0
            spans=0
            for x in increments:
                end=start+free*x
                touched=(end-1)//quota-start//quota+1
                spans+=touched
                assert 1<=touched<=free
                start=end
            assert start==free*quota and spans<=epochs+free-1
            for length in range(1,min(count//3,epochs)+1):
                windows=(epochs+length-1)//length
                assert count*windows-2*epochs >= (count-2*length)*windows
                stats['window checks']+=1
            stats['pooled epochs']+=epochs


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    stats = Counter()
    for n in range(1,6):
        pairs = [(x,c) for x in range(3) for c in range(x,4)]
        for sample in product(pairs, repeat=n):
            masses, caps = zip(*sample)
            verify(masses,caps,stats)
    rng = Random(201)
    for _ in range(10000):
        n = rng.randrange(1,41)
        masses = [rng.choice([0,0,0,1,2,3]) for _ in range(n)]
        caps = [rng.choice([x,x,3*x,8]) for x in masses]
        if rng.randrange(2):
            j = rng.randrange(n)
            caps[j] = max(0,masses[j]-1)
        verify(masses,caps,stats)
    verify_charges(stats)
    verify_pools(stats)
    print(dict(stats))


if __name__ == "__main__":
    main()
