# The 30-point simplification pass

[Historical report](report.md) · [Original change identifiers](historical-changes.csv) · [Reconstructed comparison](change.json) · [R1 rubric](../../rubric/README.md)

The manuscript in this repository predates the proposal. The report was written when that manuscript was unavailable for reconciliation. The historical list of changed IDs survives. The JSON expands that list into a new mapping of cases, replacement obligations and charges against R1.

## Reproducing and challenging the estimate

| Assumptions | Retired | Added | After | Saved | Reaches 30 in the count |
|---|---:|---:|---:|---:|---|
| Historical proposal | 53 | 18 | 193 | 35 | Yes |
| Withhold the neutral-destination use | 52 | 18 | 194 | 34 | Yes |
| Five stricter counting charges alone | 53 | 23 | 198 | 30 | Yes |
| Both adjustments | 52 | 23 | 199 | 29 | No |

All four are **conditional comparisons**. The reconstructed count reproduces the historical claim by design. The other rows test what happens if particular assumptions change. None is a proof of the new protocol. The proposal preserves all five recursive roles.

```sh
p=proposals/pass30
python3 rubric/score.py "$p/change.json"
python3 rubric/score.py "$p/change.json" --overlay "$p/review.json"
python3 rubric/score.py "$p/change.json" --overlay "$p/strict.json"
python3 rubric/score.py "$p/change.json" --overlay "$p/review.json" --overlay "$p/strict.json"
```

The [review overlay](review.json) changes coverage. The [strict overlay](strict.json) changes granularity. They answer different questions. Count them together only if selecting the path and selecting a neutral destination are considered independent duties.

## One additional use found in the recovered manuscript

For `A.deputy`, [the manuscript](../../manuscript/sections/app6.tex#L1100-L1110) minimizes the sum of the representative label's degree fractions over live graphs. A path gives each label at most two incident transfers, which addresses the transfer tree. But the same objective is explicitly used to choose a **neutral destination inside an inherited private class**. The [cost argument](../../manuscript/sections/app6.tex#L1136-L1141) applies the averaging estimate there too.

The [archived path paragraph](report.md#L116) covers the degree of the transfer path. The separate question is whether assigning the common destination can expose too many individual readings in an enclosing call. The review overlay keeps this use alive. The evidence leaves a proof obligation open. It supplies no counterexample to the path.

A way to discharge it would be to choose any preceding-private label that retains a reader. Show that the destination needs only one current measure, that its ordinary grants disappear into a private quota before an ancestor reads them separately, and that all remaining exceptional readings already fit the public budget. Check backup pieces and whole-host movements explicitly. Compare [the destination rule](../../manuscript/sections/app6.tex#L418-L436), [pooling](../../manuscript/sections/app6.tex#L1095-L1098) and [the descendant cost](../../manuscript/sections/app6.tex#L1143-L1166). Until this is reconciled, a single omitted use could move the result by one point.

## Other review targets

| Area | Evidence already in the experimental draft | Open issue for the candidate |
|---|---|---|
| Scheduling | [Whole-class merging and individual heavy degree](../../manuscript/sections/app2.tex#L272-L304), [ordinary stopping conditions](../../manuscript/sections/app4.tex#L70-L83) | Check the two-child induction for all types of local replacement and every failed or abandoned trial. |
| Verification | [The actual assignment is retained](../../manuscript/sections/app6.tex#L490-L493), [guards follow retired rivals](../../manuscript/sections/app6.tex#L397-L410) | Show the simultaneous guard survives private recutting and both calibration layouts with the new aggregate tolerance. |
| Prices | [The private-price alternative](../../manuscript/sections/app1.tex#L215-L251) | Verify that the new optimization, the cap and the timing of physical marks fit the actual entrance and failure accounts. |
| Placement | [Common mate at enclosed launches](../../manuscript/sections/app2.tex#L59-L63), [terminal placement](../../manuscript/sections/app6.tex#L1006-L1024) | Verify the posted choices for enclosed and genuine comparable stock. Confirm every compared table uses recorded readings. |
| Division | [Exceptional rates](../../manuscript/sections/app3.tex#L371-L397), [two market children](../../manuscript/sections/app5.tex#L478-L523) | Bound batch work on every failed refinement. The market recursion still has two separate proof obligations. |
| Small populations | [Base cases](../../manuscript/sections/app3.tex#L15-L30), [singleton child](../../manuscript/sections/app4.tex#L277), [physical singleton](../../manuscript/sections/app5.tex#L43), [finite base](../../manuscript/sections/app6.tex#L1193-L1204) | The new terminal rule must cover all entry sites, including solver leaves. Keep null and prescribed-division precedence. |

**Examples of zero credit.** The fee cap, shortfall budget, statistic and cycle proof survive. They are `I.fees`, `I.budget`, `I.stat` and `P.cycle`. Removing their former consumers changes the list of uses, with no reduction in the underlying point count. The selector still has to justify flat, movable and terminal exchanges.

The earlier 35-point report describes finite experiments. The pass-specific [test script and scoring program](../../archive/v1/README.md) were recovered after reconstruction and rerun successfully. The Python files under `checks/` test the earlier mathematical draft. The tests under `tests/` verify rubric behavior and source integrity.
