# cubic-cake-cutting-

Research on simplifying deterministic, exact, complete envy-free cake cutting in **worst-case O(n³) individual Robertson–Webb queries**. Keep every finite nonnegative nonatomic valuation and every legal cut reply in scope, including ties and plateaus.

## Start here

- [Three-page protocol guide](archive/protocol-guide.pdf) and [experimental manuscript](archive/simpler-cubic.pdf)
- [Simplicity rubric](rubric/README.md) and [all 228 obligations with source links](rubric/INDEX.md)
- [Later simplification proposal](proposals/pass30/report.md) and [review of its 35-point estimate](proposals/pass30/README.md)

## Current research state

The **experimental manuscript** is the working mathematical baseline. The later proposal is a separate candidate. Its changes have not been integrated into the manuscript or formally verified.

The **R1 rubric** reconstructs the earlier accounting system. It tracks 228 items and 366 uses. One remaining use keeps an item fully charged. Shortening the write-up earns zero.

| Dimension | Baseline | Historical proposal | With one point withheld |
|---|---:|---:|---:|
| Rules | 71 | 56 | 57 |
| Branches | 42 | 33 | 33 |
| Recursive roles | 5 | 5 | 5 |
| Handoffs | 29 | 27 | 27 |
| Proof arguments | 81 | 72 | 72 |
| Total | **228** | **193** | **194** |

The target was to save 30 points. The historical estimate saves 35. The review withholds one point for a second use of the transfer representative. Five additional counting charges would bring the two readings to 30 and 29. All are conditional.

**Next mathematical question.** Can a neutral destination be chosen inside an inherited private class without the weighted representative rule, while still bounding readings for all ancestors? The [case review](proposals/pass30/README.md) gives the source locations and other open checks. Keep this issue separate from whether the compensation path itself has bounded degree.

## Reproduce the comparison

Use Python 3.10 or later with assertions enabled. No Python packages are required.

```sh
python3 rubric/score.py
python3 rubric/score.py proposals/pass30/change.json
python3 rubric/score.py proposals/pass30/change.json --overlay proposals/pass30/review.json
python3 -m unittest discover -s tests -v
python3 checks/check_simplifications.py
```

The first three commands inspect R1 and the declared changes. The unit tests check accounting and file consistency. The final script runs finite mathematical tests from the experimental revision. The later proposal's original scripts and the old v1 scoring program were missing at reconstruction. Their results are recorded in the historical report.

## Source and provenance

The [upstream paper and Lean projects](https://github.com/YQL-Skorpion/cubic-EF-cake-cutting-slop/tree/7e35f195a8dedc1ef86242293a5941fb7af4c7f9) are by the contributors credited in the manuscript. This research copy uses commit `7e35f195a8dedc1ef86242293a5941fb7af4c7f9`. The experimental upper bound is an independent revision. Upstream formalizations do not verify this revision.

- [Editable manuscript](manuscript/main.tex) with the bibliography and all sections. From `manuscript/`, run `pdflatex main.tex`, `bibtex main` and `pdflatex main.tex` twice more with a full TeX installation. Use a separate working copy for experiments to preserve the R1 references.
- [Original revision patch](archive/simpler-cubic.patch) applies to the upstream commit. It uses the upstream directory names `latex/` and `research/`, corresponding here to `manuscript/` and `checks/`. The source consistency test checks all 13 patch entries.
- [Guide source](archive/guide.tex) and [earlier cutoff exploration](archive/alternative.md) are retained for context.

## Continuing this work

Give each new proposal its own folder under `proposals/`. Record its exact claim, replacement arguments, unresolved cases and a change file against a named baseline. Save counterexamples and the programs that reproduce checks. Keep the proof, the working score and any alternate counting conventions distinguishable. Update this page when the state of the project changes so the next session can resume from Git alone.
