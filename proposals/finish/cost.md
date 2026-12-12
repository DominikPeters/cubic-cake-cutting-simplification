# Exact completion at bounded directional dimension

A group with coincident preferences on a measured grid need not be indifferent to the whole cake. Indifference **within each of several lists of units** is enough. Give every buyer one unit from each list. The number of lists needed for the other buyers depends on their directional dimension, independently of the size of the indifferent group.

The first result is an exact completion with a transcript test. The second, for arbitrary small-dimensional profiles, supplies strict comparisons across separated groups at the same order of cost. The latter alone does not justify releasing any reader. We give the recursive accounting that separates a single affordable test from expensive repeated use.

## 1. One unit from each list

Use $k$ positive readers. Have one reader cut $kq$ equal cells and record them publicly at cost $O(k^2 q)$ individual Robertson–Webb queries including all new endpoints. Each of $q$ lists has $k$ units. Sort and group the cells using all the answers. Units may instead be disjoint unions of already recorded pieces covering the cake to be allocated. Cost the original readings in that case. No regularity within units is assumed. The result applies to arbitrary legal replies, including plateaus.

Index each unit by $t$ and let $B(t)$ be its list. For each reader $i$ subtract the average on that list from each unit value,
$$
 a_{it}=v_i(t)-\frac1k\sum_{u\in B(t)}v_i(u),\quad
 \sigma_i^2=\frac1{kq}\sum_t a_{it}^2,\quad
 z_{it}=a_{it}/\sigma_i
$$
with $z_{it}=0$ if $\sigma_i=0$. Let $s$ count the **active** readers, those with $\sigma_i>0$, and $d$ be the linear rank of the $z$ rows. An inactive reader may have a different preference between every two lists. For any allocation giving exactly one unit per list to each reader, all awards are equal in her measure.

Suppose $s\ge2$, $L\ge1$, $0<g\le1$, and
$$
 |z_{it}|\le L,\qquad
 \frac{1}{kq}\sum_t z_{it}z_{jt}\le1-g
 \quad(i\ne j\text{ active}).
$$
The following list count suffices,
$$
 q\ \ge\ \max\left\{2048(L/g)^2\log(16s^2),\
                         48d L^2/g\right\}.                    \tag{1}
$$
There is a complete exact envy-free allocation by list permutations. Each active reader prefers her own assignment to every other by at least $\sigma_i qg/(8L)$. This also works with old holdings $H_{ij}$ if each inactive reader already weakly prefers her label and each active reader's deficit against every relevant rival is at most $\sigma_i qg/(8L)$. In that extension the net advantage can be zero. With $s=0$ every permutation works from empty holdings. With $s=1$ the active reader takes her favorite in each list, even for $q=1$.

For fixed $L,g$, (1) requires a threshold of order at most $d+1$. Indeed the active rows divided by $\sqrt{kq}$ have Euclidean norm one in dimension $d$ and pairwise distance at least $\sqrt{2g}$. Disjoint open balls of radius $\sqrt{g/2}$ fit inside a ball of radius $1+\sqrt{g/2}$, hence $s\le (1+\sqrt{2/g})^d$. A dimension bounded independently of $k$ therefore admits an $O(k^2)$ test. This is about the data returned at the tested size. It does not presume that the parameters remain bounded under refinement.

Use deterministic finite search over lists and permutations. Raw envy tests suffice. For a margin guarantee one may maximize the smallest active margin divided by $\sigma_i$ for fixed lists, comparing signs and squared ratios. The calculation can be expensive. No random queries, square-root oracle or lower bound on a nonzero $\sigma_i$ is needed.

### Give the active readers their units

Let $\bar z_t=k^{-1}\sum_j z_{jt}$. Start with fractional assignments
$$
 F_{tj}=\frac1k\left(1+\frac{z_{jt}-\bar z_t}{2L}\right).
$$
In each list this is a doubly stochastic matrix since every row of $z$ sums to zero there. The centered score advantage in active row $i$ over every other $j$ is at least
$$
 \sum_t z_{it}(F_{ti}-F_{tj})\ge qg/(2L)=4b,\qquad b=qg/(8L).
$$

Round on cycles within the separate lists as in the [whole-cell argument](../parallel/exact.md#rounding-without-changing-the-cell-counts). The same product bound holds over all lists. One step changes at most two factors of any one recipient's product, in opposite directions. For each fixed active row and recipient, the probability of changing the centered score by more than $b$ is at most
$$
 4\exp\big(-qg^2/(2048L^2)\big).
$$
Indeed apply the product bound separately to the positive and negative parts of $z_{it}$, each with weighted second moment at most $2q$ since $F_{tj}\le2/k$. Test both tails at $b/2$ with exponential parameter of magnitude $g/(64L)$.

If $s>k/2$, test all $sk\le2s^2$ entries in active rows. Otherwise test **only the $s^2$ entries for active readers judging active recipients**. In either case the probability of any failure is at most $1/2$ by (1), proving existence. In the first case the margin is already at least $2b$ in centered units. In the second case fix the active awards from a successful rounding and forget the other assignments.

### Balance the rest with an error independent of their number

There are $m=k-s\ge s$ vacant labels and exactly $m$ remaining units per list. For a given active row, every vacant label had the same fractional target. The mean remaining score differs from this target by at most $sb/m\le b$ because the active awards changed their total by at most $sb$.

In a subproblem with $r\ge2$ vacant labels and $r$ units per list, set $h=\lfloor r/2\rfloor$. Choose fractions in $[0,1]$ of the units, exactly $h$ per list in sum. Require each row of the active scores to receive fraction $h/r$ of its current total. The constant fraction is feasible. At a vertex there are at most $2d$ strictly fractional units. Indeed if there are $f$ fractional units in $a$ affected lists, then $f\le a+d$ by rank and $2a\le f$ by the integral list totals. Within each affected list round these units in any way preserving the list count. Each side's total in every active row is within $2dL$ of its intended share. Recurse on both sides down to single labels.

The error in a child's mean relative to its parent's mean is at most $2dL$ divided by the child's size. Along any path these reciprocal sizes sum to at most three, since a child is at most two thirds of its parent. Thus each final centered score is within $6dL\le b$ of the initial residual mean. It differs from its original target by at most $2b$. The active reader's own award lost at most $b$, leaving advantage at least $4b-b-2b=b$. Returning to physical units proves (1). These numerical splits introduce no oracle calls.

### A measured example beyond the zero-row case

Take $k$ a multiple of four, $k\ge8$, and $q$ even. Use $q$ lists of $k$ units split into two equal halves each, making $2kq$ measured cells. Take the reference reader uniform. Give $k-3$ other readers respective densities
$$
 1+c_i\big((-1)^\ell\pm e_t\big)
$$
on the two halves of unit $t$ in list $\ell$, with $0<c_i\le1/4$ and distinct $0<e_t<1/4$. All these readers have nonzero, positively proportional deviations on the finer grid, with no repeated cell values within a row. All are indifferent within each list of paired units. For the last two readers give each list equally many of the four sign pairs $(X_t,Y_t)\in\{-1,1\}^2$. Use densities $1+\epsilon X_t$ and $1+\epsilon Y_t$ on their respective units for arbitrary $0<\epsilon<1$. The residual test has $s=d=2$, $L=g=1$. There is no required relationship between the individuals' discrepancy scales. The earlier [single-grid separation test](../parallel/exact.md#sufficient-condition) fails on the repeated directions at the finer scale. The present test verifies a complete exact allocation for sufficiently large constant $q$. Only the cell readings matter for that verification.

A ray of repeated preferences by itself gives no such guarantee. For the [binary uniqueness example](../parallel/exact.md#why-this-leaves-a-genuine-obstruction), even equal-count bundles cannot tie in that ray. The list hypothesis is doing genuine work.

## 2. Cross-group comparisons on an arbitrary low-dimensional grid

Now dispense with the list restrictions. Use the same $kq$ cells, subtract each reader's overall cell mean, normalize deviations by their root mean square as before, and keep $|z_{it}|\le L$. Exact cancellation within groups is no longer promised. For any fractional allocation $F$ with unit cell totals and recipient totals $q$, suppose that every $z_i$ is within $\eta$ in supremum norm of a row $w_i$ of a common subspace of dimension $d$. There is an integral assignment $X$ with the same counts satisfying
$$
 \left|\sum_t z_{it}(X_{tj}-F_{tj})\right|
     \le (2d+2)(L+\eta)+2q\eta=:E                  \tag{2}
$$
for every reader $i$ and recipient $j$.

**Proof.** Keep every count exact, fix all integral entries and initially preserve the $d$ independent subspace moments at every recipient. Permanently drop these moment equations at a recipient as soon as at most $2d+2$ of its entries are fractional. There is always a nonzero rounding direction if any fractional entries remain. Write $f$ for their count, $T$ for their incident cells, $J$ for their incident recipients and $C\subseteq J$ for recipients still constrained by the extra moments. Integrality of the counts gives degree at least two at all incident vertices. Thus
$$
 |T|\le f/2,\qquad |J|+d|C|\le f/2,
$$
with the second inequality strict if $C\ne\varnothing$, by the dropping rule. If $C$ is empty, one count equation is redundant. The remaining equations have rank less than $f$. Move in a null direction to the first new integral entry. Repeat, breaking ties in fixed order.

When recipient $j$ drops its equations, its moment for $w_i$ is still the target. All its subsequent changes affect at most $2d+2$ cells, each with weight of magnitude at most $L+\eta$. For $z_i-w_i$ compare the original and final assignments directly, both having mass $q$. This gives (2).

Use the fractional formula of section 1. If designated comparisons by active readers satisfy $z_i\cdot z_j/(kq)\le 1-g$, and
$$
 \eta\le g/(32L),\qquad q\ge64(d+1)L^2/g ,
$$
then $E\le qg/(8L)$. Every designated comparison has advantage at least $\sigma_i qg/(4L)$ after rounding. Every other comparison has deficit at most $2E\sigma_i$, by Cauchy–Schwarz in the fractional formula. Inactive readers are indifferent. In particular a single isolated direction against one tight cluster costs $O(k^2)$ at fixed concentration and gap when the cluster approximates a single direction to the required supremum error. Designate both directions across those groups wherever the observer is active. The result at $\eta=0$ can use the row span directly. A finite search for an allocation works also if only existence of an approximating subspace is known.

This does not permit handing the cluster the union of its awards to divide arbitrarily. Recutting might destroy an isolated reader's advantage, and the cluster's current deficits need not vanish. The $O(k^2)$ bound covers preparation of the comparisons.

## 3. What may be charged recursively

If a node of population $k$ has child sizes $k_j$ summing to at most $k$, let $a=k-\max_j k_j$ with maximum zero for a terminal node. Then
$$
 k^3-\sum_j k_j^3\ge k^3-k(k-a)^2\ge k^2 a .
$$
A geometric sequence of measured grid trials through $q$ costs $O(k^2q)$ even if all earlier grids are discarded. A terminal success can pay for $q=O(k)$, while an actual split with $a$ departing readers can pay for $q=O(a)$ from this budget. In particular one may spend a fixed number of constant-size grids per genuine population reduction, including unsuccessful attempts before another method achieves that reduction. Be explicit about counting every failure in the same population. A general schedule that allows order $\log k$ full grid layers at every unit decrease has sum of allowances $\Theta(n^3\log n)$. This is a limitation of that accounting, not a lower bound for arbitrary protocols.

[Finite checks](check_cost.py) exercise the rounding, residual balancing, measured example, and query potential. No unconditional deletion of a last-use obligation follows.
