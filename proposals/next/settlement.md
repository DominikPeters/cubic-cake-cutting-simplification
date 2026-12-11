# One inequality per comparison and one fixed probe for angles

This is a proposed replacement for [the previous audit](../pass30/report.md#L143-L200). It uses the [two-child schedule](schedule.md), including its rule that the second child receives exactly the first child's surviving graph. It assumes the manuscript's entrance shift, available stock, private upper prices, physical payment and local progress lemmas. The argument here concerns lifting and inspecting a stopped trial. It does not verify those independent lemmas.

Three changes matter.

- A single bound on each entrance comparison supplies both the next matching and all surviving witnesses. A significant return only needs a grant pass on the calibration cake.
- Every new measured return can use an indicator on its actual unspent account. No recursive statistic changes density.
- One designated prefix in a spare that is intact in **both** layouts replaces both kinds of opposite-layout interval record. Even on a nonneutral cycle, the retained layout finishes the calibrated exit. The second layout is still used for signed exchanges and failed compensation.

## The contract

Keep the [three kinds of division](../../manuscript/sections/app6.tex#L361-L383). Use the current population $k$, $N=1000k$ and the manuscript's small entrance tolerance $\tau_0$. Count the number $h$ of *enclosing speculative calls*, starting at zero at each genuine invocation, independent of which graph scale it enters. Put $t_h=8^{-h}\tau_0$. An invocation receives a matching within $t_h$ in its residue units. Require that the first child's converted table be within $t_{h+1}$. The second child has the same depth and takes the first child's continuing state as is. A new genuine invocation again uses $t_0$. This avoids requiring a tighter tolerance merely because the actual graph has become sparse.

Write $E$ for the returned held cake, $g_\ell$ for its refund rates, $w=1-\sum g_\ell$ and $s_i=\int_E w\,dv_i$. Write $V$ for the table of all fixed holdings including those refunds. For each entrance edge $i\ell$, let $b_{i\ell}$ be one exactly when the return installs its removal. Require

```math
 V_{iM(i)}-V_{i\ell}\ \ge\ (2b_{i\ell}-t_h)s_i. \tag{1}
```

- A continuing or graph return has no refunds, so $s_i=v_i(E)$. The positive guard $2-t_h>1$ covers every possible later addition to a removed rival. Unmarked cross-component comparisons stay open.
- A measured or null return reinstates the entrance graph and sets every $b$ to zero. A completion uses $E=\varnothing$ and must give actual favorites over the entire entrance graph. Zero-value rows satisfy (1) without normalization.
- A measured return points to one recorded set with separated normalized means in the **effective** measures $w\,dv_i$. A set may comprise several recorded runs. At the genuine division one still converts the fractional plan to physical rates by [the original formula](../../manuscript/sections/app5.tex#L95-L113). That step converts rates after finding the separation.

Take $\tau_0$ sufficiently small that $k\tau_0$ meets the summed support allowances at every level, as in [the precision setup](../../manuscript/sections/app3.tex#L51-L63). One can impose $k\tau_0\le N^{-(A+1)}$. Every fresh successful [physical payment](../../manuscript/sections/app5.tex#L168-L183) supplies (1) with its thirty-tail guard by requesting next accuracy at most $t_h$. On **every** entrance exit or failed setup test, restore the original unshifted holdings, residue and input matching. In particular, do this after computing an optimal matching and its price shift, on a failed conversion, and on a failed immediate private-price payment. An optimum by itself need only have row shortfall $kt_h$. Use the shifted optimum for the converted child entrance only. A successful immediate payment has the same fresh-payment accuracy as above. A direct modeled completion has zero shortfall.

### Two successive children

Before pooling, take one modeled row, with $t=t_{h+1}$. If only one child ran, (1) holds with error $t$. If two ran, every rival still present at the second entrance satisfies that child's inequality. For an earlier deletion let $T$ be the row's value of the first tail. The first matching beat it by at least $(2-t)T$. Its witnessing label is an entrance edge of the second child. The final matching is within $ts$ of that witness or better, even if the witness itself has since been deleted. Its value can only have increased. The rival receives at most $T-s$ including refunds, since all new awards come from that tail. Thus the new advantage is at least

```math
 (2-t)T-(T-s)-ts=(1-t)(T+s)\ge (2-2t)s.
```

This proves (1) with error $2t$ for the union of both sets of deletions in a continuing or graph outcome. The same inequality gives affordability over the original entrance on a measured, null or completed second outcome. Reinstating the earlier removals in that case only drops a nonnegative term from the target. The matching in every case uses surviving edges.

Now [pool the new private grants](../../manuscript/sections/app6.tex#L1091-L1098) in each entrance class, preserving the value of each label in its common modeled measure. Leave public grants, fixed old holdings and $E$ in place. Thus every modeled entrance comparison survives. The inequalities involving $T$ were needed only before pooling. The incoming audit uses the **actual recut** pieces. It never assumes containment of a recut individual grant in a former tail.

## One transfer test

Apply the [cap and deficit identities](../../manuscript/sections/app6.tex#L446-L493) and the unshifted variant below of the [front terms](../../manuscript/sections/app6.tex#L527-L544). In each incoming valuation select the greatest violation of the adjusted comparison (1) with $2t$ on the right in place of $t_h$, across the entrance edges. Do this separately for each layout. Use true shifted deficits on the incoming side, with one-sided private error as below. Separate raw cycle diagnostics are described later. No per-row allowance is received from the child.

For a selected edge the signed coefficient on $E$ is

```math
 g=g_{M(i)}-g_\ell+(2t-2b_{i\ell})w\in[-2,1].
```

This bound uses the fact that an installed deletion has no refunds. Apply [direct moment rounding](../../manuscript/sections/app5.tex#L235-L250) with two colors and only the modeled and incoming measures, restricted to $E$. Give the first color target $(g+2+\nu/2)/4$, with $0<\nu\le1/2$. Ask for its mass to accuracy $\nu/16$ of each measure's total on $E$. For either measure $m$, its realized set $Y$ satisfies

```math
 \frac{\nu}{4}m(E)\le 4m(Y)-2m(E)-\int_E g\,dm\le\frac{3\nu}{4}m(E).
```

A zero total imposes no moment and satisfies the formula exactly. Append four copies of $Y$ to the favorable list and two of $E$ to the adverse list. The modeled comparison survives. The incoming overstatement is below $\nu v_i(E)$ for positive $E$ value. Use [equal-reference alignment](../../manuscript/sections/app5.tex#L207-L229) on a violated list. Include the usual reference-null intervals versus the empty interval if needed. No new endpoints are made public except those of a selected witness.

Let $D_i$ be the maximum diagnosed discrepancy over both trials, including all tests in the incoming class and the raw angle diagnostics. Use $\widehat D_i=\max(D_i,b_i^{\rm price})$ with the private-price error, taking the larger bound over both working slots. A clipped rival is safe, and only the assigned private entry's price error hurts. With $P$ absorbing that extra coefficient and all list factors, the incoming posted comparison is at least

```math
 (2b_{i\ell}-2t)s_i-\nu E_i-P\widehat D_i,\qquad E_i=v_i(E). \tag{2}
```

The selected violation bounds every other comparison in the same incoming valuation by the choice of the maximum. The selected modeled comparison need not be the same as a modeled worst edge. Its own modeled bound suffices.

### No bonuses in the trial

For **both** comparable and fine neutral pairs post the larger raw arm value at the front and the smaller at the back. Use the back bound $\beta(g)=e_{\rm back}g/q$ with $g=\eta$ for comparable stock and $g=q$ for fine stock. Thus $\beta(g)\le e_{\rm back}$. Choose the actual arm that maximizes the returned front holder's value. Each rival front is worth at most its post, and each back beats its post by at most $e_{\rm back}c_i$, where $c_i=v_i(C)$. Thus (2) holds on the physical layout up to $k e_{\rm back}c_i$. Use zero back error for fixed positions. In a movable placement [the reserve takes the additional demand](movable.md). Keep $C$ unchanged in every branch.

No numerical bonus enters the trial. The density on $C$ is one unless a failed test creates a real refund there. Only the actual calibrated placement computation changes a threshold. Its new optimum is allowed to differ from the saved unshifted matching.

## Reserve and observable shares

Keep [both-trial reserve demands and the one extension](../../manuscript/sections/app6.tex#L677-L707), including the price case. In the genuine movable case use the head demand in the nonsigned position, as in [the movable calculation](movable.md). Write $R_i=v_i(R)$ and $K_t$ for the tax multiplier, so $R_i\ge K_t\widehat D_i$. An excessive discrepancy or insufficient host has the original entrance exit. An empty reserve has no attainer. For nonempty $R$ one can use [boundary shifts](audience.md) for compensation. Both prospective layouts, including the unused source, were audited by (2). All changes before a decision are reversible.

### Failed compensation

Undo compensation and use the source layout, where the two hosts are intact. Switch to **that layout's** $M,E,w,s_i$ and its own posted and recut table. In particular no smallness assumption on the originally retained tail carries over. The two-layout maximum still gives $P\widehat D_i\le P R_i/K_t$ in this layout. Set $X=R$ and let $Q$ be the failed interval. Apply [the two-host refund](../../manuscript/sections/app5.tex#L123-L166) with no current fees. On $D_i^*=c_i+v_i(X)+v_i(Q)>0$ set $x_i=v_i(X)/D_i^*$ and $y_i=v_i(Q)/D_i^*$. Move the hosts to the matched labels of respective minimizers using distinct backup positions. Remove the intervals and refund the minima on the union. A holder recovers the loss exactly, while a rival gets at most its removal. With $\Delta=1-\min x-\min y$, the failed ratio gives $\max(\operatorname{osc}x,\operatorname{osc}y)>\theta/2$ and hence $\Delta\ge\theta/2$. Null union rows lose nothing.

On $U_i=s_i+\Delta D_i^*$ use the same nullity priority as elsewhere. The three effective indicators of the new union, $X$, and $Q$ have means $z_i=\Delta D_i^*/U_i$, $z_ix_i$ and $z_iy_i$, with zero products on a null union. Return a fresh measurement if one range reaches $d\theta/8$. Otherwise all $z_i<d$. Indeed, if one were at least $d$, the first range would force all to exceed $d/2$, and the product with the wider coordinate would have range at least $d\theta/4-d\theta/8$. Therefore

```math
 D_i^*\le 2ds_i/\Delta\le s_i\quad\text{for }d\le\theta/4.
```

Restore all host positions, removed intervals and newly made refunds, and use the significant grant pass. There is no separate test of whether a removed share is large.

### Successful compensation or no reserve

On the retained layout the effective unspent account has value $U_i=s_i+c_i+R_i$. On either this account or the preceding refund account, first complete if all effective rows are null and freeze nulls for a mixed division. The error bounds below ensure exact favorites in the null rows. On positive rows inspect just the three indicators with means

```math
 s_i/U_i,\qquad c_i/U_i,\qquad R_i/U_i.
```

Any range above $\omega$ gives a measured division on this very account. Let $\rho=\theta/4$ be the density floor, $e$ the branch's small physical share parameter and $\lambda=\rho e$. Require $\omega\le\lambda$. If every $s_i/U_i\ge\lambda$, restore the discrepancy reserve and all compensation, and use the significant grant pass. Otherwise $s_i/U_i\le2\lambda$ everywhere. Since $s_i\ge\rho E_i$, this gives $E_i\le2eU_i$. In raw units $B_i=E_i+c_i+R_i$,

```math
 U_i\le B_i\le(1+2e)U_i,\qquad E_i/B_i\le 2e.
```

This avoids converting a raw-share statistic to a new density. The compiler's effective-to-physical rate conversion remains necessary.

## Significant grant pass

After either restoration $s_i>0$ everywhere and $c_i+R_i\le s_i/\lambda$, where $R_i$ refers to the withdrawn value before restoration. A modeled completion has empty $E$. A modeled null row has a named incoming representative who is itself null on $E$. Both are excluded here. Use the [original calibration grant pass](../../manuscript/sections/app3.tex#L164-L191) for all remaining types of return. Save the actual matching and unspent account $s_i+c_i$ before making grants. Use one incoming reader positive on $C$, or allocate it arbitrarily if every row values it at zero. Cut consecutive fractions $\alpha_\ell=1/k$ in the ordinary block order. Test every frozen entrance incidence against

```math
 |v_i(L_\ell)-\alpha_\ell c_i|\le\delta(s_i+c_i).
```

This tolerance is at least $\delta\rho(E_i+c_i)$ in physical units, including after the source-layout restoration. On failure read the selected grant in all rows. On the saved effective account, the reference means of $\mathbf1_{L_\ell}$ and $\mathbf1_C$ have ratio $\alpha_\ell$. The failing reader's first mean differs from $\alpha_\ell$ times the second by more than $\delta$. Thus at least one of the two indicators separates the readers by more than $\delta/2$. There is no change of density.

On success the common target cancels. Compared with the restored table, the error in any difference is at most $2\delta(s_i+c_i)$. The continuation or graph return keeps the **entire** graph change, witnessed simultaneously by the returned matching. The measured return keeps exactly the child's $E$, refunds, indicator and witnessed normalized means in the two named incoming representatives. No cut was made on $E$. No renewed supported payment or assignment-loss argument is required for this lift.

## Small held piece

Let $z$ be the absolute signed difference or nonsigned demand (price error or movable difference) at the final attainer $a$. For a nonempty reserve, $R_a\le C_3 K_t z$ with $C_3\ge1$ as in [the reserve argument](../../manuscript/sections/app6.tex#L685-L701). Set the trigger at $z\ge\chi c_a$, with $C_3 K_t\chi\le1/100$.

**Funded case.** The inequality $1-2\lambda\le(c_a+R_a)/U_a$ gives $z/U_a\ge (1-2\lambda)/(\chi^{-1}+C_3 K_t)$. Hence $z/B_a\ge\chi/3$ when $e\le1/100$. The signed, movable or price payment therefore has the original order of signal in physical units. Drop inherited refund promises, changing any comparison by at most $E_i$. Save the unspent matching on the whole raw $B$ **before** moving signed arms. The extra error is at most $2e B_i$. On payment failure undo the candidate changes, giving a discrepant indicator directly on $B$. A success satisfies (1) as a fresh payment on the original entrance graph. The movement and loss tolerances must use the smaller absolute signal $\chi/3$.

**Calibrated case.** With an empty reserve, $\widehat D_i=0$. Otherwise $z<\chi c_a$ gives $R_a/U_a<C_3 K_t\chi$. Impose $\omega\le K_t\chi$. Then $R_i/U_i\le2C_3 K_t\chi$ everywhere. In either case

```math
 c_i/U_i\ge1/2,\qquad \widehat D_i/c_i\le4C_3\chi,\qquad E_i/c_i\le4e.
```

This excludes equal stock and null-cutoff fixed placements. It also excludes the [movable case](movable.md#why-a-small-held-piece-is-always-funded) by its compulsory head discrepancy. Restore the reserve and compensation. Grant all the old $E$ to its prescribed label, dropping its refund rates. The extra cost per comparison is at most $2E_i$ including the grant. Save this layout and matching on the now plain $C$ before any change of orientation. The grant test in a failed placement gives an indicator on this **same** $C$, after reversing the changes. The ordinary payment, if successful, starts from the full entrance graph.

**Delayed neutral placement.** In $C$ units let $T_0$ be the restored unshifted posted table and $M_0$ its trial matching. Save its physical realization. Orient the names $P_s,Q_s$ of each selected pair so that some score $P_s-Q_s\ge g$ and the reference score is zero. Use a threshold $c_s\in[g/8,g/4]$ separated from all scores by $\alpha(g)=g/(30(k+1))$. Replace the front post by $\max(P_s-c_s,Q_s)$ to form $T_c$. Optimize this table afresh and orient to realize the new optimum's front choices. In the proof subtract $c_s$ from each front column that physically took $P_s$. The shifted table supports the chosen matching's posted weight or better, since backs only gain against the minimum. Every rival matching gains at most $m\beta(g)$ over its post from backs and loses at least $\alpha(g)$ for a wrong bit. The column subtractions cancel between complete matchings. Take $m\beta(g)\le\alpha(g)/8$ to get the required assignment loss.

For affordable support, the chosen matching's total *unshifted physical* value is at least $W(T_c)\ge W(T_0)-mq/4$, where $W$ denotes optimal weight. Physical row maxima exceed unshifted posted row maxima by at most $m\beta(g)$ per row. The sum of physical shortfalls for the new matching is therefore at most the sum of the **posted** $M_0$ shortfalls plus $km\beta(g)+mq/4$, small by the error bounds below and the $q$ budget. On payment failure use $M_0$ and the saved grants on plain $C$. The small raw error of $M_0$ is used for support and fallback only. It need not be below the new loss scale.

### One fixed probe instead of opposite-layout records

This replaces [angle conversion and nomination](../../manuscript/sections/app6.tex#L545-L591) and removes [the opposite-layout detour](../../manuscript/sections/app6.tex#L832-L855). It is needed only in the genuine nonneutral angle branch, including [genuine terminal calls](../../manuscript/sections/app6.tex#L1006-L1024). Every cycle reader uses the reference $r$ on the working slot. Let $H_C=v_r(C)>0$, $u=e_{\rm in}/N^6$, $J=16k$ and $a=u/J$. Reserve one more eligible public host at the common destination in both layouts, separate from the comparison spares and all reserve and payment hosts. Mark **one** prefix $Z$ of reference value $aH_C$ in that host, which fits since $H_C\le F$. Read it in all incoming measures. Do not remove it.

For the two trials make these ordinary equal-reference diagnostics *before choosing the discrepancy reserve*. In the angle class the incoming reference is the same on both the working slot and the probe host.

1. Each designated angle uses the [same two debit marks](../../manuscript/sections/app6.tex#L560-L570). Their interval $T$ has $v_i(T)\ge e_{\rm in}c_i$ in the designated reader. If $v_r(T)\le uH_C$, use $J$ copies of $Z$ as the favorable list and $T$ as the adverse list. The reference comparison holds. It suffices to do this for an angle minimizing $v_r(T)$ in that trial. Always place the mate at an opposite weak sign and maximize the number of cycles of absolute modeled alternating weight at least $uH_C/2$. At a zero designated difference choose any distinct cycle label. No conversion leads to a separate return or special placement.
2. On each passing cycle take its largest raw modeled matched gap. If that gap is at least $2aH_C$, test the incidence by appending $Z$ to its adverse list. This still leaves a nonnegative modeled comparison. Per row test only the least incoming raw advantage among these candidates. This bounds all candidates in that row. There are no bonuses or back errors on these cycles.

The [alignment proof](../../manuscript/sections/app5.tex#L207-L229) works on the ordered union of the two hosts. Every input term lies entirely in one host. The two equal-reference fragments after cancellation either lie in one host, where each has at most half the reference mass, or one lies in $Z$, in which case both have reference value at most $aH_C$. Thus the [same distinct spare](../../manuscript/sections/app6.tex#L685-L689) can preserve at least half the discrepancy in all cases. All possible source hosts are intact in the trial **other than the one diagnosed**. Include these discrepancies in $D_i$ before reserve selection. An arm drawn from $Z$ can consequently fund a signed exchange. A calibrated exit instead has restored all moves. The added host is still intact there.

On a calibrated angle exit always run the existing minimum-share refund on $C\sqcup Z$ in the **retained** layout, after assigning $E$. This is the same two-host computation with the second interval empty. Set $x_i=v_i(Z)/(c_i+v_i(Z))$. The remaining fraction $1-\min x$ is at least $1/(1+a)$ by the reference. Moving the host to the minimizing holder and refunding its minimum changes the shortfalls only by the usual whole-host movement error. The indicator of $Z$ has effective means exactly $x_i$. If its range exceeds $a/8$, return that measurement. Otherwise undo the trial refund and movement. Since $x_r=a/(1+a)$ and $a\le1/16$,

```math
 a c_i/2\le v_i(Z)\le 2a c_i \qquad\text{for every }i.
```

This one screen proves both facts needed for the placement.

- If any designated angle had $v_r(T)\le uH_C$, the tested minimum would have incoming excess $v_i(T)-Jv_i(Z)\ge(e_{\rm in}-2u)c_i$. This exceeds $P\widehat D_i$ under the calibrated bounds below, contradicting the first diagnostic. Hence each pair changes its cycle weight by at least $uH_C$. This follows by telescoping differences around the cycle and putting the mate at an opposite sign. All multiplicities are fixed before cutting bases. The [orientation argument](../../manuscript/sections/app6.tex#L230-L242) supplies at least half passing, with no requirement that cycles be vertex-disjoint.
- Subsequent modeled grants are column additions on each cycle. Before granting the small $E$, removing its refunds leaves modeled raw shortfall at most $(1+2t)v_r(E)\le8eH_C\le aH_C$. The orientation argument gives a raw modeled matched gap at least $uH_C/(8k)=2aH_C$ on every passing cycle, so none escaped the second diagnostic. Its incoming raw gap is at least $v_i(Z)-P\widehat D_i$. Granting $E$ costs at most another $4e c_i$. Consequently the final normalized gap exceeds $a/3$ and the total normalized shortfall is below $a/8$ by the choices below. Every matching through one of the distinct nominated incidences loses more than $a/8$. Use the original smaller supported-payment threshold if desired.

A failed probe uses only one refund in addition to any on its saved account. A passing probe leaves no refund. Neither outcome reopens the other layout's trial. The argument also works when a cycle has only two labels. The only geometric requirement is another eligible host, supplied by [the stock surplus](../../manuscript/sections/app5.tex#L875-L910).

## Sufficient precision and costs

The following inequalities give explicit room in all the preceding estimates. They can be imposed in addition to the [earlier order of choices](../../manuscript/sections/app3.tex#L217-L321). The constants below are convenient loose bounds. Keep all earlier stricter requirements for other uses.

1. Choose $\tau_0$ as above. For large populations take the cutoff so that $8^{H+1}\le N$. Bounded terminal calls have no children. Set $\tau_{\min}=\tau_0/N$, $\epsilon=\tau_{\min}/10^6$. Require all converted first entrances within $\tau_{\min}$, tightening the total raw setup error in each comparison below $F\tau_{\min}/4$ since every retained modeled slot has value at least $F/2$. The [credit shift](../../manuscript/sections/app3.tex#L32-L49) works from any input within $\tau_0$ and leaves matched deficit exactly zero before those errors. Fix a polynomial $P$ covering both layouts, the old price coefficient, the added $16k$ copies and the logarithmic rounding cost. The exponent can absorb the fixed multiple of $\log N$ as in the manuscript.
2. Choose $\theta\le\epsilon/(100k)$, $\rho=\theta/4$, $\nu\le\epsilon\rho$ and $d\le\theta/4$. The density on a new refund region is at least $\theta/2$ or $1/(1+a)$. Older regions are unchanged, so the global floor is a minimum. Use the preceding front orientation convention and eventually take $q\le\epsilon\rho/(1000k^2)$. For whole-host swaps the [backup guarantee](../../manuscript/sections/app5.tex#L894-L908) gives at most $5q c_i$ per position. Two moves affect a comparison by at most $20q c_i$.
3. In each branch take $e\le\epsilon$, $\lambda=\rho e$, $P/K_t\le\epsilon\lambda$, and $k e_{\rm back}\le\epsilon\lambda$ whenever a trial uses a neutral back. For the nonneutral angle case further require $e\le a/(1000k)$. Use $C_3 K_t\chi\le1/100$ and $4C_3P\chi\le\epsilon$. On the angle branch impose $k(e+4C_3P\chi)\ll h_D$ with the original $h_D=u/N^8$. Replace the old neutral fine requirement $kP\chi\ll\alpha$ by the delayed placement calculation above. It applied to certifying wrong bits against the old matching. Retaining it would conflict with the shared trigger below. Choose $\omega\le\min(\lambda,K_t\chi)$ and $\delta\le\epsilon\lambda/4$.
4. Fix common $e_C,K_C$ for comparable, neutral fine and fixed placements before choosing $q$. Impose the common signed trigger $\chi_C=N^{C_6}q$ with a sufficiently large fixed exponent by further shrinking $q$. Choose $e_{\rm back}$ next, subject also to $k e_{\rm back}\le\alpha(q)/8$, then the [movable parameters](movable.md#precision-and-charges), the inner tolerance, angle constants and angle parameters. Choose $\eta$ and raw errors last, shrinking them as needed for host movement and the tighter child entrance. The smaller $\beta(\eta)$ affects only neutrality and the final loss proof, so none of the earlier parameters depend on $\eta$. All new positive accuracies have inverse-polynomial lower bounds. No precision depends on an inherited gap.

For clarity, $t=t_{h+1}$ and $2t=t_h/4$ when a child ran. At the direct modeled completion use $t=0$. The following bounds are in addition to the inherited $2t s_i$.

| Account | Sufficient additional error in row $i$ |
|---|---|
| Successful compensation before the share test | $\epsilon s_i+\epsilon\lambda R_i+\epsilon\lambda c_i+12k\theta(c_i+R_i)\le 3\epsilon U_i$. |
| Failed compensation after its refund | $\epsilon s_i+\epsilon\lambda(R_i+c_i)+20q c_i\le3\epsilon U_i$ since $\Delta\ge2\rho$. |
| Restored significant account | $\epsilon s_i+\epsilon\lambda(R_i+c_i)\le2\epsilon s_i$. A successful grant pass adds $2\delta(s_i+c_i)\le\epsilon s_i$. |
| Funded raw fallback | At most $3\epsilon U_i+E_i\le5\epsilon B_i$ after dropping refunds. |
| Calibrated fallback | $(\nu+2)E_i+(4C_3P\chi+k e_{\rm back})c_i\le14\epsilon c_i$. A probe refund adds at most $20q c_i$ before normalization. |

The first row follows by summing the tested transfer errors. Each successful transfer with weight at most one has value at most $2(c_i+R_i)$, hence error at most $3\theta(c_i+R_i)$. A comparison sees at most twice the number of transfers. The column-independent common debit cancels. All the displayed unspent bounds, including the inherited term, fit $t_h$ and are zero on the relevant null rows. On the calibrated account the inherited term is at most $8te c_i$. On the angle branch $e,4C_3P\chi\le a/(1000k)$ and the back term vanishes, giving the claimed summed gap margin.

The signed test costs the [old linear alignment work](../../manuscript/sections/app6.tex#L1154-L1189) plus $O(\log(1/\nu))$ private two-reader work per selected comparison. Its two-moment vertex has at most two fractional cells per round, giving the same additive bound on new logical runs. The one extra prefix, its selected host movement and its failed indicator cost $O(k)$ readings per layout. The minimum-angle diagnostic uses $O(k)$ terms once per trial. For nominations the probe adds one term to each selected comparison. Settlement uses the [already charged block-ordered grant pass](../../manuscript/sections/app4.tex#L116-L127) and at most one newly selected grant. Every ordinary grant pass still uses frozen entrance audiences. A repeated or abandoned trial pays for its own cuts. Thus the changes fit the same launch allowance, including ancestor readings, whenever the original grant and audience bounds hold.

## R1 audit and remaining dependencies

This accounting concerns only [the previous proposal's sections 3 and 4](../pass30/report.md#L143-L200) and the changes here. The simultaneous verification argument assumes the separate removal of the early payment test. If that test survives, keep the associated charge.

| R1 items | Disposition |
|---|---|
| `A.install`, `B.measured`, `P.install` | The same grant pass preserves every significant return. There is no supported re-payment of a child graph. The earlier single-slot payment must also be removed. |
| `A.release`, `B.fee`, `P.release` | No current front rate is attached to a returned account. Keep the separate posting and comparison arguments wherever needed. |
| `A.dyadic`, `P.dyadic` | Direct two-moment rounding takes the place of the special lighter-half construction. Keep `P.list` and the general moment routine. |
| `B.bite` | The ordinary range test is sufficient, with no additional large-share decision. |
| `A.record`, `B.record`, `A.opposite`, `P.opposite` | Both conversion and nomination use a single unconditional spare prefix. Neither records a working-slot witness for the other layout. Keep the two layouts and their intact-host promise. |
| `P.share` | Every fresh gap is an indicator on the account actually returned. Successful settlement leaves the old means unchanged. This removes all three uses of [the density-change lemma](../../manuscript/sections/app6.tex#L607-L633). Physical rate conversion and density floors remain charged. |

This gives **14 proposed retirements** in this slice. Conservatively charge `P.direct` for the common lift and `I.accuracy` for the rowwise input and output contract. Charge a rule `A.probe` and proof `P.probe` for using the fixed prefix in both diagnostics and transferring its scale to all rows. The previous proposal's `P.fragment` is unnecessary. The working net here is **10**. Separate sensitivity charges for the rounding buffer and per-edge witnesses would make it **8**. Keep the costs of `I.budget`, `I.guard`, `I.stat`, `A.worst`, `P.guard`, `P.settle`, `A.refund`, `P.refund`, `A.screen`, `B.share`, `P.nominate` and `P.precision`. This subtotal counts the three release items only once. Any changes to `A.fees`, `I.fees` or to final placement are left to the neutral-placement comparison. The independent scheduling and compilation changes require their own accounting.

The construction establishes the stated audit implications given the local lemmas. Full promotion also requires the combinatorial placement alternatives, the private price and exchange alternatives, the population compiler and the whole query count.

**Compatibility with the previous proposal only.** If keeping [the earlier numerical bonuses](../pass30/report.md#L143-L154) temporarily, charge $pc_i$ to unspent accounts, $p\le kq/4$. For a significant grant use $\alpha_\ell=p_\ell+(1-p)/k$. The comparison after success uses the numerical bonus, so it incurs only the back and grant errors. This variant leaves all indicator and probe arguments intact, but must use the previous separate fine-branch parameter order if the old matching certifies wrong bits.
