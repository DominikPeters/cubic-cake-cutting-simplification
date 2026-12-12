# Whole copies and two choices

**Independent alternative, excluded from the main score.** The [joint comparison](split.md) bypasses the whole integer alternative. Here we ask whether the older construction could avoid its retry on its own terms.

**Proposed replacement for sections 3–6 of [the copies construction](../copies/README.md).** Keep its contract, allocation of copies, and integer alternative in sections 1–2. The replacement covers arbitrary positive active valuations. It removes all fractional payments, the boundary list and its overrun, the reserved awards for a retry, the retry itself, the common price shift and the final assignment of unwanted items. The analogue of the exceptional rows still enters the numerical calculation.

The key is to identify all exceptional readers **before** making the offers. A small enough list of readers can rate every item of one sign almost identically. Use a constant score on such a row in each of the two support calculations. That reader must win a zero-price item on each side. A zero price at the start of the payment procedure guarantees whole counts throughout it. A single tie-breaking rule works in both branches.

## Setup

Use the old notation with $b=\lceil k^{.94}\rceil$, $m=\lfloor b/10\rfloor$, $p\ge b$, $D=\lceil k^{1/16}\rceil$ and $H=\lceil k^{-1/500}D\rceil$. No larger list threshold $B$ is needed. Take one fixed even integer $C\ge1200$ such that $\Gamma_0/4,\tau\ge k^{-C/10}$. As before set
$$
 \theta=k^{-C},\quad \xi=k^{-10C},\quad L=2000C,\quad
 A=\lfloor D/(100(L+1))\rfloor .
$$
All inequalities below allow the usual absolute cutoff. All values use $U$ units unless another measure is indicated. Partition $U$ into $G,F$ as before. Each positive reader values both between $1/3$ and $2/3$. Use $G$ for the levels of copies. In $F$ the recorded statistic $Q$ separates two lists of $\lfloor b/2\rfloor$ positive readers each by at least $\Gamma_0/2$ in normalized means.

Let $s_{it}$ be the minimum value to $i$ of one of its own copies at level $t$. Every level-$t$ award is worth at most $s_{it}+\xi$ to $i$. In particular $s_{i0}\ge 1/(6pD)$. Each buyer has at least $D-H$ available awards at every level. Across levels these available awards are disjoint.

Both outcomes of the integer alternative supply a numerical score $M_i^\sigma$ for a choice $\sigma\in\{+,-\}$, a row constant $c_i$, and an error $E$. We will give buyer $i$ an award $Z_i^\sigma$ of the selected sign satisfying
$$
 v_i(Z_i^\sigma)\ge c_i+M_i^\sigma-E,\qquad
 v_i(Z_j^\sigma)\le c_i+M_i^\sigma+E\quad\text{for every }j.             \tag{1}
$$
Only one alternative per buyer has to be realized. In (1) the first inequality uses the sign selected by $i$. The second uses the sign selected by $j$, for every observer $i$. For a precision exponent $r$ there will be at least $m$ buyers preferring each sign by more than $k^{-r}$ in the scores.

## The two ways to obtain (1)

### If an integer vector separates

Use $r=C$. For the integer vector $z$ from section 2 take $z_t^+=\max(z_t,0)$ and $z_t^-=\max(-z_t,0)$. The award of sign $\sigma$ consists of $z_t^\sigma$ of the buyer's own copies at each level. Use
$$
 M_i^\sigma=\sum_t z_t^\sigma s_{it},\qquad c_i=0,\qquad E=(L+1)D\xi .
$$
The copy bounds give (1) and the two strong lists come with $z$.

### If there are integer relations

Use $r=C/2$. Recall
$$
 e_{it}=s_{it}-\sum_{u>t}a_{tu}s_{iu},\qquad |a_{tu}|\le A
$$
with integer coefficients and the empty sum at $t=L$. Let $X$ be the union over all levels of the sets of readers with $|e_{it}|>2\theta$. By the integer alternative $|X|=O_L(b)$. This includes any previously excluded reader who actually has a large residual. Every other reader, regardless of prior exclusion, has only small residuals.

**Make the offers.** On $F$ use direct rounding for a stock $T$ of rate $\alpha=k^{-20}$, the common tie and tail pieces described below and the remaining cake. Require all masses and the stock's $Q$-moment to accuracy $\xi$ in $F$ units. Then $\alpha/4\le v_i(T)\le 2\alpha$. The mean of $Q$ on $T$ differs from that on $F$ by at most $2\xi/(\alpha-\xi)<\Gamma_0/8$. For the midpoint $z_0$ of the gap on $F$, the two witness lists retain distance at least $\Gamma_0/8$ from $z_0$ on $T$.

Make $p$ offers of each sign on $T$, with rates $(1\pm(Q-z_0)/2)/(2p)$. Impose accuracy $\xi$ in normalized $T$ units for **every** item and **every** reader in the union of the two witness lists and $X$ by [private blocks](../../manuscript/sections/app5.tex#L315-L333). Record the actual values in all rows. In a given sign and a given flagged row every item is within $\xi$ in original units of the same target. Define $\widehat v_i$ on these items by using this target for $i\in X$ and the actual value for every other $i$. Thus a flagged row is constant within each sign, and the error in any entry is at most $\xi$.

**Support each sign separately.** In each sign $\sigma$, compute a complete maximum assignment of the items for scores $\widehat v_i/s_{i0}$ and subtractive supporting prices normalized to minimum zero. Denote the assigned item and its price for buyer $j$ by $O_j^\sigma,h_j^\sigma$. Write
$$
 M_i^\sigma=\widehat v_i(O_i^\sigma)-s_{i0}h_i^\sigma
    =\max_j(\widehat v_i(O_j^\sigma)-s_{i0}h_j^\sigma).
$$
Comparison with a zero-price item gives $0\le h_j^\sigma\le 12pD\alpha<1$. Every flagged reader wins an item of **exactly zero price in each sign** since its row there is constant. In any witness row the best net value in each sign lies between the lowest and highest raw numerical item values in that sign. Thus its favored sign wins by at least
$$
 \frac{v_i(T)\Gamma_0}{16p}-2\xi> k^{-C/2}.
$$
No price shift is made. Once each buyer has chosen a sign, return all unselected items to the main piece. Winners of a given sign have distinct assigned items and the two sign families are disjoint.

**Pay using whole awards.** For each buyer $j$, for its chosen sign $\sigma$, start $q_{j0}=-h_j^\sigma$ and $q_{ju}=0$ for $u>0$. Process the levels in increasing order using the same rule everywhere. Choose
$$
 d_{jt}\in\arg\max\{d e_{jt}: -1\le d\le 1,\ q_{jt}+d\in\mathbb Z\},
$$
resolving ties by a fixed order. The set is nonempty for every real $q_{jt}$.

Award $n_{jt}=\lfloor D/3\rfloor+q_{jt}+d_{jt}$ own copies at that level, and update $q_{ju}\gets q_{ju}-d_{jt}a_{tu}$ for every $u>t$. If $j\in X$ then initially all $q_{ju}$ are integers. Inductively each deviation is $0$ or $\pm1$ and all future $q_{ju}$ stay integral. Thus on a flagged row the optimum achieves the unrestricted maximum $|e_{jt}|$ on $[-1,1]$. Every payment is whole on every row. The bounds $|q_{jt}|\le1+LA$ and $|d_{jt}|\le1$ put every $n_{jt}$ in $[0,D/2]$, within the available supply.

For **every** observer $i$ the exact count identity is
$$
 \sum_t n_{jt}s_{it}
  =\lfloor D/3\rfloor\sum_t s_{it}-h_j^\sigma s_{i0}
       +\sum_t d_{jt}e_{it}.
$$
For a large residual in row $i$ its own deviation attains the maximum $|e_{it}|$ among deviations of magnitude at most one. For the small residuals each product has magnitude at most $2\theta$. Thus (1) holds for the chosen item plus whole payments with
$$
 c_i=\lfloor D/3\rfloor\sum_t s_{it}
             +\sum_{t:\,|e_{it}|>2\theta}|e_{it}|,
 \qquad E=2(L+1)\theta+(L+1)D\xi+\xi.
$$
This uses the support inequality for the rival's chosen sign, the single item error, and the copy award bounds. The constant $c_i$ does not depend on the chosen sign.

## The same tie rule in both cases

Set $w=k^{-r-100}$. In the direct rounding on $F$ include twenty pieces with rates $k^{-r-4j}$ for $1\le j\le20$ and a tail $W$ of rate $w$, all to error $\xi$ in $F$ units. Omit the offer stock in the integer-vector case. All specified rates sum to less than one. This rounding can precede the score calculation because the alternative is known from $G$.

On each of the twenty pieces run the same $D$-copy allocator from empty holdings with relative error $\xi$. Denote the minimum own values by $f_{ij}$. They satisfy
$$
 k^{-r-4j-2}\le f_{ij}\le 2 k^{-r-4j}/D .
$$
For common integer counts $0\le h_j\le D$ add $h_j$ own copies on piece $j$ to the plus alternative. The numerical increment $\sum_j h_j f_{ij}$ is less than $k^{-r}/2$ and preserves the two witness lists. Any two vectors of counts differ in increment in each row by at least $k^{-r-82}/2$. Indeed the first differing digit gives a change at least $k^{-r-4j-2}$ and all later digits change the total by at most $2\sum_{u>j}k^{-r-4u}$. Thus each reader rules out at most one count vector by requiring
$$
 \left|M_i^+-M_i^-+\sum_j h_j f_{ij}\right|>k^{-r-84}.
$$
More than $k$ vectors are available since $(D+1)^{20}>k$. Choose the first passing vector in a fixed order. Every positive reader now chooses its unique preferred numerical alternative. There is no need for a tie assumption on the original offers, prices or counts.

By (1) the bonus awards after the tie rule have shortfall at most $2E+20D\xi$ on every positive comparison, and an advantage at least $k^{-r-84}-2E-20D\xi$ across signs. This statement concerns all buyers, including readers outside the lists and all flagged readers. Every unused component except $W$ joins the main piece.

## Main matching and costs

The main piece contains at least $1/4$ in every positive row since it contains the uncommitted portion of $F$. Use the same main allocation, frozen comparisons and split of $W$ as [section 5 of the copies proposal](../copies/README.md#5-return-to-the-real-labels), adding each buyer's bonus to the label it actually wins. For both values of $r$,
$$
 2E+(20D+1)\xi=o(\tau w/k),\qquad k^{-r-84}\gg 2w,\qquad
 w/4\le v_i(W)\le2w.
$$
For the payment case this uses $C>C/2+100+C/10+1$. In the vector case $E$ involves only $\xi$ and no $\theta$. Both positive groups contain at least $m$ people. Null readers stay frozen at their old favorites and need no sign, copies or normalization. Against frozen labels the original main floor argument is unchanged. This alternative still uses the top-round gain proof in the adjacent ratio estimate, even if the main floor is supplied separately. All normalized stock and tie pieces used by a positive reader have strictly positive total. Arbitrary null subpieces, plateau marks and all legal equalities in support assignments are covered by the inherited rounding guarantees and weak comparisons. Unwanted physical pieces return to the main allocation, including those that happen to be null for their owner.

The only large stock call uses $O_L(k b)$ moments and at most $O_L(b)$ rows per color. With $\ell=\max(1,\lfloor\log_2(k)/100\rfloor)$, the product of this row count and $2^\ell$ is $O(k)$. A fixed number of private blocks suffices for accuracy $\xi$ and costs $O_L(k^2 b)$ including publication. All copy allocations together cost $O_L(k^{2.9325}\log(2k))$, direct splits cost $O(k^2\log(2k))$, and the ordinary main allocation costs $O(k^{2.76}\log(2k))$. The total, including the earlier compiler attempts, is $O(k^2 b)$ and thus $O(k^2 s)$ for $s$ outside the largest actual child. No exceptional cuts, auxiliary list, or retries are used.
