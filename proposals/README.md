# Protocol proposals

For the working candidate, start with the [consolidated draft](../protocol/README.md). Its [combined settlement rule](direct-support/settlement.md) takes precedence over earlier instructions on payments and returns. Follow the links below for the arguments it inherits.

## From the manuscript to direct support

Each row gives a complete conditional count against the same [R1 inventory](../rubric/INDEX.md). Savings already include inherited changes. The 366 recorded uses belong to 228 obligations.

| Version | Rules | Branches | Recursive roles | Handoffs | Proofs | Remaining | Saved |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Experimental manuscript](../manuscript/README.md) | 71 | 42 | 5 | 29 | 81 | 228 | 0 |
| [First proposal after review](pass30/README.md) | 57 | 33 | 5 | 27 | 72 | 194 | 34 |
| [Two-child trial](two-child/README.md) | 56 | 32 | 5 | 26 | 72 | 191 | 37 |
| [Compiler](compiler/README.md) | 54 | 32 | 4 | 26 | 72 | 188 | 40 |
| [Physical settlement](physical/README.md) | 53 | 32 | 4 | 24 | 71 | 184 | 44 |
| [Direct support](direct-support/README.md) | 50 | 27 | 4 | 24 | 70 | 175 | 53 |
| [Local scales and graph loads](loads/README.md) | 50 | 27 | 4 | 24 | 70 | 175 | 53 |
| [Direct support with the proposed market test](credits/README.md#r1-comparisons) | 50 | 26 | 4 | 24 | 70 | 174 | 54 |

1. The [first report](pass30/report.md) proposed changes later [reviewed under R1](pass30/README.md). The [recovered v1 inventory](../archive/v1/README.md) uses different counting conventions.
2. The [two-child schedule](two-child/schedule.md) fixes the trial structure. The [handoff audit](two-child/handoff.md) spells out what must survive a return.
3. The compiler replaces the prescribed child with a division loop. See the [common reserve](compiler/common.md), [rounding](compiler/rounding.md) and [high-rank ballots](compiler/ballots.md).
4. [Physical repayment](physical/refunds.md) settles a failed withdrawal in pieces. [Scalar splits](physical/scalar.md) let the division retain one matching. The optional [placement search](physical/stock.md) gives 48 with two review charges, at substantial computational cost. Direct support builds on 44.
5. [Direct support](direct-support/support.md) uses ordinary supporting prices. The [return rule](direct-support/settlement.md) preserves payouts. The [strict count](direct-support/strict.json) saves 47. The working count excludes two [retrospective branch credits](direct-support/recount.json).
6. The [market test](credits/market.md) searches for grants that leave the remaining problem nearly supported. It lowers the proposed fixed-precision bound to $O(k^{2.69}\log(2k))$ for a market of size $k$. Retaining the spending branch or charging a new search leaves the score at 53.

## Simplifying the global argument

[Local scales and graph loads](loads/README.md) keeps the direct-support payment and physical division rules. A single bound on the loss of open comparisons replaces the count of first exposures and the separate geometric decrease of the edge count. The new local reassignment proof keeps R1 at 175. [E1 improves](loads/accounting.md) because the outer sum needs only the two endpoint graphs and each child can forget the population size of its parent. The proposed market change is excluded.

[Marked certificates](certificates/README.md) replaces the graph load score by one count of surviving subgraphs with marks and samples. It covers the [single-edge shortcut](loads/limits.md#rank-can-be-the-only-large-term) as well as closure costs through physical divisions. The [comparison](certificates/accounting.md) gives E1 (3, 2, 2) and R1 176. One more rule and one more proof offset a branch saving. This variant retains the original market routine.

[Larger jumps](jumps/README.md) let one audit check a longer sequence of continuations. Choose the [pivot on the surviving graph](jumps/exchange.md) to obtain a lower bound on the sum of lost fractions. Under the same local hypotheses, $O(\log^* n)$ nested levels suffice for cubic cost. The [depth trade-off](jumps/accounting.md#global-sum-and-choice-of-depth) gives an iterated logarithm in the cost at any fixed depth. A [direct test](jumps/reach.md) removes speculation altogether at bounded-diameter entrances. The [review notes](jumps/checks.md#entanglement) discuss what this changes for the reader.

## Open questions

### What could save 100?

[Replacing the trial](flat/README.md) sets out a budget for getting down to 128 obligations and a sufficient progress lemma. The [median-cut argument](flat/median.md) proves the lemma on complete graphs. A [two-grant repair](flat/repair.md) keeps a matching when readers disagree about withdrawals.

For later calls, the [dense step](flat/dense.md) makes two sets of pieces. One stays with the old labels and the other can move. A [test on triples](flat/triples.md) selects a permutation from recorded readings alone. The [withdrawal argument](flat/reserves.md) then supplies progress when each reader and label is missing at most $k/128$ comparisons.

[Trying the terminal procedure first](flat/direct-first.md) uses a weaker progress target. It can handle [two labels with very few eligible readers](flat/corner.md) and arbitrary sparse entrances by charging the work to graph changes. The [proof](flat/direct-first.md#why-even-a-discarded-attempt-is-affordable) reuses the graph load score and global bound. An [alternative test](flat/bypass.md) uses small cuts and an extra potential term. Can we remove the fallback even when a [small group attached to a dense core](flat/satellite.md) accounts for the entire discrepancy?

[One permutation of graded pieces](flat/packets.md) suffices for strong certificate loss on every graph, with arbitrary base weights. The [physical example](flat/packets.md#one-split-on-the-repeated-scan-example) gets a split on the very hosts used in the lower bound for choosing two positions. The [cutting problem](flat/packet-cuts.md) is open when the reserve is tiny or the reader measures on the hosts have high dimension. An alternative [using whole pieces](flat/swaps.md) asks how many swaps distinguish matchings in each certificate.

### Can the approximate market use one loop?

[Sorting the stacks](market/README.md) by total normalized value per price removes the concentration argument. Deferring the newest remainder for one round gives a single sequence of markets with cost $O((1+b)k^{8/3}\log^2(2k))$ for shortfall $k^{-b}$. This permits a [lower ballot threshold](market/accounting.md#a-lower-threshold-for-the-expensive-exit). It costs 176 under R1 because the two ballot calls still have different roles. [Sorting alone](market/accounting.md#sorting-alone) keeps the earlier 174–175 range.

### Can ordinary overruns and high rank use the same payment?

[Two copies per buyer](unify/README.md) gives a [high-rank split](unify/split.md) in two top-level calls to the approximate allocator. It bypasses the [earlier integer test and retry](copies/README.md). The [ordinary construction](unify/ordinary.md) still needs a cheap way to settle choices when the minority is small. The two-copy route saves 51.

[Four payment decisions](credits/sizes.md) can choose bonus sizes at both exits. The combined experiment saves 50. The [precision trade-off](credits/limits.md) and [cost of numerical credits](credits/caps.md) explain why delivery remains different. One direction is to choose assignments, grants and a protected cut jointly, while bounding the number of partially divided cells.

### Can we drop the second trial?

The [single-trial investigation](single-trial/README.md) handles failed withdrawals. [Fixing the other grants](single-trial/visibility.md) can force arbitrarily expensive precision even for a fixed population. [Sharing the pool](single-trial/surplus.md) repairs that example in linear queries. Arbitrary disagreement outside the pool remains open.

### Can we split or finish directly?

- [Directed cuts](directed/README.md) explore [whole offers](directed/assignment.md) and [one final pool](directed/pool.md). With supplied menus and fixed reference owners, [flexible trimming](directed/dense.md) can require $\Theta(k^3\log k)$ queries. Can the reference allocation change together with the payments?
- [Parallel investigations](parallel/README.md) include [one round of high-rank choices](parallel/split.md), [two-slot assignment](parallel/cycle.md) and [exact completion after failed rounding](parallel/failed.md).
- [Direct completion](finish/README.md) handles [well-separated groups](finish/groups.md) and gives a [test before trimming](finish/certificate.md). The [elementary protocols](elementary/README.md) include an exact division for three supplied valuation types and a [contested pool](elementary/pool.md) with two exterior readers.

The obstructions apply to the specified payment or allocation rules. They give no supercubic lower bound for general envy-free division.

## Adding a proposal

Prioritize the unrestricted protocol. Use restricted examples to isolate a transferable argument or a counterexample. Give the proposal a descriptive folder here, name its parent, state the exact claim and list unresolved cases. Keep proofs, counterexamples, checks and [R1 changes](../rubric/README.md#enter-a-new-proposal) together. Record alternate counts separately. Update this index and the [project summary](../README.md) when the working candidate changes.
