"""Exhaustively check two copies of the rank obstruction and the R1 dispatch uses."""

from collections import Counter
from csv import DictReader
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path


def graph(r):
    core = {(i, j) for i in range(r) for j in range(r)}
    forced, ends, shortcuts = set(), set(), []
    for t in range(r):
        start = r + 4 * t
        for i in range(start, start + 4):
            forced.update([(i, i), (t if i == start else i - 1, i)])
        ends.add((start + 3, t))
        shortcuts.append((start + 1, t))
    return forced, core | ends, shortcuts


def connected(n, edges):
    seen = {0}
    while True:
        old = len(seen)
        for i, j in edges:
            if i in seen or n + j in seen:
                seen.update([i, n + j])
        if old == len(seen):
            return old == 2 * n


def matchings(n, edges):
    def rec(i, unused, current):
        if i == n:
            yield frozenset(current)
        for j in unused:
            if (i, j) in edges:
                yield from rec(i + 1, unused - {j}, current + [(i, j)])
    return list(rec(0, set(range(n)), []))


def certificates(n, forced, possible):
    # Every spanning connected matching-covered subgraph has degree >= 2.
    for size in range(min(len(possible), 3 * n - 2 - len(forced)) + 1):
        for chosen in combinations(sorted(possible), size):
            edges = frozenset(forced.union(chosen))
            if not connected(n, edges):
                continue
            ms = matchings(n, edges)
            if set().union(*ms) == edges:
                for m in ms:
                    yield edges, m


def test_copies(r=2):
    n = 5 * r
    forced, optional, shortcuts = graph(r)
    optional.update(shortcuts)
    old = set(certificates(n, forced, optional))
    assert old
    for t, e in enumerate(shortcuts):
        start = r + 4 * t
        whole = forced | optional
        ms = matchings(n, whole)
        assert connected(n, whole) and set().union(*ms) == whole
        # g=1. All private pairs and both signs reduce to one of these
        # coefficients on e. Test which edges extend into an optimum.
        for coefficient in (-3, -2, -1):
            weights = {m: coefficient * int(e in m) for m in ms}
            assert set().union(*(m for m in ms if weights[m] == max(weights.values()))) == whole - {e}
        optional.remove(e)
        new = set(certificates(n, forced, optional))
        images = Counter()
        for edges, m in old:
            if e in m:
                m = m - {e, (start+2, start+2), (start+3, start+3)}
                m = m | {(start+1, start+2), (start+2, start+3), (start+3, t)}
            image = (edges - {e}, m)
            assert image in new
            images[image] += 1
        print(f"shortcut {t}: {len(old)} -> {len(new)}, max fiber {max(images.values())}")
        assert set(images) == new and max(images.values()) <= 3
        old = new


def test_selector():
    # Normalize w_j to one. Exercise strict boundaries, ties, and arbitrary
    # candidate order. A weighted deletion must entail a rank loss.
    eps = Fraction(1, 10000)
    scores = (0, eps / 2, eps, 2 * eps, Fraction(1, 1000), 1)
    options = list(product(scores, [(0, False), (0, True), (1, True)]))
    checked = 0
    for family in product(options, repeat=3):
        totals = [plain + m + (i == 0) * eps
                  for i, (plain, (m, rank)) in enumerate(family)]
        for i, (plain, (m, rank)) in enumerate(family):
            if totals[i] != max(totals) or rank or plain >= eps:
                continue
            checked += 1
            assert i == 0
            assert all(other < 2 * eps and weight == 0
                       for other, (weight, _) in family)
    assert checked
    print("low winners satisfying the base condition", checked)


def audit():
    root = Path(__file__).resolve().parents[2]
    with (root / "rubric/inventory.csv").open() as file:
        rows = {row["id"]: row for row in DictReader(file)}
    change = json.loads((root / "proposals/physical/physical.json").read_text())
    for name in ("B.rank", "B.terminal", "A.rank", "A.cert", "P.rank", "P.last"):
        assert name not in change["claim"] and name not in change["extend"]
        assert all(name not in edit["remove"] for edit in change["edits"])
        print(name, rows[name]["cases"])
    print("A.best", change["add"]["A.best"]["cases"])


if __name__ == "__main__":
    test_copies()
    test_selector()
    audit()
