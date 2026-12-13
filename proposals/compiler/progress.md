# An arbitrary pivot suffices

**Result.** At every signed exchange choose the first eligible label in the fixed order. There is no need to compute the range of the scores at any label to choose the pivot. Offer the base and the two orders against each of the other eligible labels. The family still has $2b-1$ tables for $b$ eligible labels. This changes no physical query or tolerance. It works for dense and terminal exchanges, including a signed exchange funded during movable placement. The audit below also applies to the earlier minimum-range rule.

The main subtlety is that the pivot can have extreme readers whose edges were deleted by the base test. In a signed alternative those same edges can return. A bound just on the range in the base survivor graph would be insufficient. The following inequality charges each such reader to the actual base loss of its matching.

## Common comparison for both signs

Keep the [thresholds, eligible labels and physical candidate tables](../two-child/placement.md#3-one-numerical-selector). Here $G$ denotes the frozen connected matching-covered graph on $k$ rows, $a(M)$ the base weight, $W$ its optimum, $z$ the signed scores, $h$ any fixed eligible pivot and $g>0$ the lower bound on score range in the selected class. Let $M[j]$ be the holder of label $j$ in matching $M$. For partner $f\ne h$ set $Y_{fh}(M)=z_{M[f]}-z_{M[h]}$. The two tables have matching weights

$$
 a(M)+\sigma Y_{fh}(M)+c_\sigma+e_\sigma(M),\qquad
 \sigma=\pm1,\quad |e_\sigma(M)|\le\rho\le\Lambda.
$$

Use $R=g/[1600(k+1)]$, $\Lambda=R/[10^6(k+1)^4]$, and at a dense level $d=d_j$, $q_d=\lfloor d/1000\rfloor$. A table's numerical successor retains just the edges whose assignment loss is strictly less than $\Lambda$.

Every surviving edge extends to a matching of loss below $\Lambda$ whose other edges also survive. Every matching in the survivor has loss at most $k\Lambda$ by [summing nonnegative supported slacks](../../manuscript/sections/prelim.tex#L72-L105). Denote the base survivor by $G_0$. Whenever $N^\sigma$ is a matching of the sign-$\sigma$ survivor, every matching $M$ of the whole entrance satisfies

$$
 a(M)+\sigma Y_{fh}(M)
 \le W+\sigma Y_{fh}(N^\sigma)+k\Lambda+2\rho. \tag{1}
$$

Indeed $N^\sigma$ loses at most $k\Lambda$ on its own table, $a(N^\sigma)\le W$ and two perturbations cost at most $2\rho$. This is the same comparison used in the earlier wide-case proof. It holds even for a matching outside $G_0$.

## Dense exchanges

Suppose no candidate splits, lowers the [individual heavy rank](../../manuscript/sections/app2.tex#L305-L311) or removes $q_d$ edges at nonconstant heavy labels of the selected class. Here and below ranges at a label refer to its **entrance** readers unless a subgraph is specified. The proof uses a distinction between ranges. The execution always uses the same ordered family.

### At least one eligible label has range below $R$

There is a constant $c$ such that **every** matching $M$ of $G$ satisfies

$$
 |z_{M[h]}-c|\le W-a(M)+R+k\Lambda+2\rho. \tag{2}
$$

If $h$ itself has range below $R$, take any score there for $c$. Otherwise let $f$ be any eligible label of range below $R$. Since $h$ is nonconstant, fewer than $2q_d<d$ edges at $h$ are lost across the two orders for $f,h$. Choose a common surviving pivot reader $x$ and take $N^+,N^-$ through $xh$ in their respective successors. In (1) the $f$-holder of $M$ and that of $N^\sigma$ differ in score by at most $R$. The two inequalities give (2) with $c=z_x$. The algorithm never needs to find $f$ or $x$.

Split the scores at a largest consecutive gap of width at least $g/k$. Incoming classes are monochromatic. The selected class is connected by heavy incidences and joins of [whole incoming classes](../../manuscript/sections/app2.tex#L270-L288). No loss of individual heavy rank means every original heavy component remains connected and every originally heavy label is still heavy in $G_0$. Thus some heavy label $j$ still sees both colors there. Equation (2) on base matchings bounds the surviving range at $h$ by $2R+4k\Lambda+4\rho<g/k$, so $j\ne h$.

Choose a matching $P$ in $G_0$ through the less frequent color at $j$, and take the sign favoring this color. For any matching $M$ of $G$ through the opposing color at $j$, its signed loss is at least

$$
\begin{aligned}
 a(P)-a(M)+g/k-|z_{P[h]}-c|-|z_{M[h]}-c|-2\rho
 &\ge g/k-2R-4k\Lambda-6\rho\\
 &> k\Lambda.
\end{aligned}
$$

The first inequality uses (2) twice and $W-a(P)\le k\Lambda$. The term $W-a(M)$ cancels. Hence every opposing-color incidence at $j$ disappears, including at least $d/2$ of the base survivors. This contradicts the hypotheses.

A local example illustrates the need for the base loss in (2). Take four labels $f,h,j,l$, with $f$ read by rows 1 and 2 and all other labels read by all four rows. Let $z=(0,0,0,g)$ and $a(M)=-z_{M[h]}$. When $\Lambda<g$, the base survivor drops row 4 at $h$ and its remaining readers there all have score zero. Yet the minus table for $f,h$ is identically zero, so the lost edge returns. The returning matching has base loss $g$, exactly the amount needed in (2). The example concerns the local inequality only.

### All eligible labels have range at least $R$

No part of the [wide proof](../two-child/placement.md#wide-signed-exchanges-with-one-pivot) uses minimality of $h$. Here is an independent verification of its critical steps.

1. At least $4d$ distinct partners other than $h$ have every original incidence still present in $G_0$ and share a reader $r$. There were at least $100d$ original heavy neighbors of a common reader, and fewer than $q_d$ deletions at all these labels.
2. For one sign, the term $\mp z_{M[h]}$ is common to the whole family. In the intersection carrying a fixed [certificate](../../manuscript/sections/app5.tex#L185-L201) the oscillation of $Y_{j\ell}$ is at most $L_0=2k\Lambda+4\rho$ between any two indexed partners, by subtracting their tables. Every edge in this intersection belongs to a perfect matching in it. Indeed, any connected matching-covered spanning subgraph satisfies strict Hall for every proper nonempty subset of rows, since equality would force that subset to be a component. Deleting one prescribed row and label preserves Hall on the rest. This proves insertion even if the prescribed edge was absent from the subgraph.
3. For any three of the indexed partners sharing one reader in the intersection, their ranges there are at most $\Delta=2kL_0$. For each other reader at one of the three, [the omitted-neighbor cycle](../../manuscript/sections/app6.tex#L10-L26) avoids at least one of the remaining two labels. Apply the supported-slack bound on this cycle to the difference of the two columns. Each edge has slack at most $L_0$, giving distance at most $kL_0$ from the common reader's score.
4. Call a partner narrow if its own successor contains a connected matching-covered spanning subgraph retaining a strict majority of its original readers there with range at most $\Delta$. If one certificate survives at $s$ nonnarrow partners for this sign, their intersection loses fewer than $sq_d$ incidences at the offered heads. More than half retain at least $d-2q_d$ readers and a strict majority. For $s>4k/(d-2q_d)$, their total degree exceeds $2k$. A shared triple contradicts nonnarrowness. Thus if $d$ partners were nonnarrow, double counting would give some successor with at most $4k/[d(d-2q_d)]$ of the certificates. This is less than $K^{-1/2}$ at the fixed cutoff made sufficiently large.
5. Absent this decrease, at least three clean partners are narrow for both signs. For each such $j$ insert a common surviving pivot incidence into each narrow subgraph. Both matchings are in the appropriate sign successors. The insertion does not change membership of their $j$-holders in the corresponding narrow sets. Those sets overlap, so the difference between $Y_{jh}(N^+)$ and $Y_{jh}(N^-)$ is at most $2\Delta$. Apply (1) for $f=j$ on $G_0$ to bound the oscillation of $Y_{jh}$ there by $L_*=2\Delta+4k\Lambda+4\rho$. Subtract the bounds at two partners. The same three-neighbor argument at $r$ gives range at most $4kL_*<R$ at each of the three. The partners retained all their original readers, contradicting the original range.

This proves the dense claim for the arbitrary pivot. The strict Hall insertion for the common pivot incidence is needed only for the wide proof. A common incidence in the two individual successors need not itself belong to either narrow subgraph.

## Remaining cases and composition

**Terminal exchange.** With a connected $G_0$, a label seeing both colors gives matchings $P,Q$ through them. The differences $\delta_j=z_{P[j]}-z_{Q[j]}$ sum to zero, and some $|\delta_j|\ge g/k$. For any $h$ some $j\ne h$ satisfies $|\delta_j-\delta_h|\ge g/(2k)$. Reverse $P,Q$ if needed. For any entrance matching $M$ its losses in the two orders sum to at least $g/(2k)-2k\Lambda-4\rho>2k\Lambda$, by comparing with $P$ and $Q$ respectively. Thus no matching survives in both successors. Their certificate sets are disjoint. This includes two labels. With one label no nonzero signed range exists.

**Movable piece.** If the signed demand wins, use the proof above. If the movable demand wins, the [funding estimate](../two-child/movable.md#why-a-small-held-piece-is-always-funded) gives an actual protected reader with absolute normalized score above $g_0$. The common numerical base for the single-column family can be fictitious. No algorithmic step pays it. Apply the same shared count, requiring every protected incidence in each narrow subgraph. This requirement survives intersections because each such incidence is the reader's only heavy edge and a loss lowers rank. A narrow head has a nonpendant among its strict majority and contains every pendant, so all its original scores have magnitude at most $u=e_{\rm in}+\Delta$. Its surviving matchings have common-base loss at most $k\Lambda+2u+2\rho$ by direct comparison with a common-base optimum. At the extreme head, both successors retain the protected reader and at least one common nonpendant since $2q_d<d/2$. Compare a favorable holder in the narrow-head successor against an opposing holder in the extreme-head successor, choosing the direction according to the sign of the extreme. The difference at the latter head gives a loss at least $g_0-e_{\rm in}-k\Lambda-2u-4\rho>k\Lambda$. This proves the required contradiction without inserting an edge in this case.

**Public charges.** A nonconstant incoming score excludes an incoming-private label, including when incoming classes were joined for substitution. All counted signed incidences are therefore public in the sense needed by the [first-exposure bound](../../manuscript/sections/app2.tex#L290-L304). This is also true of wrong-bit edges of neutral placement, since the intended front holder has the opposite bit. The movable family arises only at genuine dense entrances. For the signed family the very existence of a positive discrepancy requires distinct incoming and modeled readings. An unselected class keeps its own representative and cannot generate such a signal. An angle diagnostic uses the selected class of its reference, or the terminal class.

**Which graph is counted.** A score-maximizing candidate need not be the one whose existence the proof supplied. Every dense alternative just proved gives either a split or a lower bound on the [score itself](../two-child/schedule.md#counting-retained-payments) of order $w_j$. At the terminal depth the factor-two certificate decrease gives $1/L\ge w_{H+1}$. Consequently the score maximizer suffices. The separate terms involving the number of edges are only needed for the other payment kinds, so they need not enter an optimization. A failed physical payment earns no graph credit.

**Schedule.** A retained path can contain an earlier first sibling only if that sibling continued with fewer than $K$ removals. There are at most $H$ live ancestors. An intervening division ends its layout. Each predecessor entrance used to certify a public label appears on the expanded path, including for second children. Edges on that path can only disappear. At fixed level the incoming-public losses thus sum to $O(Kd_{j-1})$ even when the associated class changes. Since $d_{j-1}/d_j\le 2D$, their weighted contribution is $O(Kw_j)$ there. Rank contributes at most $2Kw_j$. A large first result that stops a layout is counted as a leaf at the **parent** level and uses the extra edge-count term. Do not expand that result as one child of half the weight. Certificate logs can pass through intervening non-covered division graphs via [the injection](../../manuscript/sections/app5.tex#L194-L200). This yields the stated $O(K)$ sum of genuine weights conditional on the retained local payments, public readings and division charges.

## Implementation and accounting

- Choose a neutral pair's separated threshold **before** the block-splitting assignment of fronts. The bit vector is needed at that step. Defer the threshold-adjusted posting, matching recomputation and physical reorientation until the calibrated exit. The saved layout must include the arms as well as the old matching. This clarifies the [placement instructions](../two-child/placement.md#1-neutral-pairs-with-no-fees).
- Preserve the same actual base, both orders and every physical payment test. Use the first eligible label under the standing tie order in dense, terminal and signed-movable calls. There is no longer a score-range minimization. No extra cut or reading is needed, including for rejected numerical tables.
- Under the [current ledger](../two-child/change.json), the specific minimization in `A.pivot` can be removed from all its uses if enumeration of the fixed signed family is counted within `A.best`. Keep `P.flat`, `P.cycle`, `P.sharedcount`, `P.insert`, `P.signs` and `P.head`. Equation (2) uses the same two inequalities (1) as the wide proof, now evaluated on the full entrance. A conservative count charges its use against returning pivot outliers separately or keeps a separate rule for generating the signed family. Under either one-point adjustment there is no net saving. Trying both orders is still essential to the argument. The previous terminal search for opposed holders has disappeared.
