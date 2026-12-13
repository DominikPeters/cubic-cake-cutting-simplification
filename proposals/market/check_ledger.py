"""Score both sorted-stack alternatives against the graph load proposal."""

import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from proposals.loads import check_ledger as loads
from rubric import score


def change(delayed):
    plan = loads.change()
    for item in [*plan["add"].values(), *plan["edits"]]:
        if not item["ref"].startswith("../"):
            item["ref"] = "../loads/" + item["ref"]
    plan["name"] = "Graph loads and sorted stacks " + (
        "with a delayed remainder" if delayed else "with two recursive calls")
    ref = "README.md" if delayed else "accounting.md#sorting-alone"
    for key, case in (
        ("A.reserveGrid", "order cells by aggregate value per price"),
        ("P.reserveGrid", "sum the deterministic bounds on stack suffixes"),
        ("A.spend", "one joint search over feasible prefixes"),
        ("A.correct", "transfer the feasible credits to the physical table"),
        ("P.correct", "sum reciprocal objective losses in the reserve units"),
    ):
        plan["extend"].setdefault(key, []).append(case)
    plan["claim"].append("B.spend")
    plan["edits"].append(dict(
        remove={"B.spend": ["market grants"]},
        by=["A.spend", "A.correct", "P.correct", "A.moment", "P.moment"],
        why="Use the same feasible prefix test for every buyer. Extreme ratios still enter its proof.",
        ref=ref))
    if delayed:
        for name, meaning in [
            ("A.delay", "Add the preceding remainder to the new grid before choosing grants."),
            ("I.pending", "The pending piece must be recorded, disjoint and excluded from the current grid."),
            ("P.pending", "Halve aggregate active mass plus twice the pending mass and bound terminal error."),
        ]:
            plan["add"][name] = dict(meaning=meaning, cases=["market continuation"], ref=ref)
        plan["claim"].append("P.binary")
        plan["edits"].append(dict(
            remove={"P.binary": ["market accuracy"]},
            by=["A.delay", "I.pending", "P.pending", "I.grid", "P.reserveGrid"],
            why="There is a single grid successor. Pay the pending piece once in the new potential.",
            ref=ref))
    else:
        plan["extend"].setdefault("P.binary", []).append("sum the original normalized values across leaves")
    return plan


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", choices=("loop", "binary"))
    args = parser.parse_args()
    if args.json:
        print(json.dumps(change(args.json == "loop"), ensure_ascii=False, indent=2))
        return
    parent = score.assess(loads.change())
    assert parent["net"] == 53
    for delayed in (True, False):
        plan = change(delayed)
        for item in [*plan["add"].values(), *plan["edits"]]:
            assert (HERE / item["ref"].split("#")[0]).is_file(), item["ref"]
        result = score.assess(plan)
        assert list(result["after"].values()) == (
            [51, 26, 4, 25, 70] if delayed else [50, 26, 4, 24, 70])
        removed = {"B.spend", "P.binary"} if delayed else {"B.spend"}
        assert set(result["retired"]) == set(parent["retired"]) | removed
        assert not result["withheld"]
        disputed = dict(name="Keep the implicit split decision", baseline=plan["baseline"],
                        restore=[dict(id="B.spend", case="market grants",
                                      why="A fractional endpoint needs a cut.")], add={})
        strict = score.assess(plan, [disputed])
        assert strict["net"] == result["net"] - 1
        print(f"{plan['name']}: {228-result['net']} points, "
              f"{228-strict['net']} if the branch remains.")


if __name__ == "__main__":
    main()
