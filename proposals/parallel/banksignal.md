# Keeping a menu signal outside a spending bank

**Result.** The market grids can be measured before the final statistic is known. On one unchanged residue $U$, suppose a later measured statistic separates at least $m$ positive buyers on each side by $\Gamma>0$. If three or four previously measured banks cover $U$ and each has mass between $0.24$ and $0.40$ in every positive row, one bank can be reserved in full for spending while its complement still supports a public statistic separating at least $\lfloor m/3\rfloor$ buyers on each side by an inverse-polynomial gap. A simpler rule with the same order of minority works with just **two** banks when their initial masses were calibrated to the known gap scale.

The results allow the statistic to depend on every previous probe. No independence or within-bank regularity is needed. The choice of a complementary statistic costs **no additional queries**. The arguments concern availability of the stock, not the affordability of market spending or correctness of later rematchings.

## Setup and one order-statistic fact

Let $p\le k$ be the number of positives and $\mu_i$ their unit measures on $U$. All means below are in these units until a restriction is explicitly normalized. The banks $G_1,\ldots,G_L$ form a partition with recorded seams and values. Write $C_x=U\setminus G_x$. The initial $Q\in[0,1]$ is constant on recorded cells. We can pair $m$ high readers with $m$ low readers in disjoint pairs, each with
$$
 \int Q\,d\mu_i-\int Q\,d\mu_h\ge\Gamma .
$$
At the [physical list stop](../compiler/rounding.md#two-consumers-of-the-statistic) one can use $m=\lfloor\lceil k^{19/20}\rceil/2\rfloor$ and $\Gamma=d/(k+1)$. The results also work with pairs whose endpoints are only known to be separated in absolute value, with no common original threshold.

If $M\ge1$ disjoint pairs in a list of $p$ numbers each have absolute difference at least $D>0$, sort the entire list, resolving ties by a fixed order. Put $r=\lceil M/2\rceil$. Removing $r-1$ numbers from each end destroys fewer than $M$ pairs. The remaining interval therefore has width at least $D$. One adjacent gap there has width at least $D/(p-1)$, and a threshold in it leaves at least $r$ on each side in the original list. This includes all buyers outside the paired sample. We ask for new groups, with no requirement to keep the old signs.

## Simplest version when the split precision is a choice

Make $L\ge2$ constant-rate banks at rates $\beta_x$ summing to one, with all rates and complements bounded below by constants. Require
$$
 |\mu_i(G_x)-\beta_x|\le\Gamma/8
$$
in each row, and make the error smaller than half every nominal rate and complement. One [direct split](../../manuscript/sections/app5.tex#L231-L250) does this in $O(k^2\log(2k/\Gamma))$ individual queries for fixed $L$. It suffices to use a known lower bound for $\Gamma$. **Only masses** are needed at this time.

Put $q_{ix}=\int_{C_x} Q\,d\mu_i/\mu_i(C_x)$. Each point of $U$ occurs in $L-1$ complements. For each ordered pair above,
$$
 \sum_x \mu_i(C_x)(q_{ix}-q_{hx})
 \ge (L-1)\Gamma-\sum_x|\mu_i(C_x)-\mu_h(C_x)|
 \ge (L-1)\Gamma-L\Gamma/4 .
$$
The weights sum to $L-1$, so some complement gives a difference at least $\Gamma/2$, even when $L=2$. Charge each pair to one such omission. Some omission gets $M\ge m/L$ pairs. The restricted $Q$ and the preceding order-statistic fact give minority at least $m/(2L)$ and gap at least $\Gamma/(2(p-1))$. For a high stop with $m$ of order $k^{19/20}$ this is still the desired order. If there are other requirements on the bank sizes, choose $L=3$ and equal rates instead of two halves.

## A finite scalar projection

Consider any recorded piece $C$ with positive row masses, with probabilities $\nu_i$ on it and $D$ recorded functions $f_j:C\to[0,1]$. Suppose each of $M\ge1$ specified pairs has a difference of at least $\xi>0$ in absolute value on some coordinate of the vectors
$$
 x_i=(\int f_1\,d\nu_i,\ldots,\int f_D\,d\nu_i).
$$
The pairs here need not be disjoint. There is a **single** recorded function whose means differ by at least $\xi/(2MD)$ simultaneously on every specified pair.

Take the first $u\in\{0,1,\ldots,M\}^D$ with $|u\cdot(x_i-x_h)|\ge\xi/2$ for all the pairs. For one pair, fix all coefficients other than a witnessing coordinate. The bad values of this coefficient lie in an open interval of length at most one. Thus at most one integer is bad, and this test excludes at most $(M+1)^{D-1}$ grid points. All $M$ tests together leave a good point. Set
$$
 \widehat Q=(MD)^{-1}\sum_{j=1}^D u_j f_j .
$$
It takes values in $[0,1]$ and has the required gaps. The construction uses only measured data and finite comparisons. The arithmetic enumeration can be large. For $D=O(k)$ and $M=O(k)$ the loss factor is $O(k^2)$. One can also require all $O(k^2)$ distinguishable pairs at a further polynomial cost in precision. A scalar need not preserve the orientation of each witness.

## Three or four banks with broad mass bounds

Assume now only $\mu_i(G_j)\in[0.24,0.40]$ and $L=3$ or $4$. On $C_x$ use the list
$$
 Q,\quad \mathbf1_{G_j},\quad Q\mathbf1_{G_j}\quad(j\ne x)
$$
of at most $D=1+2(L-1)\le7$ functions. Write $q_{ix}$ for the first conditional mean as above, and $s^j_{ix},q^j_{ix}$ for the other two. A pair is bad for omission $x$ when **all** these conditional means differ by at most $\epsilon=\Gamma/40$ between its two rows.

A pair can be bad for at most one omission. Suppose it were bad for $x,y$, and choose $z$ different from both. On the overlap bank $G_z$ the two normalizations relate by
$$
 \theta_i=\frac{s^z_{ix}}{s^z_{iy}}=\frac{\mu_i(C_y)}{\mu_i(C_x)}\le2,\qquad
 s^z_{iy}\ge1/5.
$$
Consequently $|\theta_i-\theta_h|\le15\epsilon$ by subtracting $s^z_{ix}=\theta_i s^z_{iy}$ and the corresponding identity for $h$. Since $U=C_x\sqcup G_x$ and $G_x\subset C_y$,
$$
 \int_U Q\,d\mu_i =
 \frac{q_{ix}+\theta_i q^x_{iy}}{1+\theta_i s^x_{iy}} .
$$
The numerators differ by at most $18\epsilon$, and the denominators by at most $17\epsilon$. Each denominator is at least one and each quotient lies in $[0,1]$, giving a global difference at most $35\epsilon<\Gamma$. This contradicts the chosen pair.

Hence at least one omission is good for $M\ge(L-1)m/L\ge 2m/3$ disjoint pairs. Fix such an omission and use the scalar projection on its complement with $\xi=\Gamma/40$. The sorted threshold has minority at least $m/3$ and gap at least
$$
 \Gamma/(80MD(p-1)).
$$
If a smaller constant on the minority is acceptable, one may simply select a single coordinate good for at least $M/D$ pairs. This dispenses with the scalar search.

## Passing the signal to physical offers

Write $G$ for the chosen spending bank and $C=U\setminus G$. Suppose every positive row values $C$ at least $\kappa>0$ and the new means on $C$ differ between the two groups by at least $\Delta$. Choose a constant rate $0<\alpha\le1/4$ on $C$ for the menu stock $T$, and leave the remaining portion available for the main piece $F$ and any small reserve. Here constant means constant over $C$. The rate may be an inverse power of $k$. With [direct rounding](../../manuscript/sections/app5.tex#L231-L250) ask for its mass and statistic moment to error $\epsilon'\le \alpha\Delta/32$ in $C$ units. This changes each normalized mean by at most $2\epsilon'/(\alpha-\epsilon')<\Delta/8$. Thus $T$ has the same two sides with gap at least $\Delta/2$, and $\mu_i(T)\ge\kappa\alpha/2$. The bank and the stock are disjoint actual pieces. If $F$ is the whole remaining portion it has value at least $\kappa/2$ in $U$ units. With a reserve of rate at most $1/8$ and the same small error per color this lower bound also holds. This last split uses $O(k^2\log(2k/(\alpha\Delta)))$ individual queries.

In particular, a variation in bank market units cannot reverse these two signs. Center at the midpoint $c$ of the measured gap on $T$. On $T$ round $p$ copies of each rate $(1\pm(\widehat Q-c)/2)/(2p)$, writing $\widehat Q$ also for the unprojected statistic when it is retained. For a listed buyer the intended difference between any plus and any minus has magnitude at least $\Delta/(8p)$ in stock units. Mass errors $\Delta/(64p)$ there preserve the sign and leave magnitude at least $\Delta/(16p)$. Thus in any positive units $u_i\le1$ expressed on the original residue, the absolute difference is at least $\kappa\alpha\Delta/(32p)$. This supplies opposite signed lists for the [two-slot lemma](cycle.md#a-two-slot-lemma), as long as the caller only selects the prescribed number of listed buyers from each group. The sign argument uses no lower bound on $u_i$. A price **upper** bound still needs such a lower bound and belongs to the spending argument.

## Using the projection for utility measurements

The [retained sets](bank.md#the-utility-measurements-survive-in-the-unused-cells) also give coordinates, when the chosen signal stock $C$ actually contains them. In bank units let $\nu_i^G$ be the normalized measure on $G$, and let $u_i,u_i^*$ be utility units on two successive grids. Suppose the respective whole sets $U_j,U_j^*$ and weights $w_j,w_j^*\ge a/2$ recover these utilities as maxima of $\nu_i^G(U_j)/w_j$ and $\nu_i^G(U_j^*)/w_j^*$. In row units normalized on $C$, the two coordinate families
$$
 \frac{a}{2w_j}\mathbf1_{U_j},\qquad \frac{a}{2w_j^*}\mathbf1_{U_j^*}
$$
then have maxima
$$
 X_i=\frac{a\mu_i(G)}{2\mu_i(C)}u_i,\qquad
 Y_i=\frac{a\mu_i(G)}{2\mu_i(C)}u_i^* .
$$
Both are positive and $X_i/Y_i=r_i=u_i/u_i^*$. For $Y_i\ge y_*>0$ and $r_i\le R$, a pair differing by $\omega$ or more in $r$ has
$$
 y_*\omega\le |X_i-X_h|+R|Y_i-Y_h|.
$$
A maximum changes by no more than the largest coordinate change. Hence the scalar projection applies with $\xi=y_*\omega/(1+R)$ to all desired pairs. For a bounded number of grids with $\mu_i(G)$ bounded below, the [utility bounds](bank.md#the-measured-markets) give an inverse-polynomial $y_*$ and polynomial $R$. The same conclusion holds for arbitrary extra material in $C$ because its normalization cancels from the ratio. This application is **separate** from omitting $G$ above. A stock disjoint from $G$ cannot use the indicator functions of sets inside $G$.

## Scope and counterexamples

- A prescribed single bank could contain all information. Two readers can agree everywhere off it and assign different masses to its subcells at the same total bank mass. No statistic on that particular complement separates them. The guarantee that all but one omission work for each pair cannot be strengthened in this respect.
- With just two banks and no fine control of their relative masses, each reader can be uniform conditional on either bank and yet have different overall bank shares. The indicator of one bank separates them globally. Neither complement admits any distinguishing statistic.
- Even with three broad banks the restriction of $Q$ alone can fail on **every** complement. Use mass vectors $(.3,.3,.4)$ and $(.4,.3,.3)$. Take the same conditional means $c=(.45,.50,.55)$ on the three complements in both rows. For bank masses $a_j$ set $q=\sum_j (1-a_j)c_j/2$ and give $Q$-mass $q-(1-a_j)c_j$ to bank $j$. Each such mass lies strictly between zero and $a_j$, so a binary $Q$ on split banks realizes them with positive densities. The global means are $.4975$ and $.5025$. Repeating the rows gives large groups. The other coordinates in the broad version address precisely this loss.

Every use above is on **one unchanged physical residue**. A probe that merely records endpoints can refine the public partition without altering the rates or earlier statistics. If the residue changes, the argument requires a fresh choice on that residue or a separate preservation proof. In particular no result here makes old bank grids valid on a new reserve.

[Finite checks](check_banksignal.py) cover the two-bank and broad-bank calculations, the grid projection, threshold sizes, utility ratios, physical gaps and the counterexamples.
