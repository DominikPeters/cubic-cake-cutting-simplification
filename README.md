# cubic-cake-cutting-

Research on simplifying deterministic, exact, complete envy-free cake cutting in **worst-case O(n³) individual Robertson–Webb queries**. Keep every finite nonnegative nonatomic valuation and every legal cut reply in scope, including ties and plateaus.

## Start here

- [Three-page protocol guide](archive/protocol-guide.pdf) and [experimental manuscript](archive/simpler-cubic.pdf)
- [Simplicity rubric](rubric/README.md) and [all 228 obligations with source links](rubric/INDEX.md)
- [Current proposal and audit](proposals/next/README.md), [two-child handoff](proposals/next/handoff.md) and [optional market chain](proposals/next/division.md)
- [Earlier 35-point proposal](proposals/pass30/report.md) and [review of that estimate](proposals/pass30/README.md)

## Current research state

The **experimental manuscript** remains the mathematical baseline. The current candidate uses at most two children per layout, one comparison inequality for the returned graph, delayed placement with no provisional fees, and one pivot for signed exchanges. Its local proofs and tests are in [the research notes](proposals/next/README.md). Integration and a full mathematical review are outstanding.

The reconstructed **R1 rubric** tracks 228 items and 366 named uses. One remaining use keeps an item fully charged. Shortening the write-up earns zero.

| Dimension | Baseline | Earlier proposal after review | Current proposal | With market chain |
|---|---:|---:|---:|---:|
| Rules | 71 | 57 | 56 | 57 |
| Branches | 42 | 33 | 32 | 32 |
| Recursive roles | 5 | 5 | 5 | 5 |
| Handoffs | 29 | 27 | 26 | 26 |
| Proof arguments | 81 | 72 | 72 | 73 |
| Total | **228** | **194** | **191** | **193** |
| Points saved | — | **34** | **37** | **35** |

The goal is to save at least 30 points while preserving the exact guarantee. The [destination argument](proposals/next/audience.md) addresses both uses of the previously disputed representative rule. The current proposal saves **37 points (16.2%)** conditionally. Charging the same five supplementary duties as before gives **32**, up from 29. [Five more disputed charges](proposals/next/stress.json) give **27**. No score certifies correctness.

The [one-reserve alternative](proposals/next/division.md) replaces a binary recursion inside the market by a chain. Allocating unused options still requires the independent allocation contract elsewhere. The chain adds two duties on balance. The [connector construction](proposals/next/global.md) also shows why widening a representative class alone cannot justify dropping the movable case under the present local progress estimates.

**Next mathematical work.** Integrate the [current proposal](proposals/next/README.md) in a separate copy of the manuscript. Check the global choice of exponents, all recursive return paths and the individual endpoint charges including rejected work. The [handoff audit](proposals/next/handoff.md) covers a failed withdrawal after a measured second child.

## Reproduce the comparison

Use Python 3.10 or later with assertions enabled. No Python packages are required.

```sh
python3 rubric/score.py
python3 rubric/score.py proposals/pass30/change.json
python3 rubric/score.py proposals/pass30/change.json --overlay proposals/pass30/review.json
python3 proposals/next/compare.py
for check in proposals/next/check_*.py; do python3 "$check" || exit 1; done
python3 -m unittest discover -s tests -v
python3 checks/check_simplifications.py
```

The first three commands inspect R1 and the earlier proposal. The current comparison checks the declared changes and restores each retired use individually. The finite examples exercise specific local arguments. The final two commands run the baseline unit tests and the experimental revision checks. The original v1 scoring program and historical scripts were missing at reconstruction. Their results are recorded in the historical report.

## Source and provenance

The [upstream paper and Lean projects](https://github.com/YQL-Skorpion/cubic-EF-cake-cutting-slop/tree/7e35f195a8dedc1ef86242293a5941fb7af4c7f9) are by the contributors credited in the manuscript. This research copy uses commit `7e35f195a8dedc1ef86242293a5941fb7af4c7f9`. The experimental upper bound is an independent revision. Upstream formalizations do not verify this revision.

- [Editable manuscript](manuscript/main.tex) with the bibliography and all sections. From `manuscript/`, run `pdflatex main.tex`, `bibtex main` and `pdflatex main.tex` twice more with a full TeX installation. Use a separate working copy for experiments to preserve the R1 references.
- [Original revision patch](archive/simpler-cubic.patch) applies to the upstream commit. It uses the upstream directory names `latex/` and `research/`, corresponding here to `manuscript/` and `checks/`. The source consistency test checks all 13 patch entries.
- [Guide source](archive/guide.tex) and [earlier cutoff exploration](archive/alternative.md) are retained for context.

## Continuing this work

Give each new proposal its own folder under `proposals/`. Record its exact claim, replacement arguments, unresolved cases and a change file against a named baseline. Save counterexamples and the programs that reproduce checks. Keep the proof, the working score and any alternate counting conventions distinguishable. Update this page when the state of the project changes so the next session can resume from Git alone.
