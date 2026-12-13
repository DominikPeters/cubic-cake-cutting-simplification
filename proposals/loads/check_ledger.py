"""Apply the load proposal to the complete direct-support inventory in memory."""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from rubric import score

PARENT = HERE.parent / "direct-support"


def change():
    plan = score.read(PARENT / "change.json")
    plan["name"] = "Direct support with graph loads and local size bands"
    for item in [*plan["add"].values(), *plan["edits"]]:
        if not item["ref"].startswith("../"):
            item["ref"] = "../direct-support/" + item["ref"]
    plan["add"]["A.fixedratio"].update(
        meaning="Use a dyadic local size, fixed degree ratio and double logarithmic depth.",
        cases=["scale choice", "square root cap on comparison pairs"], ref="README.md#three-edits")
    plan["add"]["A.best"].update(
        meaning="Prefer a split, then maximize the local score with one edge-count term.",
        ref="README.md#three-edits")
    plan["add"]["P.load"] = dict(
        meaning="Bound the drop of maximum concave load by reinserting deleted edges.",
        cases=["shared pool", "public label", "saturated reader", "division surcharge"],
        ref="README.md#one-account-for-all-deletions")
    for edit in plan["edits"]:
        if "P.public" in edit["by"]:
            # No union over exposed sets is needed for a single local audience.
            edit["by"].remove("P.public")
            edit["by"].append("P.launch")
    plan["claim"].append("P.public")
    plan["edits"].append(dict(
        remove={"P.public": ["direct charges", "enclosed charges"],
                "P.last": ["genuine terminal placements"]},
        by=["A.fixedratio", "A.best", "P.load", "P.launch", "P.last", "P.bulk", "P.classes"],
        why="Pay all deletions by one load difference. Shrink sparse stocks. Keep terminal exchanges.",
        ref="README.md#cost-of-an-entire-trial"))
    for key, case in (("P.launch", "sparse terminal audiences"),
                      ("P.bulk", "square root deletion term"),
                      ("P.last", "terminal placement with a capped stock"),
                      ("P.phases", "dyadic size bands")):
        plan["extend"].setdefault(key, []).append(case)
    return plan


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit the complete change ledger")
    args = parser.parse_args()
    plan = change()
    for row in [*plan["edits"], *plan["add"].values()]:
        assert (HERE / row["ref"].split("#")[0]).is_file(), row["ref"]
    before = score.assess(score.read(PARENT / "change.json"))
    after = score.assess(plan)
    assert before["after"] == after["after"] and not after["withheld"]
    assert set(after["retired"]) == set(before["retired"]) | {"P.public"}
    assert set(after["introduced"]) == set(before["introduced"]) | {"P.load"}
    strict = score.read(PARENT / "strict.json")
    extra = score.read(HERE / "sensitivity.json")
    assert [score.assess(plan, layers)["net"] for layers in
            [[], [extra], [strict], [strict, extra]]] == [53, 51, 47, 45]
    if args.json:
        print(json.dumps(plan, indent=2, ensure_ascii=False))
    else:
        score.render(after, score.load_inventory()[0])


if __name__ == "__main__":
    main()
