# A variance test on the pieces we already have

Suppose we can move $k$ intact pieces freely, one per label, and know their full value table. How much progress can we get **without** cutting them to a [prescribed profile](packets.md) or finding one fixed set of [swaps](swaps.md) useful to all certificates?

**Result.** There is a test on the table and the open graph alone. If it passes at $t$ labels with a constant variance threshold, some permutation splits the graph or retains at most $O(t^{-1/2})$ of its certificates. This suffices for the [cubic sum](packets.md#why-this-much-progress-would-suffice) when $t$ grows as any positive power of $k$. The test allows a different pair of matchings to witness each useful exchange. It can pass even if each reader gives the $k$ pieces just two distinct values.

## Conditions

In payment units let $V_{is}$ be reader $i$'s value of piece $s$. The new score of entry $ij$ is $A_{ij}+V_{i,\pi(j)}$ for an arbitrary fixed table $A$. Keep the payment reserve fixed. Require that all permutations be physically available and affordable. For example, suppose a saved allocation already gives each label one of these pieces, has shortfall at most $b$ and can be restored on failure. Put
$$
 \Delta=\max_i\left(\max_s V_{is}-\min_s V_{is}\right)>0 .
$$
Every entry changes by at most $\Delta$, so $k^2(b+2\Delta)<1/4$ suffices for the [price test](../../manuscript/sections/app5.tex#L47-L53). The table needs $O(k^2)$ queries if each piece costs a bounded number of queries per reader. Check the [payment and restoration conditions](../direct-support/settlement.md) separately. No part of the proof requires testing a payment on each permutation.

Choose $0<c\le1$. Count a label if **every pair of distinct open readers** $a,b$ there satisfies
$$
 \operatorname{Var}_{s}(V_{as}-V_{bs})\ \ge\ c\Delta^2
$$
under a uniform choice of one of the $k$ pieces. Use $t$ for the number counted. Require an integer $r\ge1$ with
$$
 96r\le ct,\qquad 4r(r+1)ks_*<\sqrt c\,\Delta ,
$$
where $s_*$ is the [surviving slack cutoff](../direct-support/support.md). The bound proved below is $O(1/\sqrt r)$, so the stated result uses $r=\lfloor ct/96\rfloor$ when the precision permits. The constants are for the proof. One can always inspect the best actual graph even if this sufficient test fails.

## A random pair of labels and pieces

Fix an entrance certificate. Take distinct labels $j,h$ uniformly in order, and independently take distinct pieces $s,u$ uniformly in order. A pairing of these labels with these pieces has two orientations. Call it visible if changing orientation changes the difference between the weights of two matchings in the certificate by at least $\sqrt c\,\Delta$ in absolute value.

Condition on a counted $j$. Two of its incident readers in the certificate occur in two perfect matchings $P,Q$ of the certificate. Fix them before choosing $s,u,h$. Put
$$
 x_{\ell v}=V_{P[\ell],v}-V_{Q[\ell],v},\qquad
 d_\ell=x_{\ell s}-x_{\ell u}.
$$
The change of the matching difference is $d_j-d_h$, up to sign. We have $\sum_\ell d_\ell=0$ by bijectivity and $|d_\ell|\le2\Delta$. The mean of $d_h$ over $h\ne j$ is $-d_j/(k-1)$. Consequently
$$
 \mathbb E_{s,u,h}(d_j-d_h)^2
 \ \ge\ \mathbb E_{s,u}d_j^2
 =\frac{2k}{k-1}\operatorname{Var}_{s} x_{js}
 \ \ge\ 2c\Delta^2.
$$
The square is at most $16\Delta^2$. Its probability of reaching $c\Delta^2$ is at least $c/16$. Thus the unconditional visibility probability $p$ for this certificate is at least $ct/(16k)$.

## One permutation supplies many independent switches

Randomly order the labels and independently order the pieces. Group consecutive positions into $m=\lfloor k/2\rfloor$ pairs, leaving the last assignment fixed if necessary. Forget the order of the two pieces within each pair. The number $X$ of visible pairs is now determined, with mean $\mu=mp\ge ct/48\ge2r$.

For two distinct positions in this list of pairs, the probability that both are visible is at most
$$
 p^2\left(\frac{k(k-1)}{(k-2)(k-3)}\right)^2 .
$$
Indeed, after exposing the first pair, there are at most as many visible choices as before, and the ordered choices for each of labels and pieces have fallen from $k(k-1)$ to $(k-2)(k-3)$. Hence $\operatorname{Var}X\le\mu+O(\mu^2/k)$, and Chebyshev gives $\Pr(X<r)=O(1/r)$.

Otherwise take any $r$ visible pairs. Their orientations are still independent fair bits. Each bit changes its own witnessing matching difference by more than $4r(r+1)ks_*$ irrespective of the other bits. The [antichain bound](swaps.md#proof-by-counting-subsets) gives survival probability at most $2^{-r}\binom{r}{\lfloor r/2\rfloor}$. Adding the exceptional probability proves the bound for this certificate.

The random experiment gives a uniform permutation. Average over certificates and choose a split or minimize their surviving count by finite enumeration using the same readings. The pairings and witnesses in the proof can depend on the certificate. Only the chosen permutation is implemented.

## Example and limitation

Take $k=2^m$. Index readers and pieces by binary vectors of length $m$, and set
$$
 V_{is}=w+a(-1)^{i\cdot s}
$$
with $w>a>0$ and the dot product modulo two. Here $\Delta=2a$. Every nonconstant sign row has mean zero and distinct sign rows are orthogonal. A difference of two rows has variance $a^2$ if one is constant and $2a^2$ otherwise. Thus $c=1/4$ works at every label of every connected matching-covered graph. On a tied old table we can take $a=k^{-20}$, $b=2a$ and $s_*<k^{-24}$ for sufficiently large $k$. This table can be realized with one constant density per reader on each piece and a common unit reserve. There is no grading along a single vector.

For [two concentrated changes](concentration.md), a large block of identical readers already makes the test fail there. Even unequal reader values need enough variation **across** pieces. The result gives a sufficient test on available stock. The protocol does not guarantee this stock, and its local backups need not be readable at every destination for free.

[Exact checks](check_variance.py) verify the visibility and second-moment inequalities and the example.
