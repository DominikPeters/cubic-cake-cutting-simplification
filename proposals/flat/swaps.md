# Change many whole pieces without cutting them again

The [permutation lemma](packets.md) uses one finely varied discrepancy. Here is a different sufficient condition using many independent swaps. Their reader scores can be completely unrelated. A different pair of matchings may witness each swap, even inside one certificate.

**Result.** Suppose each certificate can distinguish at least $r$ swaps in the sense below. There is a single choice of swaps leaving at most
$$
 2^{-r}\binom{r}{\lfloor r/2\rfloor}=O(1/\sqrt r)
$$
of the old certificates, or giving a split. With $r\ge k^\alpha$ for any fixed $\alpha>0$ this pays for a quadratic stage by the [same sum](packets.md#why-this-much-progress-would-suffice). The condition can also fail on every certificate, for instance if the whole pieces have identical values.

With a freely movable stock of one piece per label, the [variance test](variance.md) finds enough swaps separately for each certificate in a random pairing. The resulting choice of permutation is common to all of them.

## A possible source of swaps

At a genuine payment let $h$ be the destination of unused stock. At each of several other labels $j$ take an intact backup $B_j$ at home and a distinct unused public piece $A_j$ at $h$. Choose whether to exchange them. Use disjoint pieces, including at $h$. Leave the current payment reserve $U$ fixed. Write $y_i^j=(v_i(A_j)-v_i(B_j))/U_i$. For an entrance matching $M$ the weight change is
$$
 D_j(M)=y^j_{M[j]}-y^j_{M[h]} .
$$
The changes add exactly even though many swaps use the same destination. They need only the [home and destination readings](../two-child/placement.md#5-query-and-case-audit). Exclude consumed backups, promised grants and pieces no longer intact. No reading of a subpiece is required. All choices can be scored by finite enumeration.

Check prices before using this argument. For instance, if each $|y_i^j|\le\eta$ on both audiences and there are $m$ possible swaps, every entry changes by at most $m\eta$. For saved shortfall $b$ it suffices that $k^2(b+2m\eta)<1/4$. This uses the same [supporting price bound](../../manuscript/sections/app5.tex#L47-L53) as a single exchange. Only pay a winner, with the same saved allocation on failure. This is a local opportunity when the pieces and readings are already available. The usual stock bounds give no lower bound on the differences.

## Proof by counting subsets

Fix a certificate. Call a swap visible to it when two perfect matchings $P,Q$ within it satisfy
$$
 |D_j(P)-D_j(Q)|>4r(r+1)k s_* .
$$
Here $s_*$ is the [slack cutoff](../direct-support/support.md). Choose $r$ visible swaps and one witnessing pair $(P_i,Q_i)$ for each. Independently flip all swaps with equal probability, and condition on every other flip. Write $F_i$ for the resulting weight of $P_i$ minus the weight of $Q_i$. These are affine functions of the $r$ free bits, with $|\Delta_i F_i|>4r(r+1)ks_*$, where $\Delta_i$ denotes the change from zero to one in bit $i$.

We need one scalar whose value changes appreciably at **every** flip. There exist integers $c_i$ from $1$ to $r+1$ such that for
$$
 Z=\sum_i c_i F_i,\qquad |\Delta_j Z|>2r(r+1)ks_* \quad\text{for every }j .
$$
Indeed choose the integers independently and uniformly. For a fixed $j$ condition on the other coefficients. Consecutive choices of $c_j$ change $\Delta_j Z$ by more than the full length of the forbidden interval. At most one choice fails. The union of the $r$ bad events has probability at most $r/(r+1)<1$.

Reverse any bits needed to make all these increments positive. A surviving certificate has $|F_i|\le ks_*$ for every witness by dual cancellation. Thus $|Z|\le r(r+1)ks_*$. Two strictly nested subsets of the reoriented bits cannot both satisfy this bound. The surviving subsets form an antichain. A uniformly random maximal chain hits at most one of them and hits a fixed size-$d$ subset with probability $1/\binom{r}{d}$. This proves the displayed count. The scalar and the orientation were used only to count and may differ for every certificate.

Average over all certificates, then select a split or minimize the number surviving. If a fraction $\beta$ of certificates have too few visible swaps, the same argument gives the upper bound $\beta+2^{-r}\binom r{\lfloor r/2\rfloor}$. A polynomially small exceptional fraction is affordable as well.

## A test using just the readers

For a swap at $j$ compare the numbers $y^j_a-y^j_b$ for possible ordered pairs of distinct readers at $j,h$. If any two pairs with **different first readers** differ by more than $4r(r+1)ks_*$, that swap is visible to every certificate. Indeed a certificate has at least two readers at $j$ and each incidence extends to a perfect matching in it.

For example, number the readers $0,\ldots,k-1$. In a local table set $y^j_i=\delta(2k^2i+i^2)$ up to an additive constant. Distinct ordered pairs of unequal indices have different differences. The linear part first distinguishes different index differences since the difference of the two square corrections has magnitude below $2k^2$. The square correction then distinguishes the sums. Separation is at least $\delta$. This gives a nonempty range of tests even on a complete graph, for example with $r=k-1$, $\delta=k^{-20}$, the working cutoff and small saved shortfall. No such spacing is promised by the actual stock.

A simpler special case is a destination whose readers all agree on the difference. Then separation of the home readers alone suffices. More generally the protocol can simply inspect the actual best successor. The counting argument explains when this procedure must succeed.

[Exact checks](check_swaps.py) test the simultaneous scalar projection and antichain bound with different witnesses, including examples attaining the bound.
