# Why moving whole grants can stop working

Even on a graph missing just a matching, the [priced step](prices.md) can leave **at most four** new closures under *any* reassignment of its whole paid grants. This includes changing the winners. We give a reachable instance for every $k\ge6$. A small physical change to those same grants gives all $k$ closures.

## Producing many different prices

Modify the [first payment example](skew.md#first-call). Keep its notation, including reference reader 1. For $1\le j\le k$ put
$$
 c_j=\max(2,\min(j,k-1)),\qquad
 w_j=\frac{x}{k^2}(c_j-\bar c).
$$
The $w_j$ sum to zero, have magnitude at most $x/k$, and increase strictly except at the first and last pairs.

1. In row 1 alone, change the original grant totals by $\tau w_j$ using the constant densities **outside** the uniform prefixes. This preserves the median partition. Before boundary $b<h$, row 1 was already below target. At $b\ge h$ it moves from tied to below, leaving the $k-b$ rows above target unchanged. There is still a lower median at the geometric position.
2. The $m$th deficit is still $2\Delta$, since only the first diagonal exceeds it and $k-2$ others attain it. The other deficits are at most $\Delta+2\tau x$. All positive requests used in the ruler construction are still well beyond the end of a trim. Use reader 2 for the equal trims. The extra marks of reader 1 have no endpoint in the tail.
3. The old payment prices on the trims, zero at $h$ and $\Delta/(kL)$ elsewhere, still work. In original units the new slacks are
   $$
   \Delta\mathbf1_{i=j}+\tau\mathbf1_{i=1}(w_k-w_j).
   $$
   Only diagonal slacks reach $\eta kL$. Row 1 is tight at $k-1,k$. All other rows are tight off the diagonal. This tight graph is connected and every tight edge extends to a perfect matching. For a prescribed edge outside row 1 choose the other available top label for row 1 if necessary. The rest lacks at most a matching from a complete graph. Thus price differences are forced as before.
4. For **each other row**, change payment $j$ by $\tau w_j$ using the same interior intervals as in [the first example](skew.md#first-call). The signed mass to move left at boundary $b$ is $\tau\sum_{j\le b}w_j$, of magnitude at most $\tau x$. Row 1 needs no change to its payments. All tests pass. The earlier marks of the other rows are unchanged.

The resulting graph lacks precisely the diagonal. Every row has the same additive correction $w_j$ on its open holdings in tail units. Its new prices are $p_j=w_k-w_j$. In particular **two** labels have maximum price, **two** have minimum price, and every other price occurs once. All open slacks are zero.

## A limit on every permutation

Use the same [second profile](skew.md#second-call) with the priced nominal sizes. The sum of the absolute deviations of the sizes from $1/k$ is at most $x$ because $p_j-\bar p=-w_j$. Thus all relevant positions still fit in the uniform neighborhoods. The paid fresh grants $F_j$ from the temporary problem have values
$$
 v_i(F_j)=B_i+p_j-\Delta'\mathbf1_{i=j}
$$
for row constants $B_i$. Write $u$ for the new tail value as in the second profile.

Suppose we attach $F_j$ to $\pi(j)$, with an arbitrary matching of readers to actual labels. At actual label $l$ the open entries are, up to row constants,
$$
 d_l-\Delta'\mathbf1_{i=\pi^{-1}(l)},\qquad
 d_l=p_{\pi^{-1}(l)}-p_l .
$$
If the permutation changes any price, some $d_l$ is positive by cancellation. Choose such an $l$. Its gain is at least $x/k^2>\Delta'+tu$. Both maximum-price labels have nonpositive gain. Every reader except possibly $l$ sees the improved label and therefore cannot take either maximum-price label within tolerance. One reader cannot take both. This rules out even a change of winners.

A permutation preserving prices can move only the first and last pairs. Every possible new guarded loss must be at a moved label, because the original diagonal is already missing. Each moved label has just one strictly lower entry. Thus at most four new comparisons can close with the stated guard, even if we test the physical table directly.

## Keep a piece of each grant at its old label

Take a prefix $E_j$ worth $p_j$ to the reference inside the part of the original provisional grant **after** its trim, before reaching any payment cake. This fits since $p_j\le 2x/k$. Every row values it at exactly $p_j$ by the uniform neighborhoods. Leave $E_j$ at label $j$. Move only $F_j\setminus E_j$ to label $j+1$ cyclically and give it, together with $E_{j+1}$, to reader $j-1$.

Each winner sees its destination and so does each losing reader $j$. The fixed pieces cancel the old prices. On open edges the only differences now are the $k$ losses of size $\Delta'>(2-t)u$. All other open entries tie. Reading the prefixes in every row costs $O(k^2)$. This resolves the obstruction on this fixed profile.

More generally, when the priced temporary step returns grants $F_j$, a recorded $E_j\subset F_j$ at each label is enough if every row values $E_j$ at $p_j$ **up to a common row constant**, or sufficiently close. For a move $j\mapsto l$ the extra error is
$$
 (v_i(E_l)-p_l)-(v_i(E_j)-p_j).
$$
If the range of the bracketed quantities over labels in each row is at most $(t-t_*)u_i/2$, either side of a comparison changes by at most this much. Thus the [assignment proof](prices.md) works across *all* prices using tight winner edges and tolerance $t_*$ for the temporary step. Check the ranges on the actual physical pieces, including in null rows. Whenever the tight graph has minimum degree $3k/4$, the same one-third bound follows.

The test can fail. In particular, a price can be much larger than $u_i$ and the temporary step may leave too little cake in a grant for the proposed prefix. The [dense construction](dense.md) addresses this by making the fixed and movable pieces separately at the start. With at most $k/128$ missing edges per vertex it tolerates arbitrary old holdings satisfying the shortfall bound, including the ones here. It leaves open how to repair a prescribed transfer in general.

[Exact checks](check_prices.py) run with `python3 proposals/flat/check_prices.py`. They enumerate all permutations for $6\le k\le8$ and test the physical correction up to $k=20$.
