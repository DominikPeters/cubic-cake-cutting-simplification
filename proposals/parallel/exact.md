# How much of an approximate allocation must change?

This note also gives a [direct exact solver for separated directions](#exact-allocation-from-separated-directions-on-a-measured-grid) on a single measured grid. That result is independent of the movement bound.

A generic exactification lemma might seek a complete exactly envy-free allocation while moving as little of a supplied almost envy-free allocation as possible. Here is a threshold for that task on one class. **All transfers and permutations are allowed**. The protocol can exchange material among any number of bundles, choose a new matching and use the entire cake.

Fix $0<\gamma<1/2$ and $\delta=k^{-8}$. There are public $2\delta$-envy-free allocations of $k$ intervals and a class of strictly positive normalized piecewise constant profiles on which the following holds. Let $D_*$ be the least length that must move to reach exact envy-freeness. Both $D_*$ and the entire initial value table are given for free.

| Allowed length moved | Worst-case deterministic individual Robertson–Webb queries |
|---|---|
| $(1+k^{-1/2-\gamma})D_*$ | $\Theta_\gamma(k^3\log k)$ |
| $(1+k^{-1/2+\gamma})D_*$ | $O_\gamma(k^{3-2\gamma}\log^2 k)$ |
| $2D_*$ | $O(k^2)$, including all readings of new endpoints |

The same class works in all three lines. $D_*=k\delta/3$. Densities may be required to lie in $[1-\omega,1+\omega]$ for any fixed $0<\omega\le1/100$, with constants depending on $\omega$. Any fixed larger inverse-power exponent in $\delta$ works. The boundary exponent $1/2$ is located only up to arbitrarily small additive constants. No tight result at exactly $1/2$ is claimed.

This complements the [earlier trimming obstruction](../directed/dense.md) in the freedoms allowed for transfers, with a new assumption on their *total volume*. It uses no whole offers, prices or fixed recipients. It rules out cubic conversion with this degree of locality. It says nothing against an exact algorithm willing to move more, as the last line illustrates. The upper bound for the middle line uses a separate binary rounding lemma with no logarithmic loss in its number of strata as the desired fraction tends to zero.

## The public input

Let $k=8m$ be sufficiently large. There are $6m$ uniform readers and $2m$ other readers in $m$ pairs. Use this initial partition of the unit interval.

- $H=4m$ heavy intervals of length $h=1/k+\delta$,
- $2m$ ordinary light intervals of length $l=1/k-\delta$,
- $2m$ distinguished light intervals of that same length $l$.

Uniform readers receive the first two types. Paired readers receive the distinguished intervals. Put
$$
 \ell=1/k+\delta/3,\qquad t=h-\ell=2\delta/3,\qquad
 \lambda=1/(k\ell),\qquad \lambda'=1/(kl).
$$

Each paired reader has density $\lambda$ on the ordinary lights and $\lambda'$ on the distinguished lights. On each heavy interval she has total value $\lambda h$. The average of the two densities in each pair is exactly $\lambda$ there. All densities satisfy the stated bounds, with no bound on the number of underlying pieces. These conditions give total value one since $Hh+2ml=6m\ell$. Uniform envy is at most $2\delta$. A paired reader starts with $1/k$ and sees at most $1/k+\lambda t$.

For original intervals $X_j$, label the final awards $A_j$ by **any** bijection with those intervals. The readers holding the $A_j$ are unrestricted. Minimize
$$
 D=\sum_j |X_j\setminus A_j|=\sum_j |A_j\setminus X_j|
$$
over these labelings. Thus a pure permutation costs zero. A labeling attaining this minimum always exists and can be found from the output and lengths, without any valuation queries.

## Minimum movement

In any complete envy-free assignment every uniform reader holds an award of the largest length $x$. Hence $x\ge1/k$. Every heavy interval loses at least $h-x$ and at least $2m$ light intervals are held by uniform readers. Consequently
$$
 D\ge\max\{H(h-x),2m(x-l)\}\ge Ht=D_* .
$$
The two bounds meet at $x=\ell$.

This optimum is attained as a mathematical allocation. Send length $t$ from each heavy interval to one ordinary light interval, two heavy donors per recipient. In the common refinement of the actual step densities transfer the fraction $t/h$ from each cell of a donor. All uniform awards now have length $\ell$, the others length $l$, and every paired reader values every award at exactly $1/k$. This is an existence proof. The hidden refinement is not part of the input.

## Upper bounds by creating a little slack

Write the allowed excess as $E=sD_*$, $0<s\le1$, and set $a=E/(2k)=s\delta/6$. Send $t+a$ in length from each heavy award, again two donors per ordinary light. From each original ordinary light send $3a$ in length to a distinct distinguished light. This second transfer is made inside the original light interval, where all readers' densities are public and constant. The uniform recipients each have length $\ell-a$, the paired ones $l+3a\le\ell-a$. The movement is at most
$$
 H(t+a)+2m\cdot3a = D_*+10ma < D_*+E .
$$

Every paired reader values every distinguished award at $1/k+3\lambda a$. The other targets are $1/k-\lambda a$, up to one heavy trim error on a heavy or two on an ordinary light. It suffices that each heavy transfer differs from $\lambda(t+a)$ by at most $\lambda a$ in each paired row. This makes the actual output exactly envy-free. The slack has converted a task with exact ties into a rounding problem. At $s=1$ even arbitrary subintervals of the required length work since $|f-\lambda|\le 2/100$ at every point of paired density $f$ for large $k$, and $t+a=5a$.

For the first line of the table, use [direct binary rounding](../../manuscript/sections/app5.tex#L231-L250) on each donor at rate $(t+a)/h$, with all reader errors at most $\lambda a/4$ in original units. This costs $O_\gamma(k^2\log k)$ per donor. Correct the transferred length exactly by taking away or adding at most $\lambda a/4$ in length inside that donor, using a prefix of the selected or complementary part. The extra value error is at most $2\lambda a/4$ as all densities are below two. Measured seams and public endpoint evaluations suffice. There are $H$ donors.

### Relative binary rounding on bounded densities

Here is a deterministic improvement for the second line. On a unit interval let at most $k$ finite measures have densities at most two relative to length. For $0<r<1$ and $0<\eta\le1$, output a subset of **exact length** $r$ whose value in each measure differs from $r$ times that measure's total by at most $\eta r$. Use
$$
 O\left(k\eta^{-2}\log(2k)\log(4/(r\eta))\right)
$$
individual queries, including publication of all new endpoints. This uses only evaluations at chosen points and works with density zero as well. On an ordered piece with a known reference measure, the same proof uses exact reference cuts if each other measure is dominated by twice that reference in the stated units. The usual recorded-seam conventions handle plateaus, since reference-null material is also null in the controlled rows.

Set $\rho=\eta/8$, $q=\lceil64\lceil\log_2(2k)\rceil/\eta^2\rceil$. Partition into $q$ equal strata and measure their values. At all times each stratum has some frozen included material, some excluded material and at most one active interval with a prescribed rate $z\in[0,1]$. Start with $z=r$. Preserve planned length $r/q$ in each stratum, counting the active interval at its prescribed rate.

Measure the two halves of an active interval. For $z\le1/2$ give one half rate $2z$ and exclude the other. For $z>1/2$ include one half and give the other rate $2z-1$. The two orientations preserve the plan on average in **every** measure. Freeze rates zero and one. In row $i$ let $x_{ij}$ be the current planned mass of stratum $j$ divided by $2r/q$, and $p_{ij}$ its initial value in these units. All lie in $[0,1]$ since the density is at most two. Keep the potential
$$
 \Phi=\sum_i\sum_{\sigma\in\{-1,1\}}
       \prod_{j=1}^q
       \frac{1+\sigma\rho\,x_{ij}}{1+\sigma\rho\,p_{ij}}
$$
at most $2k$. Initially this holds. Changing one stratum only makes each product affine in that stratum's planned mass, so choose the orientation of smaller potential, breaking ties deterministically. Only arithmetic comparisons of measured data are needed.

Every product stays at most $2k$. Taking logs in the proof and using $z-z^2\le\log(1+z)\le z$ for $|z|\le1/2$ gives
$$
 \left|\sum_j(x_{ij}-p_{ij})\right|
 \le \rho q +\log(2k)/\rho\le\eta q/4 .
$$
Thus the planned mass error is at most $\eta r/2$. After $\lceil\log_2(4/(r\eta))\rceil$ levels the total length still active is at most $r\eta/4$. Finish each remaining stratum by its exact-length prefix. This adds at most $\eta r/2$ error per row. Counting all the midpoint evaluations and final readings proves the bound.

On a heavy donor use coordinates scaled by $h$, dividing both lengths and values by $h$. Set $r=(t+a)/h$, $\eta=\lambda a/(t+a)=\Theta(s)$. At $s=k^{-1/2+\gamma}$ the total over all donors is $O_\gamma(k^{3-2\gamma}\log^2 k)$, as claimed. The binary lemma's density hypothesis is essential to this proof.

## Lower bound from the movement budget

Take $s=k^{-1/2-\gamma}$ and $E=sD_*$. Fix any successful output labeled for minimum movement. For a label $j$ write $Y_j=X_j\setminus A_j$, and $b_j=|Y_j|$. The two bounds on $D$ imply
$$
 \ell-E/H\le x\le\ell+E/(2m).
$$

Suppose $u$ paired readers finish on heavy labels. Then $2m+u$ uniform readers finish on light labels. Their total incoming material has length at least
$$
 (2m+u)(x-l)\ge D_*-E/2+u\delta ,
$$
since $x-l\ge\delta$ for large $k$. Thus $u\delta\le 3E/2$ and all the paired readers together receive at most $3E/2$ in length from outside their final labels' original intervals.

For each paired reader $i$, put $z_i=\max(0,v_i(A_{\text{held by }i})-1/k)$. On any original light interval her starting value is at most $1/k$, and on a heavy it is larger by $\lambda t\le\delta$. The additional material has density at most two. Hence
$$
 \sum_i z_i\le u\delta +2(3E/2)\le 9E/2 .
$$
This estimate survives arbitrary changes of ownership.

Each heavy $j$ has $b_j\ge h-x\ge t-2E/H$, and the total removed from the heavy labels is at most $D_*+E$. Therefore $\sum_{j\ \mathrm{heavy}}(b_j-t)_+\le3E$. At least $3H/4$ heavy labels satisfy
$$
 t-2E/H\le b_j\le t+12E/H. \tag{1}
$$
Call these labels good. Their definition uses just lengths and the output.

On one good $X_j$, normalize length to the probability $\mu$. Divide each paired reader's restriction by $\lambda h$, giving the two probabilities $\nu_i$ and $2\mu-\nu_i$ for pair $i=1,\ldots,m$. Denote their holders' excesses by $z_i^+,z_i^-$. Every final award has value at most $1/k+z_i^\pm$ in the respective original row. Since $X_j\setminus Y_j\subseteq A_j$, we obtain
$$
 \lambda h\nu_i(Y_j)\ge\lambda t-z_i^+,\qquad
 \lambda h(2\mu-\nu_i)(Y_j)\ge\lambda t-z_i^- .
$$
In particular
$$
 \lambda h\sum_{i=1}^m|\nu_i(Y_j)-\mu(Y_j)|
 \le m\lambda (b_j-t)_+ +\sum_i(z_i^++z_i^-)
 \le 8E .                                                   \tag{2}
$$
Only the aggregate of these errors is small. The next step handles the possibility that most of the budget is spent on a few readers.

### A signed matrix with a sparse-vector property

Set $d=\lfloor c m\rfloor$, where $0<c\le\min(10^{-5},\omega/1024)$ is fixed. Choose a $d\times m$ sign matrix $C$ with the following two properties.

1. If at most $m/16$ specified coordinates must be zero, each coordinate vector $e_h$ has a preimage $w$ with $Cw=e_h$ and $\|w\|_\infty\le64/m$.
2. No sum of $q_0=\lfloor m/\log^2 m\rfloor$ signed columns, allowing repetition and either sign, is strictly positive on at least $4d/5$ coordinates.

Independent symmetric signs give the first with probability tending to one by the [matrix lemma](../physical/round.md#a-matrix-allowing-omissions), unchanged for smaller $d$. For any fixed sequence of signed columns, a row sum is symmetric and has probability at most one half to be positive. The rows are independent. The probability of at least $4d/5$ positives is at most $\exp(-0.18d)$ by Hoeffding. The number $(2m)^{q_0}=\exp(o(m))$ of sequences permits a union bound. Fix one matrix with both properties.

A consequence of the second property is
$$
 \|v\|_1=o(\sqrt{q_0})\quad\Longrightarrow\quad
 \#\{h:(Cv)_h\ge1/2\}<9d/10
 \quad\text{for all sufficiently large }m.                 \tag{3}
$$
Otherwise sample $q_0$ columns with replacement, choosing index $i$ with probability $|v_i|/\|v\|_1$ and signing it by $\operatorname{sign}v_i$. A coordinate with $(Cv)_h\ge1/2$ has mean at least $1/(2\|v\|_1)$ per draw. The probability of a nonpositive sum is at most $4\|v\|_1^2/q_0=o(1)$ by Chebyshev. Some sum would be strictly positive in more than $4d/5$ coordinates, a contradiction. The zero vector trivially satisfies (3).

### The adaptive physical instance

Run the [signed construction](../physical/round.md#encoding-the-bands) independently in each heavy interval. There are $d$ equal subintervals in each heavy interval, with **one band per subinterval**. We can give every subinterval seam value for free. Set
$$
 L=\lfloor(\gamma/2)\log_2 k\rfloor,\qquad \sigma=2^{-L}.
$$
In each heavy interval the following invariants hold as identities of signed measures, writing $B_a$ for the auxiliary probability on the current band of subinterval $a$:
$$
 \sum_{i=1}^m C_{ai}(\nu_i-\mu)=\sigma(B_a-\mu),\qquad 1\le a\le d . \tag{4}
$$
Initially every band fills its subinterval with uniform density there. For each $a$ choose a preimage $w^{(a)}$ of $e_a$ as in property 1. Initialize
$\nu_i=\mu+\sigma\sum_a w_i^{(a)}(B_a-\mu)$.
To change $B_a$ by a zero-total measure $D$ inside its band, add $\sigma w_i D$ to $\nu_i$, using a preimage of $e_a$ vanishing at all pairs with a queried endpoint inside that band. Change the mate oppositely. No external total changes.

Count endpoint incidences of both members of a pair, using both arguments and replies. Each individual query contributes at most two endpoints. Upon reaching $\lfloor m/32\rfloor$ incidences in an unfinished band, concentrate the band on its less queried half, keeping total mass one. Stop at depth $L$. At each update at most $m/16$ pair indices need erasure. As in the [private transcript proof](../physical/round.md#a-transcript-with-private-probes), previous evaluations and returned cut values are preserved because the changing measure is zero on every queried row inside the band and has zero total there. Interior points surviving a shrink account for at most half the previous charge, so each finished band costs $\Omega(mL)$ incidences. The construction only needs strictly positive measures.

The [density estimate](../physical/round.md#validity-of-the-densities) bounds conditional density deviations from one by $256d/m$. At a point in one heavy award there is one initial correction, at most one shrink per depth and one final tilt, so this estimate holds simultaneously on every band. The same bound holds for the opposite member of the pair. Multiplication by $\lambda=1-O(k\delta)$ still leaves densities in $[1-\omega,1+\omega]$ for large $k$. The other densities are already in this range. Each finite transcript admits step densities, and the total number of possible shrinks is finite. An infinite run would therefore already be a failure on a fixed admissible profile.

### Why many bands must finish

Fix a good heavy label $j$ at termination. Write $r_0=t/h$, so $r_0=O(k^{-7})$. By (1) we have $\mu(Y_j)=(1+O(s))r_0$. In each unfinished band independently put $z=B_a(Y_j)$ and **simultaneously** multiply its auxiliary density by
$$
 1+z-\mathbf1_{Y_j}.
$$
All these multipliers are in $[0,2]$ with mean one in their respective bands. The updates in (4) use disjoint bands, preserve every reply and keep the same output. They change each such share $z$ to $z^2$. Before the change,
$$
 z\le d\,2^L\mu(Y_j),\qquad
 z^2=O(d^2\,2^{2L}r_0^2)=o(r_0).
$$
The second bound follows from $d=O(k)$, $2^{2L}\le k^\gamma$ and $r_0=O(k^{-7})$. The argument permits arbitrary output boundaries, even ones never queried.

Apply (2) and (4) on this changed, equally admissible input. Put
$$
 v_i=\frac{\mu(Y_j)-\nu_i(Y_j)}{\sigma r_0},\qquad
 \|v\|_1\le\frac{8E}{\lambda t\sigma}
          =O(k^{1/2-\gamma/2})=o(\sqrt{q_0}).
$$
On every unfinished band,
$$
 (Cv)_a=\frac{\mu(Y_j)-B_a(Y_j)}{r_0}\ge1/2 .
$$
By (3) fewer than $9d/10$ bands in this good award could be unfinished. This reasoning can be applied separately to every good award on the original transcript. Thus $\Omega(k)$ heavy awards each have $\Omega(k)$ finished bands, at $\Omega_\gamma(k\log k)$ endpoint incidences apiece. The lower bound follows.

## What the threshold tells us

On this class the initial allocation is already very accurate and is fully measured at its seams. An optimal exact repair even exists with a simple fractional description. A cubic protocol cannot in general follow this prescription to arbitrarily high *relative accuracy in the amount moved*. Allowing a little more movement gives a short direct solution here. The lesson for a general solver is to permit slack for changing the reference allocation itself. The special uniform light intervals, the bounded densities and the common coarse table are real hypotheses of the positive result.

[Finite checks](check_exact.py) test the movement arithmetic under relabeling, conditional-expectation rounding, exact final inequalities and the hidden-band bounds. They do not prove the matrix existence estimate or the asymptotic lower bound. No unconditional R1 retirement is claimed.

---


## Exact allocation from separated directions on a measured grid

Here is a positive route to exact envy-freeness on a class defined **entirely by the answers to a single grid of queries**. Measured differences can be arbitrarily tiny. The cost of this approach depends on how different their *directions* are and how strongly they concentrate. It does not depend on a lower bound for their magnitude.

Start from empty holdings and omit agents with total value zero under the usual convention. Let $k$ count the positive readers and normalize their measures to total one. Fix an integer $1\le q\le k$. Have one of the readers cut $N=kq$ equal-value cells. Record all cell values in every row. The cost is $O(k^2q)$ individual queries, at most cubic. Use a fixed tie convention at already known seams. The argument works for any legal replies, including plateaus, whenever the resulting measured table meets the stated test.

For cell $t$ of reader $i$ form
$$
 a_{it}=N v_i(C_t)-1,\quad
 r_i^2=N^{-1}\sum_t a_{it}^2,\quad
 z_{it}=
 \begin{cases}
 a_{it}/r_i & r_i>0,\\
 0 & r_i=0.
 \end{cases}
$$
Call a row active if $r_i>0$. The cutter has zero row. There is no need for exact radicals or evaluations of logarithms in the protocol. Search all assignments with **exactly $q$ whole cells per recipient** and test the real envy inequalities, using only recorded values. The next condition guarantees success.

### Sufficient condition

For some $L\ge1$ and $0<g\le1$ suppose
$$
 |z_{it}|\le L,\qquad
 \frac{1}{N}\sum_t z_{it}z_{jt}\le1-g
 \quad(i\ne j\text{ active}),\qquad
 q\ge2048 (L/g)^2\log(8k^2).                              \tag{1}
$$
Then a complete exact allocation exists among the searched assignments. Every active reader can be made to strictly prefer her own award, with an advantage at least $r_i g/(4kL)$ over every rival in normalized utility. All zero rows are indifferent. With no active rows, every assignment in the search works without (1).

In particular bounded $L$ and a constant angular separation give $O(k^2\log k)$ queries if the condition holds on that grid. A cubic-size search grid allows $L/g$ of order $\sqrt{k/\log k}$ with a sufficiently small constant. These statements are about the observed grid. No assumption that separation is preserved on refinement is needed.

#### Fractional assignment

Put $\bar z_t=k^{-1}\sum_j z_{jt}$ and set
$$
 F_{tj}=\frac1k\left(1+\frac{z_{jt}-\bar z_t}{2L}\right).
$$
The entries lie in $[0,2/k]$, each row of the assignment matrix sums to one and each recipient column sums to $q$, since each $z$ row sums to zero. For active $i$ and any other $j$,
$$
 \sum_t z_{it}(F_{ti}-F_{tj})
 =\frac{1}{2kL}\sum_t z_{it}(z_{it}-z_{jt})\ge qg/(2L).
$$
The equal column counts make the common part of the utility cancel in every comparison. Measuring errors in the centered row before multiplying by $r_i$ is what removes the need for a minimum discrepancy scale.

#### Rounding without changing the cell counts

Use the following random process only for the existence proof. Fractional entries form a bipartite graph on cells and recipients. Each incident vertex in this graph has degree at least two by integrality of the marginals. Find a simple cycle and add a common increment with alternating signs, up to either endpoint of the feasible interval for the increment. Randomize between these two endpoints so the increment has mean zero. At least one more entry is integral after each step. Write $X$ for the resulting zero-one matrix with the same marginals.

Fix a recipient $j$ and weights $0\le x_t\le L$. For either sign of $\theta$,
$$
 \mathbb E\exp\!\left(\theta\sum_t x_t X_{tj}\right)
 \le\prod_t\left[1+F_{tj}(\exp(\theta x_t)-1)\right].        \tag{2}
$$
Indeed, evaluate the product with the current fractional entries. For column $j$ a step changes either no factors or two with opposite increments. The two exponential coefficients have the same weak sign, so the product is concave in the increment. Its conditional expectation cannot increase. At termination the product is exactly the exponential on the left.

Apply this to $x_t=\max(z_{it},0)$ and $x_t=\max(-z_{it},0)$ separately. Each has $\sum_t F_{tj}x_t^2\le2q$. For $|\theta|L\le1$, using $e^y\le 1+y+y^2$ on $[-1,1]$ gives
$$
 \mathbb E\exp\!\left(\theta\sum_t x_t(X_{tj}-F_{tj})\right)
 \le \exp(2q\theta^2).
$$
Choose $|\theta|=g/(64L)$. The probability of an error of at least $qg/(16L)$ in a specified direction on one part is at most $\exp(-qg^2/(2048L^2))$. At most $4k^2$ such tests together fail with probability at most $1/2$. Thus some assignment changes each signed score on each award by at most $qg/(8L)$. Its advantage over any rival remains at least $qg/(4L)$. Multiplying by $r_i/N$ proves the utility assertion. A deterministic exhaustive search can instead maximize the minimum normalized margin over all active rows, comparing squared ratios after checking signs.

### A general numerical certificate

The same argument accepts any fractional assignment with row sums one and column sums $q$. In the assigned table let $V_i=\max_j\sum_t F_{tj}z_{it}^2$ and $L_i=\max_t |z_{it}|$. If for each active $i$ there are numbers $0<\theta_i\le 1/L_i$ and $b_i>0$ with
$$
 \theta_i b_i -\theta_i^2 V_i\ge\log(8k^2),\qquad
 \sum_t z_{it}(F_{ti}-F_{tj})\ge4 b_i\quad(j\ne i),
$$
then the same whole-cell search succeeds. This permits a joint optimization of the fractional assignment and the slack needed for physical rounding, including unequal concentrations between rows. For given $\theta_i$ these constraints are linear using bounds on $V_i$.

### Why this leaves a genuine obstruction

Two active rows that are positive multiples of the same direction have identical rankings of equal-count awards. These rows must tie on their assigned awards if both are to be envy-free. Such a tie can be arithmetically impossible, even if all densities are close to one and continuous information outside the grid could be queried. For example, take the cutter uniform and two identical active readers with cell deviations
$$
 a_t=\epsilon\left(2^{-t}-N^{-1}\sum_{u=1}^N 2^{-u}\right),
 \qquad t=1,\ldots,N,\quad 0<\epsilon<1/2 .
$$
Use constant density $1+a_t$ on each cell for them, and uniform density for any remaining readers. For distinct equal-count subsets the sums of deviations are distinct by binary uniqueness. No assignment of $q$ whole cells each works. This obstruction concerns the stated search. The full physical problem remains outside its scope. Two identical active readers also defeat any finitely predetermined collection of uniform cutter grids with equal counts, by choosing these deviations instead on the uniform grid with the least common multiple of the cell counts.

### Two unconditional rounding alternatives

A second use of stratification gives a weaker output without (1).

- For $m$ equal target pieces and tolerance $0<\eta\le1$, cut $q m$ equal-reference cells with $q=\lceil 8\lceil\log_2(4km)\rceil/\eta^2\rceil$ and publish the values. If a reading exceeds $2/(qm)$, the cell has a disagreement with the reference of more than $1/(qm)$. Otherwise group the cells into $q$ strata of $m$ and independently permute each stratum over the $m$ labels. Each reading at one label is the sum of $q$ independent terms in $[0,2/(qm)]$, with total expectation $1/m$. Hoeffding's inequality and a union bound guarantee an assignment with all errors at most $\eta/m$. Find one by finite search. This costs $O(km\eta^{-2}\log(km))$ individual queries for $km\ge2$.
- For an arbitrary binary rate $r$, the [relative binary rounding lemma](#relative-binary-rounding-on-bounded-densities) can use a positive reader as reference even without an a priori density bound. Check all measured strata and both children at every bisection. If any value exceeds twice the reference share, stop with a recorded disagreement greater than $r\eta/(8q)$, since all tested cells have at least this much reference mass. Otherwise the potential argument applies unchanged. The frozen intervals and active intervals all passed the test, and any final active prefix costs at most its entire active interval. Even an arbitrary legal answer on a plateau is covered.

These alternatives may produce only an approximate allocation or a measured direction. They do not solve the case of unresolved exact ties in the main protocol. [Finite checks](check_exact.py) cover the fractional formula, the cycle product inequality and the positive-multiple obstruction.
