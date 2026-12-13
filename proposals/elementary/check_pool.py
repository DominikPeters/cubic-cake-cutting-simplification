"""Exact physical checks for the three-option first round in pool.md."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
from random import Random
from runpy import run_path

pieces = run_path(str(Path(__file__).resolve().parents[1]/"single-trial"/"check_adaptive.py"))
mass, cut, split, take = (pieces[key] for key in ("mass", "cut", "split", "take"))
counts = Counter()
rng = Random(45812)
H, E, DELTA, TAU = Q(3), Q(1), Q(1, 2), Q(1, 4)
B = H+E
LX, A, D, LY, Y1, Y2 = range(6)
R, ALICE, BEN, FIRST, SECOND, I, J, PRIME = range(8)


def share(cake, sizes, late):
    parts = []
    for amount in sizes[:-1]:
        if not amount:
            parts.append([])
        else:
            p, cake = take(cake, R, amount, late)
            parts.append(p)
    parts.append(cake)
    assert all(mass(g) == t for g, t in zip(parts, sizes))
    return parts


def cells(totals, n, common, flat=False):
    out = [[] for _ in range(n)]
    for row, total in enumerate(totals):
        if row != R and row in common:
            for cell in out:
                cell.append(cell[R])
            continue
        rel = [1]*n if flat else [rng.choice([0, 0, 0, 1, 3, 5, 11]) for _ in range(n)]
        if sum(rel) == 0:
            rel[0] = 1
        for cell, w in zip(out, rel):
            cell.append(total*Q(w, sum(rel)))
    return out


def round_step(parts, first_round, late):
    options = (LX, A, D) if first_round else range(len(parts))
    def offset(label):
        return E if first_round and label == LX else Q(0)

    scores = {s: {l: mass(parts[l], s)+offset(l) for l in options} for s in (ALICE, BEN)}
    top = {s: [l for l in options if row[l] == max(row.values())]
           for s, row in scores.items()}
    for a in top[ALICE]:
        for b in top[BEN]:
            if a != b:
                return dict(choices={ALICE: a, BEN: b}, suffix=[], recipient=None)
    label = top[ALICE][0]
    assert top[ALICE] == top[BEN] == [label]
    marks, best = [], {}
    for s in (ALICE, BEN):
        best[s] = max((l for l in options if l != label), key=scores[s].get)
        target = scores[s][best[s]]-offset(label)
        if target < 0:
            assert first_round and label == LX
            counts["infeasible"] += 1
            continue
        pos = cut(parts[label], s, target, late == (s == ALICE)) if target else (0, Q(0))
        marks.append((pos, s))
    assert marks
    pos, marker = max(marks)
    recipient = ALICE+BEN-marker
    trim, suffix = split(parts[label], pos)
    parts[label] = trim
    gaps = {s: mass(trim, s)+offset(label)-scores[s][best[s]] for s in (ALICE, BEN)}
    assert gaps[marker] == 0 and gaps[recipient] >= 0
    return dict(choices={marker: best[marker], recipient: label}, suffix=suffix,
                recipient=recipient, gap=gaps[recipient], marker=marker,
                other=best[recipient], label=label)


def switched_matching_case(k, y_pair, stronger):
    # Ben first takes D against the trimmed A. Alice can switch to L
    # because the gap to A is only 1/4 there and 1/2 in round two.
    assert k == 8
    def cell(length, alice=0, ben=0):
        c = [Q(length)]*k
        c[ALICE], c[BEN] = Q(alice), Q(ben)
        return c
    pool = [cell(2, Q(17, 4), 4), cell(2, Q(7, 4), 2), cell(4, 1, 4)]
    if not y_pair:
        pool[0][FIRST], pool[1][FIRST] = ((Q(1), Q(3)) if stronger else (Q(3), Q(1)))
    receiving = [cell(Q(1, 8), Q(3, 2), 1), cell(Q(1, 8), Q(1, 2), Q(1, 2)),
                 cell(Q(1, 4), 1, 1), cell(Q(3, 2))]
    exterior = [cell(Q(5, 2), 3, 2), cell(3, Q(29, 2), 13), cell(4)]
    if y_pair:
        exterior += [cell(4)] + receiving + [cell(1), cell(3)]
    else:
        exterior += receiving + [cell(2), cell(3), cell(3)]
    return pool, exterior


def check(k, y_pair, late, x, y, flat=False, special=False):
    counts["instances"] += 1
    total = H*k+4*E-DELTA
    pool_total = [2*B]*k
    pool_total[ALICE], pool_total[BEN] = x, y
    common = set(range(k))-{ALICE, BEN}
    common_pool = ({R, SECOND} if not y_pair else common-{FIRST, SECOND})
    pool = cells(pool_total, 12, common_pool, flat)
    outside = cells([total-p for p in pool_total], 28, common, flat)
    if special:
        pool, outside = switched_matching_case(k, y_pair, late)
    parts = [[] for _ in range(k)]
    nominal = [H-DELTA, B, B, H, B, B]+[H]*(k-6)
    receiving = [6, 7] if y_pair else [Y2]
    parts[A], parts[D] = share(pool, [B, B], late)
    early = max(mass(parts[l], s) for l in (A, D) for s in (ALICE, BEN)) < E
    if early:
        counts["early swap"] += 1
        inactive = parts[D]
        portions = share(outside, [mass(outside)/(k-2)]*(k-2), late)
        pick = max(range(k-2), key=lambda t: mass(portions[t], ALICE))
        rotated = sum(portions[pick:]+portions[:pick], [])
        parts[D], outside = take(rotated, R, B, late)
        assert mass(parts[D], ALICE) > E
        chunks = share(inactive, [H, B-H] if y_pair else [B], late)
        for l, block in zip(receiving, chunks):
            parts[l] = block
    sites = [l for l in range(k) if l not in (A, D)]
    grants = share(outside, [nominal[l]-mass(parts[l]) for l in sites], late)
    for l, grant in zip(sites, grants):
        parts[l] += grant
    assert [mass(p) for p in parts] == nominal

    first = round_step(parts, True, late)
    residue = first["suffix"]
    if first["recipient"] is not None:
        counts["trim light" if first["label"] == LX else "trim ordinary"] += 1
        if early:
            assert first["label"] != A
    if residue and first["label"] != LX and not early:
        counts["heavy swap" if y_pair else "hidden swap"] += 1
        size = mass(residue)
        chunks = share(residue, [min(H, size), max(Q(0), size-H)] if y_pair else [size], late)
        residue = []
        for l, block in zip(receiving, chunks):
            q = mass(block)
            if q:
                displaced, parts[l] = take(parts[l], R, q, late)
                residue += displaced
            parts[l] += block
        assert mass(residue) == size
    assert all(mass(residue, s) == mass(residue) for s in common)

    extra = {}
    if residue:
        second_parts = share(residue, [mass(residue)/k]*k, late)
        second = round_step(second_parts, False, not late)
        final = second["suffix"]
        if final:
            counts["final cut"] += 1
            if first["recipient"] == second["recipient"]:
                switch = first if first["gap"] <= second["gap"] else second
                counts["switch first" if switch is first else "switch second"] += 1
                if switch is first and (LX in first["choices"].values()) != (
                    LX in (first["label"], first["other"])):
                    counts["different matching"] += 1
                switch["choices"] = {switch["marker"]: switch["label"],
                                     switch["recipient"]: switch["other"]}
            p, q = take(final, ALICE, mass(final, ALICE)/2, late)
            if mass(q, BEN) < mass(p, BEN):
                p, q = q, p
            extra = {ALICE: p, BEN: q}

        # Send special awards to the final labels via at most two swaps.
        index = list(range(k))
        for s in (ALICE, BEN):
            dest = first["choices"][s]
            pos = index.index(second["choices"][s])
            index[dest], index[pos] = index[pos], index[dest]
        for l in range(k):
            parts[l] += second_parts[index[l]]
        for s, grant in extra.items():
            parts[first["choices"][s]] += grant

    heavy = list(range(6, k))
    choices = dict(first["choices"])
    if LX not in choices.values():
        choices[I], choices[R], y_alt = LX, Y1, LY
    else:
        choices[J], y_alt = LY, Y1
        choices[R] = next(l for l in (A, D) if l not in choices.values())
    if mass(parts[Y2], FIRST) >= mass(parts[y_alt], FIRST)+(E if y_alt == LY else 0):
        choices[FIRST], choices[SECOND] = Y2, y_alt
        counts["Y takes second"] += 1
    else:
        choices[FIRST], choices[SECOND] = y_alt, Y2
        counts["Y avoids second"] += 1
    free = [s for s in range(k) if s not in choices]
    choices.update(zip(free, heavy))
    assert sorted(choices.values()) == list(range(k))

    # Full favorite check in the frozen graph, both ordinary labels visible.
    adj = {s: list(heavy) for s in common}
    adj[R] += [LX, LY, A, D, Y1]
    adj[I] += [LX, LY]
    adj[J].append(LY)
    adj[PRIME].append(LX)
    adj[ALICE] = adj[BEN] = [LX, A, D]
    adj[FIRST] = adj[SECOND] = [LY, Y1, Y2]

    for s in range(k):
        assert sum(mass(g, s) for g in parts) == total
        scores = {l: mass(parts[l], s) for l in adj[s]}
        if s in (ALICE, BEN):
            scores[LX] += E
        if s in (FIRST, SECOND):
            scores[LY] += E
        if s == I:
            scores[LX] += DELTA
            scores[LY] += TAU-DELTA
        assert scores[choices[s]] == max(scores.values()), (s, first, choices, scores)
        counts["final favorites"] += 1


def examples():
    for k in (8, 12, 24):
        total = H*k+4*E-DELTA
        for y_pair in (True, False):
            for late in (True, False):
                for x, y in ((Q(0), Q(0)), (Q(0), 2*B), (Q(1, 2), 2*B),
                             (2*B, 2*B), (total, total), (total, Q(0))):
                    check(k, y_pair, late, x, y, flat=True)
                for _ in range(75):
                    def poolmass():
                        return rng.choice((Q(0), E/3, B/2, 2*B, total,
                                           total*Q(rng.randrange(100), 100)))
                    check(k, y_pair, late, poolmass(), poolmass())
    for y_pair in (True, False):
        for late in (True, False):
            check(8, y_pair, late, Q(0), Q(0), special=True)
    assert counts["different matching"] >= 4
    print(dict(sorted(counts.items())))
    for key in ("infeasible", "early swap", "trim light", "trim ordinary",
                "heavy swap", "hidden swap", "final cut", "switch first",
                "switch second", "Y takes second", "Y avoids second"):
        assert counts[key], key


if __name__ == "__main__":
    examples()
