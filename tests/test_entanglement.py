"""Check the published E1 profiles and the interpretation of disputed rows."""
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "rubric"))
from entanglement import count


class TestEntanglement(unittest.TestCase):
    def test_examples_match_rubric(self):
        guide = (count.HERE / "README.md").read_text(encoding="utf-8")
        for key in count.IDS:
            self.assertEqual(guide.count(f"| {key} |"), 1)
        expected = [
            (("5", "4", "6"), ("2", "4", "4")),
            (("3", "3", "6"), ("2", "3", "4")),
            (("3", "2", "4"), ("2", "2", "4")),
            (("3", "2", "2"), ("2", "2", "2")),
            (("1", "2", "2"), ("1", "2", "2")),
        ]
        for path, (fine, coarse) in zip(count.EXAMPLES, expected, strict=True):
            name, answers = count.read(path)
            self.assertEqual(count.profile(answers), fine)
            self.assertEqual(count.profile(answers, coarse=True), coarse)
            row = next(line for line in guide.splitlines()
                       if line.startswith(f"| [{name}]({path.name}) |"))
            self.assertTrue(row.endswith("| " + " | ".join(fine) + " |"))

    def test_different_division_dependencies(self):
        _, working = count.read(count.HERE / "working.md")
        _, extra = count.read(count.HERE / "extra-log.md")
        added = {key for key in count.IDS if extra[key] == "yes" and working[key] == "no"}
        self.assertEqual(added, {"D3"})

    def test_load_proposal(self):
        _, working = count.read(count.HERE / "working.md")
        _, loads = count.read(count.HERE / "loads.md")
        changed = {key for key in count.IDS if working[key] != loads[key]}
        self.assertEqual(changed, {"D4", "G1", "G5"})
        self.assertEqual(count.profile(dict(loads, G1="?")), ("3", "2", "4–5"))

    def test_marked_certificates(self):
        _, loads = count.read(count.HERE / "loads.md")
        _, marked = count.read(count.HERE / "certificates.md")
        self.assertEqual({key for key in count.IDS if loads[key] != marked[key]}, {"G2", "G4"})
        self.assertEqual(count.profile(dict(marked, G2="?", G4="?")), ("3", "2", "2–4"))

    def test_disputes_merged_by_logical_or(self):
        answers = dict.fromkeys(count.IDS, "no")
        answers.update(T2="?", T3="?", D2="?", G1="?", G4="yes")
        self.assertEqual(count.profile(answers), ("0–2", "0–1", "1–2"))
        self.assertEqual(count.profile(answers, coarse=True), ("0–1", "0–1", "1"))

    def test_invalid_review(self):
        original = count.EXAMPLES[1].read_text(encoding="utf-8")
        line = next(row for row in original.splitlines() if row.startswith("| T5 |"))
        with TemporaryDirectory() as directory:
            path = Path(directory) / "review.md"
            for changed in ("", line + "\n" + line, line.replace("T5", "T6"),
                            line.replace(" no ", " maybe "), "| T5 | no | reason |   |",
                            "| T5 | no |  | source |"):
                with self.subTest(changed=changed):
                    path.write_text(original.replace(line, changed), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        count.read(path)
