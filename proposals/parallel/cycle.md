# One assignment of whole offers and a gap on every crossing cycle

**Result.** All $2p$ whole offers can be assigned at once, with no designated first offer, family-by-family assignments, selection of winners, unchosen pieces, or redistribution. Each buyer gets two slots, one favoring each sign. Solve the assignment with a common penalty for using a slot for the other sign. The variation of the **dual slot values** as this penalty changes supplies the partition and a quantitative lower bound on every crossing comparison. The bound survives arbitrary common column-price changes when summed along alternating cycles.

This works at the [ordinary compiler restart](../compiler/common.md#offer-attempt), including a price bound obtained by centering on a median. It also works for the [high-rank offer construction](../directed/assignment.md#two-whole-offers-per-buyer) with unknown preferences outside the tested readers. At high rank a further physical payment is still needed. One cannot infer that an arbitrary final allocator respects the gap. This note identifies an exact scope for that inference and gives a counterexample to prescribing the bundle types.

## A two-slot lemma

Use arbitrary fixed positive units for the $p$ buyers. Let $v_{ig}$ be their measured values for the $p$ plus and $p$ minus goods. Every item is available to every buyer. Suppose there are $r$ buyers on each of two disjoint lists $H,L$ such that, for all plus goods $a$, minus goods $b$, $i\in H$, $j\in L$,
$$
 (v_{ia}-v_{ib})-(v_{ja}-v_{jb})>2g>0.                         \tag{1}
$$
Only a difference between the two buyers is needed. They can rank the two goods in the same order.

Each buyer $i$ has one plus slot and one minus slot. Assign every item to one slot by maximizing
$$
 \sum_{i,s} \left(v_{i,G(i,s)}-\lambda\,\mathbf 1_{\operatorname{sign}(G(i,s))\ne s}\right).
$$
For $\lambda>0$ any mixed pair must be placed in its own signs' slots. The total penalty is $\lambda$ times the number of buyers receiving a same-sign pair, called a pure pair.

On $[g/2,g]$ this maximum is the upper envelope of lines with at most $p+1$ slopes. Divide this interval into $p+1$ equal consecutive intervals. At least one contains no breakpoint in its interior. Use the first $[\lambda_0,\lambda_1]$ on which twice the midpoint optimum equals the sum of the endpoint optima. For a maximizing assignment $G$ at the midpoint its two endpoint shortfalls sum to zero by affinity, so $G$ is optimal at both endpoints. Write $D=\lambda_1-\lambda_0=g/(2(p+1))$. These choices use $O(p)$ ordinary finite assignment solves, with no additional queries or limiting convention.

At least one entire list receives only pure pairs of its favored sign. Otherwise a buyer in $H$ has a minus good and one in $L$ has a plus. Swapping those two items at fixed slots gains more than $2g$ in value, and loses at most $2\lambda$. The numbers of pure plus and pure minus buyers are equal because the sign supplies are equal. Thus there are at least $r$ of each.

### The two sets of prices

For endpoint $e\in\{0,1\}$ find supporting subtractive item prices $\pi^e_a$ and slot utilities
$$
 u^e_{i,s}=\max_a(v_{ia}-\pi^e_a-\lambda_e\mathbf1_{\operatorname{sign}(a)\ne s}).
$$
Each assigned good attains its maximum by [assignment support](../../manuscript/sections/app5.tex#L49-L52), applied to the slot rows. Write $O_i$ for the two actual goods now held by $i$, with pure indicator $P_i$. Put
$$
 h_i^e=\pi^e_{G(i,+)}+\pi^e_{G(i,-)}+\lambda_e P_i,
 \quad h_i=(h_i^0+h_i^1)/2,\quad
 z_i=(u^1_{i,+}-u^1_{i,-})-(u^0_{i,+}-u^0_{i,-}).
$$
A pure plus buyer has $u^e_{i,+}-u^e_{i,-}=\lambda_e$. Indeed the two assigned plus goods are slot maxima and can switch slots, so their unpenalized net values coincide. The same argument gives $-\lambda_e$ at a pure minus buyer. Thus $z_i=D$ and $-D$ respectively.

For any buyers $i,j$, the loss from giving $i$ the two goods of $j$ in the slots used by $j$ at endpoint $e$ is
$$
 L^e_{ij}=v_i(O_i)-h_i^e-v_i(O_j)+h_j^e\ge0.
$$
This is a sum of two nonnegative slot slacks
$$
 l^e_{ij,s}=u^e_{i,s}-u^e_{j,s}-(v_{i,G(j,s)}-v_{j,G(j,s)}).
$$
Indeed the price and penalty of the compared good cancel against the equality for $j$. Subtracting the endpoint expressions removes the remaining raw valuations. Therefore
$$
 |z_i-z_j|\le L^1_{ij}+L^0_{ij}
       =2\big(v_i(O_i)-h_i-v_i(O_j)+h_j\big).                \tag{2}
$$
Take a widest consecutive gap between $-D$ and $D$ in the measured $z$ values. Its width is at least $2D/(p-1)$. The two sides each have at least $r$ members. At the averaged prices $h$, all comparisons are supported, and every comparison in **either** direction across the partition has advantage at least
$$
 m=\frac{g}{2(p+1)(p-1)}.                                   \tag{3}
$$
A mixed recipient can land in either group. Nothing requires a particular unlisted reader to distinguish the signs. All $2p$ offers are used.

## Ordinary restart without clipping the signal

Use the [physical compiler](../physical/README.md#how-to-compose-the-physical-version). In the [original scales](../compiler/common.md#precision-and-control) change only $\delta$ to $\Lambda^{25}\eta$. This is a finer listed accuracy with a fixed exponent. The ordinary accuracy, separation $d$, and offer scale $g$ stay
$$
 \gamma=\Lambda^{15}/P_0^3,\quad
 \eta=\gamma\Lambda^{10},\quad d=\eta/P_0^9,\quad
 g=\Lambda^3\eta,\qquad \Lambda=P_0^{-D_0},\quad D_0>10.
$$
The [online list](../compiler/rounding.md#state-on-one-physical-piece) uses $e_f=\delta/(4M^2)$ throughout, including the tests leading to the trigger. All old drift bounds improve. The private depth exponent and the constant in the determinant bound, if needed, may change by a fixed factor.

Let $q_i$ be the normalized means of the snapshot statistic $Q$. Take $c$ to be a median over **all** positive buyers. Round the base grants, common reserve $W$ of rate $\gamma$, and $p$ offers of each rate
$$
 \Lambda(1\pm(Q-c)/4)
$$
together, by [scalar extraction](../physical/scalar.md#realize-two-binary-choices-before-making-grants) in the ordinary constant-rate loop on each piece. There is no pause or reuse of any color. The number of colors and the scalar error proof only decrease. Retain the same list, budgets, high-rank priority and restoration rule. Use $v_i=a_i\mu_i$ with $a_i=\gamma/\mu_i(W)$ after success. As usual $1/2\le a_i\le2$. At listed readers $|a_i-1|\le2\delta/\gamma$.

The top and bottom $r=\lfloor t/2\rfloor$ of the $t$ original snapshot readers have opposite-list differences $q_i-q_j\ge d$. For each plus-minus pair the difference in (1) is at least
$$
 (\Lambda/2)(d-4\delta/\gamma)-8\delta>2g .
$$
Here the finer listed accuracy prevents the change of units from reversing a tiny difference even when both means lie far to the same side of the median. The test uses only the initial snapshot. The change of exponent matters.

### Price spread

At either endpoint, item prices in the same family have spread at most $4\eta$, by comparing an assigned item to any other in its family at its assigned slot. Let $d_+,d_-$ be the two minimum prices. If $d_+-d_->4\eta+\lambda_e$, every buyer with $q_i\le c$ must receive two minus items. At either slot the minimum-priced minus item strictly beats every plus item since the raw plus advantage is at most $4\eta$. By the median property there are at least $p/2$ such buyers. Necessarily $p$ is even, those buyers use all the minus items, and the others use all the plus items. In this case lower every plus price by the same amount to make the difference of minima exactly $4\eta+\lambda_e$. The minus buyers retain their maxima weakly by the same comparison, and the plus buyers still have theirs. Use the sign-reversed argument for a negative excess. Thus supporting item prices exist with spread at most $8\eta+g$, even at an extreme median tie. Equivalently find supporting prices subject to that spread bound by linear feasibility. Apply (2) to these actual endpoints.

The two-offer price $h_i$ therefore has spread at most $16\eta+3g$. For the old table plus base grants take the usual supported optimum over the positive open graph with additive prices $0\le u_j\le4k\eta$. Attach $O_i$ to $i$'s winning base label $M(i)$. On each such label translate $u_{M(i)}-h_i$ to common minimum zero, and use that nonnegative number divided by $\gamma$ as its constant correction rate on $W$. Frozen labels get rate zero. The total rate is at most
$$
 k\big((4k+16)\eta+3g\big)/\gamma\le N^{-12}.
$$
Across the new groups the supported advantages add, giving in $W$ units at least
$$
 m/\gamma=\Lambda^{13}/(2(p+1)(p-1))>4\Lambda^{15}.
$$
Inside each group there is no corrected shortfall. Against frozen rivals the [same base comparison](../compiler/common.md#the-true-supported-target-on-the-common-reserve) loses at most $(2+8k)\eta$ in original units, and both offers and the translated rate are nonnegative. The one-matching invariant returns. All rewinds, failed tests and committed renewals retain the [original minority charge](../compiler/common.md#cost-and-termination).

One may compute the base matching and two-slot matching in the same numerical optimization on disjoint parts of a bipartite graph. The base still needs a true rematch. Accordingly this removes redistribution but leaves a use of the combined cleanup/rematch obligation. Keep that obligation charged under the last-use rule. The two-endpoint comparison is a new proof, and the price spread argument is still necessary. These observations do not establish a net score improvement.

## High rank and measured payment regions

At the [high-rank menu](../directed/assignment.md#two-whole-offers-per-buyer), use the same listed cut accuracies and immediate positive units $c_i$ supplied there. Every favored-opposite pair at the two listed types has signed difference strictly greater than $g$ in that buyer's units. Thus (1) holds. A single item is worth between zero and $L=16\alpha/c$. Endpoint prices have spread at most $L+g$ by comparison with a cheapest item. The bundle price spread is at most $2L+3g<1/(1000k)$. Apply the existing [payment rule](../directed/assignment.md#a-sufficient-credit-problem) with the coefficient $g/(p+1)$ replaced by $m$. In the setup of that note decrease $w$ to
$$
 w=\min\{N^{-10},cm/1000\}
$$
before rounding, and recompute $e$ from this $w$. Its lower bound $c_i\ge c/8$ gives crossing lead at least $(c/8)m-2e>2w$. The smaller precision is still a fixed inverse power. The same solution for a low-rank payment region and the possibility of skipping the main approximation remain valid. The proof needs no additional physical query on top of the same $O(k^2B)$ bound. A general way to pay the prices on arbitrary high-rank inputs remains open.

## Which cycle margins actually survive?

Write $h_i$ for the preceding bundle prices in the units used to construct them. In the two-slot table every directed crossing cycle loses at least $2m$, since subtractive prices cancel and it crosses at least twice. More generally consider the same assignments after a fixed change of row units by positive factors $r_i$, and arbitrary additional physical entries $A_{ij}$ in those new units at the labels indexed by buyers. For any simple directed cycle $C$ with successor $\sigma(i)$ the actual alternating loss has the exact decomposition
$$
 \sum_{i\in C}\left[
 r_i L_{i,\sigma(i)}
 + (r_i-r_{\sigma^{-1}(i)})h_i
 + A_{ii}-A_{i,\sigma(i)}
 \right],                                                \tag{4}
$$
where $L_{ij}=v_i(O_i)-h_i-v_i(O_j)+h_j$ is the old supported loss. This formula applies on any subgraph where the old matching remains. It shows precisely the drift left by the prices when row units change. A sufficient test is to subtract
$$
 \frac{\operatorname{osc} h}{2}
 \sum_{i\in C}|r_i-r_{\sigma^{-1}(i)}|
$$
from the sum of the first and third terms. The coefficient $1/2$ is sharp for fixed $r$ and unrestricted prices of given spread, by setting high prices at the negative coefficients. Large total awards common to a row cancel outright. A common price attached by column in **new** units also cancels, even if very large.

Use as final units the values of the actual tail. If the resulting bound on every crossing cycle is at least its length, no strongly connected component of the vulnerable graph can contain both types. A crossing arc on a path inside such a component lies on a simple crossing cycle, every edge of which has loss less than one. If $r$ buyers are forced on each side, this gives components of size at most $p-r$. For $r\ge2$ the [directed test](../physical/directed.md) gives a cut with minority at least $\lfloor r/2\rfloor$ on positive labels. Frozen nulls can join the source side once positive-to-frozen comparisons are protected. In every application the actual shortfall and earlier witnesses still have to be checked. In a complete near-EF table this sufficient test needs only ordinary graph calculations.

No stability statement that discards the drift term can hold. On two buyers use $h=(H,0)$ and old raw advantages $(m+H,m-H)$. Both supported losses equal $m$ and the initial cycle loss is $2m$. After rescaling by $(1,1+\delta)$ the loss is $(2+\delta)m-\delta H$, which is zero for $H=(2+\delta)m/\delta$. An additive correction by column in the new units can now tie every entry of each row. This example is physical at the table interface by adding constants within rows to make entries nonnegative and using separate disjoint intervals for old labels, corrective grants and the tail. For any fixed inverse-polynomial distortion it can have inverse-polynomial prices and margins simultaneously.

## Why fixed bundle counts can destroy the approach

Even granting an arbitrary common region for payment, a prescribed distribution of pure pairs can force the entire vulnerability graph to be strongly connected. Take $p>8r$ divisible by four, $r$ high and $r$ low listed readers, all others indifferent among offers. Each listed reader strictly prefers one sign and treats all items of a sign as equal. The signs can use exact offer rates with distinct listed means. All buyers agree on the value of a cash piece and any parts subsequently distributed, and on a positive tail. Old holdings are tied and all comparisons open.

Prescribe $p/4$ pure plus pairs, $p/4$ pure minus pairs, and $p/2$ mixed pairs. The holders can be chosen arbitrarily. At least one unlisted reader gets each pure type. Write $x_j$ for the amount of common cash allocated to buyer $j$, and $x_*$ for the maximum. Suppose the combined table has shortfall at most $s$ in tail units, with $3s<1$. Every unlisted holder receives at least $x_*-s$. Every listed buyer sees an unlisted holder of her favored pure type. Comparing to that holder forces her own cash to be at least $x_*-2s$. She reaches that unlisted holder by a vulnerable edge, since she can gain at most $s$ in cash and nothing on the two offers. Every unlisted buyer reaches every label because its cash is within $2s$ of the maximum and it is indifferent on offers. Thus all pairs belong to the same component. The same argument covers any forced counts with more than $2r$ pure pairs per sign. In a large common currency this is a genuine obstruction despite the possibility of supporting the prescribed table. For example all cash equal and the listed readers in their favored pure type yield zero envy. The two-slot lemma avoids the problem by determining the number of pure pairs during the assignment itself.

[Finite checks](check_cycle.py) exercise the two endpoint dual inequalities, the median price bound, assignments with nontrivial ties, the change of units and the fixed-count obstruction. They are numerical tests of the local results.
