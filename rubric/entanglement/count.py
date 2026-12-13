"""Tally the E1 worksheets. The mathematical judgments belong to their reviewers."""
import argparse
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXAMPLES = [HERE / name for name in (
    "original.md", "working.md", "loads.md", "certificates.md", "extra-log.md")]
QUESTIONS = {
    "Trial": ("T1", "T2", "T3", "T4", "T5"),
    "Division": ("D1", "D2", "D3", "D4"),
    "Global accounts": ("G1", "G2", "G3", "G4", "G5", "G6"),
}
MERGES = (("T2", "T3", "T4", "T5"), ("G1", "G4", "G5"))
IDS = {key for group in QUESTIONS.values() for key in group}


def read(path):
    """Read the four-column review table, requiring evidence even for a no."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or not lines[0].startswith("# ") or not lines[0][2:].strip():
        raise ValueError(f"{path}: missing protocol title")
    answers = {}
    for index, line in enumerate(lines, 1):
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells[:2] == ["ID", "Answer"] or all(cell.strip("-:") == "" for cell in cells):
            continue
        where = f"{path}:{index}"
        if len(cells) != 4:
            raise ValueError(f"{where}: expected four columns")
        key, answer, reason, source = cells
        if key not in IDS or key in answers:
            raise ValueError(f"{where}: unknown or duplicate ID {key}")
        if answer not in {"yes", "no", "?"} or not reason or not source:
            raise ValueError(f"{where}: {key} needs yes, no or ?, a reason and a source")
        answers[key] = answer
    missing = IDS.difference(answers)
    if missing:
        raise ValueError(f"{path}: missing {', '.join(sorted(missing))}")
    return lines[0][2:].strip(), answers


def profile(answers, coarse=False):
    """For each group count a definite yes once, otherwise allow a disputed yes."""
    merged = {key: group for group in MERGES for key in group} if coarse else {}
    result = []
    for keys in QUESTIONS.values():
        groups = {merged.get(key, (key,)) for key in keys}
        outcomes = [{answers[key] for key in group} for group in groups]
        low = sum("yes" in group for group in outcomes)
        high = sum(group != {"no"} for group in outcomes)
        result.append(str(low) if low == high else f"{low}–{high}")
    return tuple(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--coarse", action="store_true",
                        help="group T2–T5 together, and G1, G4 and G5 together")
    parser.add_argument("worksheets", type=Path, nargs="*", default=EXAMPLES)
    args = parser.parse_args()
    try:
        reviews = [read(path) for path in args.worksheets]
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print("| Protocol | " + " | ".join(QUESTIONS) + " |")
    print("|---|---:|---:|---:|")
    for name, answers in reviews:
        print("| " + " | ".join((name, *profile(answers, args.coarse))) + " |")


if __name__ == "__main__":
    main()
