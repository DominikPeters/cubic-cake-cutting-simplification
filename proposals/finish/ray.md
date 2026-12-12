# Exact completion by trimming in order

Suppose one reader cuts a uniform grid. All other readers prefer the same direction of change in cell values, with possibly different strengths. They need not agree on any final award. A single ordered pass of trims can resolve all their internal comparisons exactly. If the cutter's initial award is sufficiently unattractive to them, the cutter absorbs all the trims and the cake is exhausted.

The query bound is $O(k^2 q)$ on a grid of $kq$ cells, including the initial grid and final verification. The trims alone use $O(k^2)$ queries. For a class with bounded normalized deviations, bounded relative trimming costs and a constant minimum relative strength, $q=O(k)$ suffices, independently of how small the deviations are. When the active readers are all identical there is no relative trimming cost assumption. The result extends the [separated directions test](../parallel/exact.md#exact-allocation-from-separated-directions-on-a-measured-grid) to an opposite extreme. It does not cover arbitrary profiles and earns no general retirement.

## An ordered trimming lemma

Let $m$ people have provisional pieces $P_1,\ldots,P_m$ available, with no previous ownership. They have measures
$$
 v_i=\mu+t_i h,\qquad h=\nu-\mu,\qquad 0\le t_1\le\cdots\le t_m\le1.
$$
Here $\mu,\nu$ are two readers' measures. The proof assumes the identities on the pieces actually used. The final inequalities can also be verified directly from a smaller set of readings. An additional outsider may have any measure.

For $i=1,\ldots,m$ perform the following operations on the remaining pieces.

1. Let $u_i$ be the least of their values to reader $i$. Trim each from the right to a prefix worth $u_i$ to that reader. Leave a piece alone if already worth $u_i$.
2. Of the resulting prefixes award one minimizing $h$ to $i$. Leave the other prefixes available. Set all trimmings aside.

Use fixed orders for choices at ties. For zero target one may retain the empty prefix when trimming is needed. Denote the awards by $A_i$ and their original pieces by $P_{j(i)}$. The first bound below always holds under these affine assumptions. For the second, assume also that the original $\mu(P_j)$ are equal and all $t_i>0$.
$$
 v_i(A_i)\ge v_i(A_j)\quad\text{for all }i,j,
 \qquad v_i(A_i)\ge\min_j v_i(P_j).                    \tag{1}
$$
In particular, all comparisons are exact inside this group.

To prove the first assertion, after step $i$ reader $i$ regards all remaining pieces as tied with $A_i$, hence no later subset can be better. For any $s\ge i$, each piece $P$ remaining just after this step satisfies
$$
 v_s(P)-v_s(A_i)=(t_s-t_i)(h(P)-h(A_i))\ge0.
$$
In particular $v_{i+1}(A_{i+1})\ge v_{i+1}(A_i)$. Since $v_i(A_{i+1})\le v_i(A_i)$, affine dependence gives $v_s(A_{i+1})\ge v_s(A_i)$ for all $s\ge i+1$ if $t_{i+1}>t_i$. At a repeated coefficient the next reader performs no trimming, and the minimum-slope choice gives the same conclusion. Transitivity proves the missing comparisons.

For the second assertion, write $a$ for the common initial mass and $d=\min_j h(P_j)$. Reader 1 gets at least $a+t_1 d$. Since $\mu(A_1)\le a$, this implies $h(A_1)\ge d$. Inductively
$$
 v_i(A_i)\ge v_i(A_{i-1})\ge a+t_{i-1}d+(t_i-t_{i-1})d=a+t_i d,
$$
so $h(A_i)\ge d$ as well. This proves the second bound under the common-mass and positive-coefficient hypotheses.

**Implementation.** The provisional pieces are ordered unions of cells whose seams have been read publicly. Every evolving piece is a prefix of one fixed union. At a step read its current values only in the acting reader, and read new prefixes in $\mu,\nu$. Each operation costs a constant number of queries using the recorded seams, including when an endpoint lies on a plateau. In the final assignment publish at most one endpoint per original piece. Thus the extra cost is $O(k^2)$ for $m\le k$, counting verification in every row. The intermediate prefixes need no public table.

The affine identities on all intermediate prefixes suffice for the proof and hold automatically if the actual measures are affine on the whole stock. To give a test on unrestricted valuation profiles, verify (1) directly on the final awards, using the second bound only for equal initial masses and positive coefficients. Also verify the affine identities on those awards if using the loss estimates below. Intermediate private prefixes need no affine test when the final inequalities themselves have been checked. Alternatively, simply test final envy-freeness in all original rows. No inference that the measures are affine inside an unqueried cell is valid.

## A cutter who takes every trimming

Normalize the $k\ge3$ positive readers to total value one. Choose reader $0$ as cutter $\mu$. Have the cutter make $N=kq$ pieces of equal value and publish their readings. Suppose the other $m=k-1$ rows are all on one ray from $\mu$ on the grid. Take the furthest row as $\nu$, write $v_i=\mu+t_i h$ on the grid with $h=\nu-\mu$, and order the readers by $0<g=t_1\le\cdots\le t_m=1$. All these conditions are numerical. If all grid rows coincide the equal-count assignment already works.

Give the cutter the $q$ cells of smallest $h$, forming $X$. Sort the others by $h$. Divide them into $q$ consecutive blocks of $m$ cells each. At each block assign the highest score to the provisional bundle of least current score, the next highest to the next least, and so on. The difference between two new totals is the difference of two equally ordered differences, so the range of the totals is at most the largest range within any block. All $m$ provisional bundles have $\mu$-value $a=1/k$.

Write
$$
 x=h(X),\qquad d=\min_j h(P_j),\qquad
 D=\sum_j(h(P_j)-d).
$$
Apply the ordered trimming lemma. Let $Y_j$ be the total shaved from $P_j$ and let $Y=\bigcup_jY_j$. Give $X\cup Y$ to the cutter. The cutter cannot envy anyone, since the other awards are subsets of pieces initially worth $1/k$ to the cutter.

Suppose (1) and the affine identities hold on the grid and awards. For the eventual holder $i$ of piece $j$ the loss satisfies
$$
 (1-t_i)\mu(Y_j)+t_i\nu(Y_j)
   = v_i(Y_j)\le t_i(h(P_j)-d).
$$
Thus $\nu(Y)\le D$. In particular the following is a sufficient numerical certificate for complete exact envy-freeness,
$$
 D+\frac{1-g}{g}\mu(Y)\le d-x.                          \tag{2}
$$
Indeed every active reader sees $X$ at $a+t_i x$ and the trimmings at most $(1-t_i)\mu(Y)+t_i D$, giving at most $a+t_i d$. One may replace $D$ by the actual $\nu(Y)$ for a sharper test. If $g=1$, the cutter's value of the trimmings drops out entirely.

The same argument handles an external reader with an arbitrary valuation $w$ and an independently prepared piece $X$. For this variant $\mu$ can be an active group's reference. Check $w(X)\ge\max_j w(P_j)$, prepare $m$ equal-$\mu$ provisional pieces of mass $a$ from the complement, and require
$$
 \mu(X)+\mu(Y)\le a,\qquad \nu(X)+\nu(Y)\le a+d .
$$
Convex interpolation gives the requisite upper bound $a+t_i d$. This version needs no relation between $w$ and the other readers. The positive-coefficient assumption in the bound can be dropped when the group includes $t=0$ readers and all its initial masses are equal. They perform no trims and choose least slope, so $h(A_i)\ge d$ at every such initial step.

## A bound independent of the amplitude

Let $r>0$ be the root mean square of $N h(C)$ over cells $C$. Assume $|N h(C)|\le L r$ throughout. Let $K$ satisfy $\mu(Y)\le K D$. It is enough, for example, that $\mu(Y_j)\le K v_i(Y_j)$ for each actual holder $i$ and its trimming. This bound is automatic under a uniform density lower bound $v_i\ge\mu/K$ on the stock. A different sufficient condition is $t_{m-1}\le1-1/K$. For every holder except the last, $v_i\ge\mu/K$ by convexity. The final buyer does no trimming. Her final award tied the preceding buyer's award at step $m-1$, so the preceding row also bounds the entire loss on that last piece by $t_{m-1}(h(P_j)-d)$. This gives the same aggregate bound even if the last reader and the cutter are mutually singular.

For
$$
 q\ge 8L^2 k\left(1+K\frac{1-g}{g}\right)                \tag{3}
$$
the certificate (2) holds. To see this, put $z_C=N h(C)/r$. The sum of positive $z_C$ equals the sum of absolute negative $z_C$, and each is at least $N/(2L)$ since $z_C^2\le L|z_C|$. The bottom $q$ cells have average at most $-1/(2L)$. If there are at least $q$ negative cells, use their average. If there are fewer, the $N-q$ largest nonnegative entries have average at least $1/(2L)$, and their total is the negative of the bottom sum. Hence $x\le-r/(2kL)$.

The range of the provisional scores is at most $2Lr/(kq)$ by the block assignment. Their mean is $-x/m\ge0$. Consequently
$$
 d-x\ge \frac{r}{2kL}-\frac{2Lr}{kq}\ge\frac{r}{4kL},
 \qquad D\le\frac{2Lr}{q},
$$
proving (2). With $L,K,1/g$ bounded, (3) needs only $O(k)$ cells per award. The $O(k^3)$ individual query bound includes all readings and holds for arbitrarily small $r$, with no search for its scale. One may instead try any smaller $q$ and inspect the actual certificate. The criterion is about the grid actually queried and makes no assumption that $L$ is stable on successive grids.

If all the active measures are identical then one of them can simply cut $k$ equal pieces, let the outsider choose first and assign the rest. This also succeeds when those measures merely agree on that new partition. The interest of the ordered version is the case of many distinct positive coefficients, even when their successive differences are arbitrarily small or zero. If some coefficient is tiny relative to the strongest one, or the observed trims are too costly in the cutter's measure, the argument supplies no general guarantee. It also does not bound the cost of repeatedly invoking this test at different populations.

[Finite checks](check_ray.py) exercise exact comparisons, repeated strengths, arbitrarily small rational deviations, the aggregate test, nonuniform densities inside cells and the cost of the trims. The analytic proof supplies the asymptotic statement.
