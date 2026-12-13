"""Recompute profiles against the unmodified R1 inventory. Python 3.10+, no packages."""
import sys
from itertools import chain
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "rubric"))
import score  # noqa: E402


def combine(a, b):
    """Compose declared uses before counting. Never sum gains in isolation."""
    assert a["baseline"] == b["baseline"]
    assert not set(a["add"]).intersection(b["add"])
    assert not set(a["claim"]).intersection(b["claim"])
    assert not a["evidence"] and not b["evidence"]
    extensions = {}
    for k, cases in chain(a["extend"].items(), b["extend"].items()):
        # A pre-existing consumer may be recorded explicitly in both ledgers.
        row = extensions.setdefault(k, [])
        row.extend(case for case in cases if case not in row)
    return dict(name="Fixed pairs and shared reserve with the one-reserve market",
                baseline=a["baseline"], add=a["add"] | b["add"],
                edits=a["edits"]+b["edits"], extend=extensions,
                claim=a["claim"]+b["claim"], evidence={})


def coverage(change):
    """A single restored use must always block credit, even with many retired uses."""
    base = score.assess(change)
    assert not base["withheld"] and not base["automatic_approval"]
    assert len(base["missing_reviews"]) == 6
    cases = 0
    for edit in change["edits"]:
        for k, labels in edit["remove"].items():
            if k not in base["retired"]:
                continue
            for case in labels:
                restore = dict(name="one-use test", baseline=change["baseline"], add={},
                               restore=[dict(id=k, case=case, why="regression test")])
                test = score.assess(change, [restore])
                assert test["net"] == base["net"]-1 and test["withheld"] == [k]
                cases += 1
    for k in ["R.left", "P.merge", "A.merge"]:
        assert "unused high-rank options" in change["extend"][k] and k not in base["retired"]
        if "P.binary" in base["retired"]:
            assert base["surviving_uses"][k] == ["unused high-rank options"]
    for k in ["P.exceptional","P.topup","P.cycle","P.lastPublic","B.price","A.fees"]:
        assert k not in base["retired"]
    assert all(not k.startswith("R.") for k in base["retired"]+base["introduced"])
    return cases


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    core, market, strict, stress = (score.read(HERE / (name+".json"))
                                    for name in ("change","market","strict","stress"))
    full = combine(core, market)
    assert set(strict["add"]) == set(score.read(HERE.parent / "pass30/strict.json")["add"])
    for source in (core, market, strict, stress):
        for r in chain(source["add"].values(), source.get("edits", [])):
            assert (HERE / r["ref"]).is_file()
    previous = HERE.parent / "pass30"
    old = score.read(previous / "change.json")
    review = score.read(previous / "review.json")
    five = score.read(previous / "strict.json")
    historical = score.assess(old, [review])
    assert historical["net"] == 34 and score.assess(old, [review, five])["net"] == 29
    current = score.assess(core)
    changed = set(current["retired"]) - set(historical["retired"])
    kept = set(historical["retired"]) - set(current["retired"])
    assert kept == {"P.lastPublic", "P.exceptional"}
    assert changed == {"A.deputy", "A.record", "A.topup", "B.flat", "B.record",
                       "I.fees", "P.share"}
    assert len(set(current["introduced"]) - set(historical["introduced"])) == 6
    assert len(set(historical["introduced"]) - set(current["introduced"])) == 4
    print("Earlier reviewed comparison saved 34, or 29 with five extra charges.")
    print("Variant             R1      Five extra    Ten extra   After by A B R I P")
    for name, plan in [("Core", core), ("With market chain", full)]:
        checks = [score.assess(plan, x) for x in ([],[strict],[strict,stress])]
        result = checks[0]
        net = [r["net"] for r in checks]
        assert net == ([37,32,27] if plan is core else [35,30,25])
        after = " ".join(str(result["after"][a]) for a in score.AXES)
        print(f"{name:18} {net[0]:4} {net[1]:12} {net[2]:12}    {after}")
        restored = coverage(plan)
        assert restored == (89 if plan is core else 90)
        print("  Restored each of", restored, "uses individually.")
    print("All results are conditional. The six mathematical review gates stay open.")


if __name__ == "__main__":
    main()
