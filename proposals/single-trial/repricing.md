# A new division of the spare can release the whole slot

The local [mixed example](exchange.md#why-a-common-reference-copy-fails-across-classes) rules out keeping reference quotas within the scale of the reserve. We can change quotas by much more. In particular we can solve **that example** using just one more ordinary grant pass and no second recursive trial. There is a useful sufficient condition for this to work on other instances. There is also a limitation that applies to any fixed finite menu of such passes based on whole-spare information.

This is a conditional shortcut to [53](../direct-support/README.md). All estimates below are on the frozen entrance, using the actual incoming valuations. We keep exactness, the guard on every paid deletion and the original query allowance as requirements. The test may decline. No retirement is claimed.

## Which state needs a second trial?

Use a single working slot $W$, a separate spare $S$ for the [direct comparison](../direct-support/alignment.md), and an additional intact eligible public piece $V$ at the common destination. Use distinct pieces for all other purposes. One can reserve $V$ as the unused second working slot. For a single trial take the maximum of the diagnostic demands on that trial alone. Its own comparison, placement and shortfall estimates require only its own demands. Extend the reserve once as in [equation (1)](../direct-support/settlement.md#select-a-reader-without-a-demand-type). A nonempty signed arm from $W$ can cross assigned grants or the held piece.

The [withdrawal construction](withdrawal.md) handles a failed boundary shift separately. Alternatively leave failed shifts to the parent paired procedure. On successful compensation let $E\subseteq W$ be the held piece and $U=E\sqcup C\sqcup R$ the remaining account. Use the original null and share tests. If the inherited result can be retained by [test (3)](../direct-support/settlement.md#the-one-decision-after-the-screens), use it. Otherwise all $U_i=v_i(U)>0$ and each of $E_i/U_i,c_i/U_i,R_i/U_i$ has range at most $\omega$.

Keep all ordinary candidates with an available physical realization. The remaining issue is a signed family with its first host in use. There is a simple way to obtain two intact hosts again.

## Use the complement of the held piece

Set $B=C\sqcup R$, $b_i=B_i/U_i=1-E_i/U_i$. The lowercase $b_i$ here is a share, unrelated to the private price fit. We have
$$
 b_i>\tfrac{1-\lambda}{2}-\omega>\tfrac13,\qquad
 \operatorname{range}_i(c_i/B_i)\le 6\omega. \tag{1}
$$
In fact failure of (3) at some $a$ gives $1-b_a<R_a/U_a+\lambda\le b_a+\lambda$. The screen propagates this inequality up to $\omega$. For the second bound write $p_i=c_i/U_i$, so $0\le p_i\le b_i$. Then
$$
 \left|\frac{p_i}{b_i}-\frac{p_j}{b_j}\right|
 \le\frac{|p_i-p_j|+|b_i-b_j|}{b_i}.
$$

Thus moving **all of $E$ back into $W$** leaves a positive account without losing the useful signal. We never need to divide $E$ or reproduce it elsewhere. The first allocation and its account $U$ remain available as records.

## One ordinary pass

For this alternative discard all grants in $W$, put the whole $W$ at the common destination and take $V$ out of it. Keep the successful boundary shifts, the reserve, calibration, bases, backups and the actual original placement outside those pieces. Leave the comparison spare $S$ at the common destination. The unassigned pieces are exactly $B$ and $V$. No claimed deletion from the trial enters this alternative.

1. Let $H_{i\ell}$ be the actual fixed table now. Use the maximum weight assignment with entries $H_{i\ell}/v_i(V)$ and ordinary nonnegative supporting prices $p_\ell$. If $\sum p_\ell>1$, decline. Otherwise set
   $$
    x_\ell=p_\ell+(1-\textstyle\sum p)/k .
   $$
   The assignment gives everyone a favorite if granting the fraction $x_\ell$ of $V$ supplied exactly $x_\ell v_i(V)$ to every incident reader.
2. Cut $V$ in the stock reference at these fractions in the [ordinary block order](../compiler/queries.md#the-one-level-rule). Include the entire remainder in the last grant. Read only the required incidences. Write $T$ for the actual resulting table. Test for a perfect matching $M$ of edges with
   $$
    \max_{\ell':\,i\ell'\in G} T_{i\ell'}-T_{i\ell}\le\epsilon B_i. \tag{2}
   $$
   If none exists, decline. The test uses a bipartite matching calculation on the recorded entries. It can accept a different matching from the priced one.

The first condition is directly checkable. For example, any matching with shortfall at most $1/(2k^3)$ on the first normalized table ensures $\sum p_\ell\le1/2$ by the [price bound](../../manuscript/sections/prelim.tex#L94-L106). Given feasible fractions, a simple sufficient condition for the second test is
$$
 |v_i(V_\ell)-x_\ell v_i(V)|\le\epsilon B_i/2
 \quad\text{on every required incidence}. \tag{3}
$$
This includes identical normalized restrictions to $V$, even when the readers use different modeled measures on $W$. Exact proportionality on arbitrary subpieces is unnecessary. Only the reads in the chosen pass matter. A failed test on $V$ **does not** by itself supply a measured division on $B$. The discrepant grant lies outside $B$.

## Signed progress on the new base

On a pass of (2), include the actual reallocated base and both orders of the [usual family](../compiler/progress.md) with hosts $W,S$. These candidates use $B$, while the original placement candidates still use $U$. Compare the same graph scores, with split priority. Keep the winning candidate's own account. Only that candidate is paid. There is no comparison of matching weights **between** accounts.

To verify this, let $z_i=v_i(X)-v_i(Y)+\alpha c_i$ be the recorded difference at the old extension, where $X\subseteq W$, $Y\subseteq S$, $0\le\alpha\le u$ and $z_r=0$ at the selected class's representative $r$. This includes the numerical calibration case with empty $X$. Write $y_i$ for the actual signed score on $B$. The extension and (1) give
$$
 y_i=z_i/B_i-\alpha c_i/B_i,\qquad
 |y_i|\le 1/K_t+u .
$$
When the [large-signal proof](../direct-support/settlement.md#proof-that-some-candidate-suffices) needs this witness, some $|z_a|/U_a\ge\chi/3$. Hence
$$
 |y_a-y_r|\ge\chi/3-6u\omega\ge\chi/4.
$$
The same estimate holds when the funding attainer changed on extension. Ratios are taken only on positive accounts. As in the parent, each incoming class uses one measure, so its scores are monochromatic. All target audiences are in the selected class in a dense exchange, or in the full population at terminal depth.

The common base for the signed proof is now $T$ in $B$ units. Every whole-host error is still bounded by $20e_0$ per entry since $c_i\le B_i$, with $e_0=q$ or $\eta$. Relative to this base the two matching changes are the required signed differences up to the old $20ke_0$ error. Large changes from the old quotas never enter that error. The sum of prices at a fresh optimum is at most
$$
 k^3\big(\epsilon+2(1/K_t+u+20e_0)\big)<1/4
$$
by (2) and the price bound. Thus the [ordinary payment](../direct-support/support.md) at $s_*=\sigma^{320}$ is available with its original guard. A failure undoes the signed move and attempted payment, returning the failed-reading statistic on the intact $B$ with the **new** unspent allocation and matching from (2). They already satisfy $\epsilon<t_h$. No change of normalization or restoration of a child result is needed on that exit.

All other cases of the parent's existence proof still use their original base on $U$. This includes private, movable and small-signal placements. A local success starts on the frozen graph and needs no credit from the discarded child. Run the ordinary lift on $U$ if test (3) of the parent had passed instead.

Only one new ordered pass needs queries. The two whole pieces have public readings. Removing the old grants uses recorded values. New cuts, their local evaluations, block boundaries and any selected host endpoints cost $O(k+\sum_\ell a_\ell)$ locally plus the usual publications and seam accounting. Here $a_\ell$ counts distinct incoming readers on that label. A returned allocation still has an ordinary block pass, two possible moves and a payment pass. Old $W$ grants are gone. Thus the [attempted-work proof](../compiler/queries.md#summing-the-attempts) covers this extra local calculation. All unselected choices are numerical.

If a shortcut declines, one can restore the pre-audit entrance records and finish the [paired protocol](../two-child/schedule.md) reusing the first stopped layout, including its marks on $W$. The trial and its physical stock must have been prepared with compatible slots from the start. Rerun the joint maximum and all dependent compensation tests. A unilateral reserve is insufficient once the other result can also be returned. Using the original payment stocks and declining on a failed shift is the simplest such implementation. The separate two-size solution is optional. Do not restart the first child tree or count a failed attempt as graph progress.

## A sharp distinction in the mixed example

Use the labels and offsets of [the two-outside-group example](exchange.md#physical-data). For clarity write $\varepsilon_0$ for the outside bias, $\delta_0$ for the core bias and $u_0$ for the account size. Assume the ordinary replacement spare is uniform across readers, $E=\varnothing$ and $F>8\varepsilon_0$. Whole-host substitutions at the common destination are exact. Removing the old grants subtracts the same reference amount from every label along with the two exceptional deviations. Up to row constants the resulting table $H$ has the listed offsets alone.

Give each of the four $B$ labels a price $\varepsilon_0/F$ and all other labels price zero. One supported assignment has the following holders.

| Labels | Assigned readers |
|---|---|
| $L_X$ | $i$ |
| First $B_Y$ | $r$ |
| $L_Y$, second $B_Y$ | The two readers of group $Y$ |
| Both $B_X$ | The two readers of group $X$ |
| Heavy labels | All other core readers |

Reader $i$ strictly prefers $L_X$. Reader $r$ maximizes at the two accessible $B$ labels. Each outside reader values all three of its options equally after pricing. The other core readers can take any heavy label. This gives nonnegative support of sum $4\varepsilon_0/F<1/2$. The ordinary minimal prices are no larger, since any optimal matching is tight at the given prices and the longest-path construction gives componentwise minimal nonnegative support. The reference quotas at $B$ can change by order $\varepsilon_0\gg u_0$. Condition (3) is exact. Both hosts are free and the extreme score survives.

This solves the local release problem even though the original base has zero deletions and the fixed-quota replacement fails. The example makes no assertion about reachability from the full trial.

## Why a predetermined menu cannot finish the job

Now leave every input of that calculation unchanged, including **all whole-spare values** and the $W$ diagnostics. Give the two readers in group $X$ the same modified density on $V$. For the displayed price pass transfer a small mass $\zeta$ from the second $B_X$ grant to the first, with constant density changes on those grants. Choose $\zeta$ smaller than half the mass of each grant and much larger than $u_0$. The same total, reference cuts and prices result. Both readers now uniquely prefer the first $B_X$ by at least $\zeta$. One must miss it. Neither (2) nor an ordinary final payment of total price at most $1/4$ in account units can repair this. Whole-host movement and the signed swap at heavy labels do not affect those readers.

There is a uniform version. Suppose a rule offers $m\ge1$ partitions of $V$ into grants, all determined independently of the two outside readers' internal readings on $V$. The partitions may be disconnected, use different pricings, and depend on $u_0$ and the other data.
Keep the exterior in the example, so in group $X$ the fixed offsets on $L_X,B_X^1,B_X^2$ are $\varepsilon_0,0,0$. Allow empty grants and put no lower bound on any quota. The obstruction is uniform for fixed $m$ as $u_0/\varepsilon_0$ decreases.

Let $\mu$ be the reference measure on $V$. Index the three unordered pairs of visible grants in each partition, for $D=3m$ indices. Choose an orientation for each. For index $j$ with grants $P_j,Q_j$, define $f_j=\mathbf1_{P_j}-\mathbf1_{Q_j}$ and $\bar f_j=\int_V f_j\,d\mu/F$. Give the two outside readers the same density on $V$ relative to $\mu$,
$$
 1+\frac{1}{8D}\sum_{j=1}^D t_j(f_j-\bar f_j),
 \qquad -1\le t_j\le1.
$$
The mass of $V$ is unchanged and the density lies in $[3/4,5/4]$. The new measures remain nonnegative and nonatomic. The coefficient $1/8$ can be decreased to any fixed positive smaller value with a corresponding reduction in the gap below.

For a pair of reference masses $p,q$, the difference in total label values is affine in $t_j$ with slope
$$
 \frac{1}{8D}\left(p+q-\frac{(p-q)^2}{F}\right).
$$
Only pairs with $p+q\ge\varepsilon_0/2$ and $\max(p,q)<3F/4$ can be the best and second-best options with gap at most $\varepsilon_0/4$.

* At least one of those options is a $B_X$ grant. To reach within $\varepsilon_0/4$ of the maximum it needs value at least $3\varepsilon_0/4$, since the fixed offset alone gives that maximum at least $\varepsilon_0$. Its reference mass must be at least $3\varepsilon_0/5$.
* A grant of reference mass at least $3F/4$ has value at least $9F/16$. Every other option is worth at most $5F/16+\varepsilon_0$, using $F>8\varepsilon_0$.

On the indicated pairs the slope is at least $\varepsilon_0/(64D)$, since $(p-q)^2\le\max(p,q)(p+q)$. For existence only, take the $t_j$ independent and uniform. Conditional on all but $t_j$, the probability that this pair's gap in absolute value is at most $\varepsilon_0/(128D^2)$ is at most $1/(2D)$. By the union bound some deterministic choice makes every indicated pair exceed that threshold. Therefore **every partition** has a unique favorite with margin above $\varepsilon_0/(128D^2)$ for the two identical readers. At least one must miss it. Taking $u_0$ sufficiently smaller defeats any fixed multiple of $u_0$ for later correction.

This rules out guaranteeing acceptance by any such finite menu, including the direct price pass. It also covers adaptive selection **from a previously fixed menu** after its readings. It leaves open genuinely adaptive cuts using the conflicting rows, changing the exterior in response, using more cake to set prices, or pursuing a different kind of progress. It does not lower-bound the full protocol. The [arithmetic checks](check_repricing.py) exercise both outcomes and an exact finite version of the simultaneous perturbation.
