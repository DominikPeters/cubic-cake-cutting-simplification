# Even small simultaneous margins require the logarithm

Consider the proposed shortcut of making all the [ballot options](../compiler/ballots.md#making-a-ballot) in one round, with all the readers on each side protected on every pair. The [positive-combination bound](round.md#globally-separating-options) rules this out at a fixed fraction of the natural margin. Here is a further obstruction when one can sacrifice **any fixed polynomial factor** in that margin. The earlier bound permits overlap among the second options. Here each family of options is disjoint, as in a physical allocation.

## Statement

Fix $a>1$. For all sufficiently large $k$, give a deterministic protocol a binary statistic $Q$ on a publicly measured interval, two balanced groups of readers and their gap $0<\Gamma\le k^{-2}$ in normalized $Q$-means. Ask for $k$ pairs of measurable sets $(A_j,D_j)$ such that

- the $A_j$ are pairwise disjoint, and the $D_j$ are pairwise disjoint,
- every high reader weakly prefers $A_j$ to $D_j$ for every $j$,
- one specified low reader prefers $D_j$ to $A_j$ by at least $\Gamma k^{-a}$ for every $j$.

For each such protocol there is an input of $k$ normalized readers with densities in $[1/2,3/2]$ requiring $\Omega_a(k^3\log k)$ individual Robertson–Webb queries. Cross-family intersections are allowed. The specified low reader's entire valuation may be public. Private probes are allowed throughout, including at points not previously used.

In particular take $\Gamma=k^{-2}$. For any fixed inverse-polynomial gap at most $k^{-2}$ the stronger requirement of $2k$ disjoint options and the stated margin in **all** rows on their respective sides has matching upper bound $O(k^3\log k)$. Indeed the fractional rates $(1\pm(Q-c))/(2k)$, with $c$ the gap midpoint, have lead at least $\Gamma/(2k)$. Use [direct rounding](../../manuscript/sections/app5.tex#L235-L250) with error at most $\Gamma/(10k)$ and take $k$ sufficiently large depending on $a$.

The proof is local to this simultaneous comparison task. It leaves open strict inequalities with no quantitative margin, different groups, and constructions that choose whom to protect separately for each pair. It makes no lower-bound claim for finding an envy-free allocation.

## Why two scales matter

Encode many auxiliary probability measures $B_h$ on disjoint intervals. High and low preferences force **each** option difference to have almost the same positive integral in all these measures. The size of this integral is chosen by the protocol. It may be very small.

We arrange that each time a protocol learns a new subdivision of one auxiliary measure, the new masses can be described using a bounded number of signed powers of two in that measure's units. The cumulative cost of **all** leaf descriptions increases by only a constant per subdivision. Final allocations need not respect these subdivisions, but we show that their integrals must be close to sums of whole leaf masses. Two different units for the powers of two prevent short descriptions from agreeing to the required relative accuracy. The proof therefore charges many subdivisions even if the protocol tries to harvest all options in very small areas.

## Two incompatible units

Put $b=\lceil a\rceil+8$, $u=k^{-b}$, $R=\lceil b\log_2 k\rceil$. For a sufficiently small fixed $c_b>0$ let $s=\lfloor c_b\log_2 k\rfloor$. Let $\mathcal V$ consist of real numbers expressible as sums of at most $s$ terms of the form $\pm2^{-r}$ with $0\le r\le R$. Repeated terms are allowed. Counting the multiplicities of the possible terms gives
$$
 |\mathcal V|\le {2(R+1)+s\choose s}
 \le \left(\frac{e(2R+2+s)}s\right)^s\le k^{1/10}.
$$
Such a $c_b$ exists since $c\log(1/c)$ tends to zero.

Choose $\alpha\in[1,2]$ so that
$$
 |v-\alpha w|>10 k^{-1/2}|w|
 \qquad(v,w\in\mathcal V,\ w\ne0). \tag{1}
$$
The excluded intervals have total length at most $20 k^{-1/2}|\mathcal V|^2<1$. One may choose a rational $\alpha$ and disclose it. Assign units $\alpha_h=1,\alpha,1,\alpha,\ldots$ to consecutive auxiliary measures.

## Physical readers and the comparison identities

Let $\mu$ be uniform on $[0,1]$, $S=[0,1/2]$, $Q=\mathbf1_S$ and $\rho=(2Q-1)\mu$ a signed measure. Then $\mu+\rho$ is uniform probability on $S$. Put $m=\lfloor k/8\rfloor$, $d=\lfloor m/10^5\rfloor$. Use the [sign matrix with erasures](round.md#a-matrix-allowing-omissions) $C$ of size $d\times m$. For any $h$ and any set $E$ of at most $m/16$ indices we may solve $Cz=e_h$ with $z_i=0$ on $E$ and $\|z\|_\infty\le64/m$.

Partition $S$ into $d$ equal public intervals $J_h$. Each probability $B_h$ is initially uniform on $J_h$ and will always be supported there. Use $\sigma=k^{-1/4}$. Maintain signed measures $P_i$ of mass zero on each half such that
$$
 \sum_i C_{hi}P_i=\sigma(B_h-\mu-\rho).
$$
Initially set $P_i=\sigma\sum_h z_i^{(h)}(B_h-\mu-\rho)$ using the solutions without erasures. On changing $B_h$ by a signed measure $\Delta$ of mass zero in one subinterval, add $\sigma z_i\Delta$ to $P_i$ with the erasures specified below.

The $2m$ coded high readers occur in pairs
$$
 \nu_i^\pm=\mu+\Gamma\rho\pm P_i.
$$
Their $Q$-means are $1/2+\Gamma/2$. Add a public high reader $\mu+\Gamma\rho$ and the specified public low reader $\mu-\Gamma\rho$. Fill the population to $\lfloor k/2\rfloor$ high and $\lceil k/2\rceil$ low readers with public measures $\mu+t\rho$, taking distinct $t$ in $[2\Gamma,3\Gamma]$ on the high side and in $[-3\Gamma,-2\Gamma]$ on the low side. All initial seam values are public. The actual gap is $\Gamma$. Density bounds, including all later changes, are proved below.

Write $B\psi=\int\psi\,dB$. For an output pair set $\psi=\mathbf1_A-\mathbf1_D$ and $x=\rho\psi$. The public high and low inequalities imply
$$
 x\ge k^{-a}/2,\qquad |\mu\psi|\le \Gamma x.
$$
Both coded high inequalities then give $|P_i\psi|\le\mu\psi+\Gamma x\le2\Gamma x$. Hence
$$
 |B_h\psi-x|\le \tau x,\qquad
 \tau=(1+2m/\sigma)\Gamma=O(k^{-3/4}). \tag{2}
$$
The same $x$ works for all $h$ and every completion of the transcript, since $\rho$ and the output are fixed. The relative tolerance in (2) lets us keep the gap $k^{-2}$ even when the requested margin is much smaller.

## Learning a subdivision costs a linear number of queries

Each $J_h$ starts as a single leaf of mass one. Keep $B_h$ uniform on each current leaf. A leaf of mass at most $u$ is stopped. On other leaves track interior endpoint incidences of queries to either coded reader of each pair, including arguments and returned cut points. At most two incidences arise per individual query. Answer with the current measures. When a leaf reaches $T=\lfloor m/32\rfloor$ incidences, split it at a median interior endpoint, counting repetitions. There are at most $T+1$ incidences there after the query. Each open child inherits at most $(T+1)/2$, including when many endpoints coincide at the split point. If more than one leaf is triggered, process each.

Let $M$ be the parent mass and $t\le1/2$ the shorter child's fraction of its length, choosing the left in case of equality. Fix $\delta=1/(1000b)$. Assign the shorter child mass $y$ satisfying
$$
 (1-\delta)tM\le y\le tM
$$
by rounding $tM/\alpha_h$ down to a fixed number $p_b$ of significant binary digits and multiplying back by $\alpha_h$. For example $2^{1-p_b}\le\delta$ suffices. The other child has mass $M-y$. The update to $B_h$ has zero total within the parent. Erase all indices of coded pairs having an interior incidence in that parent, at most $T+1\le m/16$. Their measures are unchanged. All cumulative readings in every other row survive because the update has zero total and all their endpoints are exterior to the open parent. This preserves the two ends of every earlier cut. Endpoints on a seam are harmless.

Each split needs at least $(T-1)/2$ new incidences on its leaf after its creation. The incidences so charged are disjoint across all splits, including ancestor and descendant. Thus $n$ splits require $\Omega(kn)$ queries. It suffices to consider a transcript of fewer than $k^4$ queries. If that bound is reached, freeze the current profile, which already witnesses the required cost. Under the bound there are at most $2k^4$ splits and at most $3k^4$ leaves.

## Positive densities throughout

A child occupying fraction $r$ of its parent's length has mass fraction at most $r^{1-2\delta}$. This is immediate for the shorter child. For the longer one use $r=1-t\ge1/2$ and
$$
 r^{1-2\delta}\ge r(1+2\delta\log(1/r))
 \ge r+2\delta rt\ge r+\delta t.
$$
Here logs without a base in the density estimates are natural. A leaf of relative length $\ell$ in $J_h$ has mass at most $\ell^{1-2\delta}$. A parent being split has mass greater than $u$, so $\ell>k^{-b/(1-2\delta)}$ and its density is at most
$$
 2d\ell^{-2\delta}\le 2d\,k^{2b\delta/(1-2\delta)}\le 2d\, k^{1/100}.
$$
Its children have densities at most $4d\,k^{1/100}$, even if stopped.

The coefficients used in updates can vary. To control their sum, follow a point in one $J_h$ along its path. Each relative density change in absolute value is at most $\delta$ on a shorter child or $\delta t/(1-t)$ on a longer child. Both bounds are at most $2\delta\log(1/r)$, and both are at most $\delta$. Up to the parent of the last split these logarithms telescope to at most $b\log k/(1-2\delta)$. Use the bound $\delta$ for the last change. Thus the sum of the absolute changes in the auxiliary density at that point is $O_b(d\,k^{1/100}\log k)$, even if the path uses a great many unbalanced splits. One final change by a factor in $[0,2]$ on a leaf also fits this bound.

At initialization the pointwise sum of absolute densities of $B_h-\mu-\rho$ over $h$ is at most $4d$. Each update at a point uses just one $h$ and coefficients at most $64\sigma/m$. Thus every physical density differs from one by at most
$$
 3\Gamma+O_b\bigl((d/m)k^{-1/4+1/100}\log k\bigr)<1/2
$$
for sufficiently large $k$. All densities refer to almost-everywhere values. The profiles are normalized, strictly positive and nonatomic. There is no dependence on plateau behavior.

## Arbitrary output cuts cannot avoid the count

Fix $h$ and one output $\psi$. In each unstopped leaf let $Z$ be the value of $\psi$ in its conditional distribution under $B_h$. Multiply that leaf's density by
$$
 1+(\mathbb EZ-\psi)/2.
$$
This factor lies in $[0,2]$ and preserves its mass. Make the updates on these disjoint leaves with their respective interior indices erased. Each leaf has fewer than $T$ incidences. The transcript and public data are unchanged, the physical bounds above hold, and $B_h\psi$ drops by $\sum M\operatorname{Var}(Z)/2$ over these leaves. By (2) in both completions we must have
$$
 \sum_{\mathrm{unstopped}}M\operatorname{Var}(Z)\le4\tau x.
$$
Each pair can be tested against a different completion of the same transcript.

Replace the contribution of such a leaf by $M s_j$, with $s_j=1$ if $\psi_j=1$ on a strict majority of its conditional mass, $s_j=-1$ for a strict majority of $-1$, and zero otherwise. For a random variable taking values in $\{-1,0,1\}$,
$$
 |\mathbb E Z-s_j|\le4\operatorname{Var}(Z).
$$
Indeed if any value has mass $p>1/2$, it is the selected value, the error is at most $2(1-p)$ and the variance is at least $p(1-p)$. Otherwise the variance is at least $(1-\sum_z\Pr(Z=z)^2)/2\ge1/4$, by taking two independent copies. At most one index $j$ selects $+1$ on any leaf since the $A_j$ are disjoint, and at most one selects $-1$ since the $D_j$ are disjoint. Set all coefficients on stopped leaves to zero. Their combined mass is at most $3k^4u$. Thus for each pair the signed sum of the chosen leaf masses differs from $x_j=\rho\psi_j$ by at most $17\tau x_j+3k^4u$.

## Counting the binary terms

Describe each root mass by one special term $1$. At every split give the shorter child the at most $p_b$ terms $\alpha_h 2^{-r}$ of $y$. Give the longer child all the old terms and the negatives of those new terms. The special term survives in just one leaf. If $n_h$ splits occurred in $J_h$, the total number of ordinary terms across all its leaves is at most $2p_b n_h$. Ignore ordinary terms with $r>R$. The error per signed sum is at most $4p_b n_h u$. Consequently its truncated version $v_{hj}$ satisfies, for sufficiently large $k$,
$$
 |v_{hj}-x_j|\le 17\tau x_j+(3+8p_b)k^4 u
 \le k^{-1/2} x_j. \tag{3}
$$
Here $x_j\ge k^{-a}/2$ and $b\ge a+8$. Each ordinary term occurs in at most two sums for that $h$. Only two sums at most use the special term.

Pair consecutive indices $h,h+1$ with units $1,\alpha$ respectively. For at least $k-4$ pairs of options $j$, neither signed sum uses a special term. If both sums for one such $j$ used at most $s$ ordinary terms, then $v_{hj}=v$ and $v_{h+1,j}=\alpha w$ for $v,w\in\mathcal V$. By (3), $|w|\ge(1-k^{-1/2})x_j/2>0$ and $|v-\alpha w|\le2k^{-1/2}x_j$. This contradicts (1). Hence
$$
 4p_b(n_h+n_{h+1})\ge (k-4)(s+1).
$$
There are $\lfloor d/2\rfloor=\Omega(k)$ such index pairs. This forces $\Omega_a(k^2\log k)$ splits, each charged $\Omega(k)$ individual queries. This proves the stated obstruction.

