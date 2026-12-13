# From 40 toward 60

**Recommendation.** Use the physical version for the next mathematical draft. The optional numerical search removes more decisions but increases the number of proof arguments. Neither version reaches 60. Both are proposed modifications of the [40-point parent](../compiler/README.md), with the same mathematical baseline, the [experimental manuscript](../../manuscript/simpler-cubic.pdf).

The goal throughout is a deterministic complete exact envy-free allocation with worst-case $O(n^3)$ **individual** Robertson–Webb queries, for finite nonnegative nonatomic valuations, with every legal answer allowed. Numerical computation is free. All query estimates below include abandoned attempts. The proofs here are local substitutions. A complete integrated proof and validation of the inherited lemmas remain open.

## What changed physically

Previously a failed withdrawal could be repaired by promising fees on future cake. This affected the comparison tests on the way back through a trial and the rounding procedure at an eventual division. It was the last source of such promises.

[Settle the failed withdrawal now](refunds.md). In the intact opposite layout the two disputed pieces form a pool. The different opinions of two readers ensure there is room to cover both removals at their low shares. A third tiny prefix, taken from an unused intact slot, protects every reader, including one who does not value the retained sample. Round only for three readers. For each of three claims take the earliest prefix that pays some recipient exactly, and put the associated host at that recipient's matched label. Nobody values a replacement more than what was removed. One recipient cannot need three backups, because that would require the pool to pay more than its entire value in that recipient's eyes.

A return now consists of actual grants, an actual remaining piece and the comparison certificate. There are still two speculative layouts and failed compensation can still require restoration. The gain is that no debt, density or exceptional-label count crosses that boundary.

### How to compose the physical version

1. Keep the [two-child scheduling rule](../two-child/schedule.md), [entry prices](../two-child/prices.md), [stock and placement](../two-child/placement.md), [movable case](../two-child/movable.md), [progress proof](../compiler/progress.md) and [audience accounting](../compiler/queries.md). Use the [precision corrections](../compiler/precision.md), including the reference-held probe and tied reserve attainer.
2. Use the [trial contract](../two-child/settlement.md#the-contract) with every actual refund rate zero. The remaining row value is simply the value of the held piece. Apply the [constant-fraction comparison](transfer.md#counted-version) to the actual recut holdings. Keep all installation guards. Apply [physical repayment](refunds.md) instead of the failed-compensation paragraph of the older settlement note. Nullity is tested before division by any account value. Other exits keep their existing actions with no outstanding rates.
3. At every genuine division keep [one supported matching](../compiler/entrances.md). Virtual corrections for preparing a split are still needed. Set the real rates to zero, both density parameters to one, and take the measured statistic on the actual piece.
4. Use the [common reserve](../compiler/common.md) with [scalar extraction](scalar.md). This replaces every batch, continuation basis and future moment in ordinary and menu attempts. Use the list across **all** provisional pieces on one residue. Otherwise the original [growth argument](../compiler/common.md#cost-and-termination) need not hold. The constant-span one-color lemma in the physical note is an alternative justification. The score includes no extra saving for scalar extraction.
5. At high rank keep [the sparse ballots](../compiler/ballots.md) with no initial payments. The main rate is $1/2$ at every round. Keep both approximate allocations and the manuscript's market solver. A true daughter receives the usual physical state and resets trial depth. No stronger recursion hypothesis is introduced.

The return step costs $O(k\log N)$ locally plus the already budgeted ancestor and list work. The ordinary attempt with peak list size $R$ costs $O(k^2R)$, including failures. The sum of peaks is charged to the minority $a$ of the actual division. Ballots still cost $O(k^{2.95}+ke)$ with $e$ actual closures and $a=\Omega(k^{0.95})$ there. Thus the inherited invocation bound $O(k^2a+ke)$ and phase sum are unchanged. Exposure of unpromoted backups is charged when they are selected. Every additional physical endpoint is either public, accounted for in its own list, or a recorded seam.

### Optional placement search

[One uniform search](stock.md) replaces the executable decisions about bits, angles, front and back placement, and the movable alternative. It commits sites before cutting bases. It tests the same physical permutations under a common progress and affordability test. It has to work for arbitrary possible numerical backgrounds using only already measured data. Deciding those quantified linear inequalities can take enormous time. This is suitable for the query model and unattractive if computation matters.

Keep the earlier constructive arguments as existence witnesses, including both ways of getting progress. In the calibration witnesses the extra demand is zero, so the funding implication is vacuous. In the movable witness the chosen demand rules out the calibration premises. At a failed withdrawal use the new posting error $\xi$ in place of $k e_{\rm back}$, as in the [physical proof](refunds.md). The same two backup positions suffice.

## What the score buys

The [frozen R1 inventory](../../rubric/README.md) has 228 obligations and 366 original uses. These are conditional counts. They do not measure runtime, query constants, proof validity or percentage reduction in human effort.

| Version | Rules | Branches | Recursive roles | Handoffs | Proof arguments | Total | Saved |
|---|---:|---:|---:|---:|---:|---:|---:|
| Experimental manuscript | 71 | 42 | 5 | 29 | 81 | 228 | 0 |
| Compiler parent | 54 | 32 | 4 | 26 | 72 | 188 | 40 |
| [Physical](physical.json) | 53 | 32 | 4 | 24 | 71 | 184 | **44** |
| [Search](change.json) with [two review charges](placement.json) | 50 | 27 | 4 | 25 | 74 | 180 | **48** |
| Search, grouping both disputed charges with older items | 50 | 27 | 4 | 24 | 73 | 178 | 50 |

The four physical points are the two disappearing handoffs `I.density`, `I.rates`, the exceptional-label argument `P.exceptional`, and removal of the compiler addition `A.batch`. The repayment rule and proof are still charged. Treating the sample construction as a proof separate from physical repayment would cost one point. Similarly the literal two-bit preprocessing in [scalar extraction](scalar.md) could be charged separately, or replaced by the bounded-span one-color method with the same bound.

The placement search retires eleven rule or branch items. Charge three new rules and two proofs in its basic ledger. My preferred comparison also charges the simultaneous realization guarantee `I.realize` and the simultaneous position proof `P.positions`. Hence four additional points, with **three more proof arguments** than the physical version. The search offers less conceptual benefit than the raw total suggests. [Three further charges](strict.json) reduce 48 to 45. Applying all fifteen historical sensitivity charges as well gives a mechanical stress count of 30, with 84 proof obligations. Some of those charges concern choices now used only in the existence proof. That stress count is a comparison of conventions.

[The generator](ledger.py) starts from the parent, checks replacement references, and restores each retired use independently. The physical version retires 64 items with 99 original uses and adds 20. The search retires 75 with 116 uses and adds 27 after review. Restoring any one of those uses costs a full point.

## Other routes and what survived

| Idea | Outcome | Why it matters |
|---|---|---|
| [Give every buyer two whole offers](whole.md) | Local construction, optional | Control the price of the unused family by limiting its signal on the central range of means. All cutting can precede assignment. The second assignment and base rematch keep `A.cleanup` alive. |
| [One interval per transfer](transfer.md#optional-one-interval-version) | Works with dyadic precision | It removes the buffer but reintroduces `A.dyadic` and `P.dyadic`. The [overlay](dyadic.json) subtracts two. |
| [Uniform market spending](market.md) | Alternative formula | A single minimization limits fractional cells. The selective quota and both recursive roles survive. No credit included. |
| [One recipient or fixed market winner](pricing.md) | Counterexamples to the indicated substitutions | An incoming holder's tie can be lost on rematching. In a tight table a spending inversion can prevent support on the next reserve. |
| [Rescan a flat graph](global.md) | Sharp obstruction in a progress game | Even an extra restriction per move can cost $\Omega(K^3\log K)$ scans with interleaved bulk losses. The construction does not force actual stock preparation to realize these histories. |
| [Fine common quotas](round.md) | $\Theta(k^3\log k)$ for fixed accuracy $k^{-2-\delta}$, $\delta>0$ | Holds even for densities between $1/2$ and $3/2$. Rival caps with a free rematch are also covered. |
| [Coarse common quotas](coarse.md) | $\Omega(k^3)$ for any fixed $C/k$ cap and positive constant distributed fraction | Densities can grow with $k$. A cubic charge on a $k$-agent call can exceed its $O(k^{2.95})$ minority allowance. |
| [Simultaneous option pairs](signs.md) | $\Omega(k^3\log k)$ on the indicated hard profiles | Even a gap times any fixed inverse power, adjustable common prices, and audiences chosen after querying can be hard when the total audience exceeds half by a fixed fraction. The current sparse procedure stays outside this condition. |

These are bounds on **specific subproblems**, not on general envy-free division. The hard inputs supply physical measurements. No claim is made that all are reachable with the prior transcript of a particular trial. Neither the optional whole offers nor any market variant changes the two main ledgers.

## Where a path to 60 could start

The [one-direction completion lemma](directed.md) is a concrete weaker interface for replacing high rank. Find a partial allocation with very small true shortfalls and **any** balanced directed cut in the comparisons still vulnerable to the remaining piece. Only one direction must be protected. Give the opposite side a tiny proportional pool and keep one much smaller reserve for the protected side. The gifts pay for all previously unprotected comparisons. Even the matching may change inside each child. The completion needs $O(k^2\log k)$ queries at the prescribed precision. The missing step is to produce that partial allocation and cut for every high-rank input within budget.

The market area alone still has 16 charged items, including the two recursive roles. A replacement might also remove the options and ballot rules, but some duties have other consumers, particularly the gain against frozen rivals. Starting at 44 needs another **16 net points**. A new solver, a proportional rule and proof obligations would all count. This is a reason to attack the entire high-rank construction. It is not a forecast or a claim that a single replacement suffices.

## Reproduction and outstanding review

Run from the repository root with Python 3.10 or later and assertions enabled.

```sh
python3 proposals/physical/ledger.py
python3 rubric/score.py proposals/physical/physical.json --require-coverage
python3 rubric/score.py proposals/physical/change.json --overlay proposals/physical/placement.json --require-coverage
for f in proposals/physical/check_*.py; do python3 "$f" || exit 1; done
python3 -m unittest discover -s tests
```

The local checks passed, including 896 repayment fixtures, 29,568 ownership comparisons, 1,080 rows of scalar errors, 210 whole-offer tables, 24,576 neutral placements, 29,160 funded placements, and 1,435 small directed graphs meeting the sufficient condition. An early test used the identity of the large reader instead of the actual front holder. The corrected fixture uses the holder's true maximum, even for a tiny positive difference, and the full threshold shift. The exact-arithmetic counterexample checks cover finite ingredients, not the asymptotic theorems.

All six R1 review areas remain open for the integrated protocol. The most useful next checks are the simultaneous physical accounting across a full nested pair of layouts, recovery of the saved graph on every failed payment, and publication of endpoints across older true populations. The scripts test local statements and the ledger. They do not execute a general end-to-end cake protocol or check a formal proof.
