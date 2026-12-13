# A sharp threshold for moving cake between reference awards

Take the [whole offers and reference awards](../directed/dense.md) as given. Each buyer may now receive arbitrary material from **any** reference award. Count a buyer once if her resulting award receives any part of another buyer's original reference award. Call her a recipient of a transfer. Everyone, including buyers with no such receipt, may give away or discard arbitrary parts of their original awards.

**Theorem.** There is a family of strictly positive profiles with $k$ buyers, $k$ a sufficiently large multiple of $16$, and $s=k/8$, with these properties.

* For any fixed $0<\delta<1$, limiting transfers to at most $(1-\delta)s$ recipients gives worst-case query cost $\Theta_\delta(k^3\log k)$ for the comparison problem below. The algorithm chooses the recipients. It may use private probes and any supported assignment of the whole offers. The lower bound needs no preserved reference award, predetermined cross margin or separate accuracy requirement on the trims.
* At $s$ recipients the same profiles can be solved with $O(k^2)$ individual queries, including public endpoints, by $s/2$ exchanges of whole awards and a cut in each of the newly received awards. The comparison is exactly envy-free and one large side strictly protects itself against the other. The $s$ count is the leading-order threshold for this class.
* There is also a solution in which every buyer keeps at least $1-8\beta$ of the original award in her own measure, with $\beta=(1000k)^{-12}/10$. It uses disjoint bilateral exchanges of tiny pieces, with a linear number of recipients, and the same query bound. This route works by letting previously tied observers gain more than the entire price discrepancy.

The class has hidden variation inside a linear number of measured reference awards. It strengthens the fixed-owner obstruction in [the earlier lower bound](../directed/dense.md#fixed-owners-need-no-intact-award). The theorem counts transfers relative to **the initial ownership**. A free permutation of that ownership would already permit the second construction. The result assumes a supplied menu, a support condition for its assignments, and a comparison to be met before any further main allocation. None of those assumptions is forced in the full protocol. This is a local separation, with no general lower bound for exact envy-free division.

## The physical input and the task

Set
$$
 \alpha=(1000k)^{-12},\quad \beta=\alpha/10,\quad
 \zeta=\alpha k^{-8},\quad \beta'=\beta-\zeta,\quad
 \Gamma=k^{-4},\quad B=\lceil k^{19/20}\rceil .
$$

There are $k$ equal-length reference intervals $X_j$, each initially owned by $j$. All rows value each at $u=1/(3k)$ in original units. Until the final application divide all rows by $u$. Write $\mu$ for length normalized to one on each reference interval, so the full reference cake has mass $k$. The symbol $v_i$ means value in these units.

A separate stock of value $3k\alpha$ in every row has $k$ plus offers, of which $s$ are heavy, and $k$ minus offers. All nonheavy offers are light. The $B$ listed buyers consist of $\lceil B/2\rceil$ positive-sign and $\lfloor B/2\rfloor$ negative-sign buyers. Use a high-premium set $H$ of size $k/4+c_0$, where $c_0\in\{0,1,2,3\}$ makes the remaining $2m=k-B-|H|$ low-premium buyers a collection of an even number $m$ of pairs. Thus $m\sim 3k/8$. All buyers in $H$ and all listed buyers are uniform on the reference cake.

Use the [menu values in the dense example](../directed/dense.md#a-few-expensive-offers). A high-premium buyer values a heavy offer $\beta$ more than a light one, a low-premium buyer $\beta'$ more. In each such row all light offers have the same value, determined by the total. A listed buyer has a mean $q_i$ on the assigned side of $1/2$, at distance in $[\Gamma/2,\Gamma]$, and values one offer of sign $\pm$ at
$$
 \frac{3\alpha}{2}\big(1\pm(q_i-1/2)/2\big).
$$
These can be distinct means realizing the stated calibrated menu by the same binary statistic as in the dense example. No variation inside reference cells needs to be revealed for that statistic.

The protocol partitions the offers into two whole offers $O_i$ per buyer, supported by common subtractive prices, so for some $h$,
$$
 v_i(O_i)-h_i\ \ge\ v_i(O_j)-h_j\qquad(i,j).
$$
It chooses disjoint reference awards $Z_i$ from the entire reference cake. Some cake may remain unused. The only comparison test is
$$
 v_i(Z_i)+v_i(O_i)\ \ge\ v_i(Z_j)+v_i(O_j)-\zeta\qquad(i,j).
 \tag{1}
$$
Let $w$ count recipients with $Z_i$ using material outside $X_i$, ignoring null sets. The reference totals, macro cells below, their values and all offer data are supplied. A free choice of output boundaries is allowed.

Write $r_j$ for the number of heavy offers at $j$. The support test forces every heavy offer into $H$. Indeed some member of $H$ has no heavy offer. Compared to that buyer the price difference required by this member is at least $r_j\beta$. A low-premium holder permits at most $r_j\beta'$, and a listed holder permits at most $3\alpha\Gamma<\beta'$. Thus the number of heavy holders is between $s/2$ and $s$ regardless of the allocation algorithm.

## The measurements on the reference cake

Call an interval a coded source if its initial owner is in $H$ or listed. Denote their union by $A$. On these sources each low-premium pair consists of opposite perturbations of $\mu$ with density deviations at most $k^{-1/4}$ for sufficiently large $k$. The hard perturbations will be constructed later. The **upper** bounds work for any such perturbations.

Pair up the $m$ low-premium pairs by a fixed involution $\pi$ without fixed points. Write their buyers as $a^+,a^-$ for $1\le a\le m$. Each low-premium interval has two public bands $P,Q$ of uniform mass $8\beta$ each, and one remaining common region. On $X_{\pi(a)^+}$ buyer $a^+$ has density $3/2$ on $P$, $1/2$ on $Q$ and one elsewhere. On $X_{\pi(a)^-}$ reverse the two densities. Give $a^-$ the opposite deviations. All other rows are uniform on those two intervals. This defines the whole low-premium part of the cake. In particular each buyer is uniform on her own low-premium award. The two measures in any low-premium pair sum to $2\mu$ on the **entire** reference cake.

## The two physical solutions

Assign two heavy offers per buyer to $s/2$ distinct members of $H$. Give each listed buyer two light offers of the preferred sign. Among the remaining buyers distribute one light plus with one minus until all plus offers are used, then two minus offers to everyone still unserved. This fits since the positive-sign listed buyers are at least as numerous as the negative-sign ones. Prices $h_j=r_j\beta$ support this allocation. High-premium buyers are indifferent, low-premium buyers prefer light bundles, and listed buyers have their favored pair at zero price.

**Exactly $s$ recipients.** Exchange each heavy holder's $X_j$ with the entire reference award of a different low-premium buyer. Remove a slice of mass $2\beta$ from the common region of each newly received low-premium interval at a heavy holder. Every observer sees exactly $1-h_j$ at each label. Adding the offers therefore gives (1) with zero error. Each cut fits the common region and uses one uniform mark and at most $k$ individual readings of its endpoint. All other steps use public data.

**Small bilateral transfers.** In place of exchanging whole awards, keep the heavy holders on their original intervals. Remove a uniform-mass $2\beta$ slice at each heavy holder by a high-premium reader's mark. No precise values in the low-premium rows are needed. For every partnered pair of indices $a,\pi(a)$ exchange their $P$ bands at the two plus buyers and separately at the two minus buyers. Each low-premium buyer gives up $8\beta$ and gets $12\beta$ in her own measure. In any such row every other low-premium award gains at most $4\beta$, since the only nonuniform observed $P$ bands have deviations of opposite signs and neither band moves to the other's interval. Thus all light competitors are harmless. Even an untrimmed heavy reference award with two heavy offers has excess at most $2\beta'<4\beta$ over the original light assignment. This proves (1) with zero error in all low-premium rows. Uniform observers see exactly $1-h_j$ as before. All cuts and readings again cost $O(k^2)$.

**A directed split and an exact special case.** In both versions every positive-sign listed buyer leads every other type of buyer by at least
$$
 \Delta=\min\{2\beta,3\alpha\Gamma/4\}.
$$
Against other holders of two plus offers, use the heavy payment. Against all remaining buyers outside this group at least one plus replaces a minus. The group has size $\lceil B/2\rceil$. In the first version the discarded slices are a common currency. They can be divided equally by uniform marks among all $k$ buyers and attached to conclude a complete exact allocation on the reference cake and stock alone. This last redistribution is outside the transfer count for the partial comparison task.

To compose either solution with the [physical high-rank entrance](../directed/assignment.md#hypotheses) on this class, take no null rows and allow any remaining open graph and original holdings with shortfall at most $(1000k)^{-10}$ in original units. The unused cake $F$, including trimmings, has value at least $1/2$ in every row. Use direct two-color rounding to keep a tail $W$ of relative rate $z=u\Delta/100$ on $F$, to relative accuracy $z/4$. Use one ordinary fixed-label approximation on $F\setminus W$ with the original holdings and absolute error at most $\tau^2 z/(10^6 k)$ for child tolerance $0<\tau\le1$. Its entrance holds by the mass of $F\setminus W$. Attach the awards and offers by buyer to the winning labels. In original units the shortfall is at most that error, the protected margin exceeds $u\Delta/2$, and $3z/8\le v_i(W)\le5z/4$. Hence [one-direction completion](../physical/directed.md) works with the positive-sign listed buyers on the protected side. The cost for the stock, even charging publication, is $O(k^2)$ and the whole invocation uses $O(k^{2.76}\log k)$ individual queries for the prescribed precisions. The high-rank trigger and scarce payment region are not inferred for an arbitrary run of the compiler.

## Why fewer recipients can be expensive

Fix $0<\delta<1$ and assume $w\le(1-\delta)s$. We give the difficult profiles before describing how the common price and the transfer count constrain them. The upper estimate $O(k^3\log k)$ with no transfers follows by the same supported menu and full-audience direct rounding on each heavy holder's interval at retained rate $1-h_j$, with absolute error at most $\zeta/3$ in the current units.

### A code that tolerates lost observers

Apply [the matrix lemma for both omitted readers and private endpoints](../physical/signs.md#a-matrix-for-both-omitted-readers-and-private-probes) with fraction $1/4$, $m$ pairs and $d=\lfloor m/400\rfloor$. It gives a real $m\times 3d$ matrix $F$ with norm at most $8\sqrt m$ and a fixed $t>0$. Every submatrix on at least $m/4$ rows has minimum singular value at least $t\sqrt m$. The same bound holds for the transpose of the last $d$ columns restricted to at most $d/4$ rows, for nonempty restrictions. The first statement even holds after projecting off a common scalar.

On each coded $X_a$ use its own uniform probability $\mu_a$. Split it into $d$ public equal cells. In each cell put one auxiliary probability $B_{ah}$ initially uniform there. Let $V_a$ be a vector of $3d$ signed measures whose first $d$ coordinates are $B_{ah}-\mu_a$, whose middle $d$ coordinates vanish and whose final $d$ coordinates initially vanish. Set $\lambda=k^{-3}$. The two rows in low-premium pair $i$ on $X_a$ are
$$
 \mu_a\ \pm\ \lambda F_i V_a .
$$
Use independent auxiliary cells across all coded sources, with the **same matrix** $F$. Their public cell values remain fixed.

Inside a cell shrink the current auxiliary band into the less queried half after $\lfloor d/8\rfloor$ endpoint incidences there, retaining full mass. Stop shrinking at depth $\lceil\log_2 k\rceil$. For an update $D$ to $B_{ah}$ let $E$ collect every pair with either member having a private endpoint in this band. There are at most $\lfloor d/8\rfloor+1\le d/4$ such rows. Add $yD$ to the final $d$ coordinates of $V_a$, choosing $G_E y=-F_{E,h}$ where $G$ is the last block of $F$. The matrix properties give $\|y\|_2\le8/t$, with $y=0$ if $E$ is empty. This erases all changes on queried rows there. Every other observation is preserved because the change has total zero within the band. As usual count both arguments and replies, using at most two endpoint incidences per individual Robertson–Webb query. Endpoints on a band boundary need no erasure.

The initial vector density norm is $O(d)$. At a point the total absolute auxiliary change is $O(d\,2^{\lceil\log_2 k\rceil})$ by geometric growth, including a final factor in $[0,2]$ if needed. The perturbation is therefore $O_t(\lambda\sqrt m\, d k)=O_t(k^{-1/2})$ pointwise. This gives the promised density bound for all sufficiently large $k$. A finished band costs $\Omega(k\log k)$ incidences since each halving retains at most half of the previous incidences. All these arguments are the one-band versions of the [private transcript proof](../physical/round.md#a-transcript-with-private-probes).

### Common value and the low donors

Let
$$
 M=\max_j\{\mu(Z_j)+r_j\beta\},\qquad T=\beta k^{-4}.
$$
By (1) each $j\in H$ satisfies
$$
 M-\zeta\le\mu(Z_j)+r_j\beta\le M.
 \tag{2}
$$
There are at least $|H|-s-w\ge\delta k/8$ light holders in $H$ who receive no foreign material. Thus $\beta\le M\le1+\zeta$ since at least one heavy offer exists.

Call a buyer untouched if she receives no foreign material. For every pair $i$ of low-premium buyers whose members are both untouched, each has own reference value at most $M$, since she is uniform on her own $X$. Both received only light offers. Applying (1) to each member and to any $j\in H$ gives
$$
 v_{i^\pm}(Z_j)\le M-r_j\beta'+\zeta\le\mu(Z_j)+4\zeta .
$$
The sum of the two rows is $2\mu$, so
$$
 |v_{i^\pm}(Z_j)-\mu(Z_j)|\le4\zeta.
 \tag{3}
$$
By comparison against a light holder in $H$, each member's own reference mass is at least $M-6\zeta$. At least $m-2w\ge m/4$ low-premium pairs have **both** their own and their partner pair entirely untouched, for sufficiently large $k$. Denote this set by $I$.

### Case 1. A visible shortfall from one unit

Suppose $M\le1-T$. At each untouched light $j\in H$, $Z_j\subseteq X_j$ with mass $a=\mu(Z_j)\in[\beta-\zeta,1-T]$. Using (3) on $I$ with the singular-value bound gives
$$
 |B_{jh}(Z_j)-a|\le\|V_j(Z_j)\|_2\le4\zeta/(\lambda t)=o(T)
$$
for every $h$. If any such band is unfinished, put $z_h=B_{jh}(Z_j)$ and multiply its density by $1+z_h-\mathbf1_{Z_j}$. This factor is in $[0,2]$, preserves total mass and changes the share to $z_h^2$. Use the same erasures as in a shrink. Since $z_h(1-z_h)\ge T/4$ for large $k$, the identical output cannot satisfy both profiles. The target $a$ is unchanged as it uses only $\mu$. All $d$ bands of $\Omega_\delta(k)$ sources must finish.

### Case 2. Most of one unit remains

Suppose $M>1-T$. For a heavy holder $j$, write $a_j=\mu(Z_j\cap A)$. We first show that $\Omega_\delta(k)$ such holders satisfy
$$
 \delta/4\le a_j\le1-\beta+\zeta .
 \tag{4}
$$
The upper bound follows from (2). Every untouched low-premium buyer, even with a touched mate, keeps $1-o(1)$ of her own award in uniform units. Indeed she can compare to an untouched light holder in $H$, whose award lies wholly on a coded source and has value at least $(1-k^{-1/4})(M-\zeta)$ in her row. Her own award is measured uniformly in that row. Thus all untouched low-premium donors together can supply only $o(k)$ to other labels.

Let $K$ be the heavy holders below the lower bound of (4). Each has received at least $1-\delta/2$ from low-premium sources by (2), for large $k$. Each is counted in $w$. The touched low-premium donors supplying them are distinct from $K$ and each can supply at most one unit. Hence
$$
 w\ge (2-\delta/2)|K|-o(k).
$$
Since $w\le(1-\delta)s$ and there are at least $s/2$ heavy holders, this leaves $\Omega_\delta(k)$ satisfying (4).

For every $i\in I$ the only low-premium sources where its measures differ from $\mu$ belong to its partner pair. Both those donors keep at least $M-6\zeta$. Thus the absolute contribution of the low-premium part of $Z_j$ to the deviation in (3) is at most $2(T+6\zeta)$. Put
$$
 V(Z_j)=\sum_{a\in A_{\rm ind}} V_a(Z_j\cap X_a),
$$
where $A_{\rm ind}$ indexes the coded sources. Applying the common matrix to this **sum** and using (3) gives
$$
 \left|\sum_{a\in A_{\rm ind}} B_{ah}(Z_j\cap X_a)-a_j\right|
 \le\|V(Z_j)\|_2\le \frac{2T+16\zeta}{\lambda t}=o(\beta)
 \tag{5}
$$
for every $h$. The use of a common code ensures that mixing arbitrarily many coded sources does not avoid this aggregate test.

Fix $h$ and a holder satisfying (4). Let $z_a=B_{ah}(Z_j\cap X_a)$. By nonnegativity and (5) every $z_a\le1-\beta/2$. If the unfinished bands at this coordinate contribute at least $\delta/8$ in total to this grant, apply the preceding squaring perturbation to all those bands on their disjoint sources. The sum in (5) drops by at least $\delta\beta/16$, impossible on two consistent profiles. The target, recipients, prices and $\mu$ do not change. It follows that the finished bands contribute at least $\delta/16$ to each of $\Omega_\delta(k)$ disjoint grants for large $k$. Each band has mass one, so $\Omega_\delta(k)$ must finish at this coordinate. Summing over $d=\Theta(k)$ coordinates proves the same number of finished bands as in Case 1.

Each case therefore requires $\Omega_\delta(k^3\log k)$ individual queries. The conclusion is about the leading fraction of transfer recipients. It leaves open the exact transition in a shrinking neighborhood of $s$.


## One swap on the original all-coded example

There is also a direct way to escape [the initial all-coded obstruction](../directed/dense.md#why-all-these-cuts-are-expensive) without the preceding new strip or Gaussian construction. In that example take the same public band readings on every $X_j$. Within each low pair the two perturbations are opposite. Suppose each low buyer values the two first public bands differently, by more than $2\beta$. Then each pair trades its less desired band for the more desired one. A buyer who prefers band one gives away band two and receives band one from the other interval. Both buyers gain their full absolute difference. Every other low award gains at most that same absolute difference in this row. All high and listed buyers see no change, as the two bands have equal length.

Use the previous whole-offer assignment and remove $2\beta$ in uniform units at each heavy holder. The heavy offers cannot consume any low buyer's full gain, even if that buyer sees the removal as worthless. All light competitors are covered too. This again gives exact envy-freeness and the same protected listed side in $O(k^2)$ queries. Many awards remain intact. The only repeated columns needed for this exchange are the two public bands. There are no quantitative constraints on their hidden interiors.

The original signed-matrix adversary can meet this hypothesis throughout. In its notation take the same initial right inverse columns $x^{(h)}$ on every award. For each coordinate $i$ of the $m$ low pairs choose columns $y^{(h,i)}$ from the erasure lemma with row $i$ zero. Then
$$
 z^{(i)}=e_i-\sum_h C_{hi} y^{(h,i)}
$$
lies in the kernel of $C$, has coordinate $i$ equal to one and other coordinates bounded in magnitude by $64d/m<1$. Add $\sum_i r_i z^{(i)}/m^2$ to $x^{(1)}$, with each $r_i$ independent uniform on $[-1,1]$. Conditional on the other choices, the probability that the new $|x_i^{(1)}-x_i^{(2)}|$ falls below $m^{-4}$ is at most $m^{-2}$. A simultaneous successful choice therefore exists. The initialization bound grows from $64/m$ to $65/m$, within the original density allowance. All later hidden changes preserve whole-band values, including the absolute difference at least $2^{-\lceil\log_2 k\rceil}m^{-4}>2\beta$. Thus an explicit subclass of the earlier hard inputs permits a simple exchange solution. The earlier lower bound for no exchanges continues to hold on exactly this subclass.

## Free relabeling with one intact award

Here is a separate threshold on another family. As in the first version of [the dense problem](../directed/dense.md#statement), allow **any** initial permutation of $X_j$ at no charge. Require one entire reference interval to be kept at a buyer, who may receive additional material too. After the free permutation count a recipient only if she receives something from a different reference interval. Use the same menu, with $|H|=k/4+c_1$ where $0\le c_1\le5$ makes $m$ divisible by three.

* At most $(1-\delta)m$ recipients, for any fixed $0<\delta<1$, still gives worst-case cost $\Theta_\delta(k^3\log k)$.
* Exactly $m$ recipients suffice with $O(k^2)$ queries. The construction even keeps $1-o(1)$ in each original interval, with no initial permutation. Here $m=(3/8+o(1))k$.

This time all $k$ intervals can hide the coded variation. The disjoint transfers needed for the upper bound come from their public coarse bands. We give the construction since relabeling alone would defeat the preceding family.

### A public pattern of exchanges

Keep $\lambda=k^{-3}$. Let $n=\lceil\log_3 m\rceil$ and assign the $m$ pairs distinct ternary words of length $n$ so that each digit position sees each symbol equally often. Use any $m/3$ orbits under adding one modulo three to all digits. Every $X_j$ has a public strip of uniform mass $c=2\beta$ and a bulk part subdivided into $d$ equal public cells, $\sqrt k\le d\le k$ for sufficiently large $k$. Buyers in $H$ and listed buyers are uniform. Low pair $i$ on each interval consists of a plus buyer and a minus buyer with measures averaging to uniform. The plus buyer sees strip density $3/4$, the minus buyer $5/4$. Bulk densities differ from one by at most $k^{-1/4}$. These signs are the two members of a low pair and are distinct from the sign of an offer.

All measured bulk cell values are repeated from interval to interval within each row. Associate the first $3n$ cells in consecutive triples to digit positions. In a triple, replacing the bulk cell of symbol $r$ with that of $r+1\bmod 3$ changes plus buyer $i$'s value by an amount in

$$
 \begin{cases}
 [1.98,2.02]\lambda & \text{if her digit is }r,\\
 [-1.02,-0.98]\lambda & \text{otherwise}.
 \end{cases}
$$

For the minus buyer reverse the signs. The three changes have sum zero. We verify below that the public pattern can coexist with the hidden variation.

Use the same menu allocation as in the two physical solutions. At each heavy holder remove the entire strip. At each digit, group plus buyers into triples with one of each symbol. In every triple rotate one whole cell at each plus buyer so she sends her digit's cell and receives its successor's. This is feasible by balance. The same plus buyers participate at every digit. On each resulting plus award also remove uniform mass $3n\lambda/2$ from the untouched bulk outside these triples, by a uniform reader's mark. The required cuts fit since $3n/d=o(1)$. This uses $O(k^2)$ individual queries including publication. Every reference recipient keeps at least $1-O(n/d+n\lambda+\beta)$ of her original value.

To a plus buyer her own rotated award gains at least $1.98n\lambda$ before removal. Another plus award loses to it by at least $2.96\lambda$ before removal, since words differ and common digits have identical gains. The difference of the two removals in this row is at most $3n\lambda k^{-1/4}=o(\lambda)$. Her remaining gain is at least $0.4n\lambda$, which covers every heavy-offer premium and every unchanged light award. A minus buyer gains nothing on her own reference, but sees every rotated award gain at most $1.02n\lambda$ before removal and lose at least $1.5n\lambda(1-k^{-1/4})$ in the removal. She values a removed heavy-holder strip at $5\beta/2>2\beta'$. Thus both low buyers satisfy exact envy-freeness. Uniform buyers see the original payments at the heavy holders and additional reductions only at the low plus holders. Listed buyers and high-premium buyers retain their own target values. This again gives the protected listed side with margin $\Delta$, and the same application with the main allocator.

### Realizing the pattern with a robust code

For the lower bound take $d=\lfloor\delta m/100\rfloor$. We need the preceding erasure matrix properties on sets of at least $\delta m$ rows, now **after projection off the constant vector**, and we prescribe the first $3n$ columns to accuracy $1/100$. For each row and each triple prescribe entries $(0,2,1)$ starting at the buyer's digit and proceeding cyclically. The cyclic differences are $2,-1,-1$. All other prescribed entries are zero.

Take an $m\times3d$ matrix $F$ with these means and independent normal errors of standard deviation $\sigma=1/(1000\sqrt{\log k})$. With probability tending to one, all errors have magnitude at most $1/100$ by the Gaussian tail and a union bound. Also $\|F\|\le C\sqrt{m\log k}$ with high probability by the Frobenius bound on the means and the usual two-net operator bound on the random part. The following two lower singular-value estimates hold simultaneously with high probability for $t=k^{-1/16}$.

1. For every row subset $I$ of size at least $\delta m$, writing $\Pi_I$ for projection off the constants, $\|\Pi_I F_I x\|_2\ge t\sqrt m\|x\|_2$.
2. For the last $d$ columns $G$ and every nonempty $E$ of at most $d/4$ rows, $\|G_E^\top y\|_2\ge t\sqrt m\|y\|_2$.

Indeed a fixed unit input gives a translated isotropic Gaussian of standard deviation $\sigma$ in dimension $p=|I|-1$ or $d$ respectively. The probability of norm at most $2t\sqrt m$ is at most $(C_\delta t/\sigma)^p$ by bounding the density by its maximum and multiplying by the ball volume, independently of the translation. Use nets of radius $t/(2C\sqrt{\log k})$ on the unit input spheres. For each of the two bounds, the total failure probability on these nets is at most
$$
 2^m(C'\sqrt{\log k}/t)^q (C_\delta t/\sigma)^p,
$$
with $(q,p)=(3d,\lceil\delta m\rceil-1)$ or $(\lfloor d/4\rfloor,d)$. In both cases $p-q=\Omega_\delta(m)$, so the logarithm tends to minus infinity. The operator estimate extends the inequalities from the nets. Fix a successful matrix.

On $X_a$ let $\omega_a$ be uniform probability on its bulk, and $\mu_{a,R}$ the restriction of uniform length to its strip, of mass $c$. Build $V_a$ by the same one-band code with $\omega_a$ replacing $\mu_a$. For each pair $i$ the plus buyer has measure on $X_a$
$$
 \mu_a+\tfrac14(c\omega_a-\mu_{a,R})+\lambda F_i V_a ,
$$
and the minus buyer has the opposite perturbation. Totals equal one. In the difference of two whole bulk cell values all common terms cancel and the result is $\lambda$ times the difference in the corresponding columns, which gives the public pattern. The hidden updates still work, now with $\|y\|_2=O(\sqrt{\log k}/t)$ in the erasure step. Pointwise density deviations on the bulk are
$$
 O\left(c+\lambda\sqrt{m\log k}\,d k\,\sqrt{\log k}/t\right)
 =O(k^{-7/16}\log k)=o(k^{-1/4}).
$$
This verifies the promised bounds on every transcript, including the final perturbation.

### The lower bound with arbitrary initial permutation

When $w\le(1-\delta)m$, at least $\delta m$ pairs have neither member receiving foreign material. Take these as $I$. Each such buyer values her own reference grant at most one since it lies in a single initial interval, wherever that interval was placed. Every heavy holder sees an intact award worth at least one in uniform units, with an offer value at least the light value. Comparing to it gives $\mu(Z_j)\ge1-r_j\beta-\zeta$ for every heavy holder $j$. Both low rows of every pair in $I$ see $v_{i^\pm}(Z_j)\le1-r_j\beta'+\zeta$ by (1). Averaging gives
$$
 |\mu(Z_j)-(1-r_j\beta)|\le3\zeta,\qquad
 |v_{i^+}(Z_j)-\mu(Z_j)|\le4\zeta .
$$

Put $S_j=\sum_a\omega_a(Z_j\cap X_a)$ and $V(Z_j)=\sum_a V_a(Z_j\cap X_a)$. The plus deviations in the last bound are precisely
$$
 \tfrac14(S_j-\mu(Z_j))\mathbf 1+\lambda F_I V(Z_j).
$$
Projection and the first singular-value estimate imply $\|V(Z_j)\|_2\le4\zeta/(\lambda t)=o(\beta)$. Using the full vector inequality and the operator bound then gives $|S_j-\mu(Z_j)|=O_\delta(\zeta\sqrt{\log k}/t)=o(\beta)$. In particular even access to the publicly biased strips cannot settle the payments for free. For every $h$ the sum of the $h$th auxiliary shares over all sources at this grant differs from $1-r_j\beta$ by $o(\beta)$.

Apply the aggregate squaring argument of Case 2. The sum is at least $3/4$, each share is at most $1-\beta/2$, and unfinished contributions of at least $1/4$ would permit changing the sum by at least $\beta/8$. Thus each heavy grant consumes at least $1/2$ of finished mass for each coordinate. There are at least $s/2$ heavy grants, proving $\Omega_\delta(k^3\log k)$ queries as before. The matching query upper bound with zero recipients follows by leaving at least one light award intact and rounding the heavy trims in all rows.

Together these examples show why nonlocal exchanges can evade a trimming lower bound. They do not show that the high-stop measurements always contain the repeated variations needed to carry them out.

## Checks

[check_exchange.py](check_exchange.py) uses integer arithmetic on complete small menu tables, the bilateral exchanges, ternary rotations, both signs, donor and omitted-observer inequalities, and the aggregate squaring bounds. These checks are independent of the asymptotic matrix and adversary arguments.
