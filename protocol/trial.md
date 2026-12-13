# Trial, verification and settlement

This chapter uses the [state and scales](README.md) of the working protocol. Each trial freezes its entrance. It can return a result on a different residue, but must explain **every original comparison** in that state's units. The two layouts are rival allocations of the same cake. Their grants never coexist.

## Conventions

Normalize each positive row on the entrance residue. Nullity, then a graph requiring division, precede stock construction. A failed measurement on the untouched entrance returns the entrance matching and the separating indicator. For any physical table, optimize total open matching weight and take minimal nonnegative additive supporting prices $p$. Thus $A_{iM(i)}+p_{M(i)}\ge A_{ij}+p_j$. On the entrance $\sum p_j\le k^3t_h$. Use [ordinary support](../proposals/direct-support/support.md) throughout.

Fix $T\ge40$ above the [entrance allowance](../manuscript/sections/app3.tex#L51-L63) exponent by more than 20, then $B>T+40$ sufficiently large for the [local multiplicity bounds](../proposals/compiler/precision.md#a-simultaneous-choice-of-tolerances). Write $\sigma=N^{-B}$ and $P=1/\sigma$. Here are the powers of $\sigma$ used together. The symbols are local to this chapter.

| Quantity | Exponent |
|---|---:|
| Shift tolerance $\theta$, transfer buffer $\nu$, sample fraction $p_s$ | 6, 12, 14 |
| Pair scale $q$, back tolerance $e_b$, angle tolerance $e_i$ | 34, 46, 65 |
| Calibration weight $\xi$, repayment cutoff $d_*$, fine stock tolerance $\eta$ | 70, 100, 200 |
| Raw reading error, share range $\omega$, grant error $\delta$, deletion slack $s_*$ | 260, 300, 310, 320 |

On fine nonneutral angles set reserve multiplier $K_t=\sigma^{-100}$ and reuse threshold $\lambda=\sigma^{72}$. Elsewhere take $\sigma^{-24}$ and $\sigma^4$. These assignments include neutral fine stock in the second case. Increase the large-size cutoff so $8^{H+1}\le N$. In particular $t_h\ge N^{-T-1}$ at every used depth. The [combined inequalities](../proposals/direct-support/settlement.md) use these powers.

```text
Trial(entrance, level j, depth h)
    handle nullity and graph divisions
    shift prices, fit private deficits, pay early if the fit is too large
    prepare the stock, placements and two alternative slots
    for each layout, starting from the frozen entrance
        convert its table
        if terminal, exhaust its slot with one modeled measure
        otherwise run Trial at (j+1,h+1)
            if it continues with fewer than K deletions
                run Trial at (j+1,h+1) on that entire successor
        pool and recut private grants, then audit the stopped layout
    select a discrepancy pair and reserve using both audits
    withdraw on the opposite layout or repay on the source
    screen the resulting physical account
    if every reader passes the reuse test, try to retain the layout
    otherwise pay one alternative on the same account
```

An entrance exit terminates the call immediately. A proposed division or completion of a **child** stops that layout for audit. It cannot by itself divide the real population.

## Preparing the layouts

**Representatives.** At a genuine entrance start with singleton classes. In a dense call a heavy label has at least $d_j$ readers. Join whole incoming classes and heavy incidences. For each component containing a reader with at least $100d_j$ heavy neighbors, substitute one incoming representative on the working slot. Other classes stay intact. At a terminal call substitute one reference for everyone. A label is private for a partition if all its open readers are in one class. Use incoming classes for pricing and the new classes for pooling. At genuine entry put unused stock at a minimum-degree label. Take the dense reference with many heavy neighbors, or a maximum-degree reader at terminal entry. In an enclosed call use the first parent-private destination and its representative. Such a label stays private as edges disappear and classes merge. See [class selection](../manuscript/sections/app2.tex#L270-L288).

**Prices.** Let $p^0$ support an optimal entrance matching. In the adjusted table $A_{ij}+p^0_j$ let $x_{ij}$ be the deficit from the open row maximum. Within each incoming class minimize $b\ge0$ over row and label potentials with
$$
 0\le x_{ij}-(z_i-z_j),\qquad x_{ij}-(z_i-z_j)\le b
$$
on private edges, allowing fewer than $k$ exceptions to the upper bound. Enumerate exceptions and solve [difference constraints](../proposals/two-child/prices.md). Post $y=(z_i-z_j)_+$ there and $y=x$ on exceptions and public edges. Thus $0\le x-y\le b$ and matched zeros are exact. Any positive fit forces at least $k$ private slacks of that magnitude, since subtracting actual support slacks leaves a feasible additive lower table. If a fit exceeds the [private cap](../proposals/two-child/prices.md#large-errors-need-an-explicit-exit), pay immediately on the original table using $p^0$ and that cap, restoring the supplied matching on failure. Choose the cap so $K_t$ times it fits below $F/(100k)$ in either regime.

**Stock.** Put $m=\min(k,\lceil K/1024^{j-1}\rceil)$, using $k$ below cutoff, and $F=N^{-3}$. Cut $1000m+100$ public pieces of reference size $F$, one calibration host and two backups per label. Read backups at home and destination. Check raw readings against targets. In the calibration host mark each deviation from a row's original panel median divided by $4q$ and $4\eta$. At either scale promote the $100m$ latest local pieces or all if fewer. Read these publicly. For each enlarged panel piece take its latest deviation mark at divisor $q$. Remove the calibration prefix $C$ up to the mark of ascending rank $|S|-20m$, where $S$ is the enlarged panel. Check $c_i=v_i(C)\le4\sigma^{260}/q$.

Take a maximal disjoint matching of pairs with a positive difference at least $\eta c_i$ somewhere. With at least $40m$ pairs take $m$ avoiding pieces strictly past the cutoff, at scale $g=\eta$. Otherwise take the first $m$ marks at or beyond the cutoff, pairing each piece to a fresh eligible original on the opposite weak side of its attaining row's median, at scale $g=q$. Exclude first pieces, late pieces and matching endpoints from the eligible supply in the latter case. The [stock lemma](../proposals/direct-support/stock.md) gives enough backups and near mates even when some $c_i=0$.

**Placement.** Orient each pair so its difference $z_{is}$ is at least $gc_i$ in its witnessing row. Fix a threshold $a_s$ on the $k+1$ point grid of $[g/8,g/4]$ avoiding every row by $gc_i/(30(k+1))$. The bit is $[z_{is}>a_sc_i]$. Choose these bits before assigning positions.

- A back is neutral if every incident difference has magnitude at most $\beta c_i$, $\beta=e_bg/q$. When at least $m/4$ pairs have neutral backs, assign fronts by the [block splitting rule](../manuscript/sections/app5.tex#L784-L797). Post the maximum at the front and minimum at the back. Give the front holder its maximizing arm and the back the other. An enclosed layout has a common neutral back.
- Otherwise use [distinct heads and edge-disjoint cycles](../proposals/two-child/placement.md#2-precision-nonneutral-cases-and-stock). Pair a designated angle with the edge crossing to the opposite weak sign. In genuine dense fine stock use the [movable alternative](../proposals/two-child/movable.md) if a pair has $d_j$ offered heads with all nonpendants within $e_i c_i$. Place the original outlier at one such head and dedicated near pieces at the others. The terminal case uses [maximum-degree placement](../manuscript/sections/app6.tex#L1006-L1023).
- Fine angles use the [converted cycle and nomination tests](../proposals/direct-support/funding.md). With $u=e_i/N^6$ and $a=u/(16k)$, compare a collapsed conversion interval against $uc_i$ and deduct $ac_i$ in the raw nomination test for modeled gaps at least $2ac_r$. These are numerical terms. No extra probe is cut.

**Caps and conversion.** Give each layout a working slot, spare and payment piece of size $F$ each. Keep the other layout's three hosts intact and a separate discrepancy host at the destination. Give each label $F/k$ from the payment piece in reference units, destination last. With $n_j$ other stock positions cut a base of size
$$
 (1-2F)/k-n_jF+p^0_j-\sum_\ell p^0_\ell/k .
$$
Use [balanced caps](../manuscript/sections/app6.tex#L446-L469) adding the same shift to each base cap as to its target. Debit the difference between cap and reading, including withdrawn cake. Convert debits and posted deficits to the model on the working slot by reading incoming marks there. For a value $x$ on a slot worth $w$, use $\lfloor x/w\rfloor$ whole copies plus the remainder prefix. Difference two such expressions for a positive potential difference. No clipping. Test individual marks, not a large multiplied coefficient. Shifted favorites have zero old deficit, all converted deficits are nonnegative and the [debit bound](../proposals/compiler/precision.md#bounds-for-every-population) fits the child tolerance. A failed setup reading gives a measured exit on the untouched entrance.

## Stopping and auditing

In the terminal model optimize the converted table and grant every label its supporting price plus an equal share of the surplus in slot units. This exhausts the slot at exact modeled favorites. In a dense model follow the two-child rule above. For an earlier deletion let $T'$ be the first tail value and $s$ the second. The final matching is within $ts$ of the earlier witness, where $t=t_{h+1}$. The rival gains at most $T'-s$. Thus the new lead is at least
$$
 (2-t)T'-(T'-s)-ts=(1-t)(T'+s)\ge(2-2t)s.
$$
This proves the union guard. Reinstating the graph for a measured or null return only weakens the requirement.

Group labels private to a modeled class into one block per class, all others into one public block. Order successive grants by the [immediate parent partition](../proposals/compiler/queries.md), one public block at the root. Freeze the current partition for both children. Recut their pools in parent order. Pool new grants at private labels by their common modeled reader and recut the original quotas. Publish run extremes and special endpoints. Read each recut in its actual incoming audiences before auditing. This preserves the model's comparison values on private labels.

Let $E$ be the stopped residue. In each row check the worst adjusted comparison including proposed deletions. For a nonterminal call append a favorable fraction $2t+\nu/2$ of $E$ rounded within $\nu/4$ for the modeled and incoming reader, and $2b_{ij}$ adverse copies of $E$. At terminal completion put $t=0$. Include the angle diagnostics. In any modeled nonnegative but incoming negative list cancel whole-slot coefficients first. The [opposite signs](../proposals/direct-support/prices.md#why-every-required-comparison-is-short) bound the remaining whole copies by twice the number of other terms. Compare each side in order against repeated traversals of its spare at equal modeled length. The cumulative value of the spare is monotone, so a violation is bounded by the number of terms times the largest individual discrepancy. See [alignment](../proposals/direct-support/alignment.md) and [transfer](../proposals/physical/transfer.md#counted-version).

Let $D_i$ be that maximum magnitude over both layouts, including an empty pair. Let $x_i$ be the movable demand on its offered audience, zero elsewhere. Mark $K_t\max(D_i,b_i,x_i)$ on the reserve host, taking the latest mark. Keep that attainer's diagnostic pair and source layout regardless of which demand was largest. Measure its signed differences $z_i$ in the selected class, zero outside. Extend once for $K_t|z_i|$. Replace the attainer only at a strictly later mark, without changing the pair. Check excessive discrepancies before either request and the payment grant sizes for the final attainer. The [size tests](../proposals/compiler/precision.md#bounds-for-every-population) return entrance measurements on failure. For prefix $R$ and final attainer $a$,
$$
 R_i\ge K_t\max(D_i,b_i,x_i,|z_i|),\qquad
 R_a/K_t=\max(|z_a|,b_a,x_a).
$$
The original attainer has $D_a=|z_a|$. A strictly later mark attains its new target exactly. This handles plateaus without changing the source.

## Settlement

Try the layout **opposite** the diagnostic source. On payment grant $j<k$ take a suffix $Q_j$ worth $jR_a/k$ to the attainer. Test both adjacent audiences on the full entrance graph for
$$
 |v_i(Q_j)-jR_i/k|\le\theta(\xi c_i+R_i+v_i(Q_j)).
$$
On success slide all boundaries left by these suffixes and withdraw $R$ at the last label. Each label loses $R_i/k$ within $6\theta(\xi c_i+R_i)$. Leave the shifts in place. Set $U=E\sqcup C\sqcup R$. Zero reserve needs no shift.

**Failure.** Abandon the shifts. Switch to the source layout's own matching and $E$. The failed suffix $Q$, reserve and abandoned working slot now lie in intact hosts. On $D=R\sqcup Q$ the attainer and failing reader differ in their $R$ shares by more than $\theta/2$. Let $x_0,y_0$ be their respective minimum shares of $R,Q$, so $x_0+y_0\le1-\theta/2$.

1. In the abandoned slot take the latest prefix $Z$ for $p_s v_i(D)$ across rows. Retain its positive attainer.
2. For these three readers round $D$ into pools of rates $x_0+\theta/16,y_0+\theta/16,2p_s$ and a residual sample $H$. Include the moment $H\cap R$ and use accuracy $p_s$ in $D$ units.
3. For each of $R,Q,Z$ pay from its pool by the earliest feasible mark for the removal value among rows positive on $D$. A minimizer or the third attainer can make that mark. The payout equals the removal for its attainer and is worth at most the removal to everyone. One reader cannot attain all three since her total demand would exceed her value of $D$. Move the intact hosts by backup swaps to the recipients' matched labels, remove the three pieces and attach the payouts. Two backups per label suffice.

Now $U$ consists of $E,C,Z$ and the unspent part of $D$. **Keep all three payouts.** Each replacement preserves its own holder's value and can only decrease a rival's. The three whole-host moves cost at most $30qc_i$ in a comparison. See the [payout construction](../proposals/physical/refunds.md#physical-grants).

**Saved state.** With $v_0=ke_b$ on neutral layouts and zero elsewhere, the transfer and movement estimates give the matched lead
$$
 (2b_{ij}-2t-\nu)E_i-(P/K_t)R_i-v_0c_i
 -\begin{cases}12\theta(\xi c_i+R_i)&\text{shift},\\30qc_i&\text{repayment}\end{cases}
$$
as a lower bound. Keep the original $R_i$ even after payout. Dropping the bit gives shortfall at most $(2t+6\sigma)U_i\le t_h U_i$ since on repayment $U_i\ge E_i+c_i+p_s v_i(D)$ and $P/(p_s K_t)\le\sigma^9$. Handle nulls now.

On success test the ranges of shares of $E,C,R$ against $\omega$. On repayment test $Z\sqcup H,Z,H\cap R,C$ against $\gamma=d_*\theta/100$. A failed screen returns a measured division with the frozen graph. By the [sample estimate](../proposals/physical/refunds.md#accuracy-and-the-share-test), a passed repayment screen forces $(Z_i+H_i)/U_i<d_*$. The failed shift implies $c_f/U_f<d_*/(p_s\theta\xi)=\sigma^{10}$ in the failing row. Hence $E_i/U_i>1/2$ and $R_i/U_i\le d_*/p_s$ everywhere.

## One return decision

If **all** $E_i\ge R_i+\lambda U_i$, grant the whole complement of $E$ in $U$ equally by a positive reference, arbitrarily if null to all. Check every entrance reading against $(U_i-E_i)/k$ to error $\delta U_i$. On failure undo only this pass. Either the grant or the complement separates by more than $\delta/2$ on $U$. On success $R_i\le E_i$ and $U_i\le E_i/\lambda$. Substitution in the saved lead, with the stronger $U_i<2E_i$ on repayment, leaves at least $(2b_{ij}-t_h)E_i$. Keep the full verified graph change or the measured statistic on unchanged $E$. A modeled null or completion is impossible because the representatives are incoming readers.

Otherwise repayment is impossible. Use the shifted state on **all** $U$. Compare the unchanged table, both orders of the signed arms against a fixed eligible pivot for each other eligible label, and all offered movable positions. Move only physical arms. For neutral pairs add the orientation maximizing the adjusted front posts $\max(P_{is}/U_i-a_sc_r/U_r,Q_{is}/U_i)$ with minimum backs and front holders choosing. For comparable angles add the orientation maximizing the number of packed cycles of absolute weight at least $\beta/4$. Fine angles retain their trial orientation.

For each actual table compute ordinary support in $U$ units. Retain edges with slack strictly below $s_*$. Prefer a division, otherwise maximize the [entire leaf score](README.md#why-the-composition-would-be-cubic). Pay only this winner. Cut price grants plus equal surplus after reserving a tail of reference size $\min(s_*/40,1/40,1/(2J))$ for $J$ runs. Test all required grant and tail readings to error $t_h$ times that size divided by ten. Failure restores the saved account on $U$ and returns a measured indicator. Success gives the guard by the [payment lemma](../manuscript/sections/app5.tex#L168-L184). Use the corresponding slack in the early fit payment. At bounded sizes score terminal alternatives with $K=k$, $w_j=d_j=1$ and $L=\lceil\log_2(2k)\rceil$.

**Local progress dependency.** Every surviving matching loses less than $ks_*$ by dual cancellation. If an edge belongs to no surviving matching the graph already requires division. The [combined progress proof](../proposals/direct-support/settlement.md#proof-that-some-candidate-suffices) uses $\chi=N^{12}q,\sigma^{56},\sigma^{180}$ for ordinary, movable and fine-angle regimes. If $R_a/U_a\ge K_t\chi/3$, a private, movable or signed witness exists. The [exchange bounds](../proposals/compiler/progress.md) give a division, bulk loss, rank drop or certificate decrease. Otherwise the share screens force $E_i/U_i\le2\lambda$ and $c_i/U_i\ge1/2$. Wrong neutral bits lose support, comparable cycles force slack by cancellation, or fine cycles nominate distinct losing edges. At terminal depth a constant certificate loss or $\Omega(e/K)$ placement loss suffices. These are cases of the proof only. The [affordability and packing estimates](../proposals/direct-support/settlement.md#affordability-of-the-entire-family) are imported here.
