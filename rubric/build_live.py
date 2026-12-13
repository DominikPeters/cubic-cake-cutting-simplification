"""Index the working candidate by surviving obligation, including additions."""

from build_index import NAMES, refs
from score import HERE, assess, load_inventory, read

PROPOSAL = HERE.parent / "proposals/direct-support"
OUTPUT = HERE.parent / "protocol/obligations.md"

# Assign each new obligation once, to its principal consumer.
ADDITIONS = {
    "schedule": "A.fixedratio A.twocalls B.big I.two P.all P.split",
    "model": "A.fit B.largePrice P.realize P.anchor P.net",
    "audit": "I.accuracy P.direct A.best P.repost P.omit",
    "progress": "P.sharedcount P.insert",
    "compile": "P.online P.ballot",
}


def render():
    _, inventory = load_inventory()
    change = read(PROPOSAL / "change.json")
    result = assess(change)
    groups = {area: [] for area in NAMES}
    for key, item in inventory.items():
        if key in result["retired"]:
            continue
        uses = result["surviving_uses"].get(key, item["cases"])
        groups[item["area"]].append((key, item, uses, " ".join(refs(item["sources"]))))
    extra = []
    for area, keys in ADDITIONS.items():
        for key in keys.split():
            item = change["add"][key]
            path = (PROPOSAL / item["ref"]).resolve().relative_to(HERE.parent)
            groups[area].append((key, item, item["cases"], f"[new](../{path})"))
            extra.append(key)
    assert sorted(extra) == result["introduced"]
    total = sum(map(len, groups.values()))
    assert total == sum(result["after"].values())

    lines = [
        "# What still costs a point?",
        "",
        f"The [working protocol](README.md) retains {total - len(extra)} original obligations "
        f"and adds {len(extra)}, for **{total}** under the [candidate ledger](../proposals/direct-support/change.json). "
        "The old descriptions and use names identify what is charged. Some implementations have changed. "
        "A source link on an original item identifies its baseline, and **new** links to a replacement argument.",
        "",
        "Each obligation appears once. Grouping the additions by principal consumer is editorial. "
        "Replacing an entire section may still require some of its obligations elsewhere.",
        "",
        "| Area | Retained | New | Total |",
        "|---|---:|---:|---:|",
    ]
    for area, rows in groups.items():
        n = len(ADDITIONS.get(area, "").split())
        name = NAMES[area]
        lines.append(f"| [{name}](#{name.lower().replace(' ', '-')}) | {len(rows)-n} | {n} | {len(rows)} |")
    for area, rows in groups.items():
        lines.extend(["", f"## {NAMES[area]}", "",
                      "| ID | Obligation | Surviving uses | Source |", "|---|---|---|---|"])
        for key, item, uses, source in rows:
            fields = [key, item["meaning"], " · ".join(uses), source]
            lines.append("| " + " | ".join(v.replace("|", "&#124;") for v in fields) + " |")
    lines.extend(["", "Regenerate from the repository root with `python3 rubric/build_live.py`.", ""])
    return "\n".join(lines)


if __name__ == "__main__":
    OUTPUT.write_text(render(), encoding="utf-8")
