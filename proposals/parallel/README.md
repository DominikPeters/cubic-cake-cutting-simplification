# Parallel investigations into simpler physical divisions

**Recommendation.** Keep the [physical proposal](../physical/README.md) as the working version at **44 saved out of 228**. We have a new general candidate for its high-rank step, a smaller way to assign offers, and a reason to investigate exact completion before making a split. The high-rank candidate improves the local query guarantee and removes repeated ballots. It requires substantially more reasoning about markets. I would keep it as a research result while looking for a simpler proof.

The target remains deterministic, complete, exactly envy-free allocation with worst-case $O(n^3)$ individual Robertson–Webb queries for arbitrary finite nonnegative nonatomic valuations. Here $k$ is the population at the current division, $p$ the number positive on its residue and $e$ the number of newly closed comparisons. A local split must pay for its discarded work too. Approximations in a split are an entrance to the existing exact children. The local results do not verify the entire modified protocol.

## 1. The general candidate

Read [the construction and query accounting](split.md) first. The result assumes the physical compiler's restored entrance and the cited market, rounding and allocator lemmas. It adds no rank, genericity, positive-density or sparsity hypothesis. It may change the partition that caused the original stop.

| At a high-rank exit | [Existing ballots](../compiler/ballots.md) | [Proposed replacement](split.md) |
|---|---|---|
| When the ordinary list stops | $\lceil k^{.95}\rceil$ | $\lceil k^{.91}\rceil$ |
| Choices at mixed labels | Repeat until separated | At most one simultaneous round |
| Calls to the full approximate allocator | Two per ordinary round | One or two over the entire exit |
| Local upper bound including discarded trials | $O(k^{2.95}+ke)$ | $O(k^2 b)$ for the achieved split scale $b$, always $O(k^{2.95})$ |
| Why the cost fits | Minority and actual deletions | Minority alone |
| Extra work in the replacement | | Many measured markets, two precision levels and a new proof controlling later changes of owners |

The number of full allocator calls is a **top-level count**. The calls can still recurse. The replacement uses a population-independent but enormous number of market grids and numerical computations. The choice round can include many binary choices at a label. This is not a bound on the number of adaptive query rounds. Both versions retain a conditional global $O(n^3)$ bound.

### The idea

Split the current residue into two measured halves. On both, look at how buyers' utility per dollar changes as a market sets aside a small reserve for another market. These measurements precede any commitment.

* **If the ratios concentrate**, use [one assignment with two slots per buyer](cycle.md) on one half. A penalty for putting an offer in the wrong slot supplies a gap in both directions between large groups. Use the other half to settle these prices while keeping the same buyers. Most payments use whole cells. A failed cut for an exceptional buyer contributes a new measured direction. If enough failures occur, swap the uses of the halves once and use that stronger separation to pay for direct cuts.
* **If the ratios spread**, use the changing market values themselves to divide the buyers. A [quadratic charge for deviating from a common spend](bank.md) makes it costly for two very different buyers to want the same label. Choose a threshold with few labels that still attract both sides. Even if owners change at every subsequent market, [the continuation argument](suffix.md) bounds the number of near comparisons at all finally mixed labels by $O(k^{1.88})$. Use leftover whole cells to [distinguish opposite buyers](banksignal.md). Sort those near each label by a measured scalar. Prepare a binary tree of comparisons all at once. Every opposite pair disagrees on at least one choice. Resolve ownership once and give each winner her preferred options.

Both arms first produce physical bonus awards that can be compared across **all** positive buyers. A market at the very first level puts an award worth at least $1/(2k)$ in bank units into some permanent column for each buyer. A final winner can still compare to that column. This supplies the gain against frozen labels even after a rematch. One ordinary allocation handles old holdings on the actual open graph. Attach the bonus to the person winning the main label. The paid awards and two real child reserves now give the original physical division contract.

Three accounting details matter. First, the lower stop must apply on every earlier residue. A large discarded list on a previous residue cannot be charged to a later, smaller split. Second, errors on exceptional boundaries must be tested in whole-bank units to produce a useful signal. Third, a mixed column can have many individually tiny comparisons. Counting only the columns or only the buyers who received a particular type of award would miss some paid readings.

## 2. What the other investigations established

| Route | Useful result | Limitation |
|---|---|---|
| [Joint prices](joint.md) | One recomputation of a divisible Fisher market leaves error quadratic in the budget change. Exact consistency of the two separate price systems can fail. | Physical realization has a verifiable sparsity condition. |
| [Cycles and offers](cycle.md) | A two-slot assignment uses every offer. Endpoint prices force strict individual gaps and give a gap around every crossing cycle. | $O(p)$ numerical assignment solves may be needed. Uncontrolled changes of units can erase cycle margins. The base rematch remains. |
| [Exchange](exchange.md) | On a supplied family, allowing $s=k/8$ transfer recipients gives a quadratic solution. Limiting them to $(1-\delta)s$ for any fixed $\delta>0$ costs $\Theta_\delta(k^3\log k)$. | The comparison problem fixes the initial ownership and supplies the menu. A free relabeling changes the problem. |
| [Actual failed rounding](failed.md) | After the specified scalar history reaches its original high stop, exact completion costs $\Theta(k^2)$ on one class. A directed split of minority $b=\lfloor\lceil k^{.95}\rceil/16\rfloor$ with any positive remainder costs $\Theta(k^2 b)$. | The construction assumes a particular measured entrance, tied old holdings and a family of profiles. It allows arbitrary directions of the split. |
| [Disjoint spending and signal pieces](banksignal.md) | Two calibrated pieces or three coarsely balanced pieces can preserve a usable separation even when the statistic is measured later. | A projection may reverse the order of some pairs. This is why the general candidate tests a tree at each mixed label. |
| [Geometry](exact.md#exact-allocation-from-separated-directions-on-a-measured-grid) | With $kq$ equal cells in one reader, bounded and separated normalized deviations suffice for an exact whole-cell solution in $O(k^2q)$ queries. The deviations can be arbitrarily small. | The measured directions may coincide. The sufficient test starts from empty holdings. |
| [Lazy audits](incremental.md) | On passing fixed consecutive payments the cost is within a constant factor of a minimum certificate, up to additive overhead. One final pool escapes the earlier repeated-payment example. | A late failed audit can leave no usable direction on the original cake. |
| [Exact repair](exact.md) | On one family, moving at most $(1+k^{-1/2-\gamma})D_*$ costs $\Theta_\gamma(k^3\log k)$ while allowing $2D_*$ gives a quadratic repair. Here $D_*$ is the minimum moved length and $0<\gamma<1/2$ is fixed. | This bounds the cost of near-minimum movement. It is no lower bound on freely chosen allocations. |

## 3. What to try next

The strongest reason to try a different architecture is the separation in [failed.md](failed.md). Forcing a positive remainder can be expensive **even after observing the failures**. A simpler protocol could exploit the absence of a requirement to keep that remainder. A concrete next test is to take the [whole-cell construction](exact.md#exact-allocation-from-separated-directions-on-a-measured-grid) and let some normalized directions coincide. Can we assign whole cells to separated readers and leave one smaller exact problem among the coincident readers, while preserving all comparisons to the finished awards? The first hard case is one cluster of coincident directions and a single isolated reader. The search must pay for an unsuccessful grid as well as for the remaining exact problem.

For the market route the most useful target is a direct argument bounding the number of vulnerable comparisons under later ownership changes. That would have to replace the [successive utility and jump estimates](suffix.md) in every case, including extreme increases in a row's utility. The current proof supplies a benchmark for that effort.

## 4. Accounting and reproduction

[The overlay](change.json) records an unchanged adoption decision. It does **not** score the larger experimental replacement as if its new arguments were free. Under [R1](../../rubric/README.md), one remaining use counts in full.

* The ordinary two-slot replacement removes redistribution, but the base rematch still uses A.cleanup. Its dual-price argument is additional work.
* The general candidate would remove the repeated charge to full losing groups, P.ballot. Mixed-label options, their proof, market allocation, the high stop, the positive gain guarantee and both child entrances remain. The early-payment argument keeps the fixed-label top-stack proof P.floor out. The new bank selection, control of subsequent markets, sparse choice construction and restart proof would all need a charge before adoption.
* A shortcut requiring a special grid, transfer pattern, rank, favorable history or successful audit retains its fallback. No such shortcut earns a universal retirement.

Run from the repository root with assertions enabled.

~~~sh
for check in proposals/parallel/check_*.py; do python3 "$check" || exit 1; done
python3 rubric/score.py proposals/physical/physical.json --overlay proposals/parallel/change.json --require-coverage
~~~

Each companion program checks finite examples or numerical inequalities for its named argument. [check_split.py](check_split.py) also checks the scales, coalesced binary trees, posted choices, changes of both matchings, and the gain after attaching awards by buyer. These tests cannot verify the asymptotic existence arguments, every legal oracle transcript or the composition with the full exact protocol.
