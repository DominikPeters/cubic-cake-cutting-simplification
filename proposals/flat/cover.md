# Covering readers missed by a two-grant repair

The [dense grant test](reserves.md) sometimes has two pieces worth nothing to a reader who still needs a positive allowance. This note gives that reader a separate reserve. We need to protect the reserve's **holder** against losing too much. If any other reader values it highly, that can itself supply a measured division.

## Data for the repair

Use the notation of the [two-grant lemma](repair.md). The whole residue has been provisionally assigned to the $k$ labels. The deficits $d_{ij}$ are measured from the maximum open value in each row. Let $k\ge128$, $q\le k/128$ bound the number of missing edges at each vertex, $m=\lceil k/32\rceil$, $t=(1000k)^{-T}$ for fixed $T\ge40$, $\rho=t^{140}$ and $L=t^4$.

Suppose recorded pieces $R^b$ inside the respective new grants and numbers $r_i\ge0$ satisfy

1. for each $b$, among edges $ij$ whose reader also sees $b$, fewer than $m$ have $d_{ij}>\rho R^b_i$,
2. for each $i$, at least $k/4$ indices $b$ have $R^b_i\le r_i$.

Subscripts on pieces denote their values. Seeing a label means having an open edge to it. Call $ij$ cheap when $d_{ij}\le\rho r_i$. There are fewer than $k/6$ noncheap edges in total. Each is counted in (1) at least $k/4-q$ times, so their number is at most $k(m-1)/(k/4-q)<k/6$.

Suppose two removals $X,Y$ from distinct new grants satisfy the [cost inequality](repair.md#hypotheses) with $g=t^{12}$. Put $D=X\sqcup Y$. Assume that for some label $c$
$$
 D_i\ge L r_i\qquad\text{whenever }i\text{ sees }c.
$$
**Conclusion.** In $O(k^2)$ individual queries we can return a null or measured division on the original graph, with shortfall at most $t$ and measured gap at least $t^{200}$ when positive throughout. We do not assume the matching extension hypothesis of the two-grant lemma.

## Protect a separate reserve for each missing reader

Run the [two-grant construction](repair.md#keep-a-small-piece-for-everyone) through the two actual payments, stopping before extending the winners. Their distinctness and favorite status use only the cost inequality. No open score exceeds its provisional row maximum. The unspent $U^0$ contains the sample $H$ and satisfies $U^0_i\ge t^{32}D_i$. If all $D_i>0$, one of $H,H\cap X$ has share range at least $t^{24}/32$ on $U^0$. The calculation uses only the two designated rows.

For each of at most $q$ readers $i$ missing $c$, select a different extra label $b$ seen by $i$ and an unused holder $\ell$ for $b$ seeing $c$, with
$$
 \ell b\text{ cheap},\qquad R^b_\ell\le r_\ell.
$$
Avoid the two payment labels and winners. The missing reader may already have won a payment. Its extra label is simply a source of reserve.

**Availability.** There are at least $k^2/4-kq-k/6>k^2/5$ pairs $(\ell,b)$ with the displayed properties before requiring sight of $c$. Hence at least $k/8$ labels have at least $k/16$ such holders, since $1/8+1/16<1/5$. Choose greedily. At most $2q+2$ labels are unavailable by visibility and earlier choices. At most $2q+2$ holders are unavailable by visibility of $c$ and earlier choices. Both bounds are strictly below $k/16$.

Carve $Z^i\subseteq R^b$ from the new grant at $b$. Bisect repeatedly in $\ell$'s measure, keeping the half preferred by $i$, for $\lceil\log_2(t^{-80})\rceil$ steps. Keep the whole current interval if the bisector is null. Thus
$$
 Z^i_i\ge (t^{80}/2)R^b_i,\qquad Z^i_\ell\le t^{80}R^b_\ell.
$$
Only these two readers need intermediate cuts. Publish the final interval. All $Z^i$ are disjoint from each other and the two payments. Put $U=U^0\sqcup\bigsqcup_i Z^i$. Withhold these intervals and fix the chosen holders at their labels.

## Extend and check

Each extra holder loses at most $(\rho+t^{80})r_\ell$ relative to the provisional maximum. Since $U_\ell\ge t^{36} r_\ell$, this is within $tU_\ell$. The two payment winners still have exact favorites. For the rest allow the following edges on the remaining labels.

- If the reader sees $c$, allow cheap open edges. Its allowance covers $\rho r_i$.
- If the reader misses $c$, use its own reserve source $b$ and allow open edges of deficit at most $\rho R^b_i$. The allowance covers this by the lower bound on $Z^i_i$. By (1) fewer than $m$ open edges are excluded in this row.

Writing $s\le q+2$ for the number of prescribed pairs, the remaining graph has minimum degree at least $k-s-q-k/6-q$ on both sides. Indeed all extra restrictions from readers missing $c$ cost at most $q$ per column and fewer than $m$ per such row, with $m-1<k/6$. This exceeds $(k-s)/2$, so Hall gives a matching. Zero bounds give exact favorites.

If some row is null on $U$, take the mixed-null exit. The two designated rows remain positive. Otherwise test each $Z^i$ for share range at least $t^{200}$ on $U$. Its own holder sees share at most $t^{44}$, also when $r_\ell=0$. If every test fails, the extra intervals together have share at most $k(t^{44}+t^{200})$ everywhere. So all rows are positive on $U^0$, hence also on $D$. The share of any subset of $U^0$ changes by at most that total share in each row. The sample gap therefore still exceeds $t^{200}$ on $U$.

The extra work is $O(k\log k)$ private queries and $O(k^2)$ readings of final endpoints. The provisional grants and the earlier marks remain available until this repair is selected.
