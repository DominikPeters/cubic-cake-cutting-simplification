# Choose all market grants by one feasibility test

**Result.** At any fixed precision exponent, the [approximate allocation lemma](../../manuscript/sections/app5.tex#L368-L377) can use $O(k^{2.69}\log(2k))$ individual queries with one rule for all ratios. This improves the $2.76$ exponent in that lemma and the [previous uniform formula](../physical/market.md). It does not change the exponent of the full exact protocol.

The implementation need never decide which ratios are exceptional or compute a spending formula. Choose physical prefixes whose **next** table is already nearly supported at a small price range. The reason a feasible choice exists is a reciprocal penalty in the proof. We bound the **sum** of the losses, using the actual sum of utility ratios. This lets us use a coarser price grid.

## Keep the stacks and the two reserves

Keep the [market, grid and stacks](../../manuscript/sections/app5.tex#L385-L425) and use the [single terminal segment construction](../physical/market.md#one-terminal-segment) with the following parameters for sufficiently large $k$. The size parameter stays fixed in all recursive calls, including when fewer buyers participate.
$$
 a=\frac1{10^5\lfloor k^{1/100}\rfloor},\qquad
 b=\lceil k^{1/6}\rceil,\qquad P=\frac1{\lceil k^{69/100}\rceil},\qquad
 S=\left\lceil\frac{2k}{ab^2}\right\rceil,\qquad
 \gamma=\frac{a}{10^6 k^{10}} .
$$
In particular $P=o(a)$. Keep the absolute bounded-size convention. Let $u_i$ be current equilibrium utilities, and $M$ the current matching, supported on open entries of the fixed table $A$ by additive prices $0\le q_j\le a/20$ in $u_i$ units. The usual entrance gives such a support since $u_i\ge v_i(U)/k$ and the sum of the normalized shortfalls is at most $3k^2(1000k)^{-8}$. Here and throughout use the [small-price support lemma](../../manuscript/sections/app5.tex#L45-L52) after an optimal rematch.

Stack $i$ has price $g_i\in[1-P,1+P]$. A prefix of nominal price $x$ is worth $x u_i$ to its owner and at most $x u_h$ to observer $h$, counting a boundary fraction in the nominal table. In each stack choose an end at a cell boundary. Its terminal whole cells meeting the last $6a$ form $H_i$ and its shortest suffix of price at least $a$ forms part of the reserve $R$. Use the joint choice of ends in the cited construction. It gives
$$
 v_i(H)\le150a\log(2k+2)v_i(U),\qquad H=\bigcup_i H_i .
$$
That proof needs only $P=o(a)$. Build the new grid on $R$ with price cap $P$ and recorded boundaries between stacks, so each reserved suffix is a union of new goods. With new utilities $u_i^*>0$, the suffixes have total new price at most $k$ and each has price at least $a u_i/u_i^*$. Hence
$$
 r_i=u_i/u_i^*,\qquad \sum_i r_i\le k/a. \tag{1}
$$

## Actual algorithm

Give label $M(i)$ a prefix of stack $i$ outside $R$, leaving unused only material in $H_i$. Permit at most $S$ prefixes with a fractional boundary. Let $\widehat A$ be the old table plus the nominal grants. Find such prefixes, numbers $z_j\in[0,a/100]$ and nonnegative $e_i$ satisfying
$$
 \widehat A_{iM(i)}/u_i^*+z_{M(i)}+e_i
 \ \ge\ \widehat A_{ij}/u_i^*+z_j
 \quad\text{on each open edge},\qquad \sum_i e_i\le a/1000. \tag{2}
$$

Enumerate the boundary cell or whole endpoint of each prefix, with at most $S$ cells permitted to split. Endpoints of those cells are allowed. For each pattern, (2) is linear in the fractions and the displayed variables. Order patterns by fewest permitted splits first, then a fixed tie order. Use the first feasible pattern and a deterministic vertex. No test of $r_i$ appears in the procedure. There may be very many arithmetic operations. No new oracle replies are needed for this search.

Realize each selected boundary fraction by [two-color direct rounding](../../manuscript/sections/app5.tex#L231-L251) on the cell, to error $\gamma$ in every row normalized on that cell. An observer null on the cell imposes no constraint. Each grant's error in row $i$ is at most $\gamma P u_i$. Hence after physical rounding, in table $A'/u^*+z$, the sum of the shortfalls of $M$ is at most
$$
 a/1000+2\gamma P\sum_i r_i<a/500.
$$
Here division by $u^*$ means rowwise division. Support an optimum of this table. Adding the new nonnegative prices to $z$ gives support of the actual table in $u^*$ units with range at most $a/100+a/500<a/20$. Translate the minimum to zero. **The sign is addition**, since (2) used additive credits.

Pass the actual holdings, support, matching and measured grid to the call on $R$. The unused part $L$ outside $R$ is solved from empty holdings and attached by buyer. Both unallocated pieces lie in $H$, so the same [binary accuracy argument](../../manuscript/sections/app5.tex#L502-L518) works. Whole cells and cut components remain disjoint. Old recorded seams, zero regions and plateau replies follow the [ordered-piece rules](../../manuscript/sections/app5.tex#L8-L20). If there are no active rows use the existing empty allocation convention. The estimates with one active row still use $k$. The fixed-precision contract here does not call for a separate lower bound on the top grant. If needed, every allowed prefix spends at least $g_i-6a-P$, so the original lower-bound proof is available separately.

## Existence proof for (2)

The following construction is only a witness for the feasibility calculation. It never has to be performed. Put $s=a/(1000b)$. Use a scalar $y_i\in[s/b,2s]$ per buyer. Propose prefix price and column deduction
$$
 x_i=1-4a+q_{M(i)}-y_i,\qquad
 F(y)=y+s^2/y .
$$
These positive prefixes fit outside the reserved suffix, which costs at most $a+P$. They leave between $a+P$ and $6a$ of each stack unassigned, including the reserved suffix. Their corrections $z_{M(i)}=a/100-F(y_i)$ lie in $[0,a/100]$ since $F(y_i)\le 2s+sb$.

For a comparison with $M(h)$, the old support cancels the two $q$ terms from the prefix prices. In units of $u_i^*$ the corrected advantage is at least
$$
 r_i(y_h-y_i)+F(y_h)-F(y_i)
    =L_i(y_h)-L_i(y_i),\qquad
 L_i(y)=(1+r_i)y+s^2/y.
$$
Thus we need only bound the sum of the distances in objective value from the **individual minima** on $[s/b,2s]$. The minimum on the positive axis occurs at $t_i=s/\sqrt{1+r_i}$, since
$$
 L_i(y)-L_i(t_i)=(1+r_i)\frac{(y-t_i)^2}{y}. \tag{3}
$$

* When $1+r_i>b^2$, the constrained minimum is $s/b$. Use this value exactly. It can require a fractional boundary. By (1) there are at most $k/(a(b^2-1))\le S$ such buyers.
* Otherwise $s/b\le t_i\le s$. Round the nominal **prefix** down to the preceding whole-cell boundary. This raises $y_i$ by at most $P$ from $t_i$. Since $P=o(s)$, the result is in the permitted interval. Formula (3) bounds the deficit by $(1+r_i)^{3/2}P^2/s$.

Summing only the second bound, using $\sqrt{1+r_i}\le b$ there, gives
$$
 \sum_i e_i\le\frac{bP^2}{s}\left(k+\frac{k}{a}\right)
 \le\frac{2000kb^2P^2}{a^2}=o(a).
$$
Indeed $kb^2P^2/a^3=O(k^{1+1/3-1.38+.03})=O(k^{-1/60})$. For a sufficiently large absolute cutoff this is enough for (2). The square root appears only in the proof. In particular we do not have to compute exactly where a physical maximum changes.

## Cost and scope

The grid cost is $O(k^2\log(2k)/P)$, and the $S$ boundary cells cost $O(k^2 S\log(2k))$. Since $S=O(k^{2/3+.01})$, one node takes $O(k^{2.69}\log(2k))$. For large $k$ twice the contraction factor $150a\log(2k+2)$ is at most $k^{-1/200}$. At a fixed exponent the recursion tree has a constant bound on its size. Both the corrected reserve and independent remainder still occur. The [reserve grid handoff](../../manuscript/sections/app3.tex#L427-L433) is essential.

This is a standalone replacement inside the [53 candidate](../direct-support/README.md), with or without the new size rule. In R1 it changes the implementations of A.spend and A.correct. Keep P.correct, P.reserveGrid, the entire recursive account and the moment-rounding uses. Only the execution branch B.spend is a candidate for deletion. The two cases in the feasibility witness still belong to the proof. The [earlier uniform formula](../physical/market.md) had also proposed eliminating that branch. Do not add its point a second time. The new contribution is the feasibility argument and the improved cost bound.

## Does an extreme ratio still force the old action?

No such implication follows from the two grid contracts. To see it, order feasible patterns by fewest fractional boundaries first. Consider $k$ stacks of price one, with equal old cell prices at most $P$ chosen so the suffix of price $a$ and prefix of price $1-4a$ both use whole cells. This is possible since $a$ is rational. Let every owner value their own stack uniformly in its price, at total one. Buyer 1 sees nothing on the other stacks. Each buyer $j>1$ also values each cell of stack 1 exactly as much as buyer 1, but only on a private subinterval occupying $1/(k-1)$ of that cell. Other cross valuations vanish. Old unit prices and the indicated owners clear the market. Empty old holdings and complete comparisons suffice.

On the reserved suffixes, make the private subintervals visible as separate goods, subdividing as needed for the new price cap. New utilities are $2a/k$ for buyer 1 and $2a(k-1)/k$ for each other buyer. In each private subinterval give buyer 1 the fraction $2/k$ and the interested buyer the rest. Each $j>1$ keeps its own reserved suffix. On the contested goods both buyers have equal value per unit of price by the ratio $k-1$. With prices given by the maximum value divided by utility, everyone spends one. The first utility ratio is now $k/(2a)$.

Nevertheless the common prefix price $1-4a$ already gives (2) with $e=z=0$. All prefixes are whole. This example concerns compatible grids and shows why the feasibility criterion can select a different action. It does not assert that a particular sequence of earliest marks creates those grids.

For an alternative implementation avoiding the large linear search, one can restrict $y_i$ to the whole prefix values in $[s/b,2s]$ and the single extra value $s/b$. Minimize $\sum_i L_i(y_i)$ subject to at most $S$ fractional choices by taking the largest positive savings over each buyer's best whole choice. Every stack has an eligible whole boundary because $P=o(s)$. The witness for (2) is in this set, and the objective differs from the sum of individual losses by a constant. This version uses the formula in the algorithm. Its conditional use of a capped alternative is reason to keep B.spend charged if adopting it. The primary comparison uses the linear test.
