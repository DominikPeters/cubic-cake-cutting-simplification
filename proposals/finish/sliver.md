# Paying a cluster exactly while outsiders value the payment cake arbitrarily

**Result.** A cluster may disagree about all the measured awards and still settle its comparisons using a common payment piece. A single outsider can value that piece arbitrarily. Giving the outsider the largest payment in the cluster's units and then exchanging actual pieces suffices for exact completion. There is no lower bound on any strict gap. With two or any fixed number of outsiders, inverse-polynomial margins suffice by rounding their payments approximately while paying one designated cluster reader exactly.

These are deterministic tests with sufficient conditions. They never infer agreement inside a cell from agreement on its measured total. The final assignments are verified from actual evaluations. In both cases the extra cost beyond the supplied table is $O(k^2)$ individual Robertson–Webb queries. The examples below can have full valuation rank.

## The input and a numerical test

Let $C$ be the cluster and $D$ the nonempty set of outsiders, $k=|C|+|D|$, $C\ne\varnothing$. Let the remaining unallocated cake consist of recorded whole awards $B_j$ and a recorded payment piece $Y$. Fix a reader in $C$ whose value on $Y$ is positive and write $\mu$ for this reader's normalized measure on $Y$. A sufficient hypothesis for the proofs is that every reader of $C$ values subsets of $Y$ according to $\mu$ times her own total $v_i(Y)>0$. This is **only a sufficient hypothesis**. In particular we need no promise about the density on any interval.

There may already be fixed holdings on labels with a given matching. Index labels by those buyers. Write $A_{ij}$ for the old value to $i$ at label $j$ and include every open comparison, retaining any permanent witnesses from previously closed edges. For a chosen assignment of the whole awards write $H_{ij}=A_{ij}+v_i(B_j)$. Choose nonnegative cash shares $x_j$ summing to one. The following inequalities suffice in the case of one outsider $o$.

1. Every cluster reader is supported at the assigned label on the open graph,
$$
 H_{ii}+v_i(Y)x_i \ge H_{ij}+v_i(Y)x_j.
$$
2. The outsider has $x_o\ge x_j$ for every label, and $H_{oo}\ge H_{oj}$ on every open comparison.

These are numerical tests. One may search over all assignments, feasible matchings and shares without new queries. The graph requirement concerns the actual winners. It does not require a cluster buyer to see all original labels.

### One outsider, no margin assumption

Cut $Y$ by $\mu$ into the prescribed amounts. Read the outsider's actual values. Whenever the outsider strictly prefers some rival's cash piece $P_j$ to her own $P_o$, do the following.

* Take a prefix of $P_o$ of $\mu$-mass $x_j$ and give it to $j$.
* Give the outsider the entire former $P_j$ and the remainder of $P_o$.

All $\mu$-masses stay unchanged. The outsider's value strictly increases. The rival now holds a subset of the outsider's former cash and hence cannot be envied by her again. There are at most $k-1$ exchanges. At termination the outsider weakly prefers her own cash to every rival's. The two numerical conditions prove exact envy-freeness on top of the fixed holdings. Every point of the cake has been assigned.

Always use the recorded order on a union, skipping a cut for zero demand and taking the entire piece at full demand. A cut at a previously measured seam can use it directly. All permitted marks on a plateau have the required value, which is the only property needed here. Publish each new endpoint in all rows, so the $O(k)$ new marks cost $O(k^2)$ including final verification. The proof permits the outsider to be null on $Y$.

## How a measured grid supplies the conditions

Here is a useful case where no optimization over $x$ is necessary. Assume the old matching is already exactly envy-free on the open graph, including empty holdings. Use one whole award for each outsider. Every cluster reader must value **each** cluster award at least as highly as each outsider award. An outsider must like her assigned award at least as well as every other award. For multiple outsiders we will require a strict margin in that last condition.

Normalize each cluster row on $Y$. Assign the cluster awards optimally among all cluster buyers with additive prices $p_j$ supporting the assignment. Use the [finite assignment lemma](../../manuscript/sections/app5.tex#L49-L52) and translate the minimum price to zero. Take the maximum cluster price $p_*$ at every outsider label. A cluster buyer already beats a cluster award of price $p_*$, and that award is weakly preferred raw to every outsider award. **The same maximum-price award is a witness for every cluster buyer**, including a cutter who sees all raw awards as equal. This comparison uses the complete table of extra awards alone. The old comparisons are separate and may be restricted.

The winner of a minimum-price award can compare with an award of price $p_*$. Thus $p_*$ is at most the largest within-row spread on cluster awards in $Y$ units. If the resulting prices sum to at most one, add the same constant to every price to spend exactly one unit of $Y$. The conditions above follow. In particular a spread of at most $1/k$ suffices. These arguments also apply whenever the numerical tests hold directly at imperfect old holdings.

### One isolated direction and a tight cluster

For concreteness take any measured split into a grid piece $G$ and a payment piece $Y$ with $v_i(G)\le2v_i(Y)$ in the cluster. Cut $G$ into $kq$ cells equal in one cluster reader and measure every cell in every reader. Use [the normalized deviations](../parallel/exact.md#exact-allocation-from-separated-directions-on-a-measured-grid) on $G$, with positive grid totals and
$$
 v_i(G_t)=\frac{v_i(G)}{kq}(1+r_i z_{it}).
$$
The active $z_i$ have mean zero and mean square one. Assume their magnitudes are at most $L\ge1$. Thus $r_i\le L$, since the average of $z_i(1+r_i z_i)$ is $r_i$. Suppose $o$ is active, there is a unit root-mean-square centered direction $z$ bounded by $L$ with correlation to $z_o$ at most $1-g$, $0<g\le1$, and
$$
 \|z_i-z\|_\infty\le h=g/(128L)\quad(i\in C\text{ active}).
$$
No strength requirement is placed on $r_o$ or on the nonzero cluster amplitudes.

For $q\ge128L^2/g$ let all cluster recipients have direction $w_j=z$, including inactive recipients. Give $o$ direction $w_o=z_o$. Use rates
$$
 F_{tj}=\frac1k\left(1+\frac{w_{jt}-\bar w_t}{2L}\right)
$$
where $\bar w$ is the mean over recipients. Cell totals are one and recipient totals are $q$. Apply the [two-dimensional rounding argument](cost.md#2-cross-group-comparisons-on-an-arbitrary-low-dimensional-grid) for the two exact directions $z,z_o$. Each recipient score in either direction changes by at most $6L$. Along $z$, every cluster award led the outsider's award fractionally by at least $qg/(2L)$, with the opposite comparison along $z_o$. Thus the actual signed leads of active rows are at least
$$
 qg/(2L)-12L-2qh>0.
$$
Inactive readers see equal counts. As the cluster columns had identical targets, every cluster award spread in a cluster row in $Y$ units is at most
$$
 \frac{2L(12L+2qh)}{kq}<1/k.
$$
Hence the test succeeds whenever the normalized payment measures agree in the cluster. The initial grid costs $O(k^2q)$, quadratic for fixed $L,g$. An exhaustive search using the original values also finds a qualifying assignment without computing any directions. The roles of $G,Y$ and the cutter here are inputs or choices made before the trial. A failed trial earns no free charge.

### A full-rank example

Take $k\ge4$, $Y$ the first half, and $G$ the other half in $k$ equal cells indexed $0,\ldots,k-1$. The cluster cutter is uniform. Other cluster readers see money by length and value cell $j$ at $(1+\theta z_j)/(2k)$, with strictly increasing $z_j$ in $[-1,1]$ of mean zero and $0<\theta<1/4$. The outsider sees the reverse sign and can have arbitrary positive density of total mass $1/2$ on $Y$. Give cell zero to the outsider. The spread test applies with $q=1$. Distinct scores prevent two noncutter cluster readers from both receiving their favorite whole cells, yet the payments settle the problem exactly. Give the noncutter cluster readers independent zero-integral perturbations on disjoint small intervals within grid cells. A nonconstant outsider density on $Y$ and these perturbations force full rank by inspection on their respective intervals. They can be chosen small enough for all densities to be positive.

## Several outsiders with an inverse-polynomial cushion

Let $d=|D|$. Keep the cluster share inequalities of the input test. For every outsider $i$ require
$$
 H_{ii}+x_i v_i(Y)\ge H_{ij}+x_jv_i(Y)+2\epsilon v_i(Y)
$$
on open comparisons with $j\ne i$, for fixed inverse-polynomial $\epsilon>0$. There is no maximum-share requirement in this version. In the maximum-price construction it is enough for each outsider to prefer her raw award by this margin. In particular **two independent outsider measures** on $Y$ are allowed.

Round the constant shares $x_j$ as in [private blocks](../../manuscript/sections/app5.tex#L315-L333), using the mass moments of every color in $\mu$ and all nonnull normalized outsider rows. The following small change makes **all** the $\mu$ moments exact. At the final vertex there are at most $D_0\le k(d+1)$ fractional cells. Their combined active mass is at most $D_0(d+1)(3/4)^{a\ell}$. Instead of an arbitrary last rounding, realize each such cell's fractional amounts exactly in $\mu$ by consecutive marks. If the cell is $\mu$-null give it to any allowed color. The number of marks is at most $D_0$ by the bound on positive incidences minus the number of fractional cells. All earlier vertex and surrogate steps preserve the fractional targets exactly. Every outsider error is at most the same total active mass, and the cluster cutter has no error. Taking this bound at most $\epsilon$ gives exact final comparisons for all readers.

For $d+1=O(k^\alpha)$ with fixed $0\le\alpha<1$, take $\ell=\max(1,\lfloor(1-\alpha)\log_2(k)/2\rfloor)$ and sufficiently large constant $a$. The cost including publication is $O_\alpha(k^2(d+1))$, quadratic for fixed $d$. In either construction accept only after checking the actual comparisons in **every** reader. This works even if some undisclosed payment measures differ, provided the measured outcomes still pass. A successful trial exhausts the whole cake and incurs no child or later validation cost.

## A limitation for two prescribed equal payments

The scale-free exchange has a genuine one-reader feature. Suppose two payment pieces $P,Q$ must have **the same prescribed positive $\mu$-mass**. Even for uniform $\mu$, there is no fixed query bound, independent of $\eta>0$, that guarantees $|\nu(P)-\nu(Q)|\le\eta$ for arbitrary common outsider measure $\nu$. This includes two outsiders with identical cash tastes and equal cash targets who must not envy one another beyond a slack $\eta$ supplied by their fixed awards. The obstruction fixes the cash quantities. It does not rule out assigning the awards or amounts differently.

Here is a transcript proof allowing arbitrary disjoint measurable answers. Write $F$ for the cumulative of $\nu$ on $[0,1]$. A fixed query bound exposes at most $m$ additional endpoints. Give the solver the stronger access of inserting a point with either coordinate of $(x,F(x))$ specified and both returned. A cut from an unknown starting point needs at most two such insertions. Both outsider rows use the very same $F$.

Let $a$ denote the prescribed common mass. Throughout this argument the absolute integral of $f$ means $\int |f|\,dx$. After $s$ new points maintain adjacent slopes in $[2^{-s},2^s]$. Also consider all integer combinations of the points other than $(0,0)$, including $(1,1)$, with coefficients of magnitude at most $C_s=2^{m+1-s}$. A point with coefficient $c$ represents the function $c\mathbf1_{[0,x]}$. Its two coordinates are the integrals of this function against length and $\nu$. Require the vector sum to have sup norm at least $h_s>0$ whenever the corresponding step function has absolute integral against length at least $a_s=(s+1)a/(m+2)$. The constant $h_s$ depends only on $s,m,a$. Initially take $h_0=1$.

When a new coordinate is requested let $b$ be its distance to the nearer adjacent endpoint in that coordinate. Start at linear interpolation. If $b\le b_0$ for
$$
 b_0=\min\{h_s/(2^{s+2}C_s), (a_{s+1}-a_s)/(2^s C_s)\},
$$
stay there. Replacing the new point by its neighbor in any tested combination changes the absolute integral by at most $2^s C_s b_0$ and the vector sum by at most $h_s/4$. An eligible combination therefore merges to an eligible old one, since the merged coefficients obey the old bound.

If $b>b_0$, the unspecified coordinate can move by $\pm 2^{-s-1}b_0$ around linear interpolation while the enlarged slope bounds hold, also when the given coordinate is $F(x)$. For every combination with a nonzero new coefficient, the values making its unspecified sum smaller than $h_{s+1}$ in absolute value exclude an interval of length at most $2h_{s+1}$. There are at most $(2C_s+1)^{m+1}$ such combinations. Choose $h_{s+1}$ smaller than $h_s/2$ and $2^{-s-2}b_0/(2C_s+1)^{m+1}$. A valid answer remains. Combinations ignoring the new point retain the old bound. Repeated endpoints require no insertion.

At termination in each open transcript cell let $c$ be any value attained on positive length by $\mathbf1_P-\mathbf1_Q$. Write $\Delta x,\Delta F$ for the cell's length and mass. Every such selection satisfies $|\sum c\Delta F|\le\eta$, since one can concentrate the mass within each cell arbitrarily closely on its selected subset while keeping strictly positive densities and all answers unchanged. A cell with two possible values therefore has $\Delta F\le2\eta$, so the total length of those cells is at most $M=2^{m+1}(m+1)\eta$. The selected step function satisfies $|\sum c\Delta x|\le2M$ and has absolute integral at least $2a-M$. Its endpoint coefficients have magnitude at most two. For $\eta$ sufficiently small in terms of $m,a$ the absolute integral exceeds $a_s$ and both sums have magnitude less than $h_s$, a contradiction.

[Finite checks](check_sliver.py) test the cash witness, exchanges on arbitrary observed interval values, exact final cuts in one row, and the numerics of the transcript argument. These are local results. The failure of the cash test on an arbitrary cake still needs a fallback.
