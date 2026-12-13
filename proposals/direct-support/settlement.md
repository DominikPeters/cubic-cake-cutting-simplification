# One physical account after compensation

This is the main change. Start with [physical settlement](../physical/README.md#how-to-compose-the-physical-version), including its two trials, the physical three-piece repayment and no outstanding refunds. Combine [stock through zero](stock.md), [unclipped deficits](prices.md), [calibration by value](funding.md), [direct comparisons against the spare](alignment.md) and [ordinary supporting prices](support.md). The instructions here take precedence over the standalone variants.

The layout left after compensation or repayment is the one we use. A single test decides whether to pass on the child's result. Otherwise all available moves compete on one table of holdings and one remaining piece. There is no instruction to decide what kind of error won a reserve, or whether the remaining cake should fund an exchange or a calibrated placement.

## Parameters

Write $C$ for the calibration piece, $c_i=v_i(C)$, $E$ for the trial's held piece, and $R$ for the discrepancy reserve. Subscripts denote values in incoming entrance units. Use the [compiler precision table](../compiler/precision.md#a-simultaneous-choice-of-tolerances) with the following substitutions throughout the physical proposal. Here $N=1000k$, $\sigma=N^{-B}$, $B>T+40$, $T\ge40$, $P=\sigma^{-1}$ and $\epsilon=\sigma$.

| Quantity | Choice |
|---|---|
| Weight of $c_i$ in the transfer tolerance | $\xi=\sigma^{70}$ |
| Small-share cutoff after failed withdrawal | $d=\sigma^{100}$ |
| Fine nonneutral angle signal used in the proof | $\chi_D=\sigma^{180}$ |
| Near-stock threshold | $\eta=\sigma^{200}$ |
| Reuse threshold $\lambda$ | $e_D=\sigma^{72}$ on fine nonneutral angles, $e_C=e_M=\sigma^4$ otherwise |
| Paid slack at every fresh payment | $s_*=\sigma^{320}$ |

Keep $\theta=\sigma^6$, the [sample fraction](../physical/refunds.md#inputs-and-supply) $p=\sigma^{14}$, $\nu=\sigma^{12}$, $q=\sigma^{34}$, $e_{\rm back}=\sigma^{46}$, $e_{\rm in}=\sigma^{65}$, $\delta_{\rm raw}=\sigma^{260}$, $\omega=\sigma^{300}$, $\delta=\sigma^{310}$. Write $K_t$ for the reserve multiplier, $\sigma^{-100}$ on the fine angle route and $\sigma^{-24}$ elsewhere. The other proof thresholds are $\chi_C=N^{12}q$ and $\chi_M=\sigma^{56}$. The large phase size is $K$, unrelated to $K_t$. The physical version has no density multiplier in front of $E_i$. No use of the former $\lambda=\theta e/4$ remains in the rules below.

## Select a reader, without a demand type

Keep the early large-fit exit. Otherwise, for each row take

* $D_i$, the maximum absolute signed discrepancy in [the two layouts](alignment.md), retaining an attaining pair and its layout in that row,
* $b_i$, its private fitting bound, and
* $x_i$, the [movable demand](../two-child/movable.md) on the offered audience, zero off it or when no such stock was prepared.

Include the empty pair of value zero with a fixed source in the diagnostic list for every row. Break ties by fixed order. A genuine reference-null arm with positive disagreement beats the empty pair. All quantities entering the original excessive-discrepancy check are still checked. An excessive comparison with a numerical term gives the physical indicator described in [the calibration argument](funding.md#excessive-discrepancies-on-the-entrance).

Mark $K_t\max(D_i,b_i,x_i)$ on the reserve host in every row. Start with an attaining reader $a$ at the latest mark. **Always take that reader's diagnostic pair and its source**, even if $D_a$ is smaller than the other two quantities. Keep the opposite trial. Read that pair's signed differences $z_i$ throughout its selected class, zero off it. The empty pair contributes zero throughout. As usual, test for excessive differences, then extend to cover $K_t|z_i|$ once. Replace the attaining reader only on a strictly later endpoint. Keep the selected pair and source unchanged during extension. A zero request uses the starting point.

The final prefix obeys
$$
 R_i\ge K_t\max(D_i,b_i,x_i,|z_i|),\qquad
 R_a/K_t=\max(|z_a|,b_a,x_a). \tag{1}
$$
Indeed before extension $D_a=|z_a|$ for the first attainer by the direct comparison. If the endpoint stays put, that reader still attains the maximum. At a strictly later extension the new reader attains its signed target exactly, and monotonicity covers its three old demands. Ties, plateaus and an empty reserve are included. No assumption on an unrelated reader tied at the original mark is used. A positive signed discrepancy arises only in a substituted class or the terminal class, as in the [progress proof](../compiler/progress.md#remaining-cases-and-composition). In an unchanged class there is no opposed comparison. When an empty pair has no eligible positions, its only effect is the unchanged candidate.

The two-layout maximum still guarantees the comparison errors on either layout. The reserve cap, grant size test in the attaining row and signed extension use the old query and precision allowances. Changing the source is harmless even if its only role is to supply intact hosts after a failed withdrawal.

## One account

Perform the usual [boundary shifts](../two-child/audience.md#withdrawal-by-sliding-boundaries), now testing
$$
 |v_i(Q_t)-(t/k)R_i|\le\theta(\xi c_i+R_i+v_i(Q_t)).
$$
Leave the shifts in place on success. The old substitution bounds the deviation from a common debit by $6\theta(\xi c_i+R_i)$ per label, hence $12\theta(\xi c_i+R_i)$ per comparison. For zero reserve make no shifts. On this route $U=E\sqcup C\sqcup R$.

On failure undo the incomplete shifts and switch to the source layout with its own matching and $E$. Carry out the [three physical payouts](../physical/refunds.md#physical-grants). Use its actual remaining $U$, containing $C$ and $E$, and **leave the payouts in place**. As before $D=R\sqcup Q$ denotes the two removals in this paragraph, unrelated to the earlier $D_i$. The failing reader $f$ satisfies
$$
 |Q_f-wR_f|>\theta(\xi c_f+v_f(D)).
$$
The $R$-share separation on $D$ is still greater than $\theta/2$, so the same payout and sample estimates hold. Put $\gamma=d\theta/100$ in the [four-indicator screen](../physical/refunds.md#accuracy-and-the-share-test). On a pass the sample plus third prefix $B'$ satisfies $p v_i(D)\le v_i(B')<dU_i$ as before. Since $\theta\xi c_f<v_f(D)$,
$$
 c_f/U_f<d/(p\theta\xi)=\sigma^{10},\quad
 c_i/U_i<\sigma^{10}+\gamma,\quad
 E_i/U_i\ge1-\sigma^{10}-\gamma-d-d/p>1/2.
$$
Here $U_i>0$ is assumed only after the null exits below. Also $R_i/U_i\le d/p$, using the recorded original value of $R$ even if parts have been paid out. The smaller $d$ matters. Keeping the old $d$ would fail to prove the displayed bound.

In both cases use the actual matching and allocation just reached as the saved state. Write $b_{i\ell}$ for the bit indicating a proposed deletion and $t=t_{h+1}$, or zero at terminal completion. Let $A_{i\ell}$ be the lead of the matched label over an entrance rival in that state. Write $v_0=k e_{\rm back}$ on neutral placements and zero otherwise. The [physical transfer](../physical/transfer.md#counted-version) on the appropriate layout gives
$$
 A_{i\ell}\ \ge\
 (2b_{i\ell}-2t-\nu)E_i
 - (P/K_t) R_i - v_0 c_i -
 \begin{cases}
 12\theta(\xi c_i+R_i) & \text{successful withdrawal},\\
 30q c_i & \text{physical repayment}.
 \end{cases} \tag{2}
$$
For the first line the shift cost applies also to the unshifted posted table, omitting $v_0c_i$ there. For the second, each payout preserves its target reader's value of the matched label and weakly decreases a rival's value for every other reader comparing against that label. Only the whole-host exchanges can cost a comparison. This proves (2) **also with the guard bit one**, even after the three payouts. Neither operation touches the source $E$ used in that line.

Dropping the guard in (2) gives shortfall at most $(2t+6\epsilon)U_i\le t_h U_i$ on both accounts. On repayment use $U_i\ge E_i+c_i+p v_i(D)$ and $P/(pK_t)\le\sigma^9$. Thus first make the ordinary all-null completion or mixed-null return, with exact favorites in the null rows. On positive rows perform the four-indicator screen above for repayment, and the ordinary [share screen](../two-child/settlement.md#successful-compensation-or-no-reserve) on $E,C,R$ for success. A failed screen returns the corresponding measured account, with the frozen entrance graph reinstated.

## The one decision after the screens

Keep the trial outcome exactly when
$$
 E_i\ \ge\ R_i+\lambda U_i \quad\text{for every row}. \tag{3}
$$
This always holds after a passed repayment screen. Otherwise the screen passed on $E,C,R$ and we proceed to the common candidate family below.

When (3) holds, give the labels equal reference shares of **all** $U\setminus E$ in the ordinary block order. Use any reader positive on that piece, or distribute it arbitrarily if all are null there. For every entrance incidence test that the grant is within $\delta U_i$ of $(U_i-E_i)/k$. On failure undo just this grant pass, keeping the saved state on $U$. The failed grant or $U\setminus E$ separates two readers on $U$ by more than $\delta/2$ exactly as in the [original argument](../two-child/settlement.md#significant-grant-pass).

On success the new comparison error is at most $2\delta U_i$. For the first line of (2), use $R_i\le E_i$, $U_i\le E_i/\lambda$, and $v_0=0$ on fine nonneutral angles. In particular $12\theta\xi/\lambda\le12\sigma^4$, $v_0/\lambda\le k\sigma^{42}$ where applicable and $2\delta/\lambda\le2\sigma^{238}$. For the second line use $U_i<2E_i$. Thus the lead after the pass is at least $(2b_{i\ell}-2t-6\epsilon)E_i\ge(2b_{i\ell}-t_h)E_i$ in both cases.

Every $E_i>0$ here. A completion or a null modeled reader is impossible since its incoming representative would have $E_i=0$. A continuing or graph outcome keeps the entire verified graph change, including a first child's deletions. A measured outcome retains the original statistic on the unchanged physical $E$. No earlier withdrawal or physical payout is undone to reach this point.

## Otherwise make one payment

When (3) fails, keep the saved allocation on $U=E\sqcup C\sqcup R$ with no reversal of successful shifts. Write $p_i=c_i/U_i$, $r_i=R_i/U_i$, $l_i=E_i/U_i$. All three ranges are at most $\omega$. Use actual $U$ units throughout. Prepare the following alternatives from the existing numerical data.

* Include the unchanged physical base. Include both orders of each eligible [signed move](../compiler/progress.md) from (1), and every [movable position](../two-child/movable.md#one-payment-on-the-compensated-account) available in the prepared stock. Move the physical parts only, with [the numerical-term correction](funding.md#use-the-physical-scores). The empty pair can use the unchanged base, and a nonempty reference-null arm is still an arm.
* On a neutral layout include one [reoriented table](../two-child/placement.md#at-the-calibrated-exit-only). Recompute both posts on the compensated allocation. For pair $s$ with preselected threshold $a_s$ use $\max(P_{is}/U_i-a_s p_r,Q_{is}/U_i)$ at the front, where $r$ is the stock reference and arm values are in entrance units. Use the lower of the two arms in $U$ units at the back. Optimize this table and give each front holder its maximizing arm. As before, the actual payment uses the actual physical table after orientation. The deduction $a_s p_r$ is common to all rows, including when some $p_i$ vanish.
* On a comparable nonneutral layout include the orientation maximizing the number of packed cycles with absolute alternating weight at least $\beta/4$ in actual $U$ units. On a fine nonneutral angle layout the existing base already has the orientation from the trial.

Give priority to a graph failing matching coverage. Otherwise maximize the entire [retained leaf bound](../two-child/schedule.md#counting-retained-payments)
$$
 S_j+\frac{e-e'}K+\frac K L\log_2(e/e'),
$$
where $e,e'$ are entrance and successor edge counts. Keep the public, heavy rank and certificate terms in $S_j$. The edge terms are already summed in that proof. Rational coefficients allow comparison by clearing denominators and using integer powers. Use a deterministic first choice for ties. For the bounded direct terminal use $K=k$, $L=\lceil\log_2(2k)\rceil$, $w_j=d_j=1$ and the usual terminal convention for rank. A strictly positive winning score requires at least one deletion. A singleton cannot generate a positive signed or private error and its ordinary modeled completion still applies.

Use [raw supporting slacks](support.md) with the same cutoff $s_*$ on every table. Pay only the winner, checking every required entrance reading. If a payment fails, revert the attempted moves and grants to the saved compensated state on $U$, and return the same failed-reading statistic on $U$. The frozen entrance is restored. All these allocations use the same unspent piece. No piece has been granted from $E$ in advance.

### Affordability of the entire family

The unchanged table has the shortfall bound from (2). In the signed moves (1) bounds the absolute scores by $1/K_t+u$, with $u=e_{\rm in}/N^6$. In the movable ones it bounds the analogous differences by $1/K_t$. The backup error is at most $20e_0$ in each case, with $e_0=q$ or $\eta$, since $p_i\le1$. Reorienting comparable pairs costs at most $2kq$ per entry. Each bound gives total price below $1/4$ by [the standard shortfall estimate](../../manuscript/sections/prelim.tex#L94-L106).

For neutral pairs the physical table exceeds the unshifted posted maximum by at most $k\beta$ per entry, even for unbounded outliers. Its orientation matching obtains at least the shifted optimum, itself within $kq/4$ of the unshifted optimum. Thus the sum of shortfalls at a physical optimum is at most $k(2t+6\epsilon)+k^2\beta+kq/4$. Multiplying by $k$ still gives less than $1/4$. This uses the [original aggregate estimate](../two-child/placement.md#at-the-calibrated-exit-only). There is no lower bound on an individual $p_i$ in the affordability proof.

### Proof that some candidate suffices

The following cases are only in the proof. In particular the protocol never compares a discrepancy with a signal threshold.

**If $r_a\ge K_t\chi/3$**, equation (1) gives an actual witness of size at least $\chi/3$ in $U$ units. A private bound gives at least $k$ ordinary slacks of that size by [the additive fit](../two-child/prices.md#why-the-error-buys-progress) on the base, hence the edge count term alone suffices. A movable witness supplies the protected extreme of the existing head argument. A signed witness gives physical score range at least $\chi/3-u\omega\ge\chi/4$ between the attainer and its representative. This uses the screen on the same $C$ in both layouts. The [exchange proof](../compiler/progress.md) applies. None of these implications needs $l_i$ to be small once the witness is large.

**If $r_a<K_t\chi/3$**, every $r_i\le K_t\chi/3+\omega\le K_t\chi$. In all three parameter regimes $K_t\chi\ll\lambda$, in particular at most $\lambda/4$. Failure of (3) and the $E$ screen therefore give
$$
 l_i\le2\lambda,\qquad p_i\ge1/2,\qquad
 \widehat D_i\le \chi U_i,\qquad x_i\le\chi U_i. \tag{4}
$$
The zero-reserve case is included. The movable case is impossible by the observed difference larger than $e_{\rm back}c_i$ at one head. The equality and null-cutoff cases are excluded by positivity of every $c_i$. The following checks cover all remaining stock.

* **Neutral posts.** All preselected bits have the intended signs at the adjusted threshold. Indeed the absolute gap is at least $p_i\alpha-a_s\omega\ge\alpha/3$, where $\alpha=g/(30(k+1))$ and $g$ is $q$ or $\eta$. Subtract the common deduction in columns physically taking the first arm, in the proof only. Every matching using a wrong bit loses at least $\alpha/3-k\beta>\alpha/6$ by the same [wrong-bit argument](../two-child/placement.md#at-the-calibrated-exit-only). On a continuing successor every such edge is gone, since $ks_*<\alpha/6$. The block count or split follows unchanged, including publicity in enclosed calls.
* **Comparable angles.** The designated score difference is greater than $\beta/2$ after multiplying by $p_i$. Its mate straddles zero, so flipping the orientation changes the cycle sum by at least $\beta/2$. The [orientation argument](../../manuscript/sections/app6.tex#L230-L242) gives at least half passing. On each such cycle some edge has slack at least $\beta/(4k)$ by dual cancellation around the cycle. These edges are distinct and clear $s_*$.
* **Fine angles.** The [numerical tests](funding.md#calibration-and-cost) and (4) rule out a failed converted minimum since $e_{\rm in}-u>2P\chi_D$. In the modeled row $E_r\le4\lambda c_r$. The modeled gap test therefore still nominates a distinct edge on each passing cycle. Before shifting boundaries its incoming lead is at least $ac_i-P\widehat D_i$, with $a=u/(16k)\ge\sigma^{66}$. Here $r_i\le K_D\chi_D=\sigma^{80}$. Each comparison loses at most
  $$
  12\theta(\xi+r_i)\le24\sigma^{76}
  $$
  in $U$ units. Its final nominated lead exceeds $a/3$, since $a p_i-P\chi_D-24\sigma^{76}>a/3$. Meanwhile by (2) the sum of shortfalls is bounded by
  $$
  k\big((2t+\nu)2\sigma^{72}+P\chi_D+24\sigma^{76}\big)<a/8.
  $$
  Any matching using a nominated incidence loses more than $a/8$ compared with the saved matching, hence with the optimum. These incidences too disappear on a continuation. No old held cake is assigned in this argument.

Each placement has the original dense or terminal counts, now charged to the full score. For a genuine terminal with few edges the last logarithm matters. A successful splitting payment or failed reading ends the layout. A retained graph always carries the actual paid deletions, never a selected sublist.

## Precision and cost checks

The raw cutoff bounds $c_i\le4\delta_{\rm raw}/q$ and $2\delta_{\rm raw}/\eta<F-\delta_{\rm raw}$ still hold. The new fine threshold satisfies $20k\eta\le\chi_D/[6.4\cdot10^9(k+1)^5]$. The [payment and measurement scales](../compiler/precision.md#composition-with-the-return-contract) still suffice. In particular even $\beta(\eta)=\sigma^{212}$ and $\gamma=\sigma^{106}/100$ are well above the relevant smallest scales. The possible numerical arm has $u\omega\ll\chi_D$. A fresh payment can use the same lower bound $\sigma^{320}$ on supported slack, the same tail choice, and the same conservative fresh range $\sigma^{325}$. No child statistic sets a parent precision.

The spare is read locally on the [same tested lists](alignment.md#costs-and-uses). The single extension can occur even on a price-dominated mark, already inside its worst-case allowance. The [failed-withdrawal grants](../physical/refunds.md#physical-query-accounting) and their special endpoints are published. In the pass on $U\setminus E$ use the ordinary block order and cut across recorded seams. The extra interruptions on that account have only $O(1+\log N)$ public endpoints, including on a successful lift after repayment. Publish them as for a measured repayment. Each new internal boundary has the same adjacent audiences and pooling rule as for the pass on $C$. The same holds for a payment on the whole $U$ after successful compensation, already covered by the funded-payment audit. Only numerical alternatives are added. All attempted and rejected launches fit the [same cubic sum](../compiler/queries.md#summing-the-attempts).

## What remains

The proof that the compensated state is safe on a failed test is indispensable. A failed withdrawal still switches layouts and uses physical repayment. A failed final payment still undoes the attempted moves. Previously closed comparisons still require guards. The high-rank division routine is unchanged. The savings concern only the decisions between sources of progress, the price forcing, and the local stock and comparison rules. See the [combined accounting](README.md) and [checks of the inequalities](check_settlement.py).
