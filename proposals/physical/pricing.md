# Can one market absorb the unused ballot arms?

**Local result.** Two proposals for merging the [ballot markets](../compiler/ballots.md) fail under the current subroutine guarantees. One fails even with an exact allocation of the main piece. The other can require a change of matching even when the remaining stack grants consist entirely of whole cells. The second example includes a necessary and sufficient order condition for preserving a specified matching in the tight case.

These are examples at the interfaces. They do not establish that a given deterministic implementation of every upstream step visits the examples. They give no lower bound on a different allocation method. Keep `R.left`, `A.merge` and `P.merge` on this evidence, including when using the [single-reserve chain](../two-child/division.md). A new method would need to control which buyer wins a particular label or how the reserve absorbs an earlier loss.

## One designated recipient

Choose a back label $d$ to receive every unused arm. Post the maximum at each front and the sum of those maxima at $d$, evaluated separately by row. Suppose the **final** holder of $d$ is indifferent between the arms of each pair. Give each front its winner's preferred arm. Every holder attains her post, every rival sees at most the post, and an opposing selected reader at a front sees the full designated loss. Indifference up to $e$ per pair costs at most $me$ at the back for $m$ pairs. This implication requires only the usual numerical shortfall bound. The back label itself still needs a progress rule if it is mixed.

Tying the **incoming** holder, even exactly, does not suffice. Here is an example with four positive buyers and four labels. It has just one offered front $f$. The two identical readers $H_1,H_2$ have the same open incidences. Units for the arms are $u>0$.

| Buyer | Open labels | Incoming | Numerical winner | Plus | Minus |
|---|---|---|---|---:|---:|
| $H_1$ | $f,d,e$ | $f$ | $f$ | 9 | 7 |
| $H_2$ | $f,d,e$ | $e$ | $d$ | 9 | 7 |
| $B$ | $d,e$ | $d$ | $e$ | 8 | 8 |
| $L$ | $f,d,c$ | $c$ | $c$ | 7 | 9 |

Put $H_1,H_2,B$ on the high side and $L$ on the low side. Besides the proposed back, only $f$ is mixed. The old holdings can be tied on open labels, with arbitrary large leads over any omitted labels. This example extends to $k>4$ by adding pure labels and their own readers, with either sign. They have no other open comparisons. Thus both sides can be large. One can also let any number of additional high readers with arms $(8,8)$ compare $d$ besides their own pure labels. Requiring those readers to be neutral still leaves the two identical readers as possible winners.

Let $N=1000k$, $16u=N^{-12}$ and reserve a tail of value $\rho=8u/(100kN)$ in each row. Write $Y=1-16u-\rho$ for the main value. For each identical reader give $f,d$ actual main grants worth $a$ each, and every other label a grant worth $a-4u$, where
$$
ka-4u(k-2)=Y.
$$
For every other reader, let $p_i$ be her maximum arm value in actual units. Give her row main values $(Y+2p_i)/k-p_i$ at $f,d$ and $(Y+2p_i)/k$ elsewhere. The table specifies values of one physical partition. All entries are positive and each row sums to $Y$. The proposed numerical matching is exactly supported after adding posts, and the winner's value exceeds the largest open post by at least $Y/(2k)$. The entrance shortfall is at most $9u<3N^{-8}Y$.

In either orientation the two identical readers see the **same unique favorite**, whichever of $f,d$ received the plus. Its lead is $2u$. Even spending the entire tail cannot correct this. No rematching of these labels works. This remains true if the main solver is free to choose any numerical optimum on this particular table.

To realize the values, give a binary statistic means $3/4$ and $1/4$ on the high and low sides respectively. On a stock of mass $16u$ split each statistic cell into plus and minus according to $(1\pm(Q-1/2)/2)/2$. Densities constant within each cell give exactly the displayed $H$ and $L$ values. For $B$, distribute the mass of each statistic cell equally between its arms using different densities on their interiors. The high mean and the tie hold together. $B$ is outside the front's selected readers. On the main grants and tail divide each specified mass between the two statistic cells in the desired proportions and use constant densities inside the resulting subintervals. These are ordinary nonatomic measures. The example grants the proposed tie for free, with no reliance on a method for imposing it.

## Can the reserve keep a fixed winner?

A different idea realizes the preferred arms, retains their winning labels, then puts every leftover into a reserve on which the current matching must be preserved. The following test isolates the difficulty even with exact whole grants.

Use the notation of [the prefix construction](../two-child/division.md#nested-spending-prefixes). Let the signed deviation of stack $i$'s grant from $1-4a+q_{M(i)}$ be $d_i$, measured in current utility units. Put $r_i=u_i/u_i^*$ for the ratio of current to next utility. Write $-\phi_i$ for a correction at label $M(i)$ in next units. In the absence of physical errors the lower bound on $i$'s corrected advantage over $M(j)$ is
$$
r_i(d_i-d_j)-\phi_i+\phi_j .
$$
The bound is exact when the old comparison was tight with its price and both grants attain the observing buyer's price bound. Call this the tight case.

**Order criterion.** On a complete set of tight comparisons some column correction preserves the specified matching if and only if
$$
(r_i-r_j)(d_i-d_j)\ge 0\qquad\text{for every }i,j.
$$
Necessity follows by adding the two inequalities in opposite directions. For sufficiency sort by $d$, breaking ties by $r$. The ratios are nondecreasing. Starting at zero, set each next $\phi$ equal to the preceding $\phi$ plus the preceding ratio times the increase in $d$. On every interval the sum of these increments is between the endpoint ratios times the interval length. These are exactly the required comparisons. The same construction suffices whenever the displayed bounds hold, even with slack or a restricted graph. Its range is at most $\max_i r_i\, (\max_i d_i-\min_i d_i)$. Translating $-\phi$ preserves comparisons. A protocol would also have to meet its price cap and control any physical errors.

When $d_i=sr_i$ the quadratic in the market lemma is one such choice up to translation. Approximate equality alone is inadequate. A strict inversion on two tight buyers defeats **every** column correction. If one of their two original cross comparisons has strict slack $\delta$ in old units, a reversal still forces a change when the positive gain from interchanging them exceeds that buyer's $r_i\delta$.

## A strict inversion on stable prefixes

This example uses the price-cap and whole-stack guarantees, including the ability to refine the measured reserve into smaller goods before computing its utilities. It does not prescribe the original grid builder's tie order or require a particular implementation to choose these grids.

Take sufficiently large even $k$ and the [market scales](../../manuscript/sections/app5.tex#L425-L433)
$$
a=10^{-5}k^{-1/100},\qquad B=k^{1/4},\qquad
s=\frac{a}{10^4B^2},\qquad P=\frac{a}{10^6B\sqrt{k}}.
$$
Every coarse good of price $p$ is worth $p$ to every buyer. Use $k$ stacks of price one, all coarse prices at most $P$. Giving each buyer one stack is a pure equal-budget equilibrium with $u_i=1$. Take $q=0$ and $t=1-4a$. The fixed comparison table can be tied. Partition the buyers into two classes of sizes $n_-=k/2-1$ and $n_+=k/2+1$. Set
$$
d_0=\frac{s}{8a},\qquad d_-=d_0-P/4,\qquad d_+=d_0-P/2 .
$$
Arrange a boundary at $t+d_-$ on every minus stack and at $t+d_+$ on every plus stack. The next cell always has price $P$. Fill the portions on either side with $P$-cells and the final remainders. Every rotation with these chosen start points meets the enlarged-tail bound since all rows see the same coarse values. The number of coarse goods is $O(k/P)$.

Use single-interval coarse cells. Inside each place two consecutive halves, the first worth the entire cell value to the minus buyers and zero to the plus buyers, the second the reverse. Constant densities on the portions suffice. On releasing a cell reveal its physical midpoint by [ordinary evaluations](../../manuscript/sections/prelim.tex#L17-L20) and preserve this seam in the reserve grid. Further subdivisions to meet the price cap preserve these two types. With total released coarse price $T$, every buyer in a class values its common private supply at $T$. Giving each of its $n_\pm$ members an equal share of that supply is an equilibrium. Consequently
$$
 u_\pm^*=T/n_\pm,\qquad r_\pm=n_\pm/T.
$$
All previous goods can stay unchanged as releases are appended. Prices decrease within each class. For the releases below $T\ge 3ak$, so pieces of value at most $aP$ on the appropriate class already meet the cap. The initial and all later releases together have coarse value $O(ak)$. Subdividing them to that size and retaining the seams uses $O(k/P)$ goods overall. Every endpoint can be public within $O(k^2/P)$ individual queries.

Start with shortest whole prefixes reaching $t+D$, $D=sB+3P$. Their deviations lie between $D$ and $D+P<a$. Hence $T\ge3ak$ initially and after any further release. Both ratios stay below $1/(3a)<B$, so the rule takes longest whole prefixes of price at most $t+sr_i$. The first such update gives deviations in $[-P,s/(3a)]$. It only shrinks the initial prefixes. Write $\bar d$ for the average actual deviation after an update. Using $T=k(4a-\bar d)$ gives
$$
 |sr_\pm-d_0|
 \le s\left(\frac{1}{3ak}+\frac{s/(3a)+P}{24a^2}\right)
 =o(P)<P/8 .
$$
The term $1/(3ak)$ covers the one-buyer difference from half the population. The other term bounds the change in the reciprocal of $4a-\bar d$. Thus the next whole prefixes end at exactly the indicated boundaries $t+d_\pm$. All subsequent targets are identical. The updates are nested because $T$ increases and every ratio decreases.

Choose one buyer from each class. Each sees every granted coarse cell at its full price, so there is no loss in the comparison estimate. Yet $r_-<r_+$ and $d_->d_+$. Swapping their labels increases the normalized assignment weight by
$$
(r_+-r_-)(d_--d_+)=\frac{P}{2T}.
$$
Even if the minus buyer originally had a strict lead $0<\delta\le P/(10k)$ against the plus buyer's label, the gain is still $(P/2-n_-\delta)/T>0$. Such a lead is compatible with $q=0$. One may restrict the graph to the diagonal and these two cross edges. Then every optimum must use the previously losing incidence. Alternatively impose large fixed strict losses on all other off-diagonal comparisons. Every fixed table here can be realized on disjoint old hosts by nonnegative constant densities. The two-class grid is independent of those hosts.

This explains the distinction between a small sum of shortfalls and preserving a named winning incidence. The existing proof uses that small sum to **rematch**. A proposal deferring the unchosen options to this same reserve cannot silently strengthen the promise to retention of every preceding winner. The example does not preclude a redesigned grid, joint assignment of the arms with the grants, or another treatment of the losses.

## Checks

Run `python3 proposals/physical/check_pricing.py` from the repository root. The script checks 49 numerical markets and both orientations, exhausts 6,561 four-buyer pairs of score vectors with ties, and evaluates the prefix updates exactly for seven large even populations using their two class sizes. The check is arithmetic and does not exercise a full Robertson–Webb protocol.
