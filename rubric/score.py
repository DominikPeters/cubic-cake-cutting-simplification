#!/usr/bin/env python3
"""Audit structural changes to a frozen cubic cake-cutting protocol. Python 3.10+."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SECTIONS = HERE.parent / "manuscript" / "sections"
AXES = "ABRIP"
GATES = ("domain", "allocation", "queries", "precision", "progress", "coverage")


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def nonempty(text):
    return isinstance(text, str) and bool(text.strip()) and text == text.strip()


def fields(d, keys, label):
    check(isinstance(d, dict) and set(d) == set(keys.split()), f"{label} needs exactly {keys}")


def labels(xs, label, *, allow_empty=False):
    check(isinstance(xs, list) and (allow_empty or xs) and all(nonempty(i) for i in xs),
          f"Invalid list for {label}")
    check(len(set(xs)) == len(xs), f"Duplicate value in {label}")
    return set(xs)


def identifier(key):
    return isinstance(key, str) and re.fullmatch(r"[ABRIP]\.[a-zA-Z][a-zA-Z0-9_]*", key)


def no_duplicates(pairs):
    result = {}
    for k, v in pairs:
        check(k not in result, f"Repeated JSON key {k}")
        result[k] = v
    return result


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=no_duplicates)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tally(keys):
    by_axis = Counter(k[0] for k in keys)
    return {a: by_axis[a] for a in AXES}


def load_inventory():
    meta = read(HERE / "baseline.json")
    path = HERE / "inventory.csv"
    check(sha(path) == meta["inventory_sha256"], "Inventory changed. Compare with the pinned R1 commit.")
    sources = {}
    for stem, digest in meta["source_sha256"].items():
        source = SECTIONS / (stem + ".tex")
        check(sha(source) == digest, f"Baseline source changed: {source.name}. Check the references.")
        sources[stem] = len(source.read_text(encoding="utf-8").splitlines())
    table = {}
    with path.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            fields(row, "id area meaning cases sources id_origin", "inventory row")
            key = row["id"]
            check(identifier(key) and key not in table, f"Bad or duplicate ID {key}")
            check(all(nonempty(v) for v in row.values()), f"Missing field for {key}")
            check(row["id_origin"] in {"inferred", "proposal", "excerpt"}, f"Unknown ID origin for {key}")
            for ref in row["sources"].split():
                m = re.fullmatch(r"(\w+):(\d+)(?:-(\d+))?", ref)
                check(m is not None, f"Bad reference {ref}")
                name, first, last = m.groups()
                check(1 <= int(first) <= int(last or first) <= sources.get(name, 0),
                      f"Out-of-bounds reference {ref}")
            row["cases"] = row["cases"].split("|")
            labels(row["cases"], key)
            table[key] = row
    check(tally(table) == meta["totals"] and set(meta["axes"]) == set(AXES), "Baseline counts changed")
    check(sum(len(x["cases"]) for x in table.values()) == meta["cases"], "Baseline cases changed")
    return meta, table


def template(meta):
    return dict(name="New proposal", baseline=meta["inventory_sha256"], add={}, extend={},
                edits=[], claim=[], evidence={})


def assess(change, overlays=()):
    """Use set subtraction on individual uses. No formula can certify a proof."""
    meta, table = load_inventory()
    fields(change, "name baseline add extend edits claim evidence", "change")
    check(nonempty(change["name"]), "Missing proposal name")
    check(change["baseline"] == meta["inventory_sha256"], "Change targets a different inventory")
    check(isinstance(change["extend"], dict), "extend must be an object")
    remaining = {k: set(x["cases"]) for k, x in table.items()}
    new = {}
    names = [change["name"]]

    def additions(items):
        check(isinstance(items, dict), "add must be an object")
        for key, row in items.items():
            check(identifier(key) and key not in table and key not in new, f"Bad or reused ID {key}")
            fields(row, "meaning cases ref", key)
            check(nonempty(row["ref"]) and nonempty(row["meaning"]), f"Missing explanation for {key}")
            labels(row["cases"], key)
            new[key] = row

    additions(change["add"])
    for k, cs in change["extend"].items():
        check(k in table, f"Cannot extend {k}")
        extra = labels(cs, k)
        check(extra.isdisjoint(remaining[k]), f"Repeated use of {k}")
        remaining[k] |= extra

    check(isinstance(change["edits"], list), "edits must be a list")
    touched = set()
    for edit in change["edits"]:
        fields(edit, "remove by why ref", "edit")
        check(nonempty(edit["why"]) and nonempty(edit["ref"]), "Each edit needs a reason and a reference")
        check(isinstance(edit["remove"], dict) and edit["remove"], "An edit must identify affected uses")
        labels(edit["by"], "replacement obligations")
        for k, cases in edit["remove"].items():
            check(k in table, f"Unknown baseline item {k}")
            drop = labels(cases, k)
            check(drop <= set(table[k]["cases"]), f"Unknown original use of {k}")
            check(drop <= remaining[k], f"Use of {k} removed twice")
            touched.add(k)
            remaining[k] -= drop

    raw = {k for k in touched if not remaining[k]}
    claims = labels(change["claim"], "claimed retirements", allow_empty=True)
    check(claims <= touched, "Claim without a change")
    check(raw <= claims, f"Unacknowledged retirement {sorted(raw-claims)}")
    for edit in change["edits"]:
        for k in edit["by"]:
            check(k in new or (k in table and k not in raw),
                  f"Replacement {k} must be new or still in use")

    held = []
    for layer in overlays:
        fields(layer, "name baseline restore add", "overlay")
        check(nonempty(layer["name"]) and layer["name"] not in names, "Missing or duplicate overlay name")
        check(layer["baseline"] == change["baseline"], "Overlay targets a different inventory")
        check(isinstance(layer["restore"], list), "restore must be a list")
        names.append(layer["name"])
        additions(layer["add"])
        for rec in layer["restore"]:
            fields(rec, "id case why", "restored use")
            k, case = rec["id"], rec["case"]
            check(nonempty(k) and k in touched and nonempty(case) and case in table[k]["cases"]
                  and case not in remaining[k] and nonempty(rec["why"]), f"Cannot restore {k} / {case}")
            remaining[k].add(case)
            held.append(rec)

    retired = {k for k in touched if not remaining[k]}
    unearned = claims - retired
    before, gone, extra = map(tally, (table, retired, new))
    saved = {a: gone[a] - extra[a] for a in AXES}
    after = {a: before[a] - saved[a] for a in AXES}
    relation = "unchanged"
    if max(saved.values()) > 0:
        relation = "Pareto improvement" if min(saved.values()) >= 0 else "trade-off"
    elif min(saved.values()) < 0:
        relation = "regression"
    evidence = change["evidence"]
    check(isinstance(evidence, dict) and set(evidence) <= set(GATES)
          and all(nonempty(t) for t in evidence.values()), "Unknown or empty review citation")
    missing = [g for g in GATES if g not in evidence]
    status = "conditional"
    if unearned:
        status = "retirements withheld"
    elif not missing and len(names) == 1:
        status = "review citations supplied"
    return dict(name=names, version=meta["version"], baseline=change["baseline"],
                before=before, removed=gone, added=extra, after=after, saved=saved,
                net=sum(saved.values()), retired=sorted(retired), introduced=sorted(new),
                surviving_uses={k: sorted(remaining[k]) for k in sorted(touched) if remaining[k]},
                withheld=sorted(unearned), restored=held, relation=relation, status=status,
                missing_reviews=missing, target_met_in_count=sum(saved.values()) >= 30,
                automatic_approval=False)


def render(r, meta):
    print(" / ".join(r["name"]))
    print(f'{r["status"]} | {r["relation"]} | positive numbers mean fewer obligations')
    keys = ("before", "removed", "added", "after", "saved")
    print(f'{"Dimension":18}' + "".join(f'{s:>9}' for s in keys))
    for key in AXES:
        print(f'{meta["axes"][key]:18}' + "".join(f'{r[s][key]:9}' for s in keys))
    print(f'{"Total":18}' + "".join(f'{sum(r[s].values()):9}' for s in keys))
    for item in r["withheld"]:
        print(f'No credit for {item} | still used by {", ".join(r["surviving_uses"][item])}')
    if r["missing_reviews"]:
        print("Open review areas | " + ", ".join(r["missing_reviews"]))
    print("Counts check the declared edits only. Mathematical review is separate.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("change", nargs="?", type=Path, help="JSON changes against R1")
    parser.add_argument("--overlay", action="append", type=Path, default=[], help="Add charges or restore uses")
    parser.add_argument("--json", action="store_true", help="Show item IDs and remaining uses")
    parser.add_argument("--template", action="store_true", help="Print a blank change file")
    parser.add_argument("--require-coverage", action="store_true", help="Exit 1 for a premature retirement claim")
    args = parser.parse_args()
    try:
        meta, table = load_inventory()
        if args.template:
            check(not args.change and not args.overlay, "Use --template alone")
            print(json.dumps(template(meta), indent=2))
        elif not args.change:
            check(not args.overlay, "An overlay needs a change")
            if args.json:
                print(json.dumps(dict(baseline=meta, items=list(table.values())), ensure_ascii=False, indent=2))
            else:
                print(f'{meta["version"]} | {len(table)} items | {meta["cases"]} uses')
                for k in AXES:
                    print(f'{meta["axes"][k]:18} {meta["totals"][k]:3}')
        else:
            result = assess(read(args.change), [read(path) for path in args.overlay])
            if args.json:
                print(json.dumps(result, indent=2, ensure_ascii=False))
            else:
                render(result, meta)
            if args.require_coverage and result["withheld"]:
                return 1
    except (OSError, ValueError, TypeError, KeyError) as err:
        print(f"Invalid comparison: {err}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
