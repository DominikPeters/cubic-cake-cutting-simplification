"""Local exact checks for median.md and repair.md, with scaled test powers.
This tests finite instances, not the complete recursive cake protocol.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path
from random import Random
from runpy import run_path

physical = run_path(str(Path(__file__).resolve().parents[1] / "physical/check_refunds.py"))
mark, read = physical["mark"], physical["read"]
rng = Random(4208)
counts = Counter()


def support(table, allowed):
    """Exhaustive assignment and longest paths for tiny open tables."""
    n = len(table)
    rows = range(n)
    M = max(allowed, key=lambda m: sum(table[i][m[i]] for i in rows))
    p = [F(0)]*n
    for _ in rows:
        for i, j in enumerate(M):
            p[j] = max(p[j], max(a+p[l]-table[i][j] for l, a in enumerate(table[i])
                                 if a is not None))
    s = [[None if a is None else row[j]+p[j]-a-p[l] for l, a in enumerate(row)]
         for j, row in zip(M, table)]
    assert min(x for row in s for x in row if x is not None) == 0
    return p, s


def median_tables(k, partial, old_exceptions):
    m = (k+2)//3 if not partial else 2
    rows = range(k)
    holes = {(0, 0), (1, 1)} if partial else set()
    allowed = [M for M in permutations(rows) if all((i,j) not in holes
                                                  for i,j in enumerate(M))]
    for _ in range(28):
        # Old values are offsets up to irrelevant row constants. Scale the
        # planted positive slacks and price credits independently.
        credits = [F(rng.randrange(4), 10**6) for _ in rows]
        old = [[None if (i,j) in holes else -credits[j] for j in rows] for i in rows]
        for _ in range(old_exceptions):
            i, j = rng.choice([(i,j) for i in rows for j in rows if (i,j) not in holes])
            old[i][j] -= F(1, 10000)
        p0, s0 = support(old, allowed)
        voters = [i for i in rows if None not in old[i] and max(s0[i]) == 0]
        assert len(voters) >= 2*m-1
        target = [x+(1-sum(p0))/k for x in p0]
        # Positive masses on a common fine grid, with tiny disagreements.
        values = []
        for i in rows:
            split = [F(0)] + [F(rng.randint(-5, 5), 10**9) for _ in range(k-1)] + [F(0)]
            values.append([target[j]+split[j+1]-split[j] for j in rows])
        cuts = [F(0)]
        for j in range(1,k):
            marks = [mark(values[i], sum(target[:j])) for i in voters]
            cuts.append(sorted(marks)[(len(marks)-1)//2])
        cuts.append(F(k))
        assert all(a < b for a,b in zip(cuts, cuts[1:]))
        B = [[None if a is None else a+read(v,cuts[j+1])-read(v,cuts[j])
              for j,a in enumerate(row)] for row,v in zip(old, values)]
        # Arbitrary row denominators, nearly equal trim shares. Row constants
        # (including 1/k of the trim) can be dropped for assignment.
        U = [F(rng.randint(1,1000), 10**6) for i in rows]
        noise = [[F(rng.randint(-1,1),10**12) for j in rows] for i in rows]
        priced = [[None if a is None else a/U[i]-noise[i][j]
                   for j,a in enumerate(row)] for i,row in enumerate(B)]
        prices, slack = support(priced, allowed)
        # Choose the threshold just ABOVE the mth largest slack, forcing
        # the proof's sparse-slack hypothesis on every sample.
        ss = sorted((s for row in slack for s in row if s is not None), reverse=True)
        eta = ss[m-1]+F(1,10**11)
        assert max(prices)-min(prices) <= 12*k*eta
        large = 0
        for i,row in enumerate(B):
            best = max(a for a in row if a is not None)
            large += sum(best-a > (12*k+3)*eta*U[i] for a in row if a is not None)
        assert large < m
        counts["priced partial" if partial else "priced complete"] += 1


def rulers():
    for k in range(3,13):
        m = (k+2)//3
        for rep in range(35):
            # Entries in units of rho. Include zeros, ties and oversized targets.
            defects = [[F(rng.randrange(6)) for j in range(k)] for i in range(k)]
            for i in range(k):
                defects[i][i] = F(0)
            for i in range(m-1):
                defects[i][i+1] = F(100)
            if rep == 0 and m >= 2:
                defects = [[F(i == j) for j in range(k)] for i in range(k)]
            if sum(x>0 for row in defects for x in row) < m:
                continue
            ordered = [sorted(row, reverse=True) for row in defects]
            fail = []
            scales = []
            for b in range(k):
                hosts = [[F(rng.randrange(7)), F(0), F(7)] for _ in range(k)]
                if rep == 0 and m >= 2:
                    hosts = [[F(1 if i == b else 4), F(0), F(7)] for i in range(k)]
                right = rng.choice([True, False])
                def request(i, amount):
                    return (F(4) if amount > sum(hosts[i])
                            else mark(hosts[i], amount, right))
                heads = [request(i, row[0]) for i,row in enumerate(ordered)]
                seen = [0]*k
                for rank in range(m):
                    winner = max(range(k), key=heads.__getitem__)
                    val = heads[winner]
                    if rank+1 < m:
                        seen[winner] += 1
                        heads[winner] = request(winner, ordered[winner][seen[winner]])
                all_marks = [request(i, x) for i,row in enumerate(ordered) for x in row]
                assert val == sorted(all_marks, reverse=True)[m-1] < 4
                r = [read(host,val) for host in hosts]
                assert sum(x>r[i] for i,row in enumerate(ordered) for x in row) < m
                assert sum(x>=r[i] and x>0 for i,row in enumerate(ordered) for x in row) >= m
                scales.append(r)
                fail.append(next((i for i in range(k) if defects[i][b]>2*r[i]), None))
                counts["rulers"] += 1
            if None not in fail:
                assert any(defects[fail[b]][b] <= scales[c][fail[b]] and
                           defects[fail[c]][c] <= scales[b][fail[c]]
                           for b,c in permutations(range(k),2))
                counts["cross repairs"] += 1



def repair():
    # Synthetic outputs of the two-reader moment step on X and Y.
    # The other rows can concentrate all value outside the sample.
    g = F(1,100)
    for k, right, trial in product(range(3,10), [False,True], range(22)):
        X = [F(1,4), F(3,4)] + [F(rng.randrange(5),4) for _ in range(k-2)]
        Y = [1-x for x in X]
        dx = [F(rng.randrange(4),100) for i in range(k)]
        dy = [F(rng.randrange(4),100) for i in range(k)]
        u, v = X[0]+dx[0], Y[1]+dy[1]
        # Cells for first pool, second pool, sample and leftover including S.
        rates = [u+g/8,v+g/8,g/4,1-u-v-g/2]
        cells = []
        for i in range(k):
            row = []
            for mass in X[i],Y[i]:
                if i < 2:
                    parts = rates
                else:
                    a = rng.randrange(9)
                    parts = [F(a,10),F(9-a,10),F(0),F(1,10)]
                row.append([mass*f for f in parts])
            cells.append(row)
        pay = []
        winners = []
        for j, target in enumerate(([a+b for a,b in zip(X,dx)],
                                    [a+b for a,b in zip(Y,dy)])):
            pool = [[a[j],b[j]] for a,b in cells]
            where, winner = min((mark(row,target[i],right),i)
                                for i,row in enumerate(pool) if sum(row)>=target[i])
            received = [read(row,where) for row in pool]
            assert received[winner] == target[winner]
            assert all(a <= b for a,b in zip(received,target))
            pay.append(received)
            winners.append(winner)
        assert winners[0] != winners[1]
        U = [1-a-b for a,b in zip(*pay)]
        assert min(U) > 0
        sample = [(a[2]+b[2])/r for (a,b),r in zip(cells,U)]
        inside = [a[2]/r for (a,b),r in zip(cells,U)]
        assert max(abs(v[0]-v[1]) for v in (sample,inside)) >= g*g/32
        counts["pairs of payments"] += 1
        counts["other winner"] += any(i>=2 for i in winners)


def guards():
    # Check the limiting inequalities at full exponents, including the
    # tiny leftover floor and all three combinations of host and trim.
    for k in (2,3,7,100,10**6):
        t = F(1,(1000*k)**40)
        g, rho, eta = t**12, t**60, t**70
        assert k*t**15+g*g/1000 < g/8
        assert (12*k+3)*eta*k*(1+t*t)*t**8 < rho
        assert (1+8*k)*eta < rho/(2*k)
        for s,l,e in ((1,t**4,t**3), (1,t**8,t**2), (t**4,t**8,t**2)):
            q = l/s
            high = (1+e)*q/(1+e/100+(1+e)*q)
            low = (1-e)*q/(1-e/100)
            assert high >= (1+e/2)*q
            assert (l+rho)/((1-e/100)*s) <= (1+e/8)*q
            assert high-(1+e/8)*q-2*t**55 > g
            assert q/(1+e/100+q)-low-3*t**55 > g
            counts["failed test bounds"] += 2


if __name__ == "__main__":
    guards()
    for n in range(2,7):
        median_tables(n, False, (n-1)//3)
    median_tables(6, True, 0)
    rulers()
    repair()
    assert counts["cross repairs"] and counts["other winner"]
    print(dict(counts))
