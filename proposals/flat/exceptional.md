# A few exceptional labels

The [direct route](bypass.md) also works when almost all labels have high degree, even when the remaining labels form a group that the partition test misses. There is a distinction between repeatedly working on the same population and shrinking it by division.

## A quadratic step paid by a column halving

Use $K,L,j,d$ from the [graph test](bypass.md#the-graph-test) on a nonsparse entrance. Set $q=\lceil K/L\rceil$. For a list of degrees define
$$
 U_q(G)=\text{sum of the smallest }q\text{ values of }\ \log_2\max(1,\deg_G y)
$$
over the labels $y$. This is at most $q\log_2 K=O(K)$. With a fixed set of labels, deleting edges cannot increase any order statistic. Equivalently, this is a minimum over subsets of $q$ labels.

If at most $q$ labels are light, allow the direct route even if the partition test fails. Add $U_q(G)-U_q(G')$ to the candidate score. Exact comparisons still reduce to integer powers. The only new progress case is the [narrow pivot](bypass.md#narrow-pivot) with no connected set of monitored edges. The **whole** base survivor is connected, or the split option has priority. Some label has surviving readers on both sides of the gap. Choose the sign excluding its more numerous **original** color. Both sides still have a witness. The same comparison removes at least half the original edges there.

If the label is heavy the ordinary loss term suffices. Otherwise every minimizing subset defining $U_q$ includes it, since all light labels fit and their degrees are strictly below $d$. If the successor continues, the label retains a reader. Its logarithm falls by at least one. Evaluating the new sum on the old minimizing subset proves a unit decrease, even if the order changes. Only the winner of the augmented score is paid.

## Two valid uses of the bound

**A fixed population.** For any consecutive stretch with no physical division take the $k$ current labels. For large $K$, $q<k$. Whenever at most $q$ labels have degree below $d$, the direct step is available. In particular, if the total number of missing comparisons satisfies
$$
 k^2-e \le qk/2,
$$
then fewer than $q$ labels are light, since each is missing more than $k/2$ readers. No condition is imposed on how the holes are distributed. Over the stretch the total trial cost is $O(K^3)$ by the [same sum](bypass.md#a-single-cubic-sum-including-the-fallback) with $U_q$ added. A sparse entrance always uses the original direct route.

**A whole execution.** Instead compute $U_q$ on the $k$ live labels and $K-k$ additional zero degrees. Use this extension only if
$$
 K-k+\#\{\text{live light labels}\}\le q .
$$
Within the size band a departing label now changes to degree zero. All order statistics are nonincreasing across real divisions, even when the current matching changes. Thus adding this term to the potential of the direct route preserves the $O(n^3)$ bound for arbitrary interleavings and needs no inherited parameter. The original graph test remains available independently of this inequality. For example, take the [core construction](satellite.md#graph-and-signal) with $k=K$, just **one** block of size $\lfloor\sqrt K\rfloor$ and all remaining pairs in the core. The smallest cut grows like $\sqrt K$, the heavy edges miss the nonexit readers, and all light labels fit the budget. The [many-block version](satellite.md) exceeds it.

**Why the two tests differ.** Using only live labels can refill the budget. If the lowest degrees are $2,K/2,\ldots$ and the first label departs, the smallest live logarithm can rise by order $\log K$. With up to order $K$ departures the fixed-population bound cannot simply be restarted after each one. Padding by zeros keeps the charge spent. The bound on total holes by itself is therefore a sufficient test for the fixed-population result only.

Neither version proves the [linear loss target](README.md#a-sufficient-lemma). A halving at a small label can remove very few edges. The argument pays for the call via a change of potential.
