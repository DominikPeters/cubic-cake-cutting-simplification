# Cash markets with a common utility ratio or a narrow set of mixed columns

At two consecutive cash markets, the ratio of the buyers' utility units determines how to pay column credits. If almost all ratios agree, scalar transfer works with **the same buyer** retaining each grant. If many differ, we can produce a balanced threshold in actual supported values. Only $O(k^{0.73})$ columns can have nearly tight comparisons from both sides. The threshold and those columns are known from measured data.

Both results below are local to a stock with no old holdings. Cash left outside the retained market and all prepared grants returns to a separate allocation. The second result supplies a supported table, **not** a physical division on its own. In particular it does not justify charging a continuation to an unearned minority.

## The measured markets

Let $p\le k$ be the number of participating positive buyers. All prices and grants have complete comparisons in this note. Omit rows null on the whole stock $V_0$ and normalize the positive rows there. Use large $k$, fixed polynomial tolerances, and
$$
 a=10^{-5}k^{-1/100},\qquad P=k^{-9/10},\qquad T=1-4a.
$$
Fixed constant factors or rounding a power to a neighboring dyadic number are immaterial if applied consistently. At each $V_\ell$ form the [price grid and whole stacks](../../manuscript/sections/app5.tex#L385-L425) with cap $P$. Write $u_i^\ell$ for equal-budget utility, and use the actual price of every whole cell. In this grid a cell of price $p_g$ in stack $j$ is worth $p_g u_j^\ell$ to $j$ and at most $p_g u_i^\ell$ to $i$. Each stack has price in $[1-P,1+P]$.

Use the [circular reservation](../../manuscript/sections/app5.tex#L435-L454) independently of any prices we might later pay. The next piece $V_{\ell+1}$ consists of whole cells with price in $[a/2,2a]$ per stack. In every positive row it is worth at most $\lambda=20a\log(2k+2)$ times $V_\ell$. Force a seam between the contributing stacks on the next market's grid. For one transition abbreviate
$$
 u_i=u_i^\ell,\qquad u_i^*=u_i^{\ell+1},\qquad r_i=u_i/u_i^* .
$$
Every buyer remains positive. An old owner's reserved portion has value at least $(a/2)u_i$ to her, and in the new market those disjoint portions are unions of goods of total price at most $k$. Hence
$$
 \sum_i r_i\le 2k/a,\qquad r_i\ge 1/k,\qquad
 u_i^\ell\ge k^{-1}(a/(2k))^\ell .
$$
The second estimate uses $u_i\ge v_i(V_\ell)/k$ and $u_i^*\le v_i(V_\ell)$. The last uses $u_i^*\ge v_i(V_{\ell+1})/k$. Thus a bounded number of markets preserves inverse-polynomial utilities, even with null subcells. Building that many grids costs $O(k^{2.90}\log(2k))$ individual queries.

Only after the grids are built do we choose spends. In stack $j$ outside $V_{\ell+1}$ request $T+q_j+d_j$, with $|q_j|\le a/20$, $|d_j|\le a/100$. These fit with room by the stack bounds. A whole prefix allows a target $d_j$ to be approximated within $2P$. We use $d_j$ for the actual spending deviation in this case. For an exact request use one fractional boundary, writing $d_j$ for its nominal deviation. Realize the fractional boundary with [two-color rounding](../../manuscript/sections/app5.tex#L231-L250) to error $\gamma$ in the cell units of every nonnull row. A grant to column $j$ has value at most $(T+q_j+d_j+\gamma P)u_i$ in every row $i$ and at least $(T+q_j+d_j-\gamma P)u_j$ to its owner. A whole grant has zero error. The choices are deterministic after fixing orders. Use the ordered pieces, public endpoints and seam conventions of the parent lemmas, including on plateaus. Each fractional request costs $O(k^2\log(2k/\gamma))$ including publication.

## Scalar transfer on an aligned pair

Take an input assignment indexed by buyer. Allow additive column credits $q_j$ in $u_i$ units with $|q_j|\le a/20$. In particular, subtractive prices $h_j$ of offers correspond to $q_j=-h_j$. Let $c$ be a nonnegative center such that all but $m$ ratios satisfy $|r_i-c|\le\delta$. For this paragraph suppose $8P c\le a/20$. A median with $p\ge k^{.91}$ automatically qualifies by $c\le4k/(ap)$.

On central stacks request deviation zero using a whole prefix. On exceptional ones use the exact requests $+4P$ for $r_i>c+\delta$, $-4P$ for $r_i<c-\delta$. Transfer to the next market with
$$
 q_j'=-c d_j.
$$
For every observer $i$ and rival $j$, the change of corrected advantage from the old to the new table, in original physical units, is at least
$$
 u_i^*(r_i-c)(d_i-d_j)-2\gamma P u_i .
$$
Indeed the grant prices cancel the old credits and the new credits contribute $-c u_i^*(d_i-d_j)$. The product is nonnegative for both exceptional signs, and at least $-8P\delta$ for the central rows. There is no rematching. The same statement holds for any initial supported assignment of grants to buyers and even for approximate inequalities. Both numerical shortfalls and strict margins can be carried across this transition.

For $L$ successive aligned transitions with these tolerances the total loss is at most $LP(8\delta+2\gamma)$ in normalized bank units. Dropping the last credit loses at most $(a/10)\lambda^L$ since $u_i^L\le v_i(V_L)$. For a specified inverse-polynomial allowance, take $L$ large enough that the latter term fits half the allowance, then $\delta,\gamma$ small enough to fit the other half. This uses $\lambda\le k^{-1/200}$ for sufficiently large $k$. For $m<k^{.94}$ the exceptional grants per transition cost $O(k^{2.94}\log k)$ at fixed exponents, which fits a $k^{.95}$ minority. The extra work cannot in general be charged to a $k^{.91}$ minority. Preparing the measured markets alone does not spend this amount.

One may also allow a scalar **offset**. If all desired $q_j$ lie in a short interval, translate them before spending. Likewise a common term in the transferred credits can be dropped. All advantages are unchanged.

## A transition with many unequal ratios

Take the median $m_0$ of the $p$ ratios. For an inverse-polynomial $\delta>0$ suppose at least $\lceil k^{.94}\rceil$ absolute deviations $|r_i-m_0|$ exceed $\delta$. For this transition there are no prior grants or credits. We produce a balanced numerical table on the current stacks with prices for the next market. Its first-stage cost can be paid by its actual threshold minority, subject to completing the split.

### Selecting a scale

Sort those absolute deviations, including zeros, as $x_1\ge\cdots\ge x_p$. Let $J=\lceil\log_2(2k)\rceil$. Starting at $b=\lceil k^{.94}\rceil$, set $m=\lfloor b/J^2\rfloor$. Stop if
$$
 x_m\le k^{.01} x_b,
$$
otherwise replace $b$ by $m$ and repeat. There is a stop with $b\ge k^{.91}$ for large enough $k$. Indeed otherwise the ratio between the maximum deviation and the starting $x_b>\delta$ would grow by $k^{.01}$ at each of $\Omega(\log k/\log\log k)$ changes. That contradicts the polynomial upper bound $2k/a$.

Put $\zeta=x_b$ and let $\sigma$ be the majority sign among the first $b$ deviations from $m_0$, with a fixed tie rule. Define
$$
 c=m_0+\sigma\zeta/2,\quad
 A=2k^{.01}\zeta,\quad s=\frac{a}{10^4 A(1+|c|+A)},\quad
 D=s A+3P .
$$
There are at least $\lfloor b/2\rfloor$ readers on either side of $c$, each at distance at least $\zeta/2$. This follows from the majority and the median. In the negative-majority case $m_0\ge\zeta$ because the ratios are positive. Thus $c\ge\zeta/2$ in both cases. Fewer than $m$ rows have $|r_i-c|> A$, since $A-\zeta/2>k^{.01}\zeta$.

Here $p\ge k^{.94}$ so $m_0\le4k/(a p)$. Also $\zeta\le m_0+2k/(ab)$ by the sum of the ratios. Consequently
$$
 c=O(k^{.10}),\quad \zeta=O(k^{.10}),\quad
 A=O(k^{.11}),\quad s\zeta=\Omega(k^{-.13}),\quad P=o(s\zeta).
$$
The latter inequality also gives $D\le 2s A<a/100$ for large sizes.

### Spend and support

Use $q_j=0$ for the grants at this level. If $|r_i-c|\le A$, request $d_i=s(r_i-c)$ using a whole prefix, so the actual $d_i$ differs by at most $2P$. Outside this interval use the exact signed extreme $d_i=\operatorname{sign}(r_i-c)D$ with $\gamma=k^{-10}\min(1,\zeta)$. Denote the grant to $j$ by $G_j$. The extra cutting cost is at most $O(k^2m\log k)=O(k^2 b)$ with the precision-dependent constant fixed.

Work henceforth in $u_i^*$ units. Define
$$
 G_{ij}=v_i(G_j)/u_i^*,\qquad
 \Phi(d)=c d+d^2/(2s),\qquad
 f(r)=\max_{|d|\le D}\{T r+(r-c)d-d^2/(2s)\}.
$$
The maximizing argument is $d^*(r)=\operatorname{clip}(s(r-c),[-D,D])$. The slopes of $f$ are between $1-5a$ and $1$, by taking the maximum of affine functions of $r$ with slopes $T+d$. Write $H_{ij}=G_{ij}-\Phi(d_j)$. Every entry has the upper bound
$$
 H_{ij}\le f(r_i)-\frac{(d_j-d^*(r_i))^2}{2s}+\gamma P r_i . \tag{1}
$$
This follows by completing the square and projecting the unconstrained maximizer onto the interval. For the diagonal,
$$
 H_{ii}\ge f(r_i)-\frac{9P^2}{2s}-\gamma P r_i . \tag{2}
$$
For an interior request the error in $d_i$ is at most $2P$. At an extreme the request is optimal if the unconstrained maximizer lies outside the interval. If the unconstrained maximizer still lies inside, it is within $3P$ of that endpoint.

Let
$$
 E= 5k P^2/s+4\gamma P\sum_i r_i.
$$
By (1) and (2) the sum of the diagonal shortfalls is at most $E$. In particular, using [the support bound](../../manuscript/sections/app5.tex#L49-L52), an optimum $M$ on $H$ has nonnegative additive prices $\pi_j\le E$. Put
$$
 q_j^*=\pi_j-\Phi(d_j),\qquad z_i=\max_j (G_{ij}+q_j^*).
$$
The matching $M$ attains $z_i$ on the actual table with these prices. The second term in $E$ is $o(kP^2/s)$ by $s=O(1/\zeta)$ and the choice of $\gamma$. Therefore
$$
 E\le6 kP^2/s,\qquad E=O(k^{-.67}\zeta)=O(k^{-.57}),\qquad
 |q_j^*|\le a/100,\qquad |z_i-f(r_i)|\le 2E . \tag{3}
$$
Indeed $|\Phi(d)|\le 2sA c+2sA^2\le a/5000$ on the allowed interval. The value estimate uses (1), (2) and $0\le\pi_j\le E$.

### Only a small set of columns can be mixed

Call $ij$ near if $G_{ij}+q_j^*\ge z_i-E$. For every near edge (1) and (2) give
$$
 |d_j-d^*(r_i)|\le\sqrt{8sE}\le 7\sqrt k P. \tag{4}
$$
For any $\theta$ in the interval $I=f([c-\zeta/4,c+\zeta/4])$, let $r_\theta$ be the corresponding argument, and define the set of columns
$$
 F_\theta=\left\{j:\left|d_j/s-(r_\theta-c)\right|\le w\right\},
 \qquad w=5E+10\sqrt k P/s.
$$
If $j$ has near readers with $z_i\le\theta$ and $z_h\ge\theta$, then $j\in F_\theta$. Indeed (3) gives $r_i\le r_\theta+3E$ and $r_h\ge r_\theta-3E$. Clipping is monotone and does not clip these two bounds, so (4) gives both sides of the assertion. This holds regardless of the new matching.

Pick $16k$ equally spaced candidates including the endpoints of $I$, whose length is at least $0.4\zeta$. Discard those within $\zeta/(100k)$ of any $z_i$. At most $k$ candidates are discarded. Each remaining threshold has at least $\lfloor b/2\rfloor$ buyers of each sign by (3) and the initial two sets at distance $\zeta/2$ from $c$. A given column lies in the indicated set for at most $1+O(kw/\zeta)$ candidates because $f$ has slope at most one. Choose a remaining candidate minimizing $|F_\theta|$. It satisfies
$$
 |F_\theta|=O(1+kw/\zeta)=O(k^{.73}).
$$
All computations can use the explicit clipped quadratic. In particular decide membership by comparing $\theta$ with $f$ at the interval endpoints defining $F_\theta$, which avoids square roots.

For $j\in F_\theta$, $|d_j|/s\le \zeta/4+w<\zeta/3$. Hence
$$
 |\Phi(d_j)|\le |d_j|(c+\zeta/6),\qquad
 \theta-q_j^* \ge \zeta/8 .
$$
The last inequality uses $\theta\ge T(c-\zeta/4)\ge Tc/2$, $c\ge\zeta/2$, $D=o(1)$ and $E=o(\zeta)$. These threshold credits are positive in the next utility units. A consumer still needs to specify a rematch, protect the smaller margin and settle the resulting credits.

The total measured-market cost and exact-extreme rounding fit $O(k^2b)$ at this transition. The [finite checks](check_bank.py) test the geometry, support prices and arithmetic on small instances. No claim of a full end-to-end protocol follows from these local inequalities.

### Flexible width and a measured separating vector

Here are two variants useful when a later step controls only coarser losses.

* If $H\ge E$, the same calculation for $ij$ with slack at most $H$ gives $|d_j-d^*(r_i)|\le\sqrt{8sH}$. In particular take $H=s\zeta^2 k^{-.24}$. It exceeds $E$ for large $k$. Choose $r_\theta$ directly inside $[c-\zeta/4,c+\zeta/4]$ and classify by $r_i-r_\theta$. For any such column with readers on both sides, $|d_j/s-(r_\theta-c)|\le\sqrt{8H/s}$. This follows directly by monotonicity of clipping. The same candidate argument, now on the $r$ interval avoiding all $r_i$ by $\zeta/(100k)$, gives $O(k^{.88})$ columns. There are still $\lfloor b/2\rfloor$ readers on either side. The classification is usable even after a permutation if all relevant edges, including assigned edges, satisfy this *original* slack bound. That last qualification needs a separate propagation proof.
* In the original $V_0$ units the ratios are computably distinguished by physical step functions on recorded cells. For each market take all the fractional equilibrium grants as functions on $V_0$, zero off its piece. Each coordinate belongs to $[0,1]$. In a given row the maximum of the coordinates' means from the first market is $u_i$ by envy-freeness, and the second maximum over the second market is $u_i^*$. Thus for any two buyers the maximum coordinate difference $d_{ih}$ in these means satisfies
$$
 d_{ih}\ge
 \frac{|r_i-r_h|\min(u_i^*,u_h^*)}{1+2k/a}.
$$
Indeed both numerator and denominator of each ratio differ from their counterparts by at most $d_{ih}$. This inequality also applies after normalizing both sets of means on any common containing stock instead of $V_0$, with $u_i,u_i^*$ in the new units. The ratio itself is invariant under that change. A threshold with gap $\zeta/(100k)$ in the ratios therefore gives an inverse-polynomial measured distinction across the signs for a bounded number of levels.

## General transition with incoming supports

This section gives the exact inequality used on a suffix of several markets. Relabel the buyers' columns for this calculation so that the incoming supported assignment is diagonal. Restore the actual column names when passing to a later market. Write $B_{ij}$ for an old table in $u_i$ units, $q_j$ for its additive credits ($|q_j|\le a/20$), $Y_i=B_{ii}+q_i$ for the best supported value and $L_{ij}=Y_i-B_{ij}-q_j\ge0$ for its slacks. This includes an empty table. The estimates concern the entire table at each step, even if new optimizers permute the columns.

Use either the clipped ladder just constructed or choose
$$
 0\le c=O(k^{.11}),\qquad k^{-C}\le A=O(k^{.11}),\qquad
 s=\frac{a}{10^4A(1+c+A)},\qquad
 D=sA+3P,\qquad \gamma=k^{-10}\min(1,A)
$$
for fixed $C$. In particular $c$ can be zero or the median for $p\ge k^{.91}$. Here $s A=\Omega(k^{-.12})$, $P=o(sA)$, and
$$
 E=5kP^2/s+4\gamma P\sum_i r_i
 \le 6 kP^2/s=O(k^{-.68} A)=O(k^{-.57}).
$$
This implies the looser $O(k^{-.67}A)$ bound. With $A=O(k^{.01}\zeta)$ one gets directly $O(k^{-.67}\zeta)$, and an extra multiplier on $A$ can be carried into the relative error bound.

If there are $m$ extreme ratios ($|r_i-c|>A$), this transition costs $O(k^{2.90}\log(2k)+k^2m\log(2k))$ individual queries including its grid. At $c=0$, $A=k^{.11}$, the sum bound implies $m\le2k/(aA)=O(k^{.90})$. The same order holds when $c$ is the median with $p\ge k^{.91}$, since this median is $O(k^{.10})=o(A)$. For smaller cutoffs the caller must account for $m$. The additional jumps below do not change these orders.

### Optional dyadic jumps

Put $r_{\min}=k^{-.16}$ and let $\mathcal T$ contain $r_{\min}/4$ and its successive doublings through the first value at least $4k/a$. Replacing $r_{\min}$ everywhere by a fixed positive constant times this value makes no difference to the estimates. For each $t\in\mathcal T$ set
$$
 J_t=\frac{a}{10^4|\mathcal T|\max(1,t)}.
$$
The jumps can also be switched off by using no thresholds and taking all sums to be zero. For the buyer initially matched to $j$ let $S_j=\{t\in\mathcal T:t<r_j\}$ in the relabeled indices. At $j$ spend
$$
 T+q_j+d_j+\sum_{t\in S_j}J_t .
$$
For an interior ratio request the whole expression with target $s(r_j-c)$ for $d_j$ and take a whole prefix. Define $d_j$ by the actual expenditure less the other terms in the expression, so its error is at most $2P$. For an exterior ratio implement the complete expression with $d_j=\pm D$ by the single fractional boundary at tolerance $\gamma$. The extra spending and the extra tax $\sum_{t\in S_j}tJ_t$ are each at most $a/10^4$. The requests still fit and (1)–(2) use the same errors after accounting for the new terms.

For $G_{ij}$ the value of the actual new grant in $u_i^*$ units, put
$$
 H_{ij}=r_i B_{ij}+G_{ij}-\Phi(d_j)-\sum_{t\in S_j}tJ_t,\qquad
 F_i=r_iY_i+f(r_i)+\sum_{t\in\mathcal T}J_t(r_i-t)_+ .
$$
Define the nonnegative mismatch
$$
 D_{ij}^{\rm jump}
  =\sum_{t\in S_i\triangle S_j}J_t |r_i-t|.
$$
This uses the *incoming* owner of $j$ for $S_j$, even after rematching. In particular it is zero at the diagonal. Expanding $H$, the old terms combine to $r_iY_i-r_iL_{ij}$. A jump on column $j$ contributes precisely $J_t(r_i-t)$ and gains its best value for $t\in S_i$. Hence the two estimates are
$$
 H_{ij}\le F_i-r_i L_{ij}
    -\frac{(d_j-d^*(r_i))^2}{2s}-D_{ij}^{\rm jump}+\gamma P r_i ,
 \qquad
 H_{ii}\ge F_i-\frac{9P^2}{2s}-\gamma P r_i .
$$

Optimize $H$ and apply the same support lemma. For $0\le\pi_j\le E$, the transferred credits
$$
 q_j^*=\pi_j-\Phi(d_j)-\sum_{t\in S_j}tJ_t
$$
satisfy $|q_j^*|\le a/100$ for large $k$. They support the actual new table in $u_i^*$ units. The new supported slack $L_{ij}^*$, measured against the new winner, is at least $H_{ii}+\pi_i-H_{ij}-\pi_j$. Thus
$$
 L_{ij}^*\ \ge\
 r_i L_{ij}+\frac{(d_j-d^*(r_i))^2}{2s}+D_{ij}^{\rm jump}-2E . \tag{5}
$$
The margin loss in (5) follows from $9P^2/(2s)+2\gamma P r_i\le E$ and $\pi_j-\pi_i\le E$. All slacks refer to actual fixed columns, regardless of the new winner. When jumps are off the bound (3) on $z_i$ now applies to $z_i-r_iY_i$, and (4) and its ratio-threshold variant still hold.

With jumps on, let $i,h$ both see a single column $j$ with $L_{ij}^*,L_{hj}^*\le k^{-.24}$. If $\max(r_i,r_h)\ge r_{\min}$, their ratios differ by at most a factor eight. Indeed if $R=\max(r_i,r_h)>8\min(r_i,r_h)$, pick a dyadic threshold $t\in[R/4,R/2]$. The two rows demand opposite jump choices, whatever the incoming owner's choice on $j$. One of them loses at least
$$
 J_t R/8=\Omega\!\left(\frac{a\min(R,1)}{\log(2k)}\right)
           =\Omega(k^{-.17}/\log(2k)).
$$
That contradicts (5), since $E=O(k^{-.57})$. In particular a matched row of zero slack and a near observer meet the same conclusion.

### The utility measurements survive in the unused cells

At any level, use for each stack $j$ the union $U_j$ of its *whole* cells outside the reserve and outside its grant. Exclude also the entire one boundary cell if split. The sum $w_j$ of the old prices in $U_j$ satisfies
$$
 w_j\ge(1-P)-2a-(1-4a+a/20+a/100+a/10^4)-P>a/2
$$
for large $k$. Each observer values this set at most $w_j u_i$ and its original stack owner attains equality. Thus
$$
 u_i=\max_j \frac{v_i(U_j)}{w_j}.
$$
At a terminal level with no grant use all whole stacks. This identity has no rounding error. The retained whole-cell sets across levels are disjoint and recorded. With weights $(a/2)/w_j\le1$ on these sets, the maxima recover $(a/2)u_i$. This gives the same ratio signals as the preceding fractional-coordinate calculation, up to the common factor $a/2$ in the lower bound on a coordinate difference. These sets are available only until otherwise allocated. If simultaneously reserving that signal and later spending these sets, one must still specify the actual disjointness or restoration argument.
