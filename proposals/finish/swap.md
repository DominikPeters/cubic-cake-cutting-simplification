# Exact settlement by exchanging two small pieces

Take a provisional division. Two labels can each give up a small piece. Suppose the first group values the first piece more, relative to the second group's exchange rate. We use part of this difference to raise the first group's awards, measure what is left, and then set the second group's prices. **Both groups may be large**. The two pieces can be arbitrarily small. There is no subsequent division or exact consensus cut in two measures.

The application to two repeated types needs only a measured disagreement on two subpieces. The assignment version permits different rankings in the original table and full valuation rank. This is a sufficient condition for an exact finish. It needs actual agreement on specified cuts and a comparison of scales. The last section gives a limitation.

## 1. Physical input and prices

There are $m$ readers in group $A$ and $r$ in $B$, with $m+r=k$ and both groups nonempty. Start with complete provisional awards $H_j$, indexed by the current holders. This note uses all comparisons. One can independently test any result on the actual open graph with its old protection certificates. If old holdings are present, both exchange pieces must be movable and the old labels must stay intact.

Choose $p$ in $B$ and $q$ in $A$. Inside their respective awards find recorded pieces $P\subseteq H_p$ and $Q\subseteq H_q$. Measure values throughout in each reader's own units, normalized separately as follows.
$$
\begin{array}{c|cc}
 & P & Q\\\hline
 A & 1 & z\\
 B & 1 & 1
\end{array}
\qquad 0\le z<1,\qquad \gamma=1-z .
$$
For two repeated types this asks for equal $B$ values and distinct $A$ values. We may take prefixes of a common positive $B$ value in two awards and orient the more expensive one as $P$. When using new labels from empty holdings the group assignments can be chosen after the measurements.

Let $h_{ij}=v_i(H_j)$ in these units. Assume a small total shortfall for the original matching,
$$
 \sum_i\left(\max_j h_{ij}-h_{ii}\right)
   \ \le\ \epsilon,\qquad
 \epsilon=\gamma^2/(10^4 k^3).
 \tag{1}
$$
A tiny piece therefore suffices if the table is correspondingly close to an exact solution. Agreement inside the two pieces is specified below.

Independently rematch the old table within each group, maximizing the sum of the normalized entries on its own labels. Use [nonnegative additive supporting prices](../../manuscript/sections/app5.tex#L49-L52) $u_j$ on $A$, $v_j$ on $B$, of minimum zero in their respective groups. Each price is at most $\epsilon$. Indeed the gap from the sum of row maxima to each optimum is at most $\epsilon$ by (1), which also bounds the largest path weight needed to support that optimum. Every buyer now has raw shortfall at most $2\epsilon$ against any label including the other group, by comparing with her original label and dropping the prices. Write $U=\sum_{j\in A}u_j$, $V=\sum_{j\in B}v_j$.

## 2. A first allocation and a measured second target

Define
$$
 \lambda=(1+z)/2,\qquad s=\frac{\gamma}{r+m\lambda},
 \qquad t=\lambda s.
$$
The choice has two useful identities
$$
 z+mt+rs=1,\qquad s-t=t-zs=\gamma s/2\ge\gamma^2/(2k).
 \tag{2}
$$
Remove $P,Q$ from their original labels. The additions below refer to **labels**, including after the two internal rematchings.

* Give each $A$ label $j$ a piece $P_j$ of $P$ of share $t+u_j+z\mathbf1_{j=q}$. Give the entire remainder $P_p$ to $p$. Require these shares exactly in all $A$ readers and to error $\epsilon$ in all $B$ readers. For the moment assume all $B$ readers give $P_p$ the same value $x$. Then $|x-(rs-U)|\le\epsilon$.
* Only now set $s'=(x-V)/r$. Give each $B$ label $j\ne p$ a piece $Q_j$ of $Q$ of share $s'+v_j$. Give $p$ the remainder $Q_p$. Require these shares exactly in all $B$ readers. For each $A$ reader the value of $Q_j$ should be at most $z(s'+v_j+\epsilon)$ for $j\ne p$.

These are feasible requests. We have $s\ge\gamma/k$, $t\ge s/2$ and
$$
 |s'-s|\le(k+1)\epsilon/r\le(k+1)\epsilon .
$$
Thus $rs-U>0$ and $s'>0$. The sum requested from $Q$ other than at $p$ is $x-s'-v_p<1$. All the nominal fractions are nonnegative, including when $z=0$. The formulas also apply to either group of size one.

### Why this exhausts the cake exactly

In every $A$ reader the net increment to an $A$ label is exactly $t+u_j$. In every $B$ reader the net increment at a $B$ label is exactly $s'+v_j$. At the exceptional label $p$ the equality follows from
$$
 -1+x+1-\sum_{j\in B\setminus\{p\}}(s'+v_j)
 =x-(r-1)s'-V+v_p=s'+v_p.
$$
Thus every internal comparison is satisfied by the two supported assignments. The algorithm never needed an exact joint split of $P$ in both units.

A $B$ reader sees the increment on each $A$ label at most $t+2\epsilon$, including $q$, which gave up a whole $B$ unit and recovered at most an extra $z$. An $A$ reader sees the increment on each $B$ label other than $p$ at most $z(s'+2\epsilon)$. At $p$ the increment in $A$ units is at most
$$
 -1+(rs-U)+z=-mt-U\le0 .
$$
Using the raw shortfall bound and (2), both directions of crossing have advantage at least
$$
 \gamma^2/(2k)-(k+5)\epsilon >\gamma^2/(4k)
$$
in their respective units. Ties inside groups are allowed.

The identity for $p$ is why the second target is chosen after the first cut. Computing it solely from the intended shares would leave an arbitrarily small but potentially fatal envy inside the second group.

## 3. Realization and verification

The simplest sufficient hypothesis is that on $P$ and $Q$ the normalized restrictions within each group agree, allowing zero value on $Q$ in $A$. No assumptions are made about the restrictions on the other parts of the awards. Use [private blocks with an exact last cut](sliver.md) on $P$ with a representative of $A$ exact and one representative of $B$ approximate. Reverse the roles on $Q$, omitting a null observer. The final fractional cells of the block procedure can be cut exactly for the designated row since only their aggregate mass matters to the other row. There are $O(k)$ prescribed moments, constantly many active rows and $O(k)$ public endpoints, for $O(k^2)$ individual queries at any fixed inverse-polynomial lower bound on $\gamma$. The precision concerns the relative price gap, independently of the absolute packet values.

Alternatively the two representatives alone can use direct rounding to inverse-polynomial tolerance, cutting the last fractional cells exactly for the specified row. Publication of all endpoints then costs $O(k^2\log k)$, still below cubic. All methods use ordered recorded pieces, measured seams and the value of a legal mark, including marks inside zero-value stretches.

For arbitrary populations choose two representatives and **verify** the actual values of all awards in all readers at the end. The protocol can accept any perfect matching of favorites found. A sufficient structural hypothesis on pieces establishes existence on a class. Observing the total of a piece alone would not establish agreement on the parts. The cost stated above is for one trial with given representatives, including a failure. Known numerical tests, price choices and exchanges of whole recorded pieces require no new queries.

## 4. A class that the whole original grid cannot finish

Take $m,r\ge2$. Have $A$ cut $k$ consecutive awards of value $1/k$ each. Except for two awards all have $B$ value $1/k$. One has $1/k+\delta$ and the other $1/k-\delta$. Let $p$ be the high one and $q$ the low one. Take $\rho$ arbitrarily small with $0<\rho<1/(4k)$ and choose
$$
 0<\delta\le \rho/(10^6 k^4).
$$
Inside the awards $p,q$ put prefixes of $B$ mass $\rho$, with $A$ masses $\rho$ and $\rho/2$ respectively. These can be realized with $A$ uniform, $B$ densities 1 and 2 on the prefixes, and positive constant densities on each remaining part to give the specified totals. Thus $z=1/2$. Reading the $B$ prefixes of value $\rho$ finds them. Use $\rho'=10^6 k^4\delta\le\rho$ from the observed awards themselves if the scale is unknown. Both shorter prefixes stay inside the specified regions, the ratio is unchanged and the calculation below applies with $\rho'$ as well. The total shortfall in the normalized $B$ units with the high label in $B$ is at most $k\delta/\rho\le\epsilon$. The construction applies at every such scale.

Whole initial awards cannot give an exact matching. Two $B$ buyers require the same unique favorite. Even the [trim method](free.md#a-scale-free-alternative-when-more-cuts-are-allowed) using those $k$ awards has its lowest winning $B$ value tied with a rival and positive trims to redistribute. The two small pieces suffice to resolve the conflict on this family.

Conversely, on uniformly proportional interiors a pair of equal-$B$ probes can give a relative price difference as small as the original discrepancy, or none if both came from equal labels. A very small measured ratio difference can fail (1) or require precision beyond a fixed inverse power. The method supplies no general guarantee of finding useful pieces. Even when it applies, arbitrary old holdings can prevent an acceptable matching within the proposed groups. These restrictions keep the general fallback in place.
