# One permutation instead of repeated signed exchanges

**Local result.** Suppose we have $k$ disjoint pieces whose values vary in evenly spaced steps along one nonconstant vector of reader scores. Put one piece at each label. On **any** connected matching-covered entrance, with arbitrary old scores, some permutation leaves at most $2/k$ of the sparse certificates or gives a split. All permutations use the same readings. Only one payment is attempted.

This would pay for a quadratic step. The usual two orders of one exchange only guarantee a factor of two. The [physical construction below](#one-split-on-the-repeated-scan-example) works on a family defeating every choice of one or two positions. Producing suitable pieces from an arbitrary signed discrepancy can [fail at every bounded query budget](concentration.md) when restricted to the supplied hosts and a fixed reserve. There is no change to the protocol scores.

A [second argument](swaps.md) uses many independent whole-piece swaps. It allows unrelated score vectors and needs no further cuts if enough swaps are already available. The [variance test](variance.md) applies this argument to a single permutation of ungraded pieces.

## What the pieces must do

At a genuine signed exit use the current payment units $U_i>0$. Write $M[j]$ for the reader holding label $j$ in an entrance perfect matching. Number the pieces, called packets below, by $s=1,\ldots,k$. Set
$$
 t_s=(2s-k-1)/k^2 .
$$
They sum to zero, have spacing $2/k^2$ and satisfy $|t_s|<1/k$. For a permutation $\pi$ giving packet $\pi(j)$ to label $j$, suppose the weight of every matching is
$$
 W_\pi(M)=a(M)+c_\pi+\sum_j t_{\pi(j)} z_{M[j]}+E_\pi(M),
 \qquad |E_\pi(M)|\le k\epsilon .
$$
The base $a$ is fixed across permutations and arbitrary. The constant $c_\pi$ is independent of the matching. Require
$$
 \max_i z_i-\min_i z_i\ge g>0,\qquad s_*+2\epsilon<g/k^5,
$$
where $s_*$ is the common [supporting slack cutoff](../direct-support/support.md). For example, a packet table $b_i+c_s+t_sz_i$ up to entry error $\epsilon$ suffices. Row offsets $b_i$ and packet offsets $c_s$ cancel in every matching comparison. Fixed supplements can differ by label and are part of the base.

We also need physical feasibility, affordable prices and the usual restoration and payment guarantees. The comparison lemma alone does not imply these. In particular we cannot install fractional expressions as awards.

## The permutation lemma

Take any [certificate](../../manuscript/sections/app5.tex#L185-L201) of the entrance graph, including its marked matching. Within its connected subgraph follow a simple path from a lowest to a highest scoring reader. There are at most $k-1$ reader-to-reader steps. At a label on that path two incident readers differ by at least $g/(k-1)$. Each incidence extends to a perfect matching **within the certificate**. Take two such matchings $P,Q$ and put
$$
 d_j=z_{P[j]}-z_{Q[j]} .
$$
The coefficients sum to zero and some $|d_j|\ge g/(k-1)$. Thus their range is at least $g/(k-1)$. Sort them and split at a gap of at least $g/(k-1)^2$.

Fix one label $f$ on the smaller side. In a uniformly random permutation, expose the following information.

1. Fix the packet indices assigned to all other labels on the smaller side.
2. Fix the relative order of the larger side's labels in the remaining slots, in increasing order of packet index.

There are still at least $1+k/2$ equally likely places to insert $f$. As $f$ moves one place it trades packet indices $s<s'$ with a label $h$ across the gap. Consequently
$$
 a(P)-a(Q)+\sum_j t_{\pi(j)}d_j
$$
changes by $(t_{s'}-t_s)(d_f-d_h)$. The sign is always the same. The magnitude is at least $2g/[k^2(k-1)^2]$, even when some intervening packet indices are occupied.

If the certificate survives, both matchings use only surviving edges. Summing their nonnegative supported slacks puts each within $ks_*$ of the optimum. Their actual weights differ by at most $ks_*$. The displayed expression must therefore be in
$$
 [-k(s_*+2\epsilon),\, k(s_*+2\epsilon)] .
$$
Its width is strictly smaller than one insertion step. **At most one place works.** Thus the probability of survival is at most $1/(1+\lceil k/2\rceil)$, with either side chosen at a tie.

Sum over certificates. Either a candidate gives a splitting successor or some permutation has at most $2C(G)/k$ certificates. Every certificate of a successor was already a certificate of the entrance. Use finite enumeration, prefer splits and otherwise minimize the surviving count. No random queries are needed and no common choice of $P,Q$ across certificates is needed. Arithmetic may be very expensive.

## One split on the repeated scan example

The [scan lower bound](../physical/global.md#the-accounting-game) allows an adaptive choice of two mixed labels and even independent signs. With intervening bulk deletions it forces $\Omega(k^3\log k)$ total scan cost on a family from the complete graph. Choosing a sign more carefully cannot settle that game. Here we change the available physical moves.

Take the [supplied hosts](../physical/global.md#a-physical-realization-of-any-selected-single-exchange-history) at one restriction round, writing $k=K$. Each of the $k$ hosts has value $H=u/k$ for everyone. In the special host the two halves have values $H/2+x_i$ and $H/2-x_i$ with $x_i=\delta$ on the active set $B$ and zero elsewhere. The example allows constant densities on each half and on every ordinary host. Use any core reader as reference.

- Divide the first half into fractions $1/k+t_s$ and the second into $1/k-t_s$ in index order. Both lists sum to one. Combine the two parts of index $s$. This is packet $s$ with value $H/k+2t_s x_i$.
- Give every ordinary label the last $1-1/k$ fraction of its original host. Give all $k-1$ removed prefixes to the special label. These fixed supplements all have value $(1-1/k)H$.
- Place one packet at each label. The total new value is $H+2t_{\pi(j)}x_i$. No part of the payment reserve was used.

There are $O(k)$ new cuts and $O(k^2)$ individual readings, using the given host and half boundaries. The identities can be tested from those readings. No protocol for unrestricted inputs may infer constant densities from samples.

**Every permutation forces a split on these tables.** All mixed labels see the same full active block. The high readers in $B$ have no other options except labels already restricted to $B$. All earlier holdings tie within rows. Thus a fixed number $r$ of mixed labels must go to high readers. If a high reader holds a smaller index than a low reader at two mixed labels, they can exchange labels, improving total weight by at least $4\delta/k^2$. So exactly the largest $r$ mixed indices go to high readers in any optimum. With $ks_*<4\delta/(uk^2)$ in payment units, the same holds for any matching of surviving edges. This inequality holds for the example's $\delta=u k^{-20}$ and the working cutoff.

A connected matching-covered successor would now have every label monochromatic, since every surviving incidence extends to one of those matchings. This disconnects the two nonempty colors. Hence the component test fires. The extra shortfall is at most $4\delta/(uk)$ per row, so the old [price estimate](../../manuscript/sections/app5.tex#L47-L53) easily fits. A failed physical payment still uses the saved layout. The same sorting argument works on the [small groups table](satellite.md#graph-and-signal) **if** given these packets. It uses only that all high readers are confined to interchangeable mixed labels there.

This is a new move on the supplied local instance. The lower bound on histories using the old moves still holds. We have not shown that the ordinary stock procedure produces these particular hosts.

## Why this much progress would suffice

Suppose on **every** genuine funded signed exit we can construct and pay a family satisfying the lemma in $O(k^2)$ queries, or obtain a finish or valid division within that cost. Assume the usual local physical lemmas, including the [terminal reading estimate](../loads/README.md#genuine-terminal-cost), with preparation before the signed exit still costing $O(e+K^{3/2})$. This last qualification matters if a construction needs extra stock before learning which exit applies.

Run the direct terminal step at every genuine entrance with $m=\lceil e/k\rceil$ as in the [direct route](bypass.md#what-actually-runs). In the placement case select for splits and then ordinary losses. In the funded signed case use the new family. One may first score the ordinary candidates without paying. For example, accept a split or at least $e/(1000k)$ losses. The [terminal packing counts](direct-first.md#proof) exceed this threshold since both $m$ and the maximum degree are at least $e/k$. At a genuine call there is no movable alternative, no private fit on a nonsingleton covered graph and no modeled tail to retain. Thus by the [settlement alternatives](../direct-support/settlement.md#proof-that-some-candidate-suffices), if a payment is still needed, the remaining case has a funded signed witness. Only here is the quadratic construction invoked. There are no modeled successors to continue. On one [dyadic population path](../loads/README.md#global-sum) use just
$$
 \sqrt e+\frac{\log_2 C(G)}{L},\qquad L=\lceil\log_2(2K)\rceil .
$$

- A signed continuation pays a constant since $\log_2(k/2)/L=\Omega(1)$ above the cutoff. This pays for all $O(K^2)$ queries.
- A terminal placement removes $\Omega(e/k)$ edges or splits. Thus the square root drops by $\Omega(\sqrt e/K)$. At rate $K^2$ this covers $O(e+K^{3/2})$ since $k>K/2$ and $k\le e\le K^2$. A payment losing at least $k$ edges suffices too.
- Both terms sum to $O(K)$ in available potential per path, using the [certificate injection](../../manuscript/sections/app5.tex#L185-L201) across division. Each closure during physical division also drops the square root by at least $1/(2K)$ on the continuing path, charging to the empty graph at its last split. This pays the $O(ku)$ part of the [division cost](../../protocol/division.md#cost) for $u$ closures. The remaining split and exit bills use the unchanged population sum.

This gives the conditional cubic reduction without a heavy-rank account or recursive modeled trials. It retains both layouts. The missing part is [making the packets](packet-cuts.md) on unrestricted valuations, including when a diagnostic arm is worth arbitrarily many payment reserves.

[Exact checks](check_packets.py) test the permutation bound, the physical identities and the sorting argument.
