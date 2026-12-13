# Precision and physical returns under the combined trial

This audit covers the [fixed-trial proposal](../two-child/README.md) through the output of a genuine division test. The calculations assume the stated stock, audience, graph progress and physical payment lemmas. They give a simultaneous choice of tolerances for the modified returns, including nested tests. They leave the market and compiler arguments separate.

## Two corrections

**Choose the bits early.** The [front placement](../two-child/placement.md#1-neutral-pairs-with-no-fees) needs the threshold bits before cutting bases. Choose $a_s$ then, with the stated gap, and keep that choice fixed or reproducible from the frozen data. Delay its numerical application to the front objective and the new orientation until the calibrated exit. The [block argument](../../manuscript/sections/app5.tex#L784-L797) would be invalid if one could freely change thresholds at the end. On a four-reader cycle with label neighborhoods $01,12,23,30$ and scores $(0,0,g/5,g)$, both $g/8$ and $g/4$ satisfy the separation condition. Label $01$ is neutral. Label $12$ is mixed for the first choice and monochromatic for the second. The charge for computing the bits is unchanged.

**Keep the attaining row and demand type with the mark.** In the [two-step reserve calculation](../../manuscript/sections/app6.tex#L677-L701), remember the first attaining row and its demand type at the winning position. If several types tie use a fixed order. A signed source compares against the spare and keeps at least half of that row's discrepancy. Replace the attainer only if a signed extension mark is strictly later. An arbitrary other row tied at the first endpoint need not belong to the signed class. This rule gives $C_3=2$ in the bound $R_a\le C_3 K_t z$ at the final attainer $a$, and $C_3=1$ suffices for a nonsigned source. All demands are still covered by monotonicity. A zero demand always uses the starting endpoint, so a nonempty reserve has a positive attainer.

## A probe with no fractional refund

Keep the [fixed angle probe](../two-child/settlement.md#one-fixed-probe-instead-of-opposite-layout-records), its signed diagnostics and its spare host. At the calibrated exit the unspent account is exactly $C$, positive in every row. Save the actual holdings and the source matching $M$ before the probe. The probe $Z$ is intact, its host is eligible, and its defining reference $r$ satisfies

$$
v_r(Z)=a c_r,\qquad a=\frac{e_{\rm in}}{16kN^6},\qquad c_i=v_i(C).
$$

1. Move the entire host to **the label $M(r)$ held by the reference**, using a dedicated eligible backup swap if needed. Excise $Z$, leaving an unspent account $C\sqcup Z$ with no promised rates.
2. Test the indicator of $Z$. Its normalized means are $x_i=v_i(Z)/(c_i+v_i(Z))$. If the range exceeds $a/8$, return this measured allocation with $M$ and no installed deletions.
3. Otherwise undo the excision and host move. Since $x_r=a/(1+a)$ and $a\le1/16$, every $v_i(Z)$ lies between $ac_i/2$ and $2ac_i$. This gives exactly the bounds used for conversion and nomination in the [fixed-probe argument](../two-child/settlement.md#one-fixed-probe-instead-of-opposite-layout-records).

For step 2 the [backup estimates](../../manuscript/sections/app5.tex#L894-L926) bound the change of a comparison caused by the entire host move by $20\eta c_i$. The excision can hurt only the matched holder $r$. Every other row either sees a rival lose value or is unaffected. The extra loss in row $r$ is precisely $ac_r$. If the initial shortfall is at most $15\epsilon c_i$, the final shortfall on the enlarged account is at most

$$
 (15\epsilon+20\eta+a)c_i\le 16\epsilon(c_i+v_i(Z))\le t_h(c_i+v_i(Z)).
$$

The parameter choices below ensure both inequalities. A different reader can value $Z$ arbitrarily highly relative to $C$. This only helps the comparison. The original backups and readings suffice. A passed probe restores the old allocation exactly, including any displaced backup. Earlier signed exchanges and failed transfers terminate or restore their moves before this opportunity.

This eliminates the [single-interval minimum-share calculation](../../manuscript/sections/app6.tex#L845-L855) even on a literal reading of its proof obligation. The **two-interval** refund after failed compensation is independent. The version audited here keeps that general refund charge, and the probe rule and proof. The previous score already claimed the opposite-layout retirement, so there is no extra point here.

## A simultaneous choice of tolerances

Let $k$ be the live population, $N=1000k$ and $\tau_0=N^{-T}$. Take $T>A+20$ and $T\ge40$ after fixing the [summed support allowance](../../manuscript/sections/app3.tex#L51-L63). For nesting depth $h$, $t_h=8^{-h}\tau_0$. A genuine entrance has $h=0$ regardless of graph scale. Increase the large-phase cutoff so $8^{H+1}\le N$. Bounded populations use the direct terminal level. In all cases $t_h\ge\tau_0/N$.

Fix a sufficiently large **absolute** integer $B>T+40$, and put $\sigma=N^{-B}$. Use $P=\sigma^{-1}$ as a generous upper bound on list factors, local multiplicities and the number of logical payment runs. Here $\sigma$ is a scalar. Use a working error $\epsilon=\sigma$, which is at most $t_h/10^6$.

The [size argument](../../manuscript/sections/app3.tex#L217-L232) and [fixed schedule](../two-child/schedule.md#paying-for-every-attempt) give fixed polynomial bounds before choosing accuracies. In particular there are $O((\log(2K))^2)$ attempted nodes, ordinary grants and recuts are counted separately, and a retained refund adds a bounded number of rate regions. Old physical seams without a rate change are excluded. One new two-measure rounding contributes $O(1+\log(1/\nu))=O(1+B\log N)$ terms and its search cells are local. Thus the bounds needed here have the form $c N^p(1+B\log N)^q$ for absolute $c,p,q$ independent of $B$. Increasing $B$ once makes $P$ dominate these bounds for every $N\ge1000$. The compiler exponents are chosen subsequently. A true daughter starts with its physical residue and no inherited trial statistics, even if its order contains many old recorded seams.

| Parameter | Choice |
|---|---|
| Compensation tolerance, density floor | $\theta=\sigma^6,\quad \rho=\theta/4$ |
| Signed comparison, failed compensation small-share cutoff | $\nu=\sigma^{12},\quad d=\sigma^{22}$ |
| Comparable, neutral and fixed placements | $e_C=\sigma^4,\quad K_C=\sigma^{-24},\quad q=\sigma^{34},\quad\chi_C=N^{12}q$ |
| Outer neutrality | $e_{\rm back}=\sigma^{46}$ |
| Movable head | $e_M=e_C,\quad K_M=K_C,\quad\chi_M=\sigma^{56}$ |
| Inner angle, probe, nomination scale | $e_{\rm in}=\sigma^{65},\quad u=e_{\rm in}/N^6,\quad a=u/(16k),\quad h_D=u/N^8$ |
| Fine nonneutral angle | $e_D=\sigma^{72},\quad K_D=\sigma^{-100},\quad\chi_D=\sigma^{110}$ |
| Near stock, raw readings, conversion checks | $\eta=\sigma^{125},\quad \delta_{\rm raw}=\sigma^{260}$, use $\delta_{\rm raw}/6$ per prefix in private decoding |
| Successful compensation share range, significant grant tolerance | $\omega=\sigma^{300},\quad\delta=\sigma^{310}$ |
| Private fit error cap | $\delta_{\rm cap}=\sigma^{320}$ |

Use $\lambda=\rho e$ with the appropriate branch values $e,K_t,\chi$. Use the comparable settings for all neutral pairs, including fine stock. Drop the old requirement $kP\chi\ll\alpha$ on neutral fine pairs because [wrong bits are checked against the new optimum](../two-child/placement.md#at-the-calibrated-exit-only). The movable case has no back error and has its own trigger set before $e_{\rm in}$. The one-host probe above is used only with nonneutral fine angles.

### Bounds for every population

All exponents in the table are independent of the graph scale and of measured gaps. For example $N^{12}\sigma\le1$ and $16kN^6\le N^8$, so $\sigma^{66}\le h_D\le a\le\sigma^{65}$. With $C_3=2$, direct substitution gives

$$
 \nu\le\epsilon\rho,\quad d\le\theta/4,\quad
 \frac{P}{K_t}\le\epsilon\lambda,\quad
 C_3 K_t\chi\le1/100,\quad
 4C_3P\chi\le\epsilon,\quad
 \omega\le\min(\lambda,K_t\chi),\quad
 \delta\le\epsilon\lambda/4 .
$$

For example $P/K_D=\sigma^{99}$ while $\epsilon\lambda_D=\sigma^{79}/4$, and the largest $C_3K_t\chi$ is at most $2\sigma^9$. Moreover $k e_{\rm back}\le\epsilon\lambda_C$, $e_{\rm back}\le q/(240k(k+1))$, $4C_3\chi_M<e_{\rm back}$ and $e_{\rm in}<\chi_M/400$. On the angle route $k(e_D+4C_3P\chi_D)<h_D/1000$. The two initial probe losses satisfy $20\eta+a\le\epsilon$. If the probe passes, the calibrated posting error plus dropping the old tail costs at most $12e_D+4C_3P\chi_D$ per row, well below $a/(8k)$. The nomination signal after the probe test is at least $a/2-4C_3P\chi_D-4e_D>a/3$ in $C$ units.

For a funded exchange let $\Lambda=\chi/(6.4\cdot10^9(k+1)^5)$ as in [the selector](../two-child/placement.md#3-one-numerical-selector). We have $20k e_0\le\Lambda$ for the applicable stock diameter parameter $e_0$. Indeed $20k\cdot6.4\cdot10^9(k+1)^5\le N^{12}$. The comparable trigger is $N^{12}q$ and both remaining triggers exceed $N^{12}\eta$. This also covers the movable threshold and the terminal comparisons. The normalized support bound $k^3(t_h+2/K_t+40 e_0+\Lambda/k)$ is less than $1/4$. For calibrated placements use $\kappa=\beta(g)/(4k)$ with $\beta=e_{\rm back}g/q$ and $g\in\{\eta,q\}$, or $a/8$ for nominated edges. The [aggregate support proof](../two-child/placement.md#at-the-calibrated-exit-only) costs at most $k(15k\epsilon+k^2e_{\rm back}+kq/4+\kappa)$ for the neutral procedure. Reorienting comparable cycles adds at most $4kq$ per row before the ordinary support estimate. Each bound is below $1/4$.

**Setup and reserve.** All tests use current entrance units. The [stock cutoff](../../manuscript/sections/app5.tex#L856-L912) either diagnoses a difference or satisfies $c_i\le4\delta_{\rm raw}/q$. All debits on an originally supported favorite, including conversions and any cutoff withdrawal, total at most $100P\delta_{\rm raw}/q<F\tau_0/(4N)$. Indeed each small grant misses its cap by at most $2\delta_{\rm raw}$ and the large base carries at most a local multiplicity times this tolerance. The summed bound uses $P$ for those multiplicities and converted terms together. There is no inherited matched deficit after shifting prices. Every modeled slot has value at least $F/2$ and all converted rival deficits are nonnegative. Thus the first child enters within $\tau_0/N$. A second child uses the first continuation at its unchanged child depth.

If an equal-reference discrepancy exceeds $F/(100k K_t)$, one of its two arms differs from the reference by more than half this threshold in entrance units. Use the entrance exit before demanding the reserve, also on the one signed extension. The two remaining nonsigned sources require at most $\max(\delta_{\rm cap},2\delta_{\rm raw})K_t<F/(100k)$ on the ordinary reserve, with the larger private fit handled by its early payment. An insufficient reading of a reserved payment grant for the attainer likewise differs by an inverse power from its reference value. Only the retained demand of its own attainer needs the upper bound. All other rows need the lower bound obtained by monotonicity.

## Composition with the return contract

At the terminal level set $t=0$ and otherwise $t=t_{h+1}$. Keep [the single inequality](../two-child/settlement.md#the-contract) on the full frozen entrance, including old rivals when returning a new division. For an earlier deletion and a measured second child let $T'$ be the first tail value and $s$ the final effective value in the same modeled units. The rival receives at most $T'-s$, including promises. The matched lead stays at least $(2-t)T'-(T'-s)-ts=(1-t)(T'+s)$. This works unchanged for a null return or completion with $s=0$. For a second child preserving the graph change it gives at least $(2-2t)s$. Pool after this calculation. Use actual incoming grants for all further comparisons.

Write $s_i$ for inherited effective value and $E_i$ for raw value. The inherited part of the error is at most $2ts_i\le t_h s_i/4$. Since $\nu E_i\le\epsilon s_i$ and $P\widehat D_i\le\epsilon\lambda R_i$, the [transfer estimate](../two-child/settlement.md#one-transfer-test) yields the following additional bounds. For a measured or null return drop the nonnegative installed-deletion term in the target.

| Exit | Physical account that supports the return | Additional error |
|---|---|---|
| Compensation succeeds | Inherited $E$ and its old rates, plus plain $C$ and $R$ | At most $3\epsilon(s_i+c_i+R_i)$ by the [boundary shifts](../two-child/audience.md#withdrawal-by-sliding-boundaries). |
| Compensation fails | Switch entirely to the source. Retain its $E$ and old rates, plus the new two-host refund on $D=C\sqcup R\sqcup Q$ | At most $3\epsilon(s_i+\Delta v_i(D))$ since $\Delta\ge\theta/2$ and $20q\le\epsilon\rho$. |
| Significant, including after restoration | Restore the current transfers and hosts. On a passed common grant the remaining account is exactly $E$ | At most $3\epsilon s_i$ since $c_i+R_i\le s_i/\lambda$ and the pass adds at most $2\delta(s_i+c_i)$. |
| Significant grant failure | Undo that pass, retaining $E$ with its old rates and plain $C$ | At most $2\epsilon s_i$ before the pass. The failed grant or $C$ has an indicator gap greater than $\delta/2$ on this account. |
| Funded replacement | Drop old rates on $E$ and save the compensated allocation on the plain $E\sqcup C\sqcup R$ before swaps | At most $5\epsilon$ times this raw value since the loss from dropping rates is at most $E_i$. Restore the saved copy on payment failure. |
| Calibrated replacement | Undo compensation, drop rates, grant $E$ to its designated label and save with exactly $C$ unspent | The full shortfall including inheritance is at most $15\epsilon c_i$ since $E_i\le4e c_i$ and $P\widehat D_i\le4C_3P\chi c_i$. Restore **all** arms and the matching on payment failure. The probe above fits separately. |

These bounds are below $t_h$ times the corresponding remaining values. Each earlier true deletion also has its own fixed witness. A lead of $(2-t_h)s_i$ at a graph or continuing return covers every future addition to the rival. The [witness chain](../../manuscript/sections/app5.tex#L22-L38) then covers closures across real divisions. No later trial is permitted to rearrange old fixed grants.

**Nullity, completion and plateaus.** Check exact zero totals before division by any account value. A null effective row is raw-null by the uniform floor, and all displayed errors in that row vanish. Complete when every row is null and use the ordinary mixed-null division otherwise. In a significant lift every $s_i>0$, which rules out a source completion or null certificate because the source representatives are named incoming readers. If a cutoff row is null use the fixed placement. A positive calibrated exit requires $c_i>0$ in every row. Reuse every selected endpoint through restoration and recutting, as in [the handoff check](../two-child/handoff.md#endpoints-plateaus-and-cost). Equal-value cut answers can bound an interval valuable to other rows. All arguments here use its recorded readings and monotonicity. For bounded sizes the [endpoint audit](../two-child/leaves.md) uses no positive gap for a single reader. With two positive readers there is either a graph split or all four edges, and the same numerical bounds apply, even to the length-zero terminal path.

## Minimum gap and compiler interface

Request the next tolerance $t_h$ and use the [tail choice](../../manuscript/sections/app5.tex#L168-L183) with supported slack at least $\sigma^{320}$. This lower bound follows from the early price cap, the triggered price signal, $\Lambda/k$, $\kappa/k$ or $a/(8k)$ as applicable. With at most $P$ logical runs the reference tail has size at least $\sigma^{321}$ and the failed reading threshold is at least $\sigma^{323}$. An inherited measurement that passes settlement keeps the exact same effective indicator means for its named representatives. There is no multiplication by a density factor at each lift.

A common conservative lower bound on every **fresh** witnessed range in the account actually returned is $\sigma^{325}$. For payments use the previous bound. For the two compensation screens use $d\theta/8$ and $\omega$. For the common grant pass and probe use $\delta/2$ and $a/8$. For setup use the raw or prefix check, cutoff discrepancy, or excessive-demand check above. No free choice of a still smaller payment or test tolerance is needed.

At the genuine division the [effective-to-physical conversion](../../manuscript/sections/app5.tex#L95-L121) still applies once. For $k\ge2$ the measured margin is at least $\rho\,\sigma^{325}/(1000k(k-1))\ge\sigma^{333}$. The ordinary null and component constructions already have larger fixed margins. The [one-matching construction](entrances.md#obtaining-the-invariant-at-a-genuine-entrance) attains the same conservative lower bound after shrinking all virtual corrections to total at most $N^{-10}$. For the [original compiler parameters](../../manuscript/sections/app5.tex#L650-L666) one can thus take $L_0\ge1000$, $b_0\ge333B$, $T_0\ge T$ and choose the downstream precision after them, subject to the separate compiler proof. This audit supplies its ordinary-plan inputs and makes no assumption about the magnitude of a measured gap returned by a child.

The accompanying exact arithmetic program checks selected bounds for $N\ge1000$, $T\ge40$, $B\ge T+41$, and tests the probe at sharply different and zero valuations of its prefix. For a monomial $c N^p\sigma^s\tau_0^t$, reducing a bound to evaluation at $N=1000,T=40,B=81$ requires $s\ge0$, $s+t\ge0$, $p-81s-40t\le0$. The program tests these signs on each ratio before using it. The reduction from the mathematical argument to the selected numerical inequalities remains a separate review task.
