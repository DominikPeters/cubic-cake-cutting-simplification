# One spending formula for all market buyers

This is a local replacement inside [the approximation lemma](../../manuscript/sections/app5.tex#L363-L522). It needs the original equal-budget grid, whole stacks, price support, direct rounding and two recursive calls. It uses one terminal segment per stack for **both** unallocated pieces and a common spending formula for all ratios. A single joint choice limits the number of fractional boundaries. The resulting bound for fixed precision exponent is $O(k^{2.76}\log(2k))$ individual queries per invocation. This keeps the original query exponent.

The last section explains why a different shortcut, paying for precise uniform grants from closed comparisons, faces an all-table obstruction. This obstruction does **not** apply to arbitrary approximately envy-free awards.

## Inputs and unchanged facts

Use the original size parameter $k$, even within a call with $p\le k$ positive buyers. For a recorded piece $U$ write $u_i$ for the equal-budget market utility of buyer $i$ on the current grid. Each stack $i$ has total price $g_i\in[1-P,1+P]$. A union of its whole cells of price $t$ has value $t u_i$ to its owner and at most $t u_h$ to each observer $h$. The same is true for fractional accounting before physical rounding. All prices of individual cells are at most $P$. We use $v_i(U)/k\le u_i\le v_i(U)$.

Let $A$ be the fixed table. Require the current matching $M$ to have additive support $q_j\in[0,a/20]$ in $u_i$ units. Thus

$$
 A_{iM(i)}/u_i+q_{M(i)}\ge A_{ij}/u_i+q_j
$$

on every open incidence. At the top call the ordinary shortfall assumption $3(1000k)^{-8} v_i(U)$ supplies this after an optimal rematch, since the sum of normalized deficits is at most $3k^2(1000k)^{-8}$. We allow arbitrary open graphs with a perfect matching. Before the market omit any rows null on the whole piece according to the calling rule. Goods null in all participating rows can go to any active label. With no participating rows there is no market. With one positive row all estimates still use the original $k$.

Take, for large $k$,

$$
 a=\frac1{10^5\lfloor k^{1/100}\rfloor},\quad
 C=\frac a{1000},\quad S=\lceil k^{76/100}\rceil,\quad
 B=1+\frac{k}{aS},\quad
 P=\frac{a}{10^5\lceil\sqrt{kB^2}\rceil},\quad
 \gamma=\frac{a}{10^6 k^{10}}.
$$

The same scale $B$ enters the grid cap, objective and correction. No buyer is tested against it. All floors and ceilings can be computed by integer comparisons. The rounded $a$ is at least the original scale, so the entrance price allowance still covers the original one. Bounded sizes retain the original cutoff.

## One terminal segment

Choose a cyclic order on each stack, with its end at a cell boundary. Let $H_i$ comprise all whole cells touching the interior of the last $6a$ in price units. The reserve from this stack is its shortest whole-cell suffix of price at least $a$. Write $H=\bigcup_i H_i$ and $R$ for the union of the reserved suffixes.

Choose the ends to minimize $\max_h v_h(H)/v_h(U)$ over the finite boundary choices, breaking ties in a fixed order. This ensures

$$
 v_h(H)\le \lambda v_h(U),\qquad \lambda=150a\log(2k+2).
$$

Indeed, start independently from uniform price points and move each end forward to the next boundary. Each cell is included with probability at most $(6a+2P)/g_i\le 9a$, since the end moves at most $P$ and the cell has size at most $P$. A stack contributes at most $(6a+P)u_h\le 7a v_h(U)$. For the independent contributions $Y_i$ put $D=7a v_h(U)$. Bounding $\exp(y/D)$ by its chord on $[0,D]$ gives

$$
 \Pr\left(\sum_iY_i>\lambda v_h(U)\right)
 \le \exp(9(e-1)/7)(2k+2)^{-150/7}.
$$

Sum over the at most $k$ observers. This is only an existence proof for the deterministic minimization. No logarithm of an oracle value is needed.

Build the reserve market grid of cap $P$ on $R$, keeping different stacks' suffixes separated by seams. With its utilities $u_i^*$ put $r_i=u_i/u_i^*$. The original owner's reserved suffix has value at least $a u_i$ to her. The suffixes are disjoint unions of new goods, so their new prices sum to at most $k$ and

$$
 a\sum_i r_i\le k.
$$

Every participating row is positive on $R$.

## A joint choice of prefixes

The target spending deviation and its column correction are

$$
 d_i=-\frac{CB}{(B+r_i)^2},\qquad
 \Phi_i=-\frac{CB(B+2r_i)}{(B+r_i)^2}.
$$

For every stack specify a prefix of nominal price $x_i$ with

$$
 t_i=1-4a+q_{M(i)}+d_i,\qquad
 t_i-P\le x_i\le t_i,\qquad e_i=x_i-t_i.
$$

Use at most $S$ nonintegral boundary cells across **all** of the prefixes together. Minimize the single criterion

$$
 E=\max_i (B+r_i)^3 e_i^2 .
$$

One can enumerate the products of endpoint and open-cell choices with at most $S$ open cells. It suffices to include whole endpoints and, if interior, the exact target point in its cell. Indeed moving any interior choice up to the target only improves its error and never needs more than one interior boundary on that stack. Use a fixed tie rule. The prefix stops before the reserved suffix, since $g_i-t_i\ge4a-a/20-P>a+P$. All unused material lies in $H_i$ since $g_i-x_i\le4a+C+2P<6a$. More precisely the possibly fractional cell meets the last $6a$ and all later cells belong to $H_i$.

For a feasibility bound only, test exact targets on the $\min(S,p)$ largest ratios and the last whole endpoints at or below the targets elsewhere. Any unselected ratio is at most $k/(aS)$ by the sum bound. Thus the minimizer obeys

$$
 E\le 8P^2 B^3\le\frac{8a^2B}{10^{10}k}.
$$

The witness for this estimate need not be the chosen minimizer. For example, an unusually small cell near a target can let the minimizer use a fractional boundary on a lower ratio instead.

Apply [direct moment rounding](../../manuscript/sections/app5.tex#L231-L251) to the entire nominal assignment outside $R$, restricting each cell to its positive-rate colors. The colors are the grants to the $p$ labels and one unused color $L$. Impose the same value tolerance $\gamma P/k$ in $U$ units in each row for each grant. Whole cells are forced by the support restriction. At most $S$ grant colors have variable moments, so dropping constant equalities leaves at most $kS$ constraints. Equivalently, in every vertex step all descendants of a variable cell still use its single grant color and the unused color. The number of fractional cells per step is at most $kS$. Weighted bisection therefore costs $O(k^2S\log(2k))$, including publication of every new endpoint. A single grant differs from its nominal value in observer $h$ by at most $\gamma P u_h$, by $v_h(U)\le k u_h$. The actual $R$ and $L$ are disjoint subsets of $H$. Holes, plateaus and ties use the [recorded ordered-piece convention](../../manuscript/sections/app5.tex#L8-L20) at every cut.

## Sign and support

Let $A'$ include the actual grants. Put $c_{M(h)}=\Phi_h+r_h e_h$, and support the table $A'_{ij}/u_i^*-c_j$. For $j=M(h)$ the advantage of $M(i)$ over $j$ is at least

$$
 r_i(d_i+e_i-d_h-e_h)-c_{M(i)}+c_{M(h)}-2r_i\gamma P
 =
 \frac{CB(r_i-r_h)^2}{(B+r_i)(B+r_h)^2}
 +(r_h-r_i)e_h-2r_i\gamma P.
$$

The old supporting prices cancel first. The term $r_i e_i$ then cancels against the **own** correction. The competing label contributes $(r_h-r_i)e_h$. It is nonnegative for $r_h\le r_i$, since $e_h\le0$. Otherwise, with $z=r_h-r_i>0$, the first two terms are at least

$$
 \frac{CBz^2}{(B+r_h)^3}-z|e_h|
 \ge -\frac{(B+r_h)^3 e_h^2}{4CB}\ge-\frac{E}{4CB}.
$$

The error is uniform over competing labels. Summing over observing rows gives total shortfall at most

$$
 \frac{k E}{4CB}+2\gamma P\sum_i r_i<a/1000.
$$

The correction satisfies $-C-\sqrt{E/B}\le c_j\le0$, since $r_i|e_i|\le\sqrt{E/B}$. An optimal rematch of the corrected table has a nonnegative support of range at most the summed shortfall by [the supporting-price lemma](../../manuscript/sections/app5.tex#L45-L52). Subtract $c_j$ from that support and translate its minimum to zero. Its range for the **actual** table in $u_i^*$ units is less than $a/20$.

## Completion, cost and last uses

Pass the measured reserve grid, its recorded cell values, the supported matching and the corrected prices to the recursive call on $R$. Allocate $L$ independently on the complete graph from empty holdings and attach its awards by winner. Omit its null rows and give them empty awards. If every row is null on $L$, assign that piece arbitrarily. Thus the two errors add for each observer. This internal use of independent awards survives even if an outer compiler no longer needs such a call.

Each child has value at most $\lambda v_i(U)$ in every row. For large $k$, $2\lambda\le k^{-1/200}$. At depth $\lceil200(b+1)\rceil$ attach all terminal residue arbitrarily using the current supported matching. Each terminal error is at most $(1+a/20)$ times its local piece value, so summing over leaves gives at most $k^{-b}v_i(U)$. The two grids and the joint prefix rounding cost per node

$$
 O\left(k^2\log(2k)/P+k^2S\log(2k)\right)
 = O(k^{2.76}\log(2k)).
$$

Here $B=O(k^{0.25})$ and $1/P=O(k^{0.76})$. The number of nodes is $\exp(O(b+1))$. The fixed exponent used by [the ballot compiler](../compiler/ballots.md) makes this a constant. Even $O(1+k^{1/20})$ outer rounds stay inside $O(k^{2.95})$. One may recover the original top-round gain from $x_i\ge1-4a-C-P$ if needed. The ballot compiler obtains its protective gain separately, so it earns no second retirement for that argument here.

Under R1 retain `A.market`, `A.stacks`, `A.reserveGrid`, `A.spend`, `A.correct`, `A.merge`, `R.reserve`, `R.left`, `I.grid`, `I.floor`, `P.market`, `P.stacks`, `P.reserveGrid`, `P.correct`, `P.merge` and `P.binary`. Keep the market-boundary uses of `A.moment` and `P.moment`. One concentration proof covers both pieces, but its last use survives. The finite program in `A.spend` has one criterion, one output contract and a single realization method. It has no capped bonus or ratio-dependent dispatch. Under the uniform-enumeration rule the proposed retirement is just `B.spend`, case `market grants`, replaced by `A.spend`, `P.correct` and `P.moment`. Relative to the [compiler comparison](../compiler/README.md) this changes branches from 32 to 31, and total 188 to 187. A stricter count retains `B.spend` for the implicit endpoint-versus-interior choice, or charges a new proof for the weighted error quota. Each such change costs one point. The original spending rule remains a valid alternative at the same exponent.

## Why the obvious edge charge fails

Consider using physical grants that must all be worth **at most** $1/k+\xi$ to every reader on a complete graph. Suppose they cover the unit-total piece, allowing a residual of value at most $\xi$ per reader. For every reader and every grant, summing the other $k-1$ upper bounds forces its value to be at least $1/k-k\xi$. For a single reader this deduction needs an upper bound on the own grant too. With two copies of each underlying reader and a bijective rematch, at least one copy sees any given label as a rival, so rival caps suffice.

Consequently, any all-table lower bound at accuracy $k^{-10}$ for common rates $1/k$ also applies to this one-sided version with $\xi\le k^{-12}$. In particular, **conditional on the [separate all-table lower bound](round.md)** of $\Omega(k^3\log k)$, charging $O(k)$ per closed comparison cannot suffice even if all $k^2$ edges could be charged at once. This reduction uses no public-endpoint assumption beyond the one in the lower bound itself. The [stronger duplicate-row argument](round.md#consequences-and-boundary-of-the-result) even allows an arbitrary bijective rematching with rival caps at accuracy $k^{-2-\delta}$ for any fixed $\delta>0$ and a complete partition. The obstruction concerns this particular contract. It says nothing about a free personal entitlement, individualized upper targets, or a partial grant leaving substantial cake.

A different failure concerns geometric denominations. A whole cell can be price-maximal for a buyer while neither half is. Take three buyers with equal budgets and three goods $X,Y,Z$. Buyer 1 values only $X$, at one. Buyer 2 values $X,Y$ each at one and buyer 3 values $X,Z$ each at one. Unit prices and the diagonal allocation clear the market. On the physical cell $X$ put buyer 1 uniformly, buyer 2 only on its left half and buyer 3 only on its right half. At the old utility vector each half has price one and buyer 1 values it at $1/2$. She has lost both halves as maximizing goods. After repricing, the utilities are $(2/3,4/3,4/3)$, as witnessed by assigning buyer 1 two thirds of each half and giving each rival the rest of her favored half plus her private good. All three budgets then clear. Thus refining selected whole cells does not preserve the old maximizers or utilities. This example does not preclude a different construction with re-equilibration.

[The arithmetic check](check_market.py) tests the signed identity, the minimizing quota and its bound, the support-error estimate and the two numerical obstructions. It does not execute an RW protocol or establish the independent all-table lower bound.
