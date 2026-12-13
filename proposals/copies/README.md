# High rank without repeated ballots

**Research candidate for the unrestricted protocol.** At the high-rank stop of the [physical compiler](../compiler/common.md), the same approximate allocation routine used for the main holdings can make many comparable awards for each buyer. We use them either to split the population directly or to pay the prices of a separating assignment. This needs no bound on the number of distinct valuations, no density promise, and no assumed order of protected comparisons.

The point of the [small-group investigation](../elementary/ordered.md) that survives here is the comparison of *counts* of awards. Calling the exact solver once per pile would be unsafe. Two piles can each need $k-1$ people, and $2(k-1)^3>k^3$ for large $k$. Here a copy is just a repeated input to the strictly subcubic **approximate** allocator. The only exact children are the ordinary disjoint groups at the end.

The proposed replacement makes no choices at mixed labels, no repeated ballots, no intermediate ownership changes and no charge to edges closed during this split. It uses a constant number of approximate allocations with a larger population parameter, one possible retry of the offer assignment, and new reasoning about the values of the copies. It still uses the high-rank stop, the price-based approximate allocator and its recursion. This is an alternative to [ballots](../compiler/ballots.md) and the [many-market proposal](../parallel/split.md). There is **no R1 credit** pending an integrated proof and an audit of the new obligations.

## Contract and notation

Start at the same restoration point as the [physical high-rank proposal](../parallel/split.md#1-probe-on-the-unchanged-residue). All real refunds have been paid. The $p$ positive readers among $k$ people have value one on the current cake $U$ in their respective units. Old holdings have a matching of shortfall at most $(1000k)^{-10}$ on open comparisons. Frozen null readers have actual favorites. We need a complete physical split with relative child tolerance $\tau\in(0,1]$ bounded below by an inverse polynomial. We do not have to return a preassigned partition. Keep the inherited cutoff for bounded populations, raised by an absolute constant if needed. Resolve all choices deterministically.

Use these parameters for sufficiently large $k$.
$$
 b=\lceil k^{.94}\rceil,\quad B=\lceil k^{.95}\rceil,\quad
 D=\lceil k^{1/16}\rceil,\quad a=k^{-1/500},\quad H=\lceil aD\rceil.
$$
Stop the ordinary list at $b$, before a simultaneous overrun. Its [recorded statistic](../compiler/rounding.md) has an inverse-polynomial gap $\Gamma_0$ separating two sets of at least $\lfloor b/2\rfloor$ positive readers each. Thus $p\ge b$. In the [compiler accounting](../compiler/common.md#cost-and-termination) all previous peaks through this stop sum to $O(b)$ by the same doubling proof. Stopping sooner only decreases the peak allowed in the batch bound.

Choose a fixed integer $C_1\ge100$ so that $\Gamma_0/4,\tau\ge k^{-C_1/10}$. Set
$$
 C=100(C_1+100),\quad \theta=k^{-C},\quad \xi=k^{-10C},
 \quad L=2000 C,\quad A=\lfloor D/(100(L+1))\rfloor .
$$
These exponents are for proof, not practical recommendations. All costs below have constants allowed to depend on the fixed precision exponents. Round the cake into halves $G,F$ with all masses and the $F$ statistic moment accurate to $\xi$ by [direct rounding](../../manuscript/sections/app5.tex#L231-L250). Both have value between $1/3$ and $2/3$ in each positive row. The two lists on $F$ retain a gap at least $\Gamma_0/2$.

## 1. Get a list of comparable awards

Call the [ordinary variable-precision allocator](../../manuscript/sections/app5.tex#L368-L377) on $V_0=G$ from empty holdings and complete comparisons, with **$D$ copies of each positive buyer**. Use the same rule on each nested $V_t$ below, through $t=L$. These are provisional awards on a separate piece, independent of the graph of old holdings. The algorithm simulates each copy by querying the real buyer. Use population parameter $K=kD$ and a fixed exponent giving relative error at most $\xi$. Even a bound counting every copy's query separately fits.

Write $s_{it}$ for the least value to $i$ of its $D$ awards in call $t$, in the original units on $U$. Every one of its copies values every award at most $s_{it}+\xi v_i(V_t)$ by approximate envy-freeness. Moreover
$$
 \frac{v_i(V_t)}{2pD}\le s_{it}\le\frac{v_i(V_t)}{D}.
$$
The lower bound follows by summing comparisons with all $pD$ awards. The upper bound uses just $i$'s own copies.

For each $t<L$ set aside exactly $H$ of the $D$ awards per buyer to form $V_{t+1}$. Select them so $v_i(V_{t+1})\le 4a v_i(V_t)$ simultaneously. The other awards at this level are available for use, disjoint from every later level. In each row $V_{t+1}$ is positive since it includes at least $H s_{it}$ of that reader's own awards. In particular $s_{iL}\le(4a)^L\le\theta$. All future calls use actual pieces and recorded seams.

**Selection proof.** For one reader, scale the award values by $D/(2v_i(V_t))$ to get weights $w_j\in[0,1]$ of sum $D/2$. Sample a uniform $H$-subset independently within each buyer's $D$ awards. Joint inclusion of any $r$ specified awards has probability at most $(H/D)^r$. Expanding the product for $2^{\sum_{\rm selected} w_j}$ gives expectation at most
$$
 \prod_j(1+(H/D)(2^{w_j}-1))\le \exp(H/2).
$$
Here $2^w-1\le w$ on $[0,1]$. The probability of exceeding $2aD$ is at most $\exp(H/2)2^{-2aD}=o(1/k)$. Union bound and finite search give the deterministic choice. All readings are already available.

**Why adjacent values cannot drop too fast for many people.** This uses one specific property of the *implementation* of the approximate solver, beyond its stated small-envy guarantee. Put the reserved awards in owner order and require a first grid boundary between owners. In the [first market grid](../../manuscript/sections/app5.tex#L396-L418), interrupt the append rule at those boundaries. An interrupted cell still obeys the price cap, and there are at most $p$ extra appends. Inside a recorded ordered union use the known seams. No fine grid on each original component is required.

Let $u_i$ be the first equilibrium utility of a copy of $i$ on $V_{t+1}$, scaled to $U$ units. Identical copies have the same utility by the unit budgets and the price formula. Each copy's **final** holding is worth at least $u_i/2$ to it. Indeed its own first label permanently keeps a grant worth at least $9u_i/10$ in the [top-round floor proof](../../manuscript/sections/app5.tex#L512-L520). Its final comparison to that label loses at most $\xi v_i(V_{t+1})$, and $u_i\ge v_i(V_{t+1})/(pD)$. This proof works through rematching.

The reserved goods originating from $i$ have total first-market price at least $H s_{it}/u_i$, since they are a union of goods. The price of all goods is $pD$. Consequently
$$
 \sum_i \frac{s_{it}}{s_{i,t+1}}\le \frac{2pD}{H}\le 2k/a.
$$
Exclude from the numerical construction any row with a ratio above $A$ at any step. There are $O_L(k/(aD))=O_L(k^{.9395})=o(b)$ such rows. Exclusion applies only to finding coefficients. These people still receive physical awards and have all comparisons protected.

## 2. An integer choice or a way to carry prices

Set $m=\lfloor b/10\rfloor$. The following calculation on the measured positive numbers $s_{it}$ needs no queries. It gives one of the following.

* A vector $z$ of integers with $|z_t|\le A$ such that $z\cdot s_i>\theta$ for at least $m$ readers and $z\cdot s_i<-\theta$ for at least $m$ others.
* For every $t<L$, integers $a_{tu}$ for $t<u\le L$ with $|a_{tu}|\le A$, such that
  $$
    e_{it}=s_{it}-\sum_{u>t}a_{tu}s_{iu}
  $$
  has magnitude at most $2\theta$ except for $O_L(b)$ rows per $t$. Put $e_{iL}=s_{iL}$.

To see this, start each $t$ anew with all nonexcluded rows and residual $y_i=s_{it}$. For $u=t+1,\ldots,L$, maintain $|y_i|\le s_{i,u-1}+\theta$ on the retained rows. Try integers $q=-A,\ldots,A$. If $y_i-q s_{iu}$ gives both signs in the first outcome, return the corresponding integer vector immediately. Otherwise choose the **first** $q$ with fewer than $m$ residuals above $\theta$. It exists by the adjacent ratio bound. At the preceding integer fewer than $m$ residuals were below $-\theta$, or we would have returned a split. If $q=-A$, the initial lower bound already holds. Remove those two sets of fewer than $m$ rows, set $a_{tu}=q$, and subtract $q s_{iu}$. The new residual lies between $-s_{iu}-\theta$ and $\theta$ in every retained row. At the last step it has magnitude at most $2\theta$.

This is the crucial alternative. An integer relation can use **all later calls**, even if the ratios at every single transition vary. No classification by concentration of adjacent ratios is needed.

## 3. If counts separate, let people choose

Offer each buyer two ways to take some of **their own** awards across levels. The first takes $\max(z_t,0)$ whole awards at level $t$ and the second takes $\max(-z_t,0)$. The difference in the two numerical values is $z\cdot s_i$. Any buyer evaluates a rival using the same counts at no more than that buyer's own numerical value for those counts, up to $(L+1)D\xi$. The actual own value is at least the numerical one. We must also break ties for readers outside the two witness sets.

On $F$ take twenty further pieces of rates $k^{-C-4j}$, $1\le j\le20$, and a tail $W$ of rate $w=k^{-2C}$, using a single direct rounding with error $\xi$ in $F$ units. On each of the twenty pieces run the same $D$-copy allocation from empty holdings. Let $f_{ij}$ denote the minimum own value on piece $j$ as before. For large $k$,
$$
 k^{-C-4j-2}\le f_{ij}\le 2k^{-C-4j}/D .
$$
Add $h_j$ of the buyer's own copies from piece $j$ to the first choice, with common integer counts $0\le h_j\le D$. The total perturbation is less than $\theta/2$ in every row. For any two distinct count vectors, the first differing coordinate dominates all later ones in each row. Their values differ by at least $\tfrac12 k^{-C-82}$. A reader can therefore forbid at most **one** vector by requiring
$$
 \left|z\cdot s_i+\sum_j h_j f_{ij}\right|>k^{-C-84}.
$$
Since $(D+1)^{20}>k$, finite search finds a common vector. This makes no continuity assumption about the distribution of market utilities.

Every buyer takes the preferred numerical choice. The two sides retain at least $m$ readers each. At their own choices all positive buyers have shortfall at most $(L+21)D\xi$ in these awards, and lead any opposite choice by at least $k^{-C-84}-(L+21)D\xi$. Indeed the numerical alternatives bound **every** rival taking the corresponding counts. Put all unused cake except $W$ back in the main piece. Proceed to section 5.

## 4. Otherwise use the relations to pay prices

Before making any payment, designate one available award per reader and level for possible fractional use in the first attempt. Call their union $J$. These are outside the nested reserves and disjoint over levels. Keep all other available awards separate. There are at least $D-H-1$ others per buyer per level.

### Obtaining the prices

The first attempt uses the statistic on $F$, precision parameter $P=C_1$ and list size $R=b$. In the only possible retry the offer region is $F\cup J$, $P=C$, $R=B$, with a new statistic specified below. In both cases the normalized statistic gap is $\Gamma\ge k^{-P/10}$, with at least $\lfloor R/2\rfloor$ buyers on either side. The region has value at least $1/3$ in every positive row.

Use direct rounding to set apart offer stock of rate $\alpha=k^{-20}$ and a tail $W$ of rate $w=k^{-P/2}$ on the offer region. Preserve both masses and the stock statistic moment to $k^{-2P}$ in that region. The stock means retain the two lists on opposite sides of the original midpoint with at least $\Gamma/4$ distance. The stock has value between $\alpha/4$ and $2\alpha$ in original units. The tail has value between $w/4$ and $2w$.

Use the [three assignments on whole offers](../directed/assignment.md#two-whole-offers-per-buyer) in units $s_{i0}$. Specifically, if the statistic is $Q$ and midpoint is $z_0$, make $p$ items each of rates $(1\pm(Q-z_0)/2)/(2p)$ on the stock. Require mass accuracy $\Gamma/(1000p)$ in stock units only in the $2\lfloor R/2\rfloor$ designated rows. Values in every row are measured. The same argument works at the present scales. Each listed buyer prefers every item of the correct sign by more than $g=\alpha\Gamma/(100p)$ in its units, using $s_{i0}\le1$.

For clarity, support one maximum assignment in each sign by prices with minimum zero. In each family the best net value lies between the lowest and highest raw value in that row. Shift the plus prices by the midpoint of a largest gap of the $p$ net differences in $[-g,g]$, using the endpoints too. Each buyer takes its assigned item of the preferred family. All cross comparisons have net lead at least $g/(p+1)$. Assign the remaining $p$ items by one supported assignment. With both items $O_i$ and the sum $h_i$ of their prices, translated to minimum zero,
$$
 v_i(O_i)-v_i(O_j)
 \ge s_{i0}\left(h_i-h_j+\frac{g}{p+1}\mathbf 1_{\rm opposite}\right).
$$
Since $s_{i0}\ge1/(6pD)$, every raw offer value is at most $12pD\alpha$ in its row units. Comparison with a minimum-price item bounds each price spread by this same quantity. Thus $0\le h_i<1$ for large $k$. Both sides contain at least $\lfloor R/2\rfloor$ buyers.

### Rounding whole counts while preserving all prices

For buyer $j$ initialize $q_{j0}=-h_j$ and $q_{ju}=0$ at all later levels. In increasing order of $t$ choose a deviation $d_{jt}$.

* If $|e_{jt}|\le2\theta$, round $q_{jt}$ to the nearest integer, so $q_{jt}+d_{jt}$ is integral and $|d_{jt}|\le1/2$.
* Otherwise set $d_{jt}=\operatorname{sign}(e_{jt})$. Only this case may need a fractional award.

Give $j$ the nominal number
$$
 n_{jt}=\lfloor D/3\rfloor+q_{jt}+d_{jt}
$$
of its own copies at this level and update $q_{ju}\gets q_{ju}-d_{jt}a_{tu}$ for all $u>t$. Since $|q_{jt}|\le1+LA$, these counts lie between zero and $D/2$ for large $k$. Each can use the ordinary available copies, plus at most one fractional copy. All nominal counts are fixed before the fractional cuts. No cut outcome affects later counts.

For **every** observer $i$, the value computed from $j$'s counts is precisely
$$
 \sum_t n_{jt}s_{it}
 =\lfloor D/3\rfloor\sum_t s_{it}-h_js_{i0}+\sum_t d_{jt}e_{it}.
$$
On an exceptional row $i$ at level $t$, the quantity $(d_{it}-d_{jt})e_{it}$ is nonnegative against every rival. On an ordinary row it is at least $-4\theta$. Thus in the payment comparison the terms $-h_j s_{i0}$ cancel the offer prices and the total loss is at most $4(L+1)\theta$ before physical errors.

Use whole copies for integer counts. For a fractional remainder $f$, choose one more own copy and cut a subset with value within $k^{-2P}$ of fraction $f$ of that copy for every positive observer, in $U$ units. This adds at most $2(L+1)k^{-2P}$ to a comparison error. The whole-copy bounds, including the fractional copy, cost at most $(L+1)D\xi$ more. No unknown valuation is substituted for an actual reading. All held pieces go to their specified buyers.

### One possible retry, on the same copy allocations

There are $O_L(b)$ exceptional cuts. Direct rounding at $O(k^2\log k)$ each might exceed a $k^2 b$ charge. Use the [online list](../compiler/rounding.md#online-separation-proof) as in the [scalar transfer procedure](../parallel/split.md#paying-exceptional-boundaries-and-handling-the-only-restart) with one change of region.

On the first attempt all fractional candidates come from the designated copies in $J$. Use a fresh list across those cuts on **$F\cup J$**, with errors $e_o=k^{-2C_1}$ and $e_f=e_o/(1000k^3)$ in normalized units on this entire region. Start with one positive row and statistic $1/2$. At a proposed cut require error at most $e_f/4$ in the listed rows by private blocks on the copy, then test every row to $e_o$. Normalizing the construction on the copy only strengthens the bound. Omit null constraints there. Use the whole-region normalization for the test and extend each failed signed difference by zero. Retry only a failed cut. If a test fails, append the failing reader and update the statistic by the [ordinary insertion rule](../compiler/common.md#the-list-used-by-the-control-rule).

On reaching $B$ readers, discard the provisional offers, tail and fractional cuts. All remain available. The new statistic on $F\cup J$ gives a gap at least $e_o/(20 k^2(k+1))\ge k^{-C/10}$ with $\lfloor B/2\rfloor$ readers on each side. Redo the offers once on $F\cup J$. Every copy in $J$ is now excluded from payment. Use fresh fractional boundaries among the other copies by direct rounding. This is possible since all nominal counts are at most $D/2$. The same precomputed integer relations apply to the new prices. If $p<B$, the list cannot reach the retry threshold and the first attempt finishes. There is no second bank of copy allocations, no assertion that the new statistic transfers to a different piece, and no second retry.

On success the bonus awards consist of both offers and the payments. In all positive rows the total error is less than $k^{1-P}$ and the lead against the other side exceeds $10w$ for sufficiently large $k$, since
$$
 s_{i0}g/(p+1)\ge\alpha\Gamma/(600p^2D(p+1))\gg k^{-P/2}.
$$
The unused cake except $W$ joins the main piece.

## 5. Return to the real labels

The main piece includes all of $F$ apart from the small stocks and tail removed there. Its value in every positive row is at least $1/4$. In particular in a retry it loses at most the **whole** value of the stock and tail made on $F\cup J$. The $k$ original labels and their old holdings have been untouched. The restored $N^{-10}$ shortfall with $N=1000k$ meets the ordinary $3N^{-8}$ relative entrance condition here.

Use one ordinary allocation on the main piece with the old holdings and positive labels, error at most $\xi$ in $U$ units. Freeze null holders at their actual favorites. The top-round floor in the cited allocator gives each positive agent a gain of at least $1/(8k)$ over its best old positive open label, so the old shortfall bound protects it against all frozen labels too. Attach each physical bonus to the label now won by its buyer. Every comparison with a positive holder adds the corresponding bonus comparison, regardless of the change of label.

In either branch the shortfall on open positive edges is below $\tau w/100$ and the cross advantage exceeds $v_i(W)$ in every positive row. Here $w=k^{-2C}$ for the integer choice and $w=k^{-P/2}$ for price payment. The physical bound $w/4\le v_i(W)\le2w$ holds for both. All earlier protected edges retain their guards, since the additions are from the old available cake. Give the two positive groups the two halves of $W$ by direct rounding to error $1/8$ in normalized $W$ units per row. Each receives at least $3w/32$ in its own members' rows, giving the required relative tolerance. If the entrance requires a **summed** tolerance, the same inequalities hold after multiplying the shortfall by $k$, by the slack in the exponents. Frozen nulls can form a separate finished group. This is a physical division into disjoint children with no outstanding transfers.

## 6. Individual query budget

Let $s$ denote the population outside the largest actual child. It is $\Omega(b)$ in every case and $\Omega(B)$ after a retry, including when the largest group is frozen.

| Operation | Worst-case individual queries |
|---|---:|
| $L+1$ copy allocations, plus at most twenty for breaking ties | $O((kD)^{2.76}\log(2k))=O(k^{2.9325}\log(2k))$ |
| Main allocation and direct stock or tail preparation | $O(k^{2.76}\log(2k)+k^2\log(2k))$ |
| Whole offers with $R$ listed rows | $O(k^2R)$ |
| First exceptional cuts, including failures | $O_L(k B (b+B))=O_L(k^{2.90})$ |
| Direct exceptional cuts only after a retry | $O_L(k^2 b\log(2k))=O_L(k^2B)$ |

The [private-block bound](../../manuscript/sections/app5.tex#L315-L333) uses $\max(1,\lfloor\log_2(k)/100\rfloor)$ levels and a sufficiently large **constant** number of blocks at the fixed exponents. At most $B$ listed rows occur per color, giving $O(k)$ per constrained moment including published ends. For one exceptional cut there are $O(B)$ moments and every failure increases the list. For the stock there are $O(kR)$ moments. All numerical searches on measured tables are free in the query model. All physical ends needed by subsequent calls are recorded. The copy allocator's grid and split calls count public ends, with $p$ additional first-grid interruptions per level. Existing seams do not need rereading under the [ordered-piece convention](../../manuscript/sections/app5.tex#L8-L20).

Thus the replacement costs $O(k^2s)$ with the earlier compiler attempts included. The [inherited phase sum](../../manuscript/sections/app4.tex#L229-L248) would keep the protocol within $O(n^3)$ individual Robertson–Webb queries. All statements here are conditional on the same fixed-label allocator, rounding and compiler contracts, including the strengthened use of the allocator's first-market utility floor proved in section 1.

## What would actually disappear

Compared with the [scored parent](../direct-support/README.md), the high-rank split would no longer inspect the two audiences of each mixed label, attach choices there, close a subset of their comparisons and repeat on a smaller tail. Nor is there a need for the [alternate proposal's continuation analysis](../parallel/suffix.md) through a sequence of rematched prices. All comparisons of the bonus are established between buyers before the main matching is known.

The cost is substantive. The routine still uses private rounding, online insertion, support prices and recursive approximate allocation. It adds the nested selection, a bound on utility ratios, integer relations, an explicit tie-breaking construction, payment by counts and a possible offer retry. The [current ledger](../direct-support/change.json) removes the top-round floor proof (P.floor) and adds the full-batch charge (P.ballot). This candidate needs P.floor again and no longer needs that batch charge. Those two changes alone would cancel. The new obligations still need a full audit. Counting ballot deletions without charging those additions would be misleading. No proof of lower total R1 complexity is claimed.

[Finite checks](check.mjs) verify the numerical alternatives, the payment identity, the tie-breaking bound and the exponent arithmetic. They do not verify the entire Robertson–Webb protocol or the imported market theorem.
