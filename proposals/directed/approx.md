# A directed split for divisible goods and a barrier to turning it into cake

We can obtain a large [directed cut](../physical/directed.md) on measured goods with one strictly concave optimization at a fixed point. Only two numbers per grant need regularization. A sparse solution has at most $5p$ positive entries. This result is for awards from empty holdings. There is a supercubic lower bound on converting even these targets into physical awards if one caps each rival at the earned **fractional** utility plus a small error. The bound allows free rematching. It leaves comparisons against actual own awards open.

## Measured goods

Let $p\le k$ readers be positive on a recorded stock $T$. Normalize each to unit value on $T$. Suppose a recorded statistic $0\le Q\le1$ has means at least $c+\Gamma/2$ on one list of $b$ readers and at most $c-\Gamma/2$ on another list of $b$ readers. Take $0<\Gamma\le1$ inverse polynomial, $0\le c\le1$, $2\le b\le p/64$ of order $k^{19/20}$. The constants permit decreasing the target minority by a fixed factor.

Make $p$ goods of each sign $s_g\in\{+1,-1\}$ with rates

$$
 \frac{1+s_g(Q-c)/2}{2p}.
$$

Apply [private blocks](../../manuscript/sections/app5.tex#L315-L333) to the $D=4pb$ listed masses, to accuracy $\Gamma/(64p)$. With $\ell=\lfloor\log_2 k/100\rfloor$ and a sufficiently large constant number of blocks the cost is $O(k^2b)$, including public measurements. Indeed $2b\,2^\ell=O(k)$ and the precision is inverse polynomial. For sufficiently large $k$ this yields measured values $v_{ig}$ summing to one in each row. Each listed row has

$$
 \frac{1}{8p}\le v_{ig}\le\frac1p,\qquad
 v_{ig}-v_{it}\ge d/p,\quad d=\Gamma/16
$$

for every favored $g$ and opposite $t$, where the bounds on individual values apply to all goods. The planned difference is at least $\Gamma/(4p)$. No accuracy in the other rows is required. Each whole good may be disconnected. The sign guarantee is across **all** goods of opposite signs. This prevents a specialist from removing every discriminating good while leaving both lists to buy only indistinguishable goods.

## Fractional awards

Treat each measured good as a divisible unit with constant values per fraction. Give $x_{ig}\ge0$ to reader $i$, with $\sum_i x_{ig}=1$ for each good. Write $u_i=v_i x_i$ and $y_i=(\sum_{g:+} x_{ig},\sum_{g:-}x_{ig})$. Set $\eta=d/(100p^2)$. For $\theta\in[1,1+\eta p^2]^p$ maximize

$$
 \sum_i \theta_i\log u_i-\frac{\eta}{2}\sum_i\|y_i\|_2^2.
$$

The optimal pair $(u,y)$ is unique by strict concavity in these coordinates. It depends continuously on $\theta$. Indeed equal shares give a uniform finite lower bound on the objective, each summand is nonpositive, and so all optimal utilities are bounded away from zero for fixed $p$. Compactness then gives continuity by taking subsequences. Since each coordinate of $y_i$ is in $[0,p]$, Brouwer supplies a fixed point

$$
 \theta_i=1+\frac{\eta}{2}\|y_i\|_2^2.
$$

At this point consider transferring a small fraction of grant $j$ to $i$. The directional derivative at the optimum gives

$$
 \theta_i\frac{v_i x_j}{u_i}
 \le \theta_j+\eta(y_i-y_j)\cdot y_j
 = \theta_i-\frac{\eta}{2}\|y_i-y_j\|_2^2.
$$

Thus every reader weakly prefers its own grant, so $u_i\ge1/p$. Since $\theta_i\le2$, we have the quantitative margin

$$
 u_i-v_i x_j\ge\frac{\eta}{4p}\|y_i-y_j\|_2^2. \tag{1}
$$

One entire list receives only its favored sign. Otherwise some high reader consumes a minus good and some low reader consumes a plus good. Exchange the same small fraction of the two goods. The log terms increase at rate at least $2d/p$ since $\theta_i\ge1$ and $u_i\le1$. The penalty costs at most $2\eta p<2d/p$, a contradiction.

Keeping all $2p$ column sums, $p$ utilities and $2p$ family totals fixed, take any vertex. It has at most $5p$ positive entries by rank and retains the preceding conclusions. Write $+$ for the sign of a pure list, reversing names if needed.

## Size of the cut

Draw $i\to j$ if $u_i-v_i x_j<\delta$, where $\delta=\eta/(2^{16}p^3)$. By (1), the family totals of the endpoints differ by less than $1/(64p)$ in Euclidean distance. Every strongly connected component has diameter at most $1/64$ in these coordinates by using simple directed paths.

A component of size $>p-b$ would contain a pure listed reader $h$. Inside, every minus quantity would be at most $1/64$, and $y_h^+\le p/(p-b)+1/64<2$ by averaging the plus quantities. Thus $u_h\le2/p$. The component consumes minus goods worth at most $1/64$ to $h$, while the fewer than $b$ outside grants are each worth at most $2/p$ by envy-freeness. Their sum cannot cover the minus family's value of at least $1/8$ to $h$.

Taking the shortest topological prefix of components of size at least $\lfloor b/2\rfloor$ gives both sides of that size and margin at least $\delta$ from the suffix to the prefix. Dropping some comparisons only helps. This is a cut on the **new awards alone**. In particular it need not absorb an old deficit of order $k^{-8}$.

For finite arithmetic and any $0<\xi<\delta$, one can search rational matrices with at most $5p$ positive entries, exact column sums, a pure list and (1) with additive loss $\xi$. Density within the support of the sparse optimizer proves termination. The edge length bound still holds because $\delta+\xi<2\delta$. Outside grants in the size argument now cost at most $2/p+\xi$, which leaves slack. This uses no additional queries. The optimization is an existence argument and the search has no claimed running time bound.

## A barrier even for rival caps at fractional utility

Let $p$ grow through multiples of three, $k=p$, $b=\lceil p^{19/20}\rceil$, $\Gamma=p^{-20}$, $c=1/2$. Consider the following conversion problem. Given the public measured goods, their seams, the lists and any exact optimizer at a fixed point above, partition the whole stock into $p$ physical grants $Y_j$ and match them bijectively. Require only

$$
 v_i(Y_j)\le u_i+p^{-6}
 \quad\text{for every grant not matched to }i. \tag{2}
$$

There is no constraint on the matched grant, on the family totals, or on respecting the fractional support. For sufficiently large $p$ this problem can require $\Omega(p^3\log p)$ deterministic individual Robertson–Webb queries. The example realizes every listed rate exactly, even separately on each level of $Q$. The same lower bound holds with ordinary equal-budget equilibrium utilities, or after perturbing the targets by at most $p^{-6}$.

### Why the targets can be too restrictive

In each sign put $p/3$ heavy goods and $2p/3$ light goods. Every unlisted reader has identical measured values $w_g=3/(4p)$ on heavy goods and $3/(8p)$ on light goods. The listed readers of type $t\in\{+1,-1\}$ see $(1+t s_g\Gamma/4)/(2p)$. By envy-freeness all unlisted readers attain the same fractional utility $u_0\le1/(p-2b)$.

For sign coordinate $s_g$ the marginal price of a good is

$$
 \pi_g=\max_i\big(\theta_i v_{ig}/u_i-\eta y_i^{s_g}\big).
$$

A positive consumer attains the maximum by the first-order condition for shifting a fraction of this good. Thus reader $i$ spends $1-\eta\|y_i\|_2^2/2\in[1-\eta p^2,1]$. Each price is at least $3(p-2b)/(8p)-\eta p>1/4$ for large $p$. Each of the four types has at least $p/3$ goods, so the $2b=o(p)$ listed readers cannot buy a whole type. Prices are constant within a type. An unlisted consumer of that type therefore gives $\pi_g\le(1+\eta p^2)w_g/u_0$ for every good of the type. Summing prices yields

$$
 \frac1p\le u_0\le\frac{1+\eta p^2}{p(1-\eta p^2)}\le \frac1p+p^{-6}.
$$

This argument also works with $\eta=0$ for ordinary equal-budget markets. If each underlying unlisted measure appears at least twice, some copy is a nonholder of each grant. Even after the allowed target perturbation, (2) forces every such measure to value every grant at most $1/p+3p^{-6}$. Since the partition is complete, the sum of absolute deviations from $1/p$ is at most $6p^{-5}$ per underlying measure.

### Public seams consistent with a hard physical instance

Use the [signed matrix, private query adversary and density bounds](../physical/round.md#a-matrix-allowing-omissions) with $m=\lfloor(p-2b)/2\rfloor-1$ underlying rows $\nu_i$, a uniform anchor $\mu$, two copies of each and a possible spare anchor. Take $D_0=\lfloor m/10^5\rfloor$ auxiliary measures $B_h$, $L=\lceil\log_2 p\rceil$ and $\sigma=2^{-L}$. Here $D_0$ counts intervals. Partition the unit interval into $D_0$ equal intervals $J_h$. In each interval give the level $Q=(1+\alpha)/2$, $\alpha=\pm1$, a fraction $(1+\alpha\Gamma)/2$ of its length. Within each level in each interval make a cell of relative length $w_g$ for each good $g$. A good consists of its cells over all levels and intervals.

Give $B_h$ initial uniform probability on $J_h$. Its $4p$ bands are precisely the cells there, with fixed masses

$$
 a_{\alpha g}=\frac{1+\alpha\Gamma}{2}w_g .
$$

The signed encoding has $\sum_i C_{hi}(\nu_i-\mu)=\sigma(B_h-\mu)$. Initially $\nu_i=\mu+\sigma\sum_h x_i^{(h)}(B_h-\mu)$ for bounded right inverses of $C$. Every $B_h$ agrees with $\mu$ on whole goods and on $Q$, so each $\nu_i$ has the required measured values and $Q$-mean $1/2+\Gamma/2$. Changes within bands preserve all public seam readings. A listed $t$ reader gives mass $(1+t\alpha\Gamma)/(2D_0)$ to the $\alpha$ level in each $J_h$, and relative mass $(1+s_g\alpha/4)/(2p)$ there to good $g$, with constant density per cell. This gives exactly the desired list means and measured values. These readers can be disclosed completely.

For clarity, the equal band masses in the earlier adversary are unnecessary for its query accounting. The initial density of $B_h$ is still $D_0$ throughout $J_h$. A shrink to either half retains the band mass and doubles its conditional density, as before. After $\lfloor m/32\rfloor$ private endpoint incidences in a current unfinished band shrink to the less queried half, updating with a bounded right inverse that vanishes on the queried underlying rows there. Count queries to either copy. This preserves all observations, the signed identities and positive densities exactly as in the earlier proof. Each finished band therefore costs $\Omega(pL)$ incidences. At termination a mean-preserving factor in $[0,2]$ on each unfinished band is also possible by the same zero-coordinate updates.

### Why the new band sizes still force many cuts

On any consistent profile meeting (2), the signed identities and the absolute deviation bound imply, for each $h$,

$$
 \sum_j |B_h(Y_j)-1/p|
 \le (1+2m/\sigma)6p^{-5}<10^{-3}
$$

for sufficiently large $p$. Fix $h$. Temporarily assign each band wholly to a label of maximum conditional share. The resulting label masses are each within $\Gamma$ of a multiple of $3/(16p)$, because the untilted band weights with $\Gamma=0$ are $3/(8p)$ and $3/(16p)$. Every multiple differs from $1/p$ by at least $1/(16p)$. Thus each whole-band label mass differs from $1/p$ by at least $1/(20p)$.

In a band let $z_j$ denote the actual conditional shares, $a$ its mass. Rounding to a largest label changes the mass vector by at most $2a(1-\max_j z_j)$ in total absolute distance. Consequently $\sum a(1-\max_j z_j)\ge(1/20-10^{-3})/2$. If the finished bands have mass at most $1/100$, the unfinished bands contribute at least $0.0145$ to this sum.

Take the union $Y$ of a random subset of labels by independent fair coins. For its conditional share $z$ on a band,

$$
 \mathbb E[z(1-z)]=\frac{1-\sum_j z_j^2}{4}\ge\frac{1-\max_j z_j}{4}.
$$

Some fixed subset therefore has $\sum_{\rm unfinished} a z(1-z)>0.003$. On each unfinished band multiply the auxiliary density by $1+z-\mathbf1_Y$, preserving its mass and all query responses by the updates above. This decreases $B_h(Y)$ by more than $0.003$, impossible if both profiles obey the absolute deviation bound $10^{-3}$. Thus more than $1/100$ of the mass in every $J_h$ must finish. Each band weighs at most $1/p$. There are $\Omega(p^2)$ finished bands, giving the asserted lower bound.

## Consequences

The [finite checks](check_approx.mjs) exercise the fixed point identity, a sparse optimal example, the price and cut estimates, the public-cell construction and the band calculations. They do not prove an asymptotic query bound.

The obstruction is local to conversion from the stated measured data. It need not describe the actual transcript of a chosen private-block implementation or a reachable high-rank stop. A physical method may use extra information from upstream queries, change the goods or raise a rival cap when a reader actually earns more on its own grant. Neither the fixed-label deficit nor physical realization with such adaptive allowances is resolved. No protocol obligation can be removed on this evidence.
