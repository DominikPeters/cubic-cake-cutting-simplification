#!/usr/bin/env python3
"""Compose the two-copy experiment with the physical 53 ledger. No promotion."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "rubric"))
import score


def experiment():
    c = score.read(HERE.parent / "direct-support/change.json")
    c["name"] = "Two-copy separation on top of direct support and one physical account"
    for row in [*c["edits"], *c["add"].values()]:
        if not row["ref"].startswith("../"):
            row["ref"] = "../direct-support/" + row["ref"]
    del c["add"]["P.ballot"]
    additions = {
        "A.twins": ("Let both sign copies inspect each temporary label. In the physical call also simulate restricted auxiliary rows.",
                    ["ordinary overrun", "physical high rank"]),
        "A.counts": ("Set aside small independent pieces and choose common whole counts of awards on each one.",
                     ["physical ambiguity"]),
        "P.envelope": ("Compare at the other copy's label, then use the rival's sign to bound every realized choice. Check restriction and the fixed entrance.",
                       ["ordinary assignment", "physical high rank"]),
        "P.counts": ("A first different count dominates all later counts in every row, giving a common physical perturbation.",
                     ["physical ambiguity"]),
    }
    for tag, (meaning, cases) in additions.items():
        c["add"][tag] = dict(meaning=meaning, cases=cases, ref="split.md")
    ext = c["extend"]
    del ext["P.options"]
    # Keep charging the paired option construction, even at temporary labels.
    ext["A.options"] = ["pair of physical arms at every temporary label"]
    ext["A.menu"].append("one assignment over both sign copies")
    ext["P.menu"].append("common credit on a finite grid")
    ext["P.privateBlock"] = ["ordinary mass tests on listed readers", "paired arms on listed readers"]
    ext["I.floor"] = ["complete auxiliary comparisons supply gain over frozen labels"]
    # The original internal use still exists even if the outside use changes.
    ext["R.left"] = ["independent award subproblem before the real matching"]
    ext["A.merge"] = ["give the realized bonus to the eventual real winner"]
    ext["P.merge"] = ["compose the two error bounds", "average against all labels before restriction"]
    for e in c["edits"]:
        if "A.partners" in e["remove"]:
            e.update(by=["A.options", "A.twins", "P.envelope", "A.counts", "P.counts"],
                     why="Every primary label serves the same two lists. One simultaneous choice suffices.",
                     ref="split.md")
        if "P.floor" in e["remove"]:
            e.update(by=["I.floor", "P.merge", "A.twins", "P.envelope"],
                     why="A base row compares all labels and obtains a lower bound by summing before restriction. No survival bound on an initial stack is used.",
                     ref="split.md")
        if "I.rates" in e["remove"]:
            e["why"] = e["why"].replace("rounding or ballots", "rounding or choice")
    c["edits"].append(dict(
        remove={"P.options": ["high rank"]},
        by=["A.options", "A.twins", "P.envelope", "A.counts", "P.counts", "P.menu", "P.merge", "P.restart"],
        why="No mixed label is carried between rounds. A single sign choice leads to actual children and pays for all previous attempts from their sizes.",
        ref="split.md"))
    c["claim"].append("P.options")
    return c


def main():
    c = experiment()
    if sys.argv[1:] == ["--json"]:
        print(json.dumps(c, indent=2, ensure_ascii=False))
        return
    meta, _ = score.load_inventory()
    parent = score.assess(score.read(HERE.parent / "direct-support/change.json"))
    result = score.assess(c)
    assert parent["net"] == 53 and result["net"] == 51
    assert not result["withheld"]
    assert set(result["retired"]) == set(parent["retired"]) | {"P.options"}
    assert set(parent["introduced"])-set(result["introduced"]) == {"P.ballot"}
    assert set(result["introduced"])-set(parent["introduced"]) == {
        "A.twins", "A.counts", "P.envelope", "P.counts"}
    score.render(result, meta)
    strict = score.read(HERE.parent / "direct-support/strict.json")
    assert score.assess(c, [strict])["net"] == 45
    restore = {"id": "P.options", "case": "high rank", "why": "Stress-test the last use."}
    assert score.assess(c, [dict(name="Restore one case", baseline=c["baseline"],
                                restore=[restore], add={})])["net"] == 50
    print("Parent's six review charges applied: 45. Restoring P.options alone: 50.")


if __name__ == "__main__":
    main()
