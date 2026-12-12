# How much precision do adaptive whole bonuses need?

There is a trade-off even with an oracle returning **exact** envy-free awards on each bonus stock. This strengthens the [fixed list example](../unify/limit.md). The numbers of available credits and the precision of the final guard both matter. No lower bound on general cake cutting is intended.

## The contract tested

Take $p=k$ positive buyers with empty old holdings and complete comparisons. Use the [two-copy offers](../unify/split.md#the-main-observation) with the two designated lists, $B=\lceil p^{4/5}\rceil$ or any other $B=o(p)$. Every buyer has a plus award and a minus award. Both choices are true favorites within their sign. A proposed payment procedure may do the following.

1. Select at most $M\ge1$ disjoint stocks in a separate bonus region. The shape and size of each can be chosen **after** seeing all earlier answers and all menu scores. The masses $f_i$ of each stock may vary by buyer. We only require $\max_i f_i\le C\min_i f_i$, where $1\le C<p/2$. A zero stock is allowed.
2. On each stock obtain a complete envy-free division with one award per buyer. Select any subset of these calls after seeing the results. A plus winner takes their own award from every selected call. Nobody else takes a bonus. This allows arbitrary adaptivity, discards and a final choice of signs. There is no need to follow the putative maximizing signs.
3. Return all unused material, except the final reserve, to the real allocation. Use its near-favorite guarantee. Attach the chosen options and bonuses by buyer. Seek any proper division with a lead of at least $\Delta>0$ on every open comparison to another group. Even **the best** label inside the buyer's group may serve as the witness.

The allowance counts bonus awards per buyer, including ones that could be selected together after one larger call. For example, an independently prepared list of $D$ awards on equal stocks counts as $D$ opportunities. An allocator promising extra structure across a larger collection of awards is outside this model. The lower bound counts the available awards, not just the number of calls to an implementation. It assumes the awards are redeemed by their intended buyers. The rule used for the upper bound below has this form.

For the hard instances below the main allocation may always return equal shares of each remaining cell. Thus it adds no differences in any row. This is a permitted response at the specified entrance. Our lower bound concerns deductions from the solver's guarantee alone. An algorithm that deliberately controls its output or uses the remaining cake jointly with the bonuses need not satisfy this model.

## Statement

Let $\alpha$ be the common mass of the paired offer stock, $d_*=3\alpha/(64p)$, $0<\Delta<d_*$ and $R=p/(2C)>1$. Put
$$
 J=1+\left\lceil\log_R(4M d_*/\Delta)\right\rceil .
$$
If
$$
 \binom{M+J}{J}\le p-B, \tag{1}
$$
there is a **fixed** valuation profile and an online choice of exact solver outputs that defeat every such strategy. The witness lists still contain at least $\lfloor B/2\rfloor$ buyers per sign.

Three consequences for $C\le p^{1-\delta}$ with any fixed $\delta>0$ are useful.

* For a guard with $d_*/\Delta\le p^a$ for fixed $a$, one needs $M=p^{\Omega(1)}$. Indeed if $M\le p$, then $J$ is bounded by a constant depending only on $a,\delta$. Having $M>p$ is already enough for this conclusion.
* If $M=O(\log p)$, a guaranteed guard requires $\log(d_*/\Delta)=\Omega((\log p)^2)$. For $J=o(\log p)$ the logarithm of the left side of (1) is at most $J\log(e(1+M/J))=o(\log p)$. More quantitatively, if $M\le K\log p$, choose $c>0$ so that $c\log(e(1+K/c))<1/2$. Then $J\le c\log p$ already implies (1) for large $p$. The [binary upper bound](sizes.md#a-binary-version) matches the order of this logarithmic precision when $\alpha$ and the witness gap are inverse polynomial. The [previous construction](../unify/split.md) uses polynomially many available awards for fixed inverse-power precision.
* For fixed $M$ the consequence is sharper. The binomial coefficient is at most $(M+J)^M$. A guarantee requires $J=\Omega_M(p^{1/M})$, so $\log_p(d_*/\Delta)=\Omega_{M,\delta}(p^{1/M})$. The [size rule](sizes.md) attains this order with $m=M$ at the stated inverse-polynomial witness scales.

## Fixed readers

Use a binary statistic $Q$ with midpoint $1/2$. In all stocks put fraction $q_i$ of buyer $i$'s value on $Q=1$. On the paired stock use common length proportions in each binary cell for the two rates $(1\pm(Q-1/2)/4)/(4p)$. Give equal parts of the grant stock on each cell to all temporary labels. Thus in every row all labels with a specified sign have the same value and
$$
 d_i=A_i^- - A_i^+=\alpha(1/2-q_i)/(8p).
$$
The two lists can use distinct symmetric means in $[1/8,1/4]$ and $[3/4,7/8]$, including their extreme endpoints. Fix one plus witness $a$ with $d_a=-d_*$. The bonus region is a disjoint union of private bands, one per buyer. Only its owner values each band. Give every buyer the same total value on this region and split their own band into two cells in the indicated proportions. All measures are nonnegative and nonatomic, with public initial cells. The other stocks can have common cells and constant row densities on each cell. These rules realize the two-copy entrance without imposing a specific history of failures.

Define $x_j=d_*R^{-j}$ for $0\le j<J$. For every distinct sum
$$
 y=\sum_{j=0}^{J-1}n_j x_j\le d_*,\qquad n_j\in\mathbb Z_{\ge0},
 \qquad \sum_j n_j\le M
$$
include an unlisted buyer with $d_i=y$. This includes zero. Stars and bars bounds the number by the left side of (1). Fill remaining rows with $|d_i|\le d_*$. This finishes the choice of all valuations before any request.

## Online awards

On each stock let $z=\max_i f_i/p$. Give the special witness $a$ exactly the same reading $f_a/p$ on every credit award. Every other buyer must see **both its own award and the award of $a$** as favorites of the same value. This is possible at any common value $x$ in
$$
 [z,\min_i f_i/2]\supseteq[z,Rz].
$$
Give those two awards value $x$ in this reader's band and divide the remaining mass equally among the other $p-2$ awards. Each remaining value is nonnegative and at most $x$. Private bands make all rows simultaneously realizable, also for adaptively chosen subpieces. This yields exact envy-freeness.

* If $z>d_*$ use $x=z$.
* If $x_{J-1}\le z\le d_*$ use the **smallest** listed $x_j\ge z$. It lies in $[z,Rz]$.
* If $z<x_{J-1}$ use $x=z$. All such retained calls together contribute less than or equal to $\Delta/4$.

The lower bound already holds for common masses, by setting $C=1$. The wider interval shows why small errors in producing an equal-mass stock do not help.

## Why no division is certified

Let $X$ be the sum of the selected $x$ values. This is the maximum bonus in every row except $a$'s, and in each such row the award of $a$ attains it. All minus labels have exactly the same reading in any one row. All plus labels are equal in $a$'s row and beat any minus there. If all take minus, no positive lead exists. Otherwise $a$ and **all plus holders** must be in the same group, since every plus label is a global maximum for $a$.

If $a$ takes minus, every other buyer has either a plus label or every minus label among their maxima. In the second case one of these is $a$'s label. Either way an outside maximum would contradict the guard. Thus everyone belongs to the same group.

Suppose $a$ takes plus. For $X>d_*$, its label is a global maximum in every other row. For $X\le d_*$, discard from $X$ the contributions of the tiny calls in the last bullet. The resulting $y$ is one of the sums used to choose a buyer above. In that buyer's row the label of $a$ and **every minus label** are within $\Delta/4$ of the global maximum. They must all be in the buyer's group. This connects both signs even if some buyers deliberately took the worse score. It precludes any proper partition.

## If either sign can receive bonuses

With two specified opposite witnesses required to keep their signs, the same argument permits assigning any call to plus, minus, or neither. Use $C<p/3$, $R=p/(3C)$ and start the levels at $1/p$ instead of $d_*$. Stop as soon as the last level is at most $\Delta/(4M)$. At every stock give **each observer** maximum $x$ at its own award and both witnesses' awards, using two or three distinct maxima as appropriate. Split the rest equally. Now $z\le1/p$, and $[z,Rz]$ always fits. Include readers for the signed sums of absolute value at most $d_*$ with sum of absolute counts at most $M$. At most $\binom{M+2J}{2J}$ readers are needed for these sums. For the net selected difference $X$ in $[-d_*,d_*]$, the reader for the truncated sum sees both witnesses within $\Delta/4$ of its maximum. If truncation would place the sum just outside that interval, use the endpoint $d_*$ or $-d_*$ instead, which is already a listed reading. When $|X|>d_*$ the same witness wins everywhere. Once the two witnesses are together, every row has a maximum in their group. The same asymptotic consequences follow for inverse-polynomial $\alpha$.

These results concern the two-sided pre-reserve guard. A one-direction certificate, finishing exactly, a stock with very unequal masses, or extra constraints on how the solver chooses awards may all change the conclusion.
