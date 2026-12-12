# The logarithm is necessary for rounding the entire value table

**Theorem.** Let $k$ be sufficiently large, $L\ge1$ an integer and $0<\epsilon\le 2^{-L}/(1000 k^2)$. Consider any deterministic protocol for rounding the $k$ constant rates $1/k$ to absolute accuracy $\epsilon$ in every row and label. For this protocol there is an input of $k$ normalized, strictly positive nonatomic rows with densities in $[1/2,3/2]$ on one interval that takes $\Omega(k^3 L)$ individual Robertson–Webb queries. Every intermediate probe may be private. All output boundaries may be computed freely. Even the public starting cells, their values, and one entire uniform reader can be given for free.

Taking $L=\lfloor\log_2(1/(1000 k^2\epsilon))\rfloor$, the result matches [direct rounding](../../manuscript/sections/app5.tex#L231-L250) at every $\epsilon\le k^{-2-\delta}$ for fixed $\delta>0$, with constants allowed to depend on $\delta$. In particular inverse-polynomial accuracy with any fixed exponent above two has worst-case cost **$\Theta(k^3\log k)$**. The rates have span one. The row rank is of order $k$. This complements the [low-rank result](../compiler/rounding.md#a-sharp-bound-for-rounding-at-low-linear-rank).

The proof also works for any preassigned constant targets $1/(2k)\le a_j\le1/k$ on the $k$ named labels, allowing leftover colors. The consequences below cover caps on unassigned rivals with a free rematching and [globally separating options](#globally-separating-options). Neither result gives a lower bound for finding an envy-free division.

## The idea

There are $\Theta(k)$ auxiliary probability measures on separate public intervals. Each auxiliary measure gives equal mass to $\lfloor k/2\rfloor$ bands of uncertain location. A whole band would put about twice the allowed mass on one label. The challenge is to make finding each band expensive even when readers can be queried privately.

We represent the auxiliary measures by fixed linear combinations of the physical rows. On a band where few of those rows have private endpoints, we can move the band while leaving those rows completely unchanged. Moving it into the less queried half makes the next move cost a fresh linear number of endpoint observations. If too many bands have moved fewer than $L$ times, we can change them together after seeing the allocation and break the accuracy guarantee. Small perturbations of the uniform physical rows suffice through all the moves.

## A matrix allowing omissions

Use $m=k-1$ physical rows in addition to the uniform reader. Variants below use smaller $m$ with redundant readers. Put $d=\lfloor m/10^5\rfloor$. For all sufficiently large $m$ there exists a fixed $d\times m$ sign matrix $C$ with the following property. For any set $E$ of at most $m/16$ erased columns and any coordinate vector $e_h$, there is a vector $x$ with

$$
 Cx=e_h,\qquad x_i=0\ (i\in E),\qquad \|x\|_\infty\le64/m.
$$

Take independent uniform signs. For fixed unit $y\in\mathbb R^d$, the scalar product $Z$ with one column has second moment one and fourth moment at most three, by expansion. Cauchy–Schwarz on the event $|Z|\ge1/2$ gives probability at least $3/16$. The probability fewer than $m/8$ columns meet that threshold is at most $\exp(-m/128)$ by Hoeffding's inequality. On a Euclidean $1/1024$-net of the unit sphere with at most $2049^d$ points, the test therefore holds simultaneously with probability tending to one. Such nets follow by packing disjoint half-radius balls around a maximal separated set.

Also $\|C\|_{2\to2}\le8\sqrt m$ with probability tending to one. For fixed unit vectors $y,z$, the sign sum $y^\top C z$ has squared coefficients summing to one, so its absolute value exceeds $4\sqrt m$ with probability at most $2\exp(-8m)$. Use two $1/4$-nets with product size at most $9^{d+m}$. Replacing the two maximizing vectors by net vectors loses at most half the operator norm. Fix a matrix meeting both tests.

For any unit $y$, a nearest point on the first net has at least $m/16$ surviving columns with absolute scalar product at least $1/2$. Passing back to $y$ changes the sum of absolute scalar products by at most $\sqrt m\,8\sqrt m/1024$. Thus

$$
 \sum_{i\notin E}|(C^\top y)_i|\ \ge\ m/32-8m/1024\ \ge\ m/64.
$$

The left side is the maximum of $y^\top Cx$ on the cube $[-1,1]^m$ with erased coordinates fixed to zero. By separation, the image of that cube contains the Euclidean ball of radius $m/64$. Scaling gives the claimed vectors. This use of probability proves existence of a single deterministic matrix. We may disclose the matrix in advance.

## Encoding the bands

Let $\mu$ be uniform probability on $[0,1]$. Split the interval into $d$ equal public intervals $J_h$, and each of these into $q=\lfloor k/2\rfloor$ equal public cells. Supply all seam values for free. In each cell one band initially fills the whole cell. An auxiliary probability $B_h$ has mass $1/q$ uniform on each of its current bands, zero elsewhere. Initially it is uniform on $J_h$. A band may later shrink to either half of its current interval, retaining its full mass. Stop shrinking it at depth $L$. Write $\sigma=2^{-L}$.

Maintain the physical probability measures $\nu_i$, $1\le i\le m$, so that as identities of signed measures

$$
 \sum_i C_{hi}(\nu_i-\mu)=\sigma(B_h-\mu)\qquad(1\le h\le d).
$$

Initially take $x^{(h)}$ from the matrix lemma with no erasures and put
$\nu_i=\mu+\sigma\sum_h x^{(h)}_i(B_h-\mu)$.
To change only $B_h$ by a signed measure $D$ of total zero inside one band, add $\sigma x_i D$ to $\nu_i$ for a vector from the matrix lemma with $Cx=e_h$. This preserves all identities and all row totals. If $i\in E$, the whole row stays unchanged. The density bounds are checked below. The linear span of the physical rows contains all the $B_h$, which are independent by disjoint supports.

## A transcript with private probes

Count endpoint incidences in the interior of each current band, with each endpoint belonging only to the row that used it. Count arguments and returned marks of ordinary interval queries. At most two incidences are added by one query. The free seams never lie in a band interior. A query to the uniform reader needs no charge here. Previous readings supplied at additional interior points would count as incidences.

Answer each query using the current physical measures. Whenever a band of depth below $L$ reaches $T=\lfloor m/32\rfloor$ interior incidences, let $E$ consist of all rows having such an incidence there. After the query there are at most $T+1\le m/16$ incidences. Replace the band by its half with fewer interior incidences, using the update above with these erasures. The smaller count is at most $(T+1)/2$. Incidences at the midpoint are exterior to both open halves. Process any other bands triggered by the same query in the same way.

Every old cumulative reading survives. Inside the modified interval each queried row was erased from the update. Outside it every cumulative value is unchanged by zero total mass. This includes both ends of every earlier cut, so that its same physical answer remains valid. At most two incidences per individual query are used, irrespective of how many earlier endpoints the protocol reuses.

The first shrink needs $T$ incidences. Each further shrink needs at least $(T-1)/2$ fresh incidences. These charges are disjoint over the initial cells. A band reaching depth $L$ has therefore cost $\Omega(kL)$ endpoint incidences.

## Why many bands must finish

We use an aggregate form of the accuracy requirement. For proposed labels $Y_j$, put

$$
 D_0=\sum_j|\mu(Y_j)-a_j|,\qquad D_i=\sum_j|\nu_i(Y_j)-a_j|,
 \qquad Z=D_0+\sigma^{-1}\sum_{i=1}^m(D_i+D_0).
$$

All-table accuracy gives $D_i\le k\epsilon$ in every row. Even with $D_i\le 2k\epsilon$ the signed identities give, for every $h$,

$$
 \sum_j |B_h(Y_j)-a_j|\le Z\le (1+2m/\sigma)2k\epsilon\le 6/1000.
$$

Apply this first to the current measures at termination. If the aggregate bound fails we already have a counterexample. Otherwise fix $h$. At least $4k/5$ labels have $|B_h(Y_j)-a_j|\le 3/(100k)$. Call these labels good. Each band gives at most $q(1/k+3/(100k))<0.52$ of **its own** mass to any good label.

Suppose at least three quarters of the bands in $J_h$ have depth below $L$. Their combined contribution to good labels is at least

$$
 (4k/5)/(2k)-6/1000-1/4=0.144.
$$

Take a random subset of the good labels by independent fair coins. Write $Y$ for their union. In one unfinished band write $p_j$ for the conditional share of good label $j$, $u=\sum p_j$ for their sum and $b$ for the conditional share of $Y$. Then

$$
 \mathbb E[b(1-b)]
 =\frac{2u-u^2-\sum p_j^2}{4}
 \ge\frac{(1-0.52)u}{4}=0.12u.
$$

Summing over unfinished bands with weights $1/q$, some fixed choice of $Y$ has weighted sum of $b(1-b)$ at least $0.12\cdot0.144>0.012$. For that choice multiply the auxiliary density on each unfinished band by $1+b-\mathbf1_Y$, using the band's own $b$. This factor is in $[0,2]$ and its conditional mean is one. The conditional mass of $Y$ falls by $b(1-b)$. Use a separate update with the current interior rows erased for each of these bands. The changes are on disjoint cells, and all earlier answers remain valid.

Now $B_h(Y)$ has fallen by more than $0.012$, so the identical deterministic output cannot satisfy the aggregate bound on both profiles. This argument allows output boundaries never queried. Hence in every $J_h$ more than $q/4$ bands must finish. There are $\Omega(k^2)$ finished bands, proving the claimed $\Omega(k^3 L)$ bound.

## Validity of the densities

At initialization the pointwise sum of absolute densities of $B_h-\mu$ over $h$ is at most $2d$. A shrink from depth $l$ changes an auxiliary density by at most $d2^l$. Any point is involved in at most one shrink per depth, and a final redistribution changes the auxiliary density by at most $2d2^L$ there. Thus every physical density throughout either transcript deviates from one by at most

$$
 \frac{64\sigma}{m}\bigl(2d+d(2^L-1)+2d2^L\bigr)
 \le \frac{256d}{m}<1/2.
$$

All profiles are normalized nonatomic measures. In particular the adversary never needs an ambiguous plateau answer. It can stop after any finite transcript with consistent measures. At most $dqL$ shrinks are possible. If a protocol never terminates along this interaction, the eventually fixed profile witnesses nontermination.

## Consequences and boundary of the result

**Variable errors.** The proof only needs the aggregate bound $Z\le 6/1000$ for the final output. It permits adaptive private probes, arbitrary label permutations and differing row or label accuracies meeting this bound. For example every row may concentrate all of its allowed total absolute error $2k\epsilon$ in a few entries of its own choice.

**Intermediate row rank.** For a rank bound $r\le k$ growing with $k$, use $m=r-1$ and repeat the uniform reader to fill the population. The protocol may know this promise. The construction uses at most $r$ distinct rows and has rank at least $d$. The same proof works at $\epsilon\le 2^{-L}/(1000kr)$, since $(1+2m/\sigma)2k\epsilon\le6/1000$. Each finished band now costs $\Omega(rL)$ incidences, with $\Omega(rk)$ finished bands. Combining this with the [earlier bound](../compiler/rounding.md#why-simply-serving-all-readers-cannot-pay-for-a-small-minority) gives

$$
 \Omega(k^2r+kr^2 L).
$$

At fixed accuracy $k^{-2-\delta}$ this rules out an $O(k^2r)$ bound uniform in $r$ whenever $r\log k/k$ tends to infinity. The intermediate ranks are not all settled by these two bounds.

**One-sided caps and rematching.** Use the smaller $m=\lfloor k/2\rfloor-1$, duplicate each physical row including the uniform reader, and fill any spare slot by another uniform copy. Count queries to either copy as incidences of its underlying row. Suppose a complete partition into $k$ labels and a bijection must satisfy $v_i(Y_j)\le1/k+\epsilon$ only for labels **other than** the one given to reader $i$. Every label has this upper bound in every underlying row because at least one copy is a nonholder. The positive errors in each row sum to at most $k\epsilon$. Completeness makes the negative errors sum to the same magnitude. Thus $D_i\le 2k\epsilon$ for $a_j=1/k$. Even arbitrary rematching with these rival caps at $\epsilon\le k^{-2-\delta}$ costs $\Omega_\delta(k^3\log k)$. A separate own-label lower bound is unnecessary.

**Compiler interface.** The [previous singleton-minority embedding](../compiler/rounding.md#why-simply-serving-all-readers-cannot-pay-for-a-small-minority) also works here. Put the prescribed old holdings on a disjoint interval, with the own-group bonus there, and give all labels the same constant target from the current residue. The unused color and uniform group reserves are harmless for the two-sided theorem so long as each named rate stays in $[1/(2k),1/k]$. All changes in the proof occur inside the residue. The partition sizes play no part. One can use two equal groups instead when $k$ is even.

## Globally separating options

There is a different obstruction to replacing the [sparse ballot rounds](../compiler/ballots.md#making-a-ballot) by one universally certified pair per label.

**Theorem.** Fix $0<c<1/2$. Given a recorded binary statistic $Q$ separating $k$ readers into two balanced groups with normalized gap $\Gamma$, ask for $k$ pairs $(A_j,D_j)$ of physical options. Assume the $A_j$ are pairwise disjoint, every high reader weakly prefers $A_j$ to $D_j$, and one specified low reader values $D_j$ at least $c\Gamma/k$ above $A_j$ for every $j$. On a family with $L=\lceil\log_2 k\rceil$ and $\Gamma=\Theta(k^{-2})$, this already costs $\Omega_c(k^3\log k)$ deterministic individual queries. In particular the result holds when every reader on both sides needs the quantitative lead and all $2k$ options must be disjoint. A linear number of readers on each side can have distinct measured means with inverse-polynomial spacings.

### A positive combination of the high rows

Put $m=\lfloor k/8\rfloor$, $d=\lfloor m/10^5\rfloor$ and use the sign matrix above. Make a nonnegative $d\times 2m$ matrix $H$ with columns $(\mathbf1+C_i)/2,(\mathbf1-C_i)/2$ for each column $C_i$ of $C$. Each row sums to $m$. After erasing any $m/16$ or fewer columns of $H$, erase the corresponding original columns of $C$. A vector $x$ for $C$ lifts to coordinates $x_i,-x_i$ for each pair in $H$, giving the same right hand side, zeros at all erased positions, and the same bound $64/m$.

Use the same bands on the left half $S$ of the interval, with the $d$ public intervals now partitioning $S$. Thus $Q=\mathbf1_S$, each $B_h$ is supported in $S$ and its initial density there on $J_h$ is $2d$. Take $\sigma=2^{-L}$. For the initial encoding only, let $w^{(h)}$ be such a bounded vector solving $Hw^{(h)}=e_h$ without erasures and define

$$
 z^{(h)}=w^{(h)}+\frac{\mathbf1/m-\sum_l w^{(l)}}{d}.
$$

Since $H\mathbf1=m\mathbf1$, we have $Hz^{(h)}=e_h$, $\sum_h z^{(h)}=\mathbf1/m$ and $\|z^{(h)}\|_\infty\le129/m$. Initialize the $2m$ high rows by $\nu_i=\mu+\sigma\sum_h z_i^{(h)}(B_h-\mu)$. They have $Q$-mean $1/2+\sigma/(2m)$. The specified low reader is uniform. Keep the same shrink rule and $T=\lfloor m/32\rfloor$, using $H$ for the updates. These preserve the means, since every band is inside $S$. Set $\Gamma=\sigma/(2m)$.

Fill the population to $\lfloor k/2\rfloor$ high and $\lceil k/2\rceil$ low readers with publicly known densities $1+2t(2Q-1)$, using evenly spaced $t$ in $[\Gamma,2\Gamma]$ for additional high readers and $[-\Gamma,0)$ for additional low readers. These densities give mean $1/2+t$. Only queries to the $2m$ coded rows need to count toward the shrinks.

### What one low comparison forces

The identities are now

$$
 \sum_i H_{hi}\nu_i=(m-\sigma)\mu+\sigma B_h.
$$

The nonnegative left side, applied to $\mathbf1_{A_j}-\mathbf1_{D_j}$, has nonnegative integral by high preferences. The uniform low reader's lead therefore forces, for each $h,j$,

$$
 B_h(A_j)\ge \frac{(m-\sigma)c\Gamma}{\sigma k}\ge \frac{c}{4k}.
$$

If fewer than a fraction $c/8$ of the bands of one $B_h$ have finished, at least $k-q\ge k/2$ of the $A_j$ lack a strict majority in every unfinished band. This follows because the $A_j$ are disjoint and one band can have at most one strict majority. Among those labels one receives less than $c/(4k)$ from finished bands. Remove its entire share from each unfinished band and renormalize on the complement. This multiplies the remaining conditional density by at most two. Use the same separate zero-coordinate updates, preserving all responses. The required lower bound now fails.

For clarity, the initial physical density error here is at most $(129/m)3d\sigma$. The sum of all later changes is at most $(64/m)\sigma(2d(2^L-1)+2d2^L)$, including that last redistribution. Their sum is at most $643d/m<1/2$. Thus all queries and counterexamples again have strictly positive bounded densities. The same incidence charge gives $\Omega_c(k^3 L)$ queries.

This offer requirement is feasible. With $a=1/2+\Gamma/2$, give each pair fractional rates $(1\pm(Q-a))/(2k)$. They sum to one across all pairs. The planned lead in every reader is at least $\Gamma/(2k)$. Direct rounding at a sufficiently small constant times $\Gamma/k$ therefore meets the stronger two-sided requirement in $O_c(k^3\log k)$ queries for the displayed gap. The lower bound concerns the simultaneous quantitative requirement. It permits a protocol to choose the option sizes but does not cover smaller margins, a partial audience per label, selecting the label's audience after learning the holder, or changing the intended groups.

## Scope

**What remains open.** Envy-freeness compares a rival with the reader's actual own bundle. A reader may receive much more than $1/k$ and permit an equally large rival. The absolute caps and concentration around prescribed targets used here need not hold. A method using those freedoms, closing comparisons on the way, changing the allocation objective, or exploiting additional information specific to reachable entrances is outside this result. The lower bound blocks replacing the high-rank step by fine all-table rounding at cubic cost. It retires no obligation in the protocol.

[The finite check](check_round.py) exercises the signed identities, private endpoint preservation, depth charging, terminal redistribution and the nonnegative combinations for options. Its small matrix is an illustrative example. The probabilistic argument above gives the required asymptotic conditioning.
