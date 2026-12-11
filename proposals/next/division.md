# A market with one remaining piece

This is a proposed local replacement for the allocation rounds in [app5](../../manuscript/sections/app5.tex#L425-L522) and the [grid handoff](../../manuscript/sections/app3.tex#L427-L433). The division compiler remains separate. The construction changes the approximate allocator from a binary tree to one chain of length linear in the requested precision exponent. The high-rank routine also has an independent use of allocation from empty holdings. This matters for scoring.

## Statement

Keep the assumptions, floor and alternative entrance of [the approximation lemma](../../manuscript/sections/app5.tex#L368-L379). For sufficiently large original population parameter $k$, the proposed chain achieves shortfall at most $k^{-b} v_i(U)$ with

$$
O\big((1+b) k^{11/4+1/100}\log(2k)\big)
$$

individual queries. This estimate uses the same grid, stack rounding and quadratic correction as the manuscript. The improvement in the dependence on $b$ makes no change to the required cubic exponent. Throughout, $k$ stays fixed, including when there are fewer positive buyers. Give price-zero goods directly to any active label, since all active measures vanish on them.

## Nested spending prefixes

Use the [equal-budget market and whole-cell stacks](../../manuscript/sections/app5.tex#L385-L423). Write $u_i$ for the utility of buyer $i$ and $g_i\in[1-P,1+P]$ for her stack price. Her stack goods maximize her value per price, so a whole stack cell of price $p$ has value $p u_i$ to her and at most $p u_h$ to each observer $h$. As in [the original round](../../manuscript/sections/app5.tex#L425-L433), fix

$$
a=10^{-5} k^{-1/100},\quad B=k^{1/4},\quad
s=\frac{a}{10^4B^2},\quad P=\frac{a}{10^6B\sqrt{k}},
\quad \gamma=\frac{a}{10^6k^{10}}.
$$

Let $M$ be the current matching with additive support $q$ in the grid utility units, where $0\le q_j\le a/20$. Set $t_i=1-4a+q_{M(i)}$ and $D=sB+3P$. Stack $i$ supplies a prefix to label $M(i)$ and releases the rest to the next market. Always measure the prefix in **the old stack prices**. Initially keep the shortest whole-cell prefix reaching $t_i+D$. Its complement has price at least $g_i-t_i-D-P>a$, by $D<a/1000$ and $P\le a/10^6$. Even when the prefix later contracts, its price will be at least $t_i-P$ in the fractional accounting, and no released whole or partial cell will lie outside the last $6a$ of stack price, including all cells touching that suffix.

Choose the cyclic order's starting boundary so that these enlarged tails, unioned over all stacks, are worth at most $150a\log(2k+2)v_h(U)$ for each observer $h$. To see existence, independently choose a uniform point in each price circle and move forward to the next cell boundary, used as the end of the stack. The enlarged tail has price at most $6a+2P$ and each cell is included with probability at most $(6a+3P)/g_i\le 9a$. In a fixed row, independent contributions have sum of expectations at most $9a v_h(U)$ and each is at most $7a u_h\le 7a v_h(U)$. The [exponential bound](../../manuscript/sections/app5.tex#L437-L445) with scale $7a v_h(U)$ gives failure probability at most $\exp(9(e-1)/7)(2k+2)^{-150/7}$, allowing a union bound. Among the finitely many choices of boundaries minimize the maximum over observers of the enlarged-tail value divided by that observer's total. This finite comparison requires no logarithm of an oracle value.

## Append releases to the next market

Pool all initial complements in the new piece $R$. Construct a grid of cap $P$ on it, forcing a seam between stacks as in the [original reserve estimate](../../manuscript/sections/app5.tex#L447-L454). Each old owner's retained part in this initial reserve is worth at least $a u_i$ to her. Let $u_i^*$ always denote the current utility on the new grid and $r_i=u_i/u_i^*$. Since the initial parts are disjoint unions of new goods and their total price is at most $k$,

$$
a\sum_i r_i\le k.
$$

Every buyer is positive on $R$. As new goods are appended we keep every existing good unchanged. The market monotonicity argument [for adjoining supply](../../manuscript/sections/app5.tex#L405-L408) applies to the pure equal-budget market as well. Indeed the buyers with maximal old-to-new utility ratio greater than one would retain exclusive demand for their old expenditures at a higher price, exceeding their combined budget. Thus all $u_i^*$ weakly increase and all $r_i$ weakly decrease.

At each update compute the following target prefix for each stack from the current ratios.

- For $r_i>B$, take the prefix of price $t_i+D$. If a boundary cell is fractional, use [direct two-color rounding](../../manuscript/sections/app5.tex#L231-L251) within that cell with error at most $\gamma$ times its value in each row. Keep that actual set for every repeated request at this price.
- For $r_i\le B$, take the longest whole-cell prefix of price at most $t_i+sr_i$.

Append all newly released material and repeat until the targets agree with the kept grants. A change of target can only shrink a grant. On a transition from the capped to the uncapped target, $t_i+sr_i\le t_i+D-3P$, so the new prefix excludes the entire formerly fractional cell. The remaining part of that cell is available as a recorded ordered piece, even if its first split was disconnected. Each old cell is released at most once as a whole or in at most two parts. At most $k/(aB)$ stacks ever require direct rounding, by the initial ratio bound. There are finitely many updates, with all changes and all tests of stability determined by measured data. No appeal to convergence of a numerical iteration is needed.

Every released portion has endpoints and all component values already public. Treat the possibly disconnected output of direct rounding as one ordered piece. To append it, if every row's remaining total is at most its current threshold, append the entire remaining portion as a single good without a query. Otherwise use the earliest feasible mark of value $P u_i^*$ in any row with a feasible target, using this same frozen vector of utilities for all rows, and update the pure market after each new good. Use recorded endpoints on equality. The threshold is positive in each row. At the chosen mark all rows have value at most their threshold by monotonicity of cumulative values, regardless of legal plateau replies. Old prices can only decrease and each new good has price at most $P$. An attaining buyer could add the entire new good to her previous allocation, so every step attaining a threshold increases the log-utility objective by at least $\log(1+P)$. Since $a u_i/k\le u_i^*\le v_i(U)\le k u_i$, all such steps together number $O(k\log(2k)/P)$. This bound holds across every update.

Thus every step using fresh queries in the append phase costs $O(k)$ and attains a threshold. Apply the same zero-query endpoint rule during the initial augmented-market grid construction, with its own thresholds and forced seams. The number of inherited cells is immaterial for query counting. All active rows know their endpoint values. Sorting, stack binning, computing equilibrium supports, summing over disconnected pieces, testing stability and handing off the current grid require only those values. A split cell is rounded using its recorded ordered components, with no new charge per inherited component. The same buyers remain active throughout the chain. If an outside consumer needs a public reading at a newly created endpoint, charge it within the $O(k)$ cost of publishing that endpoint when first created. No later consultation requires a fresh scan by query. The round's cost is therefore

$$
O\left(k^2\log(2k)/P + k^3\log(k/\gamma)/(aB)\right).
$$

The second term pays once for each attempted split, even if its retained part is subsequently released. The equilibrium solves and combinatorial searches may be expensive in arithmetic.

## Close the induction

At the stable grid use the final ratios. Write $d_i$ for the grant's nominal price less $t_i$, with the ideal fractional price for a split. For $r_i\le B$, $|d_i-sr_i|\le P$. For $r_i>B$, $d_i=D$ is maximal. In every observing row the error from realizing the fractional boundary is at most $\gamma P u_h$. Thus the [same correction](../../manuscript/sections/app5.tex#L478-L501) with $\Phi(x)=x^2/(2s)$ works. The corrected advantage of $M(i)$ over $j=M(h)$ is at least

$$
r_i(d_i-d_h)-\Phi(d_i)+\Phi(d_h)-2\gamma P r_i .
$$

For the uncapped case, the first three terms are the difference of the squares $(d_h-sr_i)^2$ and $(d_i-sr_i)^2$ divided by $2s$. For the capped case replace $r_i$ by $B$ for a lower bound since $d_i\ge d_h$, then use $d_i-sB=3P$. The total shortfall is at most $5kP^2/s+2\gamma Pk/a<a/1000$, and $\Phi$ has range less than $a/1000$ over all deviations. Rematch and support the corrected table, transfer the column correction back and translate to minimum zero. This gives the next entrance with range below $a/20$. All previous fixed labels keep their physical grants. Pass $R$ with precisely the measured grid supporting this correction.

There is just one remaining piece at each round. Each positive observer values it at most $\lambda=150a\log(2k+2)$ times her previous total, so for sufficiently large $k$, $\lambda\le k^{-1/200}$. After $\lceil200(b+1)\rceil$ rounds assign the rest arbitrarily with the current supported matching. The shortfall is bounded by $(1+a/20)\lambda^{\lceil200(b+1)\rceil}v_i(U)\le k^{-b}v_i(U)$, and summing the displayed query bounds proves the claim. The [floor argument](../../manuscript/sections/app5.tex#L519-L520) still applies because the first grant to $M(i)$ is worth at least $(1-4a-P-\gamma P)u_i$ to $i$. No positivity of any particular subcell in a nonowner row is required. With a single positive buyer one unit of demand clears all positive goods, and all estimates keep the original parameter $k$. For bounded original populations the existing direct-rounding cutoff remains in force.

## Audit of common rounding

The [proposed batch rule](../pass30/report.md#L250-L268) works with the [original private-block lemma](../../manuscript/sections/app5.tex#L315-L333) unchanged. This avoids any need for a new switch theorem or a change to the direct-rounding subroutine. It also works if the batch size is just the linear dimension of the rate span, computed once per attempt, capped by the number of colors. The argument here uses the proposed size $w=\lceil k^{1/40}\rceil$.

For $m=O(k)$ original colors of rates $f_j$, let $d$ be their span dimension. The [rate decomposition](../../manuscript/sections/app3.tex#L371-L382) gives $d=O(H+1)=O(w)$ even if all exceptional refunds remain present. At each step let $J$ be the pending set and $K$ its complement within $J$ after removing the next batch. Write $h_j^J=f_j/\sum_{i\in J} f_i$ on a positive denominator and $h_j^J=1/|J|$ otherwise. On the current remaining cake use rates $h_j^J$ for the assigned batch and one further color of rate $p=\sum_{j\in K}h_j^J$ if $K$ is nonempty.

For $j\in K$ one has $p h_j^K=h_j^J$. If the $J$ denominator vanishes, $p=|K|/|J|$. If only the $K$ denominator vanishes, both sides equal zero. The $K$ targets span dimension at most $d+1$ by common division and one zero-set indicator. As in the [one-color argument](../../manuscript/sections/app5.tex#L283-L291), take a basis of maximal absolute minor from these targets so every coefficient has magnitude at most one. Preserve the mass of each assigned color and the selected basis moments on the continuation. The identity above makes the new conditional target differ from the old one by at most $(d+1)$ times the moment error. The final batch has no continuation. Every color sees at most $m$ steps, so errors per moment $\eta/[2m(d+2)]$ and $\delta/[2m(d+2)]$ fit the original allowances. In a cleanup use the original row normalizations on $U$, even when its subset has tiny or zero mass.

Use $R$ representative rows, counting designations as in the original compiler. There are $D'=O(wR)$ moments, each color uses at most $R$ rows, and $R<k^{0.95}$ before a cut. Use the private-block lemma to a further factor of four inside the stricter tolerance. Its per-block bound is $O(kD'+RD'2^{\ell})=O(kwR)$ for $\ell=\max(1,\lfloor\log_2(k)/100\rfloor)$. The accuracy exponents are absolute, so the block count is bounded. Test **all the same moments** in the remaining rows before accepting a batch. For a failed test the difference from a representative exceeds half the ordinary tolerance on a signed step function of magnitude at most one on the original cake, extended by zero outside the current remainder. Its boundaries are among the recorded rate boundaries and published endpoints. Summation by parts gives the same inverse-polynomial prefix separation as [the original refinement](../../manuscript/sections/app5.tex#L346-L361), with the polynomial atom bound verified below.

For a full attempt, including a possible cleanup, there are $O(k/w)$ successful batches. Sum the actual peak row counts over attempts up to the last below-cutoff peak $R_*$. These sum to $O(R_*)$ since [each restart](../../manuscript/sections/app5.tex#L668-L678) at least doubles the preceding budget and overrun before it is at most a factor of two. For a single large initial budget use actual counts throughout, as in [the null-group analysis](../../manuscript/sections/app3.tex#L440-L447). Every failed batch refines a persistent partition. There are $O(R_*)$ failures in all, including a final cutoff crossing. Thus the combined query bill and the number of newly published endpoints are bounded respectively by

$$
O(k^2R_*+kwR_*^2)=O(k^2R_*),\qquad
O(kR_*+wR_*^2)=O(kR_*).
$$

In particular the logical atom count stays polynomial. A change in the absolute prefix-gap exponent can be made before choosing the [compiler accuracies](../../manuscript/sections/app5.tex#L650-L666). Retain all restart, designation, cleanup, and prescribed-division obligations. The low-rank cost still uses the minority guarantees. The high-rank stop can [pay for the failed attempts](../../manuscript/sections/app3.tex#L448-L454), the $O(\log(2k))$ market invocations at fixed accuracy exponent, and the refund initialization within $O(k^{2.95}+ke)$, with $e$ the newly closed incidences. The global compiler charge therefore stays cubic under the manuscript's accounting.

At the [final high-rank reserve](../../manuscript/sections/app5.tex#L605-L614), apply direct two-color rounding with half rates and mass tolerance $1/8$ of that reserve in every positive row. This costs $O(k^2\log(2k))$ inside the high-rank allowance and gives each group at least $3/8$ of that reserve in each positive row. Every protected comparison already covers its full value. The new child shortfall is at most $3\epsilon/[(3/8)(\rho-\epsilon)]\le\tau_{\rm next}$ by the [original accuracy conditions](../../manuscript/sections/app5.tex#L533-L544). All-null and frozen rows require no rounding guarantees.

## Accounting and remaining uses

- The internal binary call and its binary error recurrence disappear. A fair comparison charges a new repeated release rule and a proof that the prefixes really are nested and stabilize. The grid-growth argument uses the same log-objective method as `P.market`. Preserve `A.market`, `A.stacks`, `A.reserveGrid`, `A.spend`, `A.correct`, `B.spend`, `R.reserve`, `I.grid`, `I.floor`, `P.stacks`, `P.reserveGrid`, `P.correct` and `P.floor`. If retiring `P.binary`, explicitly account for the remaining one-chain error and query estimate.
- Crucially, [unused high-rank options](../../manuscript/sections/app5.tex#L568-L581) still require a fresh-holdings allocation, attached by actual winner, with a separate error and the treatment of rows null on that union. Even though it sits outside the market recursion, it consumes the same contract. Keep `A.merge`, `P.merge` and, under the last-use rule, `R.left`. The originally indexed market range omitted this consumer. The unary market improves the precision dependence, and adds two net duties in [the comparison](market.json).
- The uniform batch rule replaces the exceptional-first operation `A.exceptional` and eliminates the proportional endgame `A.proportional`. Charge `A.batch`. Retain `I.rates`, `P.moment`, `P.switch`, `P.privateBlock`, `P.restart` and the other compiler obligations. The combined comparison keeps `P.exceptional` because the bound on the rate dimension and the failure cost are essential. The local saving for section 7 is one point, compared with two under its original convention. Neither reading removes the prescribed split or the mixed-label option argument.
- A single positive buyer inside a large market is covered above. The [endpoint audit](leaves.md) treats the other entrances.

## Two failed shortcuts

**Discard the separate option allocation by returning complements locally or pooling them.** Take an even number $k$ of positive agents, equally divided between signs, the complete graph, equal old holdings, and the first [partner round](../../manuscript/sections/app5.tex#L593-L605). There are $m=k^2/2$ pairs, $m/k$ per label. Use a binary statistic with means $3/4$ and $1/4$ on a piece $T$ worth $\alpha$ to all. Use exact realized values of the [two rates](../../manuscript/sections/app5.tex#L554-L566) at midpoint $1/2$. Each row values its favored arm at $u=9\alpha/(16m)$ and the other at $w=7\alpha/(16m)$. These values are realized by splitting each statistic cell into subintervals in the indicated proportions, with constant row densities on that cell. The numerical offer at every label is $(m/k)u$ in every row. Equal grants on the main piece meet the approximation and floor requirements, and can be made with the same statistic means.

Returning the unused arms to their own labels gives every row identical values across labels. Every intended witness gap disappears. Pooling the unused arms at one label makes it the unique favorite of every row, even allowing a rematch. Before pooling the range is at most $(m/k)(u-w)$ and the pool adds at least $mw$ to that label in each row. This local example uses exactly the promised input and output inequalities of the component routines. It rules out these two deductions from their contracts. A different allocation exploiting additional structure is still conceivable.

**Use the prefix gap directly on a child reserve at every restart.** Keeping a statistic instead of making the [two offer families](../../manuscript/sections/app5.tex#L704-L756) would have to recover a fresh precision scale somehow. For example let $v_i$ have density $1+z_i f$ on a unit interval, where $f$ is $+1$ on the first half and $-1$ on the second, with $|z_i|\le x<1/2$. On every common subset of positive length each normalized density, relative to normalized length there, lies between $(1-x)/(1+x)$ and $(1+x)/(1-x)$. Thus any two means of any statistic in $[0,1]$ differ by at most $4x/(1-x^2)$. Prefix observations can still separate $k$ distinct rows at scale $\eta$ by taking $z_i$ at spacing $4\eta$ and $x=2k\eta$. For the permitted prescribed input $\beta=\Lambda^{30}$, [the accuracy choice](../../manuscript/sections/app5.tex#L650-L664) gives $x=2k\Lambda^{40}/P_0^3$. No choice of common reserve can promote these differences to the scale $\Lambda^{30}$. Thus a general claim that conditioning the observed statistic suffices to renew the prescribed margin fails. This does not rule out a different invariant or a separate source of cross-group advantage.
