#!/usr/bin/env python3
"""Run separate R1 comparisons against the conditional 53 and 51 ledgers."""
import argparse
import importlib.util
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "rubric"))
import score


def build(route):
    if route == "market":
        plan = score.read(HERE.parent / "direct-support/change.json")
        for obj in [*plan["edits"], *plan["add"].values()]:
            if not obj["ref"].startswith("../"):
                obj["ref"] = "../direct-support/"+obj["ref"]
        plan["name"] = "Direct support with one market feasibility test"
    else:
        spec = importlib.util.spec_from_file_location("two_copy", HERE.parent / "unify/compare.py")
        two_copy = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(two_copy)
        plan = two_copy.experiment()
        plan["name"] = "Common size choice with " + ("four payments" if route == "four" else "six payments")
        for obj in [*plan["edits"], *plan["add"].values()]:
            if obj["ref"] == "split.md":
                obj["ref"] = "sizes.md"
        for e in plan["edits"]:
            e["by"] = [k.replace(".counts", ".sizes") for k in e["by"]]
            if "P.floor" in e["remove"]:
                e["why"] = "Sum one sign copy's comparisons over the 2p temporary labels on the entire grant stock."
        for ax in ("A", "P"):
            del plan["add"][ax+".counts"]
        for name, meaning, cases in [
            ("A.twins", "Both sign copies inspect every temporary label. Each physical bonus layer uses the original buyers.", ["ordinary overrun", "physical high rank"]),
            ("P.envelope", "Use the other copy's label and then the rival's sign to transfer preferences to all awards.", ["ordinary assignment", "physical high rank"]),
            ("A.sizes", "Count possible near ties before selecting a payment size and updating scores.", ["price credits", "whole awards"]),
            ("P.sizes", "Disjoint intervals reduce the number of possible ties. Bound later payments and the final gap.", ["price credits", "whole awards"]),
            ("A.repeat", "For extra precision repeat a fixed-exponent allocator with a preselected small reserve.", ["high rank"]),
            ("P.repeat", "Verify the next entrance and linear dependence on precision including each complete call.", ["high rank"])
        ]:
            plan["add"][name] = dict(meaning=meaning, cases=cases, ref="sizes.md")
        plan["extend"]["I.floor"] = ["sum sign comparisons on the complete grant stock",
                                     "sum comparisons to bound an individual credit"]
        plan["extend"]["P.merge"] = ["compose bonus errors with the true allocation",
                                     "sum complete comparisons on physical stocks"]
        plan["extend"]["P.menu"] = ["restore supports on the common reserve",
                                    "accumulate the selected price credits"]
    if route != "six":
        plan["edits"].append(dict(
            remove={"B.spend": ["market grants"]},
            by=["A.spend", "A.correct", "P.correct", "P.reserveGrid",
                "P.price", "A.moment", "P.moment"],
            why="Search prefixes and support credits jointly by a single test. No answer to a utility ratio test selects a different physical rule. Both regimes remain in the proof of feasibility.",
            ref="market.md"))
        plan["claim"].append("B.spend")
        plan["extend"]["A.spend"] = ["one linear feasibility test for all prefixes"]
        plan["extend"]["A.correct"] = ["transfer feasible table credits to actual support"]
        plan["extend"]["P.correct"] = ["reciprocal penalty and total deficit at the reserve"]
    return plan


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", choices=("market", "four", "six"))
    opt = parser.parse_args()
    if opt.json:
        print(json.dumps(build(opt.json), indent=2, ensure_ascii=False))
        return
    meta, _ = score.load_inventory()
    parent = score.read(HERE.parent / "direct-support/change.json")
    strict = score.read(HERE.parent / "direct-support/strict.json")
    assert score.assess(parent)["net"] == 53
    for route, expected in [("market",54), ("four",50), ("six",49)]:
        plan = build(route)
        r = score.assess(plan)
        assert r["net"] == expected and not r["withheld"]
        assert score.assess(plan, [strict])["net"] == expected-6
        print()
        score.render(r, meta)
        disputed = {"market": ["B.spend"], "four": ["B.spend", "P.options"],
                    "six": ["P.options"]}[route]
        for tag in disputed:
            original = next(e["remove"][tag] for e in plan["edits"] if tag in e["remove"])
            for case in original:
                overlay = dict(name="Restore a last use",baseline=plan["baseline"],add={},
                               restore=[dict(id=tag, case=case, why="Stress the last-use rule.")])
                stress = score.assess(plan, [overlay])
                assert stress["net"] == expected-1 and stress["withheld"] == [tag]
                print("Restoring", tag, "alone gives", stress["net"])


if __name__ == "__main__":
    main()
