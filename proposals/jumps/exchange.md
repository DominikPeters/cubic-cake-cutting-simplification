# Choose a pivot where the base still disagrees

[Schedule](README.md) · [Previous exchange argument](../compiler/progress.md) · [Marked count](../certificates/README.md)

A dense signed exchange used to guarantee a batch of order $d$ deleted edges, where $d$ is the heavy degree threshold. If the threshold is very small compared with the cost of a launch, this guarantee need not pay for that launch. We can replace the batch by a **constant sum of lost fractions**. The proof works even if the losses at one label cost much more than those at another.

The new choice uses the actual base graph after the support test. It removes the distinction between a narrow and a wide entrance in the signed proof. All terms below refer to this one family of alternatives on the frozen graph.

## Setup and claim

Use the [physical signed scores](../direct-support/funding.md#use-the-physical-scores) $z_i$ on a selected class, with range at least $g>0$. They are constant on each incoming class. A heavy label has degree at least $d$ in the entrance $G$. Let $D$ be the heavy labels of the selected class. There are at least $100d$ such labels and the class is connected by their incidences and joins within incoming classes. Take $K/2<k\le K$ and $d\ge K/\operatorname{polylog} K$. For a subgraph $B$ write

$$
 f_D(B)=\sum_{\ell\in D}
       \frac{\deg_G(\ell)-\deg_B(\ell)}{\deg_G(\ell)} .
$$

Use the [base and perturbed weights](../two-child/placement.md#3-one-numerical-selector). For a perfect matching $M$ denote the base weight by $a(M)$ and the holder of $\ell$ by $M[\ell]$. Fix a pivot $h$. For each $j\in D\setminus\{h\}$ the two alternatives have weights

$$
 a(M)\pm Y_j(M)+c_j^\pm+e_j^\pm(M),\qquad
 Y_j(M)=z_{M[j]}-z_{M[h]},\qquad |e_j^\pm(M)|\le\rho .
$$

On every continuing graph all its matchings are within $k\Lambda$ of optimum on the corresponding table. Use $\rho\le\Lambda\le g/(1600\cdot 10^6(k+1)^5)$ as in the [exchange proof](../compiler/progress.md#common-comparison-for-both-signs). The [raw slack rule](../direct-support/support.md#why-it-works) suffices.

**Pivot rule.** Form the base successor $G_0$ first. Choose $h$ with maximum range of $z$ on its **surviving** readers among labels in $D$, breaking ties by fixed order. A split of the base already suffices. A menu containing all ordered pairs also works.

**Claim.** Some candidate, including the base, has one of the following properties.

1. It triggers division.
2. Its $f_D$ is at least $1/16$.
3. It retains at most a $K^{-1/2}$ fraction of the current marked certificate weight at this level.

The bound is for an available candidate. As usual choose a split first and otherwise minimize the full count. A failed payment supplies the ordinary measured exit. The procedure needs no computation of $f_D$ and no search over the subgraphs used below.

## Proof

Suppose all three conclusions fail. In the base, the [retained forest argument](../certificates/README.md#a-retained-forest-connects-the-old-heavy-edges) supplies heavy paths joining the endpoints of every old heavy incidence. Along these paths and the monochromatic class joins, cross a largest gap of the scores on the class. Consequently

$$
 \operatorname{range}_{G_0}(h)\ge g/k. \tag{1}
$$

The remaining argument uses only this fact about $h$. In particular it does not need a single partner with all its old readers still present.

### Most partners are narrow in both orders

Set $L_0=2k\Lambda+4\rho$ and $\Delta=2kL_0$. A partner is narrow for one sign if the successor for that sign contains a connected matching-covered spanning subgraph retaining a strict majority of the partner's entrance readers with range at most $\Delta$ there.

Recall two facts from the [one-column argument](../two-child/placement.md#a-shared-count-for-varying-one-column). A connected matching-covered spanning graph stays so on insertion of any edge, by contraction of a perfect matching. In particular one can prescribe an edge and complete it using only edges of that graph. Also, if a reader sees three labels and the holder-score differences between each pair of these labels have oscillation at most $B$ across matchings of such a graph, each of the three has range at most $2kB$. This follows by bounding the alternating sum around a cycle through the common reader and any other reader while avoiding one of the two other labels.

Fix a sign. If a certificate survives at $s$ nonnarrow partners, intersect those $s$ successors. The intersection contains its connected matching-covered spanning subgraph. Subtracting any two tables shows that the corresponding holder-score difference has oscillation at most $L_0$ on the intersection. **Add fractions with the original denominators.** By the union bound the intersection loses total fraction less than $s/16$ across the indexed heads. Thus more than half retain at least $3/4$ of their original readers. If $s>8k/d$, their degree sum exceeds $2k$. A shared triple would make one of these partners narrow in the intersection itself.

Each certificate can therefore be retained at most $8k/d$ times on nonnarrow partners. Charge each surviving pair of marked and unmarked edge sets at its entrance weight, which bounds its successor weight. With at least $d$ nonnarrow partners of that sign, one order would retain at most $8k/d^2<K^{-1/2}$ of the weight for sufficiently large $K$. This contradicts the hypothesis. There are fewer than $d$ exceptional partners for each sign.

### The pivot would have to be narrow in the base

Fix any partner $j$ narrow for both signs. Some pivot edge survives in both successors since each loses less than $1/16$ of its original incidences at $h$. Prescribe that edge in each of the two narrow subgraphs by insertion. The resulting matchings $N^+,N^-$ stay in their respective successors and their holders at $j$ still come from the two narrow sets. Those sets overlap by strict majority. Hence

$$
 |Y_j(N^+)-Y_j(N^-)|\le 2\Delta.
$$

Compare any base-surviving matching $M$ with $N^+$ on the plus table and $N^-$ on the minus table. The latter matchings can beat $M$ on the base by at most $k\Lambda$. Therefore

$$
 Y_j(N^-)-2k\Lambda-2\rho
 \ \le\ Y_j(M)\ \le\
 Y_j(N^+)+2k\Lambda+2\rho .
$$

Write $B_*=2\Delta+4k\Lambda+4\rho$. For every doubly narrow partner, $Y_j$ has oscillation at most $B_*$ on $G_0$. There are at least $100d-1-2d$ such partners. Each still has more than $15d/16$ readers there, so three of them share a reader since $d^2\gg k$. Subtract their $Y_j$ bounds and use the same cycle fact with $B=2B_*$. For any one of the three, say $j$, its range in $G_0$ is at most $4kB_*$. Since every pivot incidence there extends to a matching, the identity $z_{M[h]}=z_{M[j]}-Y_j(M)$ gives

$$
 \operatorname{range}_{G_0}(h)\le (4k+1)B_*<g/k .
$$

This contradicts (1). The proof needs neither a bound on the pivot's original range nor control over its readers missing from the base.

## Which hypotheses matter?

* The **selected class** supplies a large set of partners even when the score gap occurs on only one of its labels. A terminal call with a discrepancy in a small group need not have (1) at a heavy label. The [small groups example](../flat/satellite.md) is still a real obstruction to that claim.
* The **three shared partners** need no prescribed common reader and can be found after the base deletions. A bound on the sum of lost fractions allows many distinct high-degree labels each to lose one edge. The earlier argument requiring untouched partners would not justify this replacement.
* For the **movable piece** the same fraction argument works with the one-column weights, requiring the narrow subgraph to contain every protected incidence. These edges survive by the forest test. The intersection and triple estimates are unchanged. The [extreme-head comparison](../compiler/progress.md#remaining-cases-and-composition) only needs a protected edge, a majority containing a nonpendant, and a nonpendant common to two successors at the extreme head. The last condition follows from at most half pendants and less than $1/16$ loss in each successor.
