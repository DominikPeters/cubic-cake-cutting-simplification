# cubic-cake-cutting-

Research on simplifying deterministic, exact, complete envy-free cake cutting in **worst-case O(n³) individual Robertson–Webb queries**. Keep every finite nonnegative nonatomic valuation and every legal cut reply in scope, including ties and plateaus.

## Start here

- [Three-page protocol guide](archive/protocol-guide.pdf) and [experimental manuscript](archive/simpler-cubic.pdf)
- [Simplicity rubric](rubric/README.md) and [all 228 obligations with source links](rubric/INDEX.md)
- [Current proposal](proposals/compiler/README.md) with the [common reserve](proposals/compiler/common.md), [rounding theorem](proposals/compiler/rounding.md) and [high-rank exit](proposals/compiler/ballots.md)
- [Two-child trial](proposals/next/README.md), [handoff audit](proposals/next/handoff.md) and [optional market chain](proposals/next/division.md)
- [Earlier proposal](proposals/pass30/report.md) and [review of that estimate](proposals/pass30/README.md)

## Current research state

The **experimental manuscript** remains the mathematical baseline. The current research candidate combines the earlier two-child trial with a division procedure that keeps the same population through all retries. It returns a single actual division. A child no longer has to carry out a specially prescribed second split. A [single matching](proposals/compiler/entrances.md) now suffices for both the target and restoration. The new [cost proof](proposals/compiler/common.md#cost-and-termination) charges the entire attempt to the minority of the actual split and the comparisons closed. The [trial audits](proposals/compiler/README.md#corrections-to-the-trial-and-scope) include corrections to the order of choosing threshold bits and to tied reserve marks.

The reconstructed **R1 rubric** tracks 228 items and 366 named uses. One remaining use keeps an item fully charged. Shortening the write-up earns zero.

| Dimension | Baseline | Earlier proposal after review | Two-child trial | With new compiler |
|---|---:|---:|---:|---:|
| Rules | 71 | 57 | 56 | 54 |
| Branches | 42 | 33 | 32 | 32 |
| Recursive roles | 5 | 5 | 5 | 4 |
| Handoffs | 29 | 27 | 26 | 26 |
| Proof arguments | 81 | 72 | 72 | 72 |
| Total | **228** | **194** | **191** | **188** |
| Points saved | — | **34** | **37** | **40** |

The working saving is **40 points (17.5%)**, pending integration and review. Counting up to fifteen disputed costs in [successive groups of five](proposals/compiler/README.md#score-and-sensitivity) gives 35, 30, then 25. The target is at least 30. The independent market chain is excluded. No score certifies correctness.

**Next mathematical work.** Integrate the modified trial and compiler in a separate manuscript. Check that every true path supplies the account and readings used in the common contract, the precision of all nested returns and the full individual query bound, including discarded attempts. Preserve all six review areas in [the rubric](rubric/README.md). The [stronger rounding problem](proposals/compiler/rounding.md#a-sharp-bound-for-rounding-at-low-linear-rank) has its own matching bounds in the stated low-rank regime. Its lower bound does not apply to an arbitrary envy-free protocol.

## Reproduce the comparison

Use Python 3.10 or later with assertions enabled. No Python packages are required. The independent checks use Node.js 18 or later.

```sh
python3 rubric/score.py
python3 rubric/score.py proposals/pass30/change.json
python3 rubric/score.py proposals/pass30/change.json --overlay proposals/pass30/review.json
python3 proposals/next/compare.py
for check in proposals/next/check_*.py; do python3 "$check" || exit 1; done
python3 rubric/score.py proposals/compiler/change.json --require-coverage
node proposals/compiler/check_score.mjs
node proposals/compiler/check_compiler.mjs
node proposals/compiler/check_entrances.mjs
python3 proposals/compiler/check_precision.py
python3 -m unittest discover -s tests -v
python3 checks/check_simplifications.py
```

See the [new test scope](proposals/compiler/README.md#reproduce-from-the-repository-root) and [v1 comparison](proposals/compiler/rubrics.md) before interpreting the numbers. The final two commands cover the original experimental revision.

## Source and provenance

The [upstream paper and Lean projects](https://github.com/YQL-Skorpion/cubic-EF-cake-cutting-slop/tree/7e35f195a8dedc1ef86242293a5941fb7af4c7f9) are by the contributors credited in the manuscript. This research copy uses commit `7e35f195a8dedc1ef86242293a5941fb7af4c7f9`. The experimental upper bound is an independent revision. Upstream formalizations do not verify this revision.

- [Editable manuscript](manuscript/main.tex) with the bibliography and all sections. From `manuscript/`, run `pdflatex main.tex`, `bibtex main` and `pdflatex main.tex` twice more with a full TeX installation. Use a separate working copy for experiments to preserve the R1 references.
- [Original revision patch](archive/simpler-cubic.patch) applies to the upstream commit. It uses the upstream directory names `latex/` and `research/`, corresponding here to `manuscript/` and `checks/`. The source consistency test checks all 13 patch entries.
- [Guide source](archive/guide.tex) and [earlier cutoff exploration](archive/alternative.md) are retained for context.

## Continuing this work

Give each new proposal its own folder under `proposals/`. Record its exact claim, replacement arguments, unresolved cases and a change file against a named baseline. Save counterexamples and the programs that reproduce checks. Keep the proof, the working score and any alternate counting conventions distinguishable. Update this page when the state of the project changes so the next session can resume from Git alone.
