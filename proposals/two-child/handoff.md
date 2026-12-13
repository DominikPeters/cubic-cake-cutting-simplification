# Two children, a measured return and failed compensation

This is a cross-check of the proposed changes at one difficult handoff. It uses the local [transfer estimate](settlement.md#one-transfer-test), [frozen audiences](audience.md) and the manuscript's physical grants. It gives no extra R1 credit.

## Which trial survives

Call the source layout $A$ and the initially retained layout $B$. The reserve was selected using both layouts. Assume $A$ ran two children. The first continued with fewer than $K$ deletions. The second produced a measured division on a held region $E\subseteq W_A$, with rates $g_\ell$, density $w=1-\sum_\ell g_\ell$ and indicator of a recorded subset $Z\subseteq E$. Use the symbols $C$ for calibration, $R$ for the withdrawal, $T_B$ for the payment host in $B$ and $Q\subseteq T_B$ for the failed suffix.

The [two-layout setup](../../manuscript/sections/app6.tex#L433-L455) places $T_B$ and the host of $R$ intact at the common destination in $A$. They are disjoint from $C$ and $W_A$. Every moved backup occupies a separate position. The physical state after failure comes from $A$ in its entirety. No grant from $B$ is retained. In particular the failed $Q$ is read inside the intact $T_B$ of $A$. The corresponding cut remains valid on that same physical host. Trying to move $B$'s already distributed $T_B$ instead would not implement the two-host refund.

## From the two children to the source

At the second entrance all first-child deletions are absent. At the measured exit the parent reinstates **its whole entrance graph**, including those deletions. For a reinstated rival, let $T$ denote the value of the first child's tail, $s$ the effective value left by the second, both in the same modeled units, and $t=t_{h+1}$. The first witness stays an entrance comparison of the second child. The second matching covers it up to $ts$. The rival acquires at most $T-s$ in grants and promised refunds. The new lead is at least

$$
 (2-t)T-(T-s)-ts=(1-t)(T+s)\ge-2ts.
$$

For a rival present at the second entrance the offered bound is already $-ts$. This proves the restored comparison in model units. There is no charge to the progress count for the reinstated edges. The first child's actual query cost remains in the attempted tree.

[Pool](../../manuscript/sections/app6.tex#L1091-L1098) all ordinary private awards from the two children at once, using the frozen parent classes. A reinstated private rival has the same representative as every other frozen reader of its column. Its column value is preserved. A public award stays where it is. The recut need not respect the earlier tail. It must exclude $E$ and the fixed old holdings. For that reason the spending inequality is used **before** recutting. The post-recut audit reads the actual result and uses the maximum discrepancy over both layouts. Retain the unshifted orientation for the source matching.

In the incoming units write $s_i=\int_E w\,dv_i$. The two named representative measures are incoming measures on $W_A$ up to row normalization, so the ratios $\int_Z w\,dv_i/s_i$ for these two readers have not changed. This statement concerns the held account alone. Other incoming readers may value $E$ at zero.

## A failed withdrawal has three possible outcomes

Undo the shifts in $B$. In $A$ move the intact hosts to the labels given by [the two minimizers](../../manuscript/sections/app5.tex#L123-L166), using both backup positions if the two minimizers agree. Excise $R,Q$ and use the refund rates on $D=C\sqcup R\sqcup Q$. They leave a constant fraction $\Delta\ge\theta/2$ available there. Retain the old rates only on $E$. No point of $D$ already carries one of them. For $D_i=v_i(D)$ the new effective account has value $U_i=s_i+\Delta D_i$. The [error estimates](settlement.md#sufficient-precision-and-costs) use $R_i$ to bound the discrepancy of **this** source. They depend on the two-layout maximum.

1. **Effective nullity.** If $U_i=0$, both $s_i$ and $D_i$ vanish and all error terms vanish in that row. Use the usual null rule before computing any ratio. An all-null effective account permits completion, and mixed nullity freezes the null rows. The trial remains a stopping result.
2. **New measurement.** Otherwise compare the ratios for the indicators of $D,R,Q$ on $E\sqcup D$ with the actual density. A range of at least $d\theta/8$ yields a fresh measurement. Keep the reserved hosts in their moved positions, the two refunds on $D$ and the old rates on $E$. Discard the old indicator. Its means on $E$ alone may have changed on the enlarged account.
3. **Restoration.** If none of these indicators separates the rows, [the range proof](settlement.md#failed-compensation) implies $\Delta D_i/U_i<d$ and $D_i\le s_i$. Thus $s_i>0$ everywhere. A row null on $E$ with $U_i>0$ cannot reach this step. Undo both refunds made on $D$ and both host moves. Put $R$ and $Q$ back in their original hosts. The account is now $E\sqcup C$ with only the inherited rates on $E$. The restored comparison error is at most $(2t+2\epsilon)s_i$.

In the third case [grant $C$ once](settlement.md#significant-grant-pass) in the ordinary block order. If it fails on $L_\ell$, undo that grant pass on the same $E\sqcup C$. Its reference means obey $\mu(L_\ell)=\mu(C)/k$. The failing row violates this equation by more than $\delta$, so $L_\ell$ or $C$ supplies a new indicator of gap above $\delta/2$. On success the additional error is at most $2\delta(s_i+c_i)\le\epsilon s_i$, well within $t_h-2t$ in relative units. Only $E$ remains available. Both old witnessed ratios on $E$ are now exactly the returned ones. A further ancestor may pool the grants of $C$ but must again exclude $E$.

## Endpoints, plateaus and cost

The grant order in $B$ gives the failed suffix its original left boundary and the old end of that grant. An attaining reader can receive any legal cut on a plateau. Use the same recorded endpoint on every later reading even if a different endpoint has the same attaining value. Another reader may value the intervening interval positively. Use an existing seam for a cumulative target and the [ordered-piece convention](../../manuscript/sections/app5.tex#L8-L20) for an interior target. A connector to an older audit must preserve the physical interval. Reconstructing it solely from the attaining value would lose this property.

The first child's stale incidences are already counted in the schedule. Private quotas cost one cut per label at the pool plus their readers. Ordinary suffixes use the two incident audiences. Only the selected $Q$, reserve, moved hosts and a failed final grant need the extra selected-piece readings. Their extreme endpoints cost $O(k)$ per selection and older component seams already have values by the [endpoint convention](../../manuscript/sections/app3.tex#L193-L215). The old rates stay on their recorded regions. Each retained lift adds a constant number of regions and at most one new indicator. No second copy of $T_B$ is cut for the switch to $A$.

[The rational check](check_handoff.py) tests 729 local examples. It varies legal positions on two reference plateaus, the mass of $E$, and whether a nonrepresentative row vanishes on $E$ or on the enlarged account. It exercises all four exits, including both outcomes of the final grant pass. It checks the numerical interface, without generating the preceding trials or claiming reachability of the examples.
