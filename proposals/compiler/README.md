# Replacing the prescribed child with one division loop

**Research status.** The central result of this pass is a proposed compiler on the **same population throughout**. It takes a verified return from the main trial, returns one true division, and leaves no pending task in a daughter population. It can abandon the proposed partition. Its cost, conditional on the inherited moment and approximation lemmas, is $O(k^2a+ke)$ for $k$ agents, $a$ outside the largest actual child and $e$ newly closed comparisons. This is exactly the bill needed by the [phase argument](../../manuscript/sections/app4.tex#L229-L248). It still requires the market allocator at high rank. All claims about the complete protocol remain conditional.

## The execution change

The [old compiler](../../manuscript/sections/app5.tex#L636-L773) can spend substantially more than the minority in the proposed split can pay for. It makes the largest child solve a prescribed second division to recover the cost. Here the cost is recovered **before** releasing any child.

| Situation | Action |
|---|---|
| Ordinary rounding succeeds | Deliver the physical division and the child reserves. |
| A reader fails a test | Append that reader to one list. Update the separating statistic with the failed moment. |
| The list exceeds the current budget | Make two families of offers. Keep the entire population and the open graph intact. On success prepare a larger split on one common reserve. |
| The list reaches $\lceil k^{19/20}\rceil$ | Restore the current unspent allocation. Use the latest statistic, with one pair of options per mixed positive label in a round. |

The last row takes priority over the budget rule. Rejected tests cost queries. They make no irreversible allocation. An offer attempt can itself fail and grow the list.

Start with budget $8(s+1)$, where $s=k-|C|$ for a largest positive part in the proposed division. When an overrun has $t$ witnesses, raise the budget to $2t$. At the next overrun on the same piece the count exceeds $2t$. After a successful offer attempt, each of two signs has at least $\lfloor t/2\rfloor$ agents. The new ordinary budget is then at least $8(\lfloor t/2\rfloor+1)>4t$. The actual triggers grow geometrically even though the list resets on each new physical reserve. A final high-rank split has a minority proportional to the list threshold. If null agents form a largest child, the number of positive readers bounds the list and the ordinary budget already exceeds $k$. Thus the sum of peak list sizes is $O(a)$, including all abandoned attempts.

This is the reason to count a recursive role as gone. There is no daughter with a special input, no second result the parent must consume, and no cost passed forward to a descendant. The algorithm still prepares a target with a quantitative margin and minority guarantee.

## What to read

1. [One matching](entrances.md) turns the null, component and measured exits into a single input. A pointwise cap on the virtual corrections makes the same matching valid on restoration. This removes the separate backup matching and the preparatory rematch within each group.
2. [One growing list](rounding.md) proves the update and the public-endpoint requirement. No inheritance of an old gap on the new reserve is assumed.
3. [One prepared base](common.md) gives the complete replacement loop. It proves the separation of both offer groups, the return of unused offers to the pending base, the true rematch, renewal of the same invariant and the cost of every failed batch.
4. [One ballot per mixed label](ballots.md) covers the high-rank exit including refunds. A losing side either pays for the test with deletions or makes that label permanently pure. The unused options join a large pool. Summing the ordinary complete-graph comparisons there gives the gain needed against frozen rivals. The two approximate allocations still run. [Two counterexamples and a covering argument](one-round.md) show where simple one-round replacements break.
5. Read the [earlier trial](../two-child/README.md) with the [simultaneous precision estimates](precision.md), [pivot and progress audit](progress.md) and [physical query audit](queries.md). The earlier dispatch for a prescribed division is superseded everywhere, including at bounded sizes. The manuscript's ordinary approximation procedure stays in place. The optional market chain is excluded from this count.

## A separate rounding theorem

[The rank argument](rounding.md#a-sharp-bound-for-rounding-at-low-linear-rank) uses the failed test columns in a determinant bound. For each fixed $0<\alpha<1$ and $2\le r\le k^\alpha$, rounding every label value in every row at sufficiently fine fixed inverse-polynomial accuracy takes $\Theta_\alpha(k^2r)$ queries in the worst case over valuation rank at most $r$. The upper bound needs publicly measured cells, $O(k)$ colors and rate span $O(\log\log(4k))$. The [lower bound](rounding.md#why-simply-serving-all-readers-cannot-pay-for-a-small-minority) already applies to equal target rates with a singleton minority. Thus an insistence on realizing every proposed grant accurately can cost more than a small minority can pay. A protocol free to choose its split or exploit its existing slack is outside this lower bound.

## Corrections to the trial and scope

- Compute the neutral threshold and bits **before** selecting the front labels. Delay only the adjusted prices, rematching and physical reorientation. A label mixed at one threshold can be monochromatic at another.
- Retain the actual attaining reader and demand type when reserve marks tie. Switch to an extension attainer only on a genuine extension. Always reuse the recorded physical endpoint on a plateau.
- The fixed probe can move to the reference reader's own matched label. Only that reader can lose from excising the probe, by exactly its small reference value. This removes the probe refund. Failed compensation still needs two-host refunds.
- The signed family can use any fixed eligible pivot. Comparing both signs against a flat partner bounds the pivot's possible outlier by the base matching's own loss plus the flat and rounding errors. Merely bounding its range on the base survivor would miss readers whose edges return.
- Only the immediate parent's **frozen** partition is needed when ordering grants. A private interior boundary disappears at the next pool. Any label public there was public at every older stop. Recomputing the partition after the first child's deletions can expose too many boundaries.

This pass changes the compiler and parts of the trial. It does not supply a fully integrated proof of the whole manuscript. The query count allows costly exact numerical searches and very large constants.

## Score and sensitivity

| R1 count | Manuscript | Earlier trial | This proposal |
|---|---:|---:|---:|
| Rules | 71 | 56 | 54 |
| Branches | 42 | 32 | 32 |
| Recursive roles | 5 | 5 | 4 |
| Handoffs | 29 | 26 | 26 |
| Proof arguments | 81 | 72 | 72 |
| Total | 228 | 191 | 188 |
| Saved | 0 | 37 | **40** |

The [combined record](change.json) retires 61 baseline items and adds 21. Relative to the earlier trial the pivot minimization, prescribed child, partner schedule, partner proof and fixed-label gain proof leave. The online separation proof and ballot count enter. Four recursive roles survive. They solve actual subpopulations, test a modeled child, continue a market on its reserve, and allocate leftovers independently.

A single surviving use blocks a retirement. In particular `A.cleanup` still pays for redistributing unused offers, `I.floor` for the protective gain, `A.prescribe` and `I.prescribed` for the stronger target and its quantitative bound. The probe refund disappears, while the two-host refund remains charged. Turning the parent partition into a one-level requirement earns zero points. The unchanged proof count since the earlier trial is a useful warning against reading too much into the shorter call structure.

The [first](../two-child/strict.json), [second](../two-child/stress.json) and [third](sensitivity.json) groups of five disputed costs reduce 40 successively to 35, 30 and 25. The 30-point target survives ten additional charges. It fails with all fifteen. These are accounting alternatives, with no claim of a confidence interval.

## Reproduce from the repository root

```sh
python3 rubric/score.py proposals/compiler/change.json --require-coverage
python3 rubric/score.py proposals/compiler/change.json --require-coverage \
  --overlay proposals/two-child/strict.json --overlay proposals/two-child/stress.json \
  --overlay proposals/compiler/sensitivity.json
node proposals/compiler/check_score.mjs
node proposals/compiler/check_compiler.mjs
node proposals/compiler/check_entrances.mjs
python3 proposals/compiler/check_precision.py
```

[The independent counter](check_score.mjs) replays R1 and restores each of the 93 uses of the 61 retired items individually. Each restored use costs exactly one point. [The integer fixtures](check_compiler.mjs) exercise the interface after rounding. In V8 the 240 cases change the base matching 183 times and check 1,616 cross-family and 960 frozen comparisons. They also check 1,770 list insertions and 262,144 losing-side counts. The [entrance tests](check_entrances.mjs) check 5,355 comparisons, including 2,907 with positive shortfall when the corrections are removed, plus two families of high-rank counterexamples. These are synthetic tables and signed moment columns. They do not run the full protocol. The [Python precision checks](check_precision.py) reproduce selected inequalities and probe examples. All the Python checks, including precision, have since run successfully. To rerun the local fixtures use `for f in proposals/compiler/check_*.py; do python3 "$f" || exit 1; done`. The [prescribed variant](prescribed.md) is retained to document the earlier fixtures.

## Review boundary

The score is conditional on the inherited lemmas and the combined substitutions. In particular, the new argument needs the physical entrance conditions for *every* genuine division, the genuine promises and density floor on the same piece, and public readings at every reused seam. A full end-to-end review of the modified protocol and its individual query accounting remains open. None of the manuscript's frozen source files has been changed.

The [rubric comparison](rubrics.md) records what was recovered of the historical scoring system and why the 40-point figure is reported only under R1.
