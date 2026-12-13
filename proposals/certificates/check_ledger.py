"""Rebuild the marked certificate ledger relative to the frozen R1 inventory."""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from proposals.loads import check_ledger as loads
from rubric import score


def change():
    plan = loads.change()
    plan["name"] = "A single count of marked certificates"
    for item in [*plan["add"].values(), *plan["edits"]]:
        if not item["ref"].startswith("../"):
            item["ref"] = "../loads/" + item["ref"]

    plan["add"]["A.best"].update(
        meaning="Prefer a split, then minimize the surviving count across all scales.",
        ref="README.md#protocol-change")
    del plan["add"]["P.load"]
    plan["add"].update({
        "A.forest": dict(
            meaning="Enumerate heavy forests inside each sparse certificate.",
            cases=["dense signed exchange", "pendant placement", "all count comparisons"],
            ref="README.md#what-is-counted"),
        "A.sample": dict(
            meaning="Weight certificates by samples outside the unmarked part.",
            cases=["label slots", "reader slots", "common slots"],
            ref="README.md#what-is-counted"),
        "P.extend": dict(
            meaning="Extend a deficient forest and bound preimages without losing samples.",
            cases=["dense signed exchange", "pendant placement"],
            ref="README.md#a-retained-forest-connects-the-old-heavy-edges"),
        "P.sample": dict(
            meaning="Bound the increase in available samples on restoring a comparison.",
            cases=["ordinary losses", "public label", "public reader"],
            ref="README.md#restoring-an-edge-always-adds-choices"),
        "P.bridge": dict(
            meaning="Pad through uncovered graphs and absorb lost charges in the split allowance.",
            cases=["initial stretch", "child restriction", "end of band"],
            ref="README.md#through-divisions-without-coverage"),
    })
    for edit in plan["edits"]:
        if "P.load" in edit["by"]:
            edit["by"].remove("P.load")
            edit["by"].extend(["A.sample", "P.sample", "P.bridge"])
            edit["why"] = "Use insertion into the certificate slots. Retain the sparse panel cap."
            edit["ref"] = "README.md#restoring-an-edge-always-adds-choices"

    old = ("A.rank", "B.rank", "P.rank")
    plan["claim"].extend(old)
    plan["edits"].append(dict(
        remove={name: ["dense signed exchange", "pendant placement"] for name in old},
        by=["A.cert", "A.forest", "A.sample", "A.best", "P.extend", "P.sharedcount",
            "I.certificate", "P.certificate", "P.bridge"],
        why="Retained weight supplies heavy paths for both uses. No independent rank test remains.",
        ref="README.md#why-the-selected-graph-pays-for-the-trial"))
    for key, case in (("A.cert", "all scale product"),
                      ("I.certificate", "restriction with departed matching"),
                      ("P.certificate", "marked child extension"),
                      ("P.phases", "padded count along the band")):
        plan["extend"].setdefault(key, []).append(case)
    return plan


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit the complete change ledger")
    args = parser.parse_args()
    plan = change()
    for row in [*plan["edits"], *plan["add"].values()]:
        assert (HERE / row["ref"].split("#")[0]).is_file(), row["ref"]
    before = score.assess(loads.change())
    after = score.assess(plan)
    assert not after["withheld"] and after["after"] == dict(A=51, B=26, R=4, I=24, P=71)
    assert set(after["retired"]) == set(before["retired"]) | {"A.rank", "B.rank", "P.rank"}
    assert set(before["introduced"]) - set(after["introduced"]) == {"P.load"}
    assert set(after["introduced"]) - set(before["introduced"]) == {
        "A.forest", "A.sample", "P.extend", "P.sample", "P.bridge"}
    strict = score.read(loads.PARENT / "strict.json")
    extra = score.read(loads.HERE / "sensitivity.json")
    assert [score.assess(plan, layers)["net"] for layers in
            [[], [extra], [strict], [strict, extra]]] == [52, 50, 46, 44]
    if args.json:
        print(json.dumps(plan, indent=2, ensure_ascii=False))
    else:
        score.render(after, score.load_inventory()[0])


if __name__ == "__main__":
    main()
