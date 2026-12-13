# Can we save 100 by replacing the trial?

**Research proposal. No change to the working score.** A protocol saving 100 would have at most 128 obligations. Here is one way of specifying the problem, a first attempt, and two obstructions. The second gives a long execution on a single profile of nonatomic measures for a particular trimming algorithm.

## Result so far

The [median-cut step](median.md) gives the sufficient lemma below at **every complete positive entrance**, including arbitrary old holdings satisfying the shortfall bound. Each boundary has its own cutter. For the [rotating example](#obstruction-2--one-deletion-per-quadratic-pass) the $k-1$ noncutters agree on all new boundaries, so the median rule finishes in its first partition. A [two-label repair](repair.md) deals with uneven withdrawals. The [attachment rule](attach.md) handles a dense graph even with no full row when the old open holdings tie. It gets through an [explicit sequence down to degree one](attach.md#all-the-way-down-to-degree-one). Arbitrary inherited shortfalls and missing comparisons together remain open.

## Where 47 more points could come from

The [live inventory](../../protocol/obligations.md) has 175 entries. Even replacing all of physical division and the approximate allocator for free would remove only $25+17=42$ entries in those sections. Further savings would have to cross section boundaries. Conversely, five sections devoted largely to the trial contain 99 entries.

| Area | Live | Keep in the design budget | Reasons to keep |
|---|---:|---:|---|
| Stock and placement | 19 | 0 | Seek a construction with no panel or orientation step. |
| Trial schedule | 14 | 1 | Count B.outer for the handoff to real division. |
| Representatives and prices | 19 | 3 | Keep A.shift, I.zero and P.shift for entrance prices. |
| Verification and settlement | 34 | 9 | Allow B.measure, A.screen, B.share, I.budget, I.stat, I.guard, I.intact, P.precision and I.accuracy. |
| Graph progress | 13 | 0 | Charge any new progress proof below. |
| All other areas | 76 | 76 | Keep even the full query accounting for now. |
| **Total** | **175** | **89** | **Room for 39 other obligations to reach 128.** |

This is a budget for designing a replacement. Each surviving old use, including one hidden inside a new subroutine, consumes a slot. The 39 must cover all additional rules, branches, proof arguments and interfaces. An example spending plan is 10 rules, 6 branches, 0 recursive roles, 5 handoffs and 18 proof arguments. The [strict review](../direct-support/strict.json) would reduce the room to 33 if all six extra charges also applied. A real submission needs a fresh combined ledger from the baseline.

## A sufficient lemma

Take any genuine positive [entrance](../../protocol/README.md#state-and-contract) with connected matching-covered graph, small physical shortfall and no trial above it. Produce in $O(k^2)$ individual queries one of

1. an exact completion,
2. a valid physical input for [division](../../protocol/division.md), or
3. a guarded continuation closing at least $ck$ edges for some absolute $c>0$.

There is no requirement to spend a positive fraction of the residue. All fresh tolerances used by the division routine must stay inverse polynomial in **current** units.

**Reduction.** Charge each continuation to its own closures at $O(k)$ each. There are at most $n^2$ pairs, since the labels persist and division never reunites two groups. The population tree has at most $n-1$ proper divisions and $n$ completions after contracting continuations. Quadratic work per such exit and the existing division bound give $O(n^3)$ in total. This removes the need for the whole weighted trial tree. A weaker sufficient condition would charge the cost of a continuation to $O(k)$ per new closure plus a telescoping potential of total size $O(n^3)$.

## Attempt 1 · trim provisional grants

Let $t=t_0$ be the genuine shortfall tolerance. Normalize on the entire starting residue. Compute entrance prices $p^0$ and a supported matching. Ask one reference to divide the entire residue into consecutive grants $P_j$ of sizes
$$
 a_j=p^0_j+(1-\sum_\ell p^0_\ell)/k .
$$
Read all $k^2$ values. A deviation from $a_j$ above $t/(100k)$ already supplies a measured division on the starting residue. Finish if there is a perfect matching of actual favorites after adding the grants.

Otherwise write $D_i$ for the range across labels of $v_i(P_j)-a_j$. The supported matching has provisional shortfall at most $D_i$. In every grant take the latest prefix $T_j$ among the requests $2D_i/(kt)$ by all readers. They fit since $D_i\le t/(50k)$ and every grant is worth at least $1/(2k)$. Use actual recorded marks, with zero at the start. Read the selected prefixes and keep $U=\bigcup_j T_j$ unallocated. The entire test costs $O(k^2)$ queries.

**What this buys.** Write $r_i=v_i(U)$. Every row has $D_i\le tr_i/2$. If the range of its $k$ trim values is at most $tr_i/2$, removing the trims increases its shortfall by at most that much. Thus if all rows pass, the original supported matching meets the division entrance bound on $U$. A row with $r_i=0$ has zero error. Handle nulls first. Any trim with normalized share range at least $t/(8k)$ now gives a measured exit on $U$.

There is a useful converse. If all $r_i>0$ and **no** trim reaches that range, write $b_i=2D_i/(ktr_i)$ and $b=\max b_i$. Every normalized share in a maximizing row is at least $b$. Every column has an attaining reader whose normalized share is at most $b$. Hence every share lies between $b-t/(8k)$ and $b+t/(8k)$. This proves the shortfall test automatically. In particular, a failed shortfall test implies an observable separation. The problem is preserving a matching on the cake exhibiting it.

### Obstruction 1 · separation without a matching

Take $k\ge4$, empty holdings, the complete graph and a uniform reference on the unit interval. Fix $0<r\le1/(100k)$ and $\Delta=tr/2$. Everyone else values grant 0 at $(1-\Delta)/k+\Delta$ and all other grants at $(1-\Delta)/k$. The full grant table has no matching of favorites. All nonreference requests equal $r/k$.

On the physical prefix of length $r/k$ of each grant let every reader see exactly $r/k$, except that two nonreference readers see $2r/k$ on each grant other than 0. Use positive constant densities separately on each prefix and complement to realize these totals. At least one ordinary nonreference reader remains to attain each latest mark. The two exceptional readers now both require grant 0. Their lead over every other grant is $\Delta+r/k>t(2k-1)r/k$, since $t<1/(2k)$. Neither rematching nor changing the proposed groups can supply the required entrance on this residue. The trim shares do differ. Restoring the original grants loses the amplified scale.

### Obstruction 2 · one deletion per quadratic pass

Even perfect trim agreement can be expensive. Consider the following specific continuation policy. Rotate the reference through the readers. Use the grants and trims above. When all trim shares agree and there is no completion, optimize the trimmed table, use minimal supporting prices and close all edges with slack at least $t/10$ by a [tested payment](../../manuscript/sections/app5.tex#L168-L184). Pay in label order along the concatenated trims, with a final tail of relative mass $t/400$. Continue on the tail. There is no progress safeguard in this policy.

**Claim.** Starting with a complete graph, this policy can spend $\Omega(k^4)$ queries before making a single division.

Maintain exact ties on all open old holdings within each row. Number readers and labels modulo $k$. In rotation $s=0,\ldots,\lfloor k/4\rfloor-1$, when reader $i$ cuts, make $j=i+s\bmod k$ the special grant. Use the preceding example with grant $j$ in place of 0 and **no** exceptional prefix values. The cutter is uniform and all other readers give the special grant the same extra $\Delta$. Every trim is worth $r/k$ to everyone. The old ties imply zero entrance prices. All initial deviations pass, and at least two noncutters compare the special label and want it uniquely.

On the trimmed table in $U$ units the special advantage for noncutters is $t/2$. Give the special label zero price and every other label $t/2$. Then the only positive slack is at $(i,j)$, of size $t/2$. Indeed all noncutters are indifferent on their open sets and the cutter is indifferent among the other labels. After removing that edge, minimum degree on both sides is at least $3k/4$. This implies strict Hall on proper nonempty row sets. Sets of size at most $k/2$ have more neighbors than members, and larger sets see every label. Thus the graph remains connected and matching-covered. A perfect matching witnesses optimality. Every surviving edge lies in an optimum, hence is tight under every optimum dual solution. Connectivity fixes the price differences and normalization gives precisely the prices above.

The prices sum to less than $1/4$. Every payment reading agrees exactly. The surviving old holdings tie again in each row, the missing edge is protected, and the tail lies strictly within the last trim because $t/400<1/k$.

**One fixed profile suffices.** First lay out the successive rounds with constant density on trim prefixes and with the required complementary totals. Within each round all readers have the same uniform normalized density on the trims. The prefix marks are either the start or the end of a trim. The payment boundaries precede or coincide with the start of the final tail. Thus no queried endpoint lies strictly inside that tail. Replace the density inside the tail for the next round, keeping each reader's total there fixed. This leaves every earlier answer valid, including cuts made by earlier references. Iterate a finite number of times and leave the last tail uniform. All densities are positive piecewise constants. The same execution results on that fixed profile. There are $k\lfloor k/4\rfloor$ rounds with $\Omega(k^2)$ fresh grant readings each.

This is a lower bound for the specified rotating policy. It does not rule out adaptive references, other partitions or the sufficient lemma. [Exact arithmetic fixtures](check.py) check the two tables, payment identities and graph paths. The script also builds the nested piecewise-constant profiles for 4 and 8 readers and replays the cuts, trims and price payments from their cumulative values. Run `python3 proposals/flat/check.py` from the repository root. The general argument above supplies the asymptotic claim.

### The same profile finishes in two attempts

Return to the **first** provisional partition before committing any trims. On the constructed profile the special grant is 0. Ask any reader other than the original cutter to make a fresh equal partition of the whole cake in the original order. For every $1\le j<k$, the value of the first $j$ original grants to this new cutter is
$$
 j/k+(1-j/k)\Delta>j/k.
$$
Every interior boundary of the new partition therefore lies strictly before the start of the last original grant. All later modifications of the profile were inside that last grant. Up to its start the $k-1$ noncutters have identical densities. They agree on every new interior boundary, hence on all new grants by equality of totals. Let the original cutter choose first. Everyone else is indifferent. The allocation is exactly envy-free and uses only $O(k^2)$ queries including the first failed partition and all checks. The replay verifies these equalities on the final profiles.

There is a general test here for empty holdings and a complete graph. Whenever $k-1$ rows of the observed value table are constant, the last reader can take a favorite. No information about equality of the measures **inside** any grant is needed. A perfect matching of favorites already detects this case. The new question is how to choose which table to elicit.

## Experiments worth doing next

1. **Keep the cutter until forced to switch.** On the long example every missing edge is incident to the cutter. A fixed cutter can lose fewer than $k$ of these before matching coverage fails. Investigate a stronger dichotomy for one cutter, charging cuts elsewhere only when there are many. A switch needs its own amortized proof. This still leaves obstruction 1.
2. **Choose the reserve and matching together.** Given a bounded number of queried marks per reader per grant, can one choose a trim from each column so that shortfall is small and the result either separates readers or permits bulk closures? Test the asymmetric example first. A winning construction must bound the cost of reading chosen cuts. Reading every candidate mark in every row is already cubic for one pass.
3. **Use the existing terminal trial as a control.** At every genuine call take $m=k$, one modeled reader and no dense recursion. Conditional on the terminal estimates, $O(k^2)$ work buys $\Omega(e/k)$ edge losses or a constant factor of the certificate count, or a stopping result. The two logarithmic potentials give $O(K\log K)$ continuations per phase, hence $O(n^3\log n)$ overall. This isolates the missing logarithm. Can the actual valuation discrepancies force more than the abstract graph proof guarantees? This control keeps much of the audit and has no claimed score.

For the first two directions the test of success is the sufficient lemma, including both obstructions and arbitrary inherited open tables. A new point count should wait for that proof.
