# Direct support and one physical account

**Candidate score of 53 saved** against [R1](../../rubric/README.md), up nine from [physical 44](../physical/README.md#what-changed-physically). The goal is still exact complete envy-freeness in worst-case $O(n^3)$ individual Robertson–Webb queries, for all finite nonnegative nonatomic valuations and all legal replies. This is a proposed composition of local proofs. An integrated proof of the modified protocol is outstanding.

## The main idea

When a trial ends, keep the physical holdings that compensation or repayment actually produced. Call the unassigned cake $U$, the portion held by the trial $E$ and the value originally withdrawn as a reserve $R_i$ in reader $i$. After the existing null and measurement screens there are two actions.

1. If every reader values $E$ at least $R_i+\lambda v_i(U)$, divide the rest of $U$ in one tested pass. Keep the trial's matching, all its proposed protections, and any measured evidence on the intact $E$.
2. Otherwise evaluate the available placements, exchanges and unchanged allocation on the same $U$. Give priority to a division, then maximize the existing total progress bound. Pay only the selected candidate. Every fresh payment uses the same ordinary price gap.

Previously the procedure also decided whether the error was large enough to fund a different allocation. If it was too small, it undid compensation, gave away $E$, returned to $C$ and made a separate calibrated payment. In the [combined rule](settlement.md) these two analyses prove that **some** candidate succeeds. Neither the type nor size of the winning error determines the next action. The guard on each deleted comparison is still proved on every path.

There are two other useful ideas.

* [Pay directly on supporting prices](support.md). A matching formed from surviving comparisons has small total loss because prices cancel in its sum. Every survivor is in such a matching unless the existing component rule divides. The procedure can stop modifying entries to force preferred gaps. It also stops choosing a separate list of private incidences to remove.
* [Compare both lists directly with a spare](alignment.md). Their total reference lengths are ordered, so the two spare readings have the same ordering. Some discrepancy is at least the average violation. Both arms are available in distinct intact hosts immediately. The [calibration value](funding.md) can participate in this comparison numerically. The physical exchange uses only real pieces, and the passed share test bounds the lost signal.

## How to read the construction

Use the [physical parent instructions](../physical/README.md#how-to-compose-the-physical-version) for all unchanged parts. In particular keep the binary trial, ordinary scalar rounding, sparse ballots and division solver. No quantified search over possible numerical backgrounds is used. The [combined settlement note](settlement.md) overrides earlier instructions on reserve selection, precision, settlement, offer generation and payment. The separate notes describe their individual substitutions and some retain the parent conventions when used alone.

| Stage | Replacement and remaining concerns |
|---|---|
| Preparation | [Use the same raw placement rule through zero](stock.md). Still test eventual nullity and prove positivity when the placement argument needs it. |
| Old entries | [Use a signed whole coefficient](prices.md) at every magnitude. Only a net coefficient in an opposed comparison ever expands. The early large-fit test stays. |
| Comparisons | [Use the spare directly](alignment.md) with the two numerical terms of [the angle diagnostics](funding.md). Keep the [ordinary two-reader rounding](../physical/transfer.md#counted-version) on the held piece. The two layouts can have different held pieces. |
| Return | [Keep current compensation or actual repayment](settlement.md#one-account), including the third prefix when a shift fails. Never use the old verification payment. |
| Selection | [Use one family on the saved physical state](settlement.md#otherwise-make-one-payment), with the [ordinary-slack rule](support.md). The two edge-count terms of the leaf bound matter for private and sparse terminal cases. |
| Division | [Keep the compiler](../compiler/README.md), as modified by the physical parent. The work here earns no credit for eliminating high rank or a recursive role. |

## Counting only new work

| Change since 44 | Removed | Charged in its place | Net |
|---|---|---|---:|
| Price forcing | A.raise, P.raise | Use existing support, dual cancellation and component priority | 2 |
| Empty and partially null cutoffs | B.equal, B.fixed | Keep P.fixed and the placement proofs | 2 |
| Deficit clipping | B.clip, P.clip | P.net for the signed coefficient bound | 1 |
| Physical angle probe | A.probe, P.probe from the parent | P.omit for the funded score bound | 1 |
| Price source and targeting | B.price, A.privatePay | Keep both fitting proofs, the early price branch and all reserve duties | 2 |
| Separate funded decision | B.funded | Keep the signal and placement arguments, all failed-payment duties and the single reuse test | 1 |

The new rule for signed lists and its proof carry the full A.compare and P.compare charges. Both probe uses, the share test, the extra host and its restoration disappear. The original small-tail private payment and the parent's added entrance use both call the same unrestricted raw payment. The distinction between the two candidate proofs survives. In particular a proposal that still selects a private list or uses a trigger to choose between two accounts cannot claim all nine points.

| R1 dimension | Original | Retired | Added | Now | Saved | Gain since 44 |
|---|---:|---:|---:|---:|---:|---:|
| Protocol rules | 71 | 25 | 4 | 50 | 21 | 3 |
| Branches | 42 | 17 | 2 | 27 | 15 | 5 |
| Recursive roles | 5 | 1 | 0 | 4 | 1 | 0 |
| Handoffs | 29 | 7 | 2 | 24 | 5 | 0 |
| Proof arguments | 81 | 23 | 12 | 70 | 11 | 1 |
| **Total** | **228** | **73** | **20** | **175** | **53** | **9** |

The [main count](change.json) represents 23.2% of R1, or a reduction of 4.9% of the 184 remaining duties in physical 44. Most of the gain simplifies execution. A stricter [six-charge overlay](strict.json) gives **47**. It keeps A.privatePay on the small-tail use and charges coefficient arithmetic, virtual input, coverage, weak inequalities and preserving the guard on repayments separately. This stress count changes only the new work. A [retrospective branch reading](recount.json) gives 55, but it also changes the parent to 46. It earns no new protocol credit. Do not add this pass to the older optional search score.

## What withstood attempts to simplify it

* [Rank](potential.md). A score with a slight preference for the unchanged option can avoid calculating ranks of all candidates. The price is a weighted test for outliers. The proof still needs rank. A sequence of shortcut graphs can consume order $K$ steps with only $o(K)$ total credit from the other terms. Zero points in the main ledger.
* [Stopping after a large first child](account.md). A second child can force the oldest audit to read $\Omega(K^2\log K)$ endpoints in a single attempt under the present exact table interface. Charging a rival its whole possible grant is safe until a rematch makes it a prospective winner. Keep the stopping test. Neither graph example claims physical reachability.
* [One extreme pair](stock.md#why-one-extreme-pair-cannot-always-supply-the-batch). With an arbitrarily small initial discrepancy, bounded queries cannot always turn one pair into even three disjoint pairs with nonzero differences. Reusing the same discrepancy in **alternative** placements remains possible.
* [Direct completion](../finish/README.md) and [high-rank division](../parallel/README.md). The new payment argument applies before that solver. The solver and its fallback remain fully charged. No general claim about their necessity follows.

For the next attempt I would target **the second layout**. The new list comparison already starts with one arm in a distinct spare. A precise test is whether the remaining arm, which may cross several already assigned grants, can be made available by a bounded number of physical changes with the same movement error. A full replacement must also supply the failed payment suffix and the third prefix after a failed withdrawal, and preserve the parent's endpoint budget. Solving only the signed exchange would leave the second layout in use. A separate path to a larger gain is to replace high rank, where the [earlier grouping argument](../finish/groups.md) still needs assumptions on the inputs.

## Review and reproduction

The hardest new point is the transition from the original lead to a protected lead **without undoing payouts**. A payout exactly compensates its own holder and is at most the removal in every other row. The cost for a comparison is confined to the movement of the whole hosts. Both successful and failed transfers therefore admit the same guarded estimate in [equation (2)](settlement.md#one-account). The common grant pass must spend precisely the complement of $E$. Returning only part of a trial's graph change would break the retained-cost proof.

Independent local reviews flagged three necessary details. The graph test must include connected graphs with uncovered edges. The threshold deducted in a neutral front column must be common across rows, using the stock reference's calibration share. Tightening the boundary test weakens the inference from a failed shift, so the old small-share cutoff after failure must also decrease. All three are in the combined rule. A further review of the common pass found no extra restoration requirement. These checks do not validate the entire inherited protocol.

Arithmetic can involve arbitrarily large integer coefficients. The new price rule avoids forced-edge optimization, but the common selector still computes certificate counts and may evaluate more alternative tables. Smaller thresholds and the ordinary fixed cutoff can be impractical. The cost claim counts individual cuts and evaluations, including discarded work.

Run from the repository root with Python 3.10 or later and assertions enabled.

```sh
python3 proposals/direct-support/ledger.py
python3 rubric/score.py proposals/direct-support/change.json --require-coverage
python3 rubric/score.py proposals/direct-support/change.json --overlay proposals/direct-support/strict.json
python3 rubric/score.py proposals/direct-support/recount.json --require-coverage
for check in proposals/direct-support/check_*.py; do python3 "$check" || exit 1; done
```

The [generator](ledger.py) restores each of 112 retired original uses individually. Each costs exactly one point. The strict overlay deliberately restores a disputed use. The arithmetic and graph checks cover 122,556 ternary assignment tables on matching-covered graphs through size three, 490,224 successor tests, 68 symbolic parameter inequalities, 70,052 reserve fixtures and 972 compensated neutral tables, plus the separate list, stock, pricing, movement and obstruction examples. None is a simulation of the whole cake protocol. The complete proof, the legal-query bound through all inherited calls and the final R1 decisions still need integrated review.
