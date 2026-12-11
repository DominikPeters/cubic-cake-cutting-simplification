# Delayed thresholds and a single pivot

This note replaces [sections 5 and 6 of the previous proposal](../pass30/report.md#L202-L248). There are two independent arguments. The placement uses no fee at any stage. The signed exchange uses no medians of the readers' scores. The stock constructor still uses its original public median.

The starting assumptions are the original [assignment and support lemmas](../../manuscript/sections/prelim.tex#L65-L118), [tested payment](../../manuscript/sections/app5.tex#L168-L183), [stock and swaps](../../manuscript/sections/app5.tex#L846-L927), [private blocks and heavy ranks](../../manuscript/sections/app2.tex#L270-L311), and the explicit audit estimates below. These are local substitutions, conditional on those interfaces. All tie choices use the fixed order. The selector uses exact finite computation on recorded readings.

## 1. Neutral pairs with no fees

Suppose all calibration values $c_i=v_i(C)$ are positive. Keep [the fixed placements for a null calibration row or equal stock](../../manuscript/sections/app6.tex#L502-L509). Let $k$ be the current number of rows, $m\le k$ the number of pairs, $q$ the stock threshold and $\eta\le q$ the near-stock diameter. Record both arms in every incoming valuation. Work in each row's $C$ units. Use the same algorithm for a guaranteed pair discrepancy of $g=\eta$ in comparable stock or $g=q$ in fine stock.

At a genuine dense fine entrance first [rematch each original far piece](../../manuscript/sections/app2.tex#L70-L78) with a distinct eligible near public piece on the opposite weak side of the witnessing median. Exclude late pieces, the stock matching endpoints and the first pairs' original endpoints from these new mates. The counts below leave over $350m$ choices for each. This step precedes the neutrality test because a later movable swap relies on the near mate. In every branch fix positions and multiplicities before cutting bases.

Orient the names $P_s,Q_s$ so some score $z_{is}=P_{is}-Q_{is}$ is at least $g$. The reference score is zero. If a fine outlier gets named $Q_s$, keep track of its original identity for a possible movable placement. Choose

$$
a_s\in[g/8,g/4],\qquad |z_{is}-a_s|\ge \alpha=\frac{g}{30(k+1)},\qquad
\beta=\beta(g)=e_{\rm back}\frac{g}{q}\le\frac{\alpha}{8k}.
$$

The forbidden intervals have total length at most $2k\alpha<g/8$. Both bits of $\mathbf1_{z_{is}>a_s}$ occur. A back label is neutral if its readers all have $|z_{is}|\le\beta$. When at least $m/4$ pairs have a neutral back, use all of them. In an enclosed call use the inherited private mate with its own representative as stock reference. Then every pair qualifies with exact zero at that back. Use the [block-splitting rule](../../manuscript/sections/app5.tex#L784-L797) to assign the fronts before cutting bases. A split cannot be at its own neutral back. After an early stop, arbitrary remaining fronts can be chosen distinct from their respective backs when $k\ge2$. For $k=1$ a nonconstant pair cannot arise. Keep the other pairs fixed.

### During the trial

At every chosen pair enter $\max(P_{is},Q_{is})$ at the front and $\min(P_{is},Q_{is})$ at the back. Denote the table with these entries by $T_0$. The maximum and minimum are in the **incoming** row, before any conversion. Convert the associated nonnegative debits against the ordinary cap exactly as for individual pieces, reusing the arm marks. There is no additional cap, rate, fee mark or refund on $C$. Every pair still fills exactly two positions.

For the returned matching $M_0$, give each front its holder's unshifted maximizing arm, with a deterministic tie rule. Give the other arm to the back. For every row the value at its assigned label is at least its post. Every rival exceeds its post by at most $m\beta$ in total, all excess coming from backs. Hence [the audit inequality for the posted table](settlement.md#one-transfer-test) transfers to this actual layout with error at most $m\beta c_i$. This covers retired rivals, private prices, all stages before the calibrated exit and all held-piece outcomes. Private labels still get a single physical allocation in their common incoming valuation. Settlement on $C$ uses equal shares $1/k$. The trial never promises a label a special share.

### Save the actual fallback before changing the assignment

Reach the calibrated case only after the failed-transfer, significant, null and funded possibilities have been resolved. Restore any discrepancy reserve and transfers. Drop the child refunds on $E$ and grant $E$ to its designated label. Save **this actual unshifted realization**, $M_0$ and all its holdings with exactly $C$ unspent. Restore this copy on payment failure.

Here is the bound justifying this timing. Write $E_i=v_i(E)$, $s_i$ for its effective value, $t$ for the child tolerance (zero at modeled completion), $\nu$ for the comparison error, $P$ for the list factor and $\widehat D_i$ for the diagnosed discrepancy including private price error. From [the transfer test](settlement.md#one-transfer-test) applied to every entrance rival, dropping refunds and placing $E$ gives posted shortfall in $C$ units at most

$$
u_i=\frac{(2t+\nu+2)E_i+P\widehat D_i}{c_i}.
$$

This uses $s_i\le E_i$ and bounds loss of the old matched refund and the new rival grant separately. At a calibrated exit $E_i/c_i\le4e$ and $P\widehat D_i/c_i\le4C_3P\chi$ in the [precision choices](settlement.md#sufficient-precision-and-costs). With $e\le\epsilon$, $4C_3P\chi\le\epsilon$, $k\beta\le\epsilon$, $t,\nu\le1/16$, the actual shortfall $u_i+m\beta$ is at most $12\epsilon$, below the current tolerance $t_h$. Here $\epsilon=(\tau_0/N)/10^6$ and $t_h\ge\tau_0/N$. If the selected payment fails, the discrepancy of its grant or tail from the reference is directly an indicator gap on the saved positive $C$. It is independent of who was to receive that grant. No changed assignment or former child density is needed for this fallback.

### At the calibrated exit only

Recompute $T_0$ in **actual incoming** $C$ units on every edge of the frozen entrance, using all true old values and the actual grants including $E$. Compute a second table $T_a$ by replacing each front maximum by $\max(P_{is}-a_s,Q_{is})$. Keep the back minimum. Choose an optimum $M_a$ of $T_a$. Reorient each pair so its front holder under $M_a$ receives its maximizing arm for this new expression. Let $A$ be the actual physical value table so obtained. Compute the payment on $A$ using an optimum of $A$ and its raised support. $M_a$ serves to set the orientations. The earlier $M_0$ belongs only to the saved layout.

**Affordability.** For a table $T$ put $W(T)=\max_M T(M)$ and $S(T)=\sum_i\max_\ell T_{i\ell}-W(T)$. The latter is the sum of shortfalls at any optimum. Write $m'$ for the number of chosen pairs. We have

$$
 A_{i\ell}\le (T_0)_{i\ell}+m'\beta,\qquad
 W(A)\ge A(M_a)\ge W(T_a)\ge W(T_0)-m'q/4 .
$$

The last step holds because each pair lowers one term of a complete matching by at most $a_s\le q/4$. Consequently

$$
 S(A)\le\sum_i u_i+k m'\beta+m'q/4.
$$

This bound controls support even if a single reoriented outlier would change a specified reader's entry by an arbitrarily large amount in $C$ units. It uses the optimum of the new table. It makes no small-movement assumption about the old matching. A simple support path costs at most $S(A)$ by [the price proof](../../manuscript/sections/prelim.tex#L94-L105). Raising entries of assignment loss at least $\kappa$ by $\kappa/k$ increases this bound by at most $\kappa$. Take $\kappa\le\alpha/2$. The choices below give $k(S(A)+\kappa)<1/4$.

**Wrong bits.** For the following comparison only, subtract $a_s$ from the front column when its chosen arm is $P_s$. The subtraction is identical in all full matchings. In this adjusted table $M_a$ achieves at least $W(T_a)$, since it realizes every front maximum and a back can only improve on its minimum. Any matching using a reader with the wrong bit at one front has weight at most $W(T_a)-\alpha+m'\beta$. Every other front contributes at most its post. Its physical loss is therefore at least $\alpha-m'\beta\ge7\alpha/8$. There is no actual deduction from any bundle and no shift carried between stages.

Mark every edge of physical loss at least $\kappa$. The block-splitting lemma gives at least $m'$ distinct deletions or monochromatic labels for a nonconstant bit. In the latter case a surviving perfect matching uses both bit classes and the graph splits. Every wrong bit lies at an originally mixed front since its chosen holder has the right bit. Thus in an enclosed placement the counted edges are public for the **incoming** classes. Other marked edges need no public charge. This proves the full $m$-edge guarantee at the enclosed last level, as well as the genuine and enclosed dense guarantees.

**Why recomputing matters.** Consider three rows, a front and a second label both read by all three rows, and a neutral back read only by rows 2 and 3. Give the pair scores $(H,0,0)$ and choose background offsets so $T_0$ is identically zero. Suppose $M_0$ assigns the front to row 1. For $H>a_s>0$ the shifted table has a single negative entry at this front in row 1. Every optimum gives the front to a zero scorer and puts $Q_s$ there. Reusing $M_0$ after that change incurs shortfall $H$ in row 1. The new physical optimum has zero shortfall. This is a local table example showing why a fallback must restore the arms as well as the matching.

## 2. Precision, nonneutral cases and stock

Choose the [comparable significance level, multiplier and signed trigger](../../manuscript/sections/app3.tex#L260-L278) for **all** neutral placements. The calibrated loss is computed on the actual table after optimization. Thus the pre-placement transfer errors only have to allow affordable support. Drop the former requirement $kP\chi\ll\alpha$ for neutral fine stock. In particular the following order works.

1. Fix the general error allowances of [the audit](settlement.md#sufficient-precision-and-costs), including $\epsilon$, density floor $\rho_*$ and $P$. Take the comparable small-share parameter $e\le\epsilon$ and multiplier $K_t$ with $P/K_t\le\epsilon\rho_*e$. Choose a sufficiently large absolute exponent $C_6$ and then $q$ so that $\chi_C=N^{C_6}q$ satisfies $C_3K_t\chi_C\le1/100$, $4C_3P\chi_C\le\epsilon$ and the original stricter conditions. Impose $q\le\epsilon\rho_* /(1000k^2)$.
2. Take $e_{\rm back}\le\min\{\epsilon\rho_*e/k,q/(240k(k+1))\}$, with any further tightening needed for fine placements. This bound pays for the unshifted trial in either stock case. Fix the [movable reserve](movable.md#precision-and-charges) multiplier and trigger $\chi_M$ first, giving $g_0=\chi_M/4$. Only then choose $e_{\rm in}<g_0/100$ and the separate angle tolerances. This order avoids making $\chi_M$ depend on a nomination threshold that itself depends on $e_{\rm in}$.
3. Choose $\eta\le q$ below all the earlier home-movement tolerances and with $20k\eta\le g_0/[1600\cdot10^6(k+1)^5]$. Compute $\beta(g)$ as above. In comparable stock its value depends on $\eta$ only at this point. For neutral placements and nonneutral comparable placements take $\kappa=\beta(g)/(4k)$. The smaller local payment threshold enters no earlier trigger. Choose raw stock and grant tolerances last, with the tighter child entrance accuracy of the audit. All losses requested here are bounded below by fixed inverse powers of $N=1000k$ in their designated units.

When fewer than $m/4$ neutral pairs exist, the following are the surviving duties.

- **Comparable stock.** Assign $\min(\lceil m/2\rceil,\Delta_r)$ nonneutral pairs to distinct neighbors of the reference reader $r$, where $\Delta_r$ is its degree. Each has another reader there of absolute score above $\beta$. Use the [angle packing and opposite-sign mate](../../manuscript/sections/app5.tex#L832-L844) on all agents, replacing $g/(32k)$ by $\beta$. After the trial choose orientations on the restored true table. At least half the packed cycles have absolute alternating sum at least $\beta/2$, hence a slack of at least $\beta/(2k)$. The new $\kappa$ suffices. Keeping the old $g/(64k^2)$ threshold would require a different argument. Reorientation changes a row's entries by at most $2mq$, since all chosen arms are early. The support bound follows as in the original comparable case. Save the preorientation allocation as above.
- **Fine stock, genuine terminal.** Use the [same reference-neighbor assignment](../../manuscript/sections/app6.tex#L1006-L1024) with $\beta(q)=e_{\rm back}$, and the converted fine-angle test. In both terminal nonneutral cases $\Delta_r\ge |G|/k$ for $|G|$ open edges. They give $\Omega(\min\{m,|G|/k\})$ closures on success, including the single-cycle case. At genuine dense comparable entrances $\Delta_r\ge100d$. Enclosed calls never enter either nonneutral case.
- **Fine stock, genuine dense.** Among the [original $12d$ heads](../../manuscript/sections/app2.tex#L30-L43) each has at most $d/2$ pendant readers. Inspect $\lceil d/2\rceil$ nonneutral pairs, available since $m\ge d$. If any such pair has at least $d$ heads where every nonpendant reader sees absolute difference at most $e_{\rm in}$ in $C$ units, keep that pair and any $d$ of those heads. Every chosen head has some reader exceeding $e_{\rm back}$ in absolute value, necessarily pendant. Use the [movable reserve construction](movable.md) on the ordinary cutoff. Otherwise every inspected pair has more than $11d$ eligible nonpendant angles. Choose distinct heads greedily. The [second-heavy-edge argument](../../manuscript/sections/app2.tex#L97-L106) loses at most $K/d=o(d)$ terminals, so still gives $\Omega(d)$ cycles. This dispenses with the bipartite maximum matching and vertex cover at this step. It keeps the distinct-angle and pendant alternatives.

**Stock constructor.** In [the stock matching and backup proof](../../manuscript/sections/app5.tex#L888-L905), replace maximum matching by greedy maximal disjoint pairs using the same positive discrepancy test. Use threshold $40m$. At or above it, at most $20m$ pairs touch late pieces, so there are enough early pairs. Below it, fewer than $80m$ endpoints cover every eligible discrepancy edge. This yields the near-stock diameter and precludes the $100m$ disjoint witness pairs that a bad unpromoted backup would give at the $4\eta$ scale. Those witness pairs exist by matching the distinct promoted local pieces to distinct original public pieces on the opposite weak side of their witnessing medians. Each row has at least $500m$ choices, including ties. If its cutoff has value zero, a strictly later mark still had a positive target. The $4q$ and equal cases are unchanged. Fewer endpoints are excluded in the fine branch than in the [original spare count](../../manuscript/sections/app2.tex#L70-L78).

## 3. One numerical selector

Consider the other two families of alternatives, the [single movable piece](movable.md) and the [funded exchange](../../manuscript/sections/app6.tex#L798-L817). On the frozen matching-covered entrance $G$, write $M[j]$ for the row holding label $j$. Use the actual normalized base matching weights $a(M)$ for signed exchanges. For movable placements use the common comparison weights from [the backup calculation](../../manuscript/sections/app2.tex#L182-L194), which replace the outlier by its near mate at the original location. Both families use the same raw unspent account $B=E\sqcup C\sqcup R_{\rm reserve}$ from the [funded case](settlement.md#small-held-piece). Only physical alternatives are eligible. Offer the union of the available families. A progress guarantee for one available family suffices for the union.

- For signed exchanges the eligible labels are the heavy labels of the selected class, or all labels at terminal depth. Let $z$ be the funded signed score. When the signed source wins, its range is at least $g>0$ on the selected class or on all agents at terminal depth. Fix one pivot $h$ minimizing the range of $z$ among the original readers of an eligible label. Take the actual base and both orders $(j,h),(h,j)$ for each other eligible $j$. For $b$ eligible labels this is only $1+2(b-1)$ tables. The two orders give $a(M)\pm Y_{jh}(M)$ with $Y_{jh}(M)=z_{M[j]}-z_{M[h]}$, up to a matching-independent constant and error of absolute value at most $\rho$.
- For movable placements take all the offered heads, including the original site. Each physical weight is $a(M)+z_{M[j]}$ up to error $\rho=2\eta$. Here the score is the original outlier minus its near mate in $B$ units. Preserve that sign even if it is negative.

Use the following loss thresholds, with $q_d$ denoting a deletion count unrelated to the stock threshold $q$.

$$
 q_d=\lfloor d/1000\rfloor,\qquad
 R=\begin{cases}
 g/[1600(k+1)]&\text{signed},\\
 g_0&\text{movable},
 \end{cases}\qquad
 \Lambda=\frac{g}{1600\cdot10^6(k+1)^5}\le\frac{R}{10^6(k+1)^4},\qquad \rho\le\Lambda.
$$

Use $\Lambda$ also in the signed base request. In the funded case use the lower bound $g=\chi/4$ on the signal under the [small-share test](settlement.md), taking $g=g_0$ in the movable case. Each $|z_i|\le1/K_t$ in the selected class by the extension, so the range is at most $2/K_t$. Whole-host movements contribute at most a constant times $kq$ or $k\eta$ to a complete matching by [the stock bound](../../manuscript/sections/app5.tex#L916-L926). Choosing $C_6$ large for $\chi_C=N^{C_6}q$ and choosing $\eta$ sufficiently small for the other triggers ensure $\rho\le\Lambda$. For the movable case the old $g_0/(10^4 k)$ threshold would be too large for the new intersection estimate. The smaller common threshold is fixed before the home-movement tolerance and only affects the local payment.

For each candidate compute the successor consisting of edges of assignment loss **strictly below** $\Lambda$. A retained edge extends to a matching of loss below $\Lambda$, all of whose edges survive. Every matching in this successor loses at most $k\Lambda$, by summing nonnegative slacks. A disconnected successor takes priority. Otherwise maximize the [local score](schedule.md) over the family. Execute only the selected tested payment, raising every marked entry by $\Lambda/k$. Use the actual table for support and choose an actual optimum. If the payment fails, restore its saved allocation. For both families it is the compensated layout from before the host moves, after dropping the child refunds, with its whole raw account unspent as in [the audit](settlement.md#small-held-piece). No candidate deletion is charged on failure.

The selected payment is affordable on every alternative. The movable per-entry change is at most $1/K_M+2\eta$ by the [reserve and backup calculation](movable.md#one-payment-on-the-compensated-account), where $1/K_M\le N^{-30}$. The signed per-entry change is at most the inverse tax multiplier plus the whole-host error, by the [extended reserve](../../manuscript/sections/app6.tex#L685-L699). Apply the price bound to the original affordable assignment on the new table, adding at most twice that entry bound to each row's shortfall and $\Lambda/k$ for raising. These amounts give total support below $1/4$ with the stated tolerances and the original multiplier conditions. The payment itself installs the next entrance accuracy. There is no requirement to reproduce that accuracy on every displaced candidate before paying.

## 4. Proof of progress

The algorithm fixes the pivot as above and executes a single selection. Colors, witnesses and auxiliary subgraphs below are only used in the proof.

### Flat pivot and terminal cases

For signed scores split the sorted scores at a widest consecutive gap, of width at least $g/k$. Denote the base successor by $G_0$. We can assume all candidate graphs connected and, at dense depth, that no candidate decreases the individual heavy incidence rank or removes $q_d$ edges at heavy labels of the selected class whose original scores vary. Such nonconstant labels are public for the incoming partition. At a genuine launch all deletions count.

At dense depth, if any eligible heavy label has range less than $R$, the chosen pivot $h$ does as well. Then there is a different heavy label $j$ still seeing both colors in $G_0$. Indeed the selected class is connected by heavy edges and joins of whole incoming classes. Those joins are monochromatic. Without rank loss, every original heavy component remains connected and no heavy label is demoted. Thus some label still crosses the gap, as in [the original flat argument](../../manuscript/sections/app6.tex#L63-L78). Favor the less frequent color among the surviving readers of $j$ by choosing the sign of the exchange. A matching in $G_0$ through this color beats every matching with the other color there by at least

$$
 g/k-R-k\Lambda-2\rho > k\Lambda .
$$

At least $d/2$ incidences therefore disappear.

At terminal depth, $G_0$ is connected. A mixed label therefore gives matchings $P,Q$ of $G_0$ through its two colors. Put $\delta_\ell=z_{P[\ell]}-z_{Q[\ell]}$. These differences sum to zero, and one has absolute value at least $g/k$, so some $j\ne h$ has $|\delta_j-\delta_h|\ge g/(2k)$. Name the matchings so that $Y_{jh}(P)-Y_{jh}(Q)\ge g/(2k)$. For any matching $M$ of the entire entrance, compare with $P$ in the plus order and $Q$ in the minus order. The two assignment losses of $M$ sum to at least

$$
 g/(2k)-2k\Lambda-4\rho>2k\Lambda.
$$

$M$ cannot survive in both successors. Thus the two surviving certificate families are disjoint, and at least one contains at most half the originals. This works with two labels. No positive signal can arise with only one.

### A shared count for varying one column

We use two elementary facts about a spanning matching-covered graph $I$.

1. A single edge can be added and used by a perfect matching whose remaining edges are in $I$. Contract any perfect matching of $I$. The digraph is strongly connected, so adding the arc and rotating on a cycle through it suffices. The same observation makes any intersection containing one shared certificate matching-covered.
2. Suppose all differences $Y_{j\ell}$ between columns in a set vary by at most $L$ across matchings of $I$. If a row $x$ sees three of the columns, each of those columns has reader-score range at most $2kL$ in $I$. For another reader $p$ at one such $j$, the [cycle through $xj,pj$](../../manuscript/sections/app6.tex#L10-L26) avoids one of the other two columns $\ell$. In the table for $Y_{j\ell}$ every edge has slack at most $L$ since every edge extends to a matching. Its alternating sum on the cycle is $\pm(z_x-z_p)$ and has absolute value at most $kL$. Vary $p$.

Consider candidates indexed by distinct heads $j$ with matching weights

$$
 F(M)+y_{M[j]}+c_j+e_j(M),\qquad |e_j(M)|\le\rho,
$$

where $F$ is common and $y=z$ or $-z$ throughout this family. For any common certificate, let $I$ be the intersection of the successors retaining it within the subfamily under consideration. Every matching of $I$ is within $k\Lambda$ of each corresponding optimum. Subtracting the tables shows that every difference $Y_{j\ell}$ among their heads has oscillation at most $L=2k\Lambda+4\rho$ on $I$. Put $\Delta=2kL$.

Call a head **narrow** if its own successor contains a spanning matching-covered subgraph with strictly more than half that head's original readers and reader-score range at most $\Delta$ there. For the movable family require also that the subgraph contain every original protected edge. These tests need never be implemented.

Suppose each successor loses fewer than $q_d$ incidences at the heads being counted. In the movable family suppose also that every protected edge survives, which follows from absence of rank loss. If a certificate survives at $s$ **nonnarrow** heads, intersect just those $s$ graphs. Fewer than $sq_d$ head incidences are lost in all. More than half the indexed heads lose at most $2q_d$ each, so retain strict majorities. For $s>4k/(d-2q_d)$ their remaining degree sum exceeds $2k$, so some row meets three. Fact 2 then makes one of them narrow in the intersection itself, a contradiction. Counting certificate-head pairs shows that **any family with at least $d$ nonnarrow heads contains a candidate retaining only $O(k/d^2)$ of the original certificates**. This is at most $K^{-1/2}$ above the cutoff.

### Wide signed exchanges with one pivot

All heavy labels under consideration now have range at least $R$. They are therefore eligible for the bulk count. If the base does not pay a bulk deletion, there are at least $4d+1$ clean heavy neighbors of the same reader $r$ with every original incidence still in $G_0$, since $r$ had at least $100d$ heavy neighbors. Choose $4d$ clean partners $j$ excluding the fixed $h$. The pivot need not be clean or adjacent to $r$. For each sign separately the shared count applies with $F(M)=a(M)\mp z_{M[h]}$.

Unless we already have a polynomial certificate drop, fewer than $d$ partners are nonnarrow for either sign separately. At least three partners are then narrow **for both signs**. Fix such a partner $j$. The two individual successors have a common surviving reader at $h$, since together they lose fewer than $2q_d<d$ there. Insert that same pivot incidence into the two narrow subgraphs by fact 1. The resulting matchings $N^+,N^-$ lie in the respective individual successors. Their $j$-holders stay in the respective narrow sets because $j\ne h$. These two strict majorities of the same original reader set overlap. Hence

$$
 |Y_{jh}(N^+)-Y_{jh}(N^-)|\le2\Delta.
$$

For every matching $P$ in $G_0$ and either sign $\sigma$, comparison against $N^\sigma$ gives

$$
 \sigma Y_{jh}(P)\le \sigma Y_{jh}(N^\sigma)+2k\Lambda+2\rho .
$$

Indeed $P$ is within $k\Lambda$ of the base optimum while $N^\sigma$ is within $k\Lambda$ of its signed optimum. Consequently $Y_{jh}$ varies by at most $L_*=2\Delta+4k\Lambda+4\rho$ on $G_0$. Subtract for each pair of the three partners. Their pair differences vary by at most $2L_*$. Fact 2 at $r$ gives range at most $4kL_*<R$ at every one, contradicting cleanliness. The strict inequality follows directly from $\rho\le\Lambda=R/[10^6(k+1)^4]$.

This avoids both the median-gain triples and the test for partners that track a pivot's centered score. The narrow subgraphs need not be the same for the two signs. Assuming a common pivot reader *inside* those subgraphs would be unjustified. Insertion uses the individual successors only.

### The movable piece

If a signed arm wins, the signed proof already guarantees progress. Suppose now that the outlier demand attains the reserve. Use the [funded bounds](movable.md#one-payment-on-the-compensated-account). At least $d$ offered heads have at most $d/2$ pendants each, all nonpendant scores have magnitude at most $e_{\rm in}<R/100$, and some protected reader has score of magnitude at least $R=g_0$. Every protected edge survives in the absence of rank loss. With no bulk or polynomial certificate drop the shared count gives a narrow head $f$. Its narrow subgraph contains all protected edges and some nonpendant at $f$. Consequently **all original** scores at $f$ have magnitude at most $u=e_{\rm in}+\Delta$.

Every matching in the $f$ successor has common-base loss at most $k\Lambda+2u+2\rho$. At a head $j$ with a protected extreme of magnitude at least $R$, that edge and some small nonpendant edge survive in both the $f$ and $j$ successors, since each loses fewer than $q_d$ edges. For a positive extreme take a matching through it in the $f$ successor and compare in the $j$ table against a surviving nonpendant holder at $j$. For a negative extreme use the nonpendant in the $f$ successor and compare against the protected holder in the $j$ successor. Either gap is at least

$$
 R-e_{\rm in}-k\Lambda-2u-4\rho>k\Lambda ,
$$

a contradiction. Thus the shared count does not dispense with the protected-edge proof or with rank.

## 5. Query and case audit

All candidate comparisons use the frozen **entrance** edges. Reconstruct the full row table numerically from the fixed values, the public grant readings and the pooled private quotas [after the actual recut](../../manuscript/sections/app6.tex#L1091-L1098). The number of stored entries need not bound the number of individual queries. In an incoming private class, old entries can differ, but a new piece assigned to a private label has one incoming reading for the class.

| Operation | Individual query requirement |
|---|---|
| Stock selection, two posts, greedy choices and hypothetical orientations | The existing $O(km)$ public readings and two reusable arm debit marks per pair per incoming valuation per slot suffice. Testing heads and enumerating thresholds use no further cuts. |
| Movable piece | The measured score enters the ordinary reserve demand, reusing its one mark per row. All head backups used for swaps are selected from the publicly read near stock. The changed columns are numerical. |
| Signed exchange | The [selected arms](../../manuscript/sections/app5.tex#L207-L229) are intervals in distinct intact hosts, each requiring [at most two new endpoint readings per measure](../../manuscript/sections/app5.tex#L8-L19). Read them once throughout the selected class, or on all rows at terminal depth, costing $O(k)$ new queries. Reuse their readings for every candidate. Each target's backup was read at its own label and at the common destination. The two hosts are public. Therefore a swap into any two permitted labels, including a target already at the common destination, has all required values. |
| Selecting and paying | Computing optimal matchings, losses, certificate counts, heavy ranks and the score of every hypothetical table adds zero queries. Pay only the winner, with one ordinary grant pass. Read at most a constant number of selected failed pieces in all rows. |

An exploratory endpoint from an unselected signed comparison remains local to that test. Only the selected witness and the physical winner receive [the endpoint and grant charges](../../manuscript/sections/app6.tex#L1143-L1184). In particular no all-row read is performed per possible assignment, pivot or sign. Along either attempted layout, $km=O(A_{j-1})$ by [the schedule](schedule.md). The remaining reading costs use the same incoming audiences and frozen ancestor bounds as the rest of that launch. The combinatorial enumeration can be exponentially expensive. The query objective counts individual Robertson–Webb calls only.

### R1 comparison with the experimental manuscript

| Change | Retire | Charge or retain |
|---|---|---|
| Common numerical selector | `A.median`, `A.simple`, `A.signs`, `B.range`, `B.pendant` | Add `A.best` and `A.pivot`. Keep the division, rank and terminal progress rules. |
| Single pivot and movable proof | `P.median`, `P.path`, `P.half`, `P.count` | Add `P.sharedcount`, `P.insert`. Keep `P.signs` for the terminal comparison and both signs at a common pivot, `P.cycle` for the three-neighbor argument, `P.flat` for the dense minority proof and `P.head` for the protected extreme. The earlier proposed `P.bad` is unnecessary. |
| One neutral decision, delayed thresholds | `A.joint`, `P.joint`, `B.flat`, `I.fees` | Keep `A.fees` for the front and back posts, `B.mate` for the uniform neutrality decision, `P.front` for the wrong-bit comparison and `A.support` for the fresh optimum. Charge `P.repost` for the aggregate shortfall estimate despite a potentially large physical change. |

This slice proposes **13 retirements and five additions**, a net eight. This includes a distinct rule for choosing the minimum-range pivot. The three former fee-release items belong to the settlement audit alone. The old per-label and total fee handoff loses all three uses, including neutral verification and significant settlement. The local bound $m'q/4$ concerns a perturbation of one assignment objective. No list of front rates or corresponding promise survives. The count for `B.flat` assumes the identical decision, pretrial layout, significance settings and calibrated computation in both neutral stock cases. A separate comparable placement path would forfeit that credit.

The greedy changes save no extra points. `A.panel`, `A.heads`, `B.heads`, `P.heads` and the nonneutral angle duties and `P.topup` remain. The separate retirement of `A.topup` belongs to [the reserve audit](movable.md#precision-and-charges). A stricter count can charge an additional proof for coupling two strict majorities and a rule for forming a second shifted table. The algebra here uses both inequalities regardless of the accounting convention.
