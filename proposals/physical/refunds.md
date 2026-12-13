# Physical settlement after a failed withdrawal

**Claim.** The [paired trial](../two-child/schedule.md) can return only physical holdings, a physical unallocated piece and its ordinary comparison certificate. No label needs a rate promised on that piece. This removes the density and exceptional-label handoffs. It also permits the [compiler](../compiler/common.md) to go back to the manuscript's one-color rounding.

The new step is local to a failed [withdrawal by boundary shifts](../two-child/audience.md#withdrawal-by-sliding-boundaries). Keep the [reference-held probe](../compiler/precision.md#a-probe-with-no-fractional-refund) and the other exits, including the [significant grant pass](../two-child/settlement.md#significant-grant-pass). This note assumes their hypotheses and the original physical stock, placement, rounding and progress lemmas. It proves the substitution, including its costs on discarded paths.

## Why a third piece helps

Two disjoint intervals $R,Q$ are available in intact hosts, along with the unallocated calibration piece $C$. Leave $C$ untouched. The failed withdrawal proves that two readers disagree on the composition of $D=R\sqcup Q$. In particular the smallest shares of $R$ and $Q$ sum to appreciably less than one. We can pay for the two removals with actual grants cut from $D$ and keep a sample showing their disagreement. Rounding accurately for the two readers is cheap. An untested reader could value the entire sample at zero, which would leave no room for her earlier comparison error.

To handle that reader too, remove a third prefix $Z$ **outside** $D$ by a latest mark. Every row values it at least at a small fixed fraction of $D$. In its own attaining row it costs exactly that fraction. Pay for the three removals by three earliest marks, leaving both $Z$ and the sample physically unallocated. If $Z$ overwhelms the sample in a different row, the share of $Z$ itself shows a disagreement.

## Inputs and supply

Keep the [simultaneous powers](../compiler/precision.md#a-simultaneous-choice-of-tolerances), in particular
$$
 \epsilon=\sigma,\quad \theta=\sigma^6,\quad
 p=\sigma^{14},\quad d=\sigma^{22},\quad q=\sigma^{34}.
$$
Here $p$ is the new mark fraction. There are no front fees. It suffices throughout that $p\le\theta^2/10^4$ and $d\le p/4$ for the sampling estimates below. Keep $\lambda=\theta e/4$ as a conservative size threshold for ordinary successful compensation. There is no density field.

On failure undo all shifts and switch to the **source** layout. Use its own matching $M$, its pooled physical grants and its own held piece $E$. No estimate about the size of the other layout's tail is needed. The [two-trial maximum](../two-child/settlement.md#one-transfer-test) bounds the comparison error on this layout also. The [layout construction](../../manuscript/sections/app6.tex#L446-L454) leaves all three required hosts intact at the common destination. Each is a different eligible public stock piece.

- The discrepancy host contains the reserve $R$.
- The abandoned layout's payment host contains the failed suffix $Q$.
- The abandoned layout's working slot supplies $Z$.

The last slot may have many tentative marks. In the source its entire physical piece is intact. Reuse recorded replies. All three hosts are disjoint from $E$ and $C$. The [ordinary two backup positions](../../manuscript/sections/app5.tex#L856-L912) per label suffice, as shown below. No extra stock is cut.

Use the current incoming entrance units and subscript $i$ for valuation $v_i$. Put
$$
 D=R\sqcup Q,\qquad D_i=R_i+Q_i,\qquad c_i=v_i(C).
$$
Here $D_i$ is a physical value, distinct from the detected error $\widehat D_i$ in the trial. With the recorded weight $w\in(0,1]$, the withdrawal attainer $a$ and failing reader $f$ satisfy
$$
 Q_a=wR_a>0,\qquad |Q_f-wR_f|>\theta(c_f+D_f).
$$
Thus $D_a,D_f>0$. In these two rows put $x_i=R_i/D_i$ and $y_i=Q_i/D_i$. Since $y_i=1-x_i$, we have $(1+w)|x_f-x_a|>\theta$. Write $x_0=\min(x_a,x_f)$ and $y_0=\min(y_a,y_f)$. Thus
$$
 x_0+y_0\le1-\theta/2. \tag{1}
$$

## Physical grants

1. In the abandoned working slot mark $pD_i$ in every incoming row, using the starting point for zero. Take the latest prefix $Z$ and retain a positive attainer $u$. Every demand fits since $D_i\le1$ and the host is worth at least $F-\delta_{\rm raw}>p$ in every row. Consequently
   $$
    Z_i\ge pD_i\quad\text{in all rows},\qquad Z_u=pD_u>0. \tag{2}
   $$
   This prefix is unrelated to the probe used at a calibrated angle exit.
2. Use [direct moment rounding](../../manuscript/sections/app5.tex#L235-L250) on $D$ in **only** the distinct rows among $a,f,u$, normalized on $D$. Make four disjoint colors covering $D$.

   | Physical color | Constant target rate |
   |---|---:|
   | $P_R$ | $x_0+\theta/16$ |
   | $P_Q$ | $y_0+\theta/16$ |
   | $P_Z$ | $2p$ |
   | $H$ | $h=1-x_0-y_0-\theta/8-2p$ |

   By (1), $h\ge\theta/4$. Ask for each color's mass, and also the mass of $H_R=H\cap R$, to additive accuracy $p$ in these units. There are at most 15 moments. No other row is required to meet a rounding target. Publish the resulting boundaries.
3. For $X\in\{R,Q,Z\}$, let every row with $D_i>0$ and $X_i\le v_i(P_X)$ mark a prefix of $P_X$ worth $X_i$. Use the earliest of these marks, retaining its attainer $b_X$, and denote the actual prefix by $L_X$. A feasible mark exists for $R$ at a minimizer of $x$, for $Q$ at a minimizer of $y$, and for $Z$ at $u$. The first two have margin at least $\theta/16-p$ and the last has enough even at the lower error limit. On $D_i=0$ every payment is worth zero, including if $Z_i>0$. On the other rows use monotonicity or, for an infeasible demand, the whole pool as an upper bound. Thus
   $$
    v_i(L_X)\le X_i\quad\text{for all }i,\qquad
    v_{b_X}(L_X)=X_{b_X}. \tag{3}
   $$
4. The same reader cannot attain all three earliest marks. Such a reader would have $D_i>0$ and
   $$
     D_i\ge v_i(L_R\sqcup L_Q\sqcup L_Z)=R_i+Q_i+Z_i>D_i,
   $$
   since all pools lie in $D$ and $Z_i\ge pD_i$. Thus at most two positions are needed at any label. Move the three intact hosts to $M(b_R),M(b_Q),M(b_Z)$ using distinct backup positions, with no swap needed for a target already at the common destination. Remove the indicated intervals and give $L_X$ to $M(b_X)$ for each $X$. Publish both ends of each selected backup, including a previously unpromoted one. Carry this out simultaneously. The same piece may supply part of its own replacement. All grants are disjoint since the pools were disjoint. The **physical** account left unallocated is
   $$
    U=E\sqcup C\sqcup Z\sqcup\bigl(D\setminus(L_R\sqcup L_Q\sqcup L_Z)\bigr).
   $$
   In particular $B=Z\sqcup H\subseteq U$. Keep the exact pre-movement state for restoration.

In any row, a removal and its replacement do not change the value of that row's own label if it is the target, by (3). Every change of this kind to a rival is weakly unfavorable to the rival. Moving each whole host costs at most $5q c_i$ at either affected label. Three moves thus change a comparison by at most $30q c_i$. This proof uses the original matching of the source, with all frozen entrance comparisons restored.

## Accuracy and the share test

Write $t=t_{h'+1}$ for a child of a launch at depth $h'$, with $t=0$ for the modeled terminal completion. By [the comparison estimate](../two-child/settlement.md#one-transfer-test), dropping the nonnegative guard when reinstating the graph, the shortfall is at most
$$
 (2t+\nu)E_i+P\widehat D_i+(k e_{\rm back}+30q)c_i
 \le (2t+\nu)E_i+(P/K_t)D_i+(k e_{\rm back}+30q)c_i .
$$
Here $E_i=v_i(E)$ with no old rates. For every branch $P/K_t\le\sigma^{23}$, $k e_{\rm back}\le k\sigma^{46}$ and $30q=30\sigma^{34}$. Their sum is at most $\epsilon p$. Also $\nu=\sigma^{12}\le\epsilon$. Since $U_i\ge E_i+c_i+pD_i$ the bound is at most $(2t+\epsilon)U_i\le t_{h'}U_i$. On $U_i=0$ every error vanishes. Use the ordinary all-null completion and mixed-null priority. In fact a positive attainer here precludes all-null.

If any row is null on $U$, take the mixed-null return immediately. Otherwise test the four actual indicators
$$
 \mathbf1_B,\qquad \mathbf1_Z,\qquad
 \mathbf1_{H_R},\qquad \mathbf1_C
$$
on $U$. Any range at least $\gamma=d\theta/100$ is a fresh measured return with the present matching. If all ranges are smaller, undo the entire construction and use the [significant grant pass](../two-child/settlement.md#significant-grant-pass) on the original source layout.

To prove the latter step, first work in $B$ units on rows where $B_i>0$. In each rounded row, $v_i(H)\ge(h-p)D_i$. Thus
$$
 \frac{Z_u}{B_u}\le\frac{p}{h-p}\le\frac{\theta}{100},
 \qquad
 \left|\frac{v_i(H_R)}{v_i(H)}-\frac{R_i}{D_i}\right|
 \le\frac{2p}{h-p}\le\frac{\theta}{100}.
$$
If the range of $Z_i/B_i$ reaches $\theta/16$, this gives a wide coordinate. Otherwise $Z_i/B_i<\theta/8$ wherever defined. The values of $x$ in rows $a,f$ have range more than $\theta/2$. Replacing that coordinate by $v_i(H_R)/B_i$ costs at most $\theta/100+\theta/8$ per row, so again a coordinate has range at least $\theta/16$. This argument allows $Z_i$ to be arbitrarily large relative to $D_i$ in untested rows.

Now put $s_i=B_i/U_i$. If some $s_i\ge d$ and the first indicator range is below $\gamma$, then all $s_i>d/2$. Multiplying the wide coordinate by $s_i$ retains a range at least $d\theta/32-\gamma>\gamma$. Consequently a passed test forces $B_i<dU_i$ in every row. The failed reader satisfies $\theta c_f<D_f$ since $w\le1$. In that row
$$
 \frac{c_f}{U_f}<\frac{d}{p\theta}=\sigma^2 .
$$
The last indicator then gives $c_i/U_i<\sigma^2+\gamma$ everywhere. Using $D_i\le B_i/p$ and $U_i\le E_i+c_i+B_i+D_i$ gives
$$
 \frac{E_i}{U_i}\ge1-\sigma^2-\gamma-d-d/p>1/2,
 \qquad c_i+R_i\le c_i+D_i\le E_i .
$$
In particular every $E_i$ is positive and $c_i+R_i\le E_i/\lambda$.

### After restoration

Undo the three grants and host movements exactly, including each part of $D$ which went to its original label. All shifts of the earlier failed withdrawal were already undone. Use the actual source $E$, matching, graph change and recuts. Write $b_{i\ell}$ for the installation bit from [the comparison contract](../two-child/settlement.md#the-contract). Before spending $C$, the matched lead against $\ell$ is at least
$$
 (2b_{i\ell}-2t)E_i-\nu E_i-(P/K_t)R_i-k e_{\rm back}c_i .
$$
There is no host error on restoration. A modeled completion or a modeled null row is impossible since its named incoming representative would have $E_i=0$. The [significant grant pass](../two-child/settlement.md#significant-grant-pass) now applies on $C$. On a failed grant the saved matching on $E\sqcup C$ has shortfall at most $(2t+2\epsilon)E_i$ with every comparison restored. The failed grant or $C$ separates by more than $\delta/2$ there. A successful grant costs at most $2\delta(E_i+c_i)\le4\delta E_i$ per comparison. Including the inherited term, the total loss from $2b_{i\ell}E_i$ is at most
$$
 (2t+\nu+P/K_t+k e_{\rm back}+4\delta)E_i
 \le(2t+3\epsilon)E_i\le t_{h'} E_i .
$$
If $C$ has zero value everywhere, any assignment satisfies the same inequality. This preserves the whole required graph change or the identical earlier measured statistic on $E$. The discarded layout supplies no deletion.

With [the scalar stock search](stock.md), use its post error $\xi$ instead of $k e_{\rm back}$ and $b$ instead of $q$ in all estimates above. Its bound $P/K_t+\xi+30b\le\sigma^{17}\le\epsilon p$ suffices. Neither $Z$ nor any exploratory grant changes the stock sites or the realized source permutation after restoration.

## Inductive closure and the compiler

The modeled terminal completion, untouched entrance exits and all fresh payments start with physical holdings and no promised rates. The second child takes the first child's physical continuing state. Before the source or retained test the [pooling rule](../compiler/queries.md#the-one-level-rule) preserves the modeled comparison. A failed withdrawal now returns just the physical account above or restores it completely. A successful withdrawal uses the ordinary physical $E\sqcup C\sqcup R$. A significant success keeps only the child's physical $E$, the funded fallback keeps the raw account, and the calibrated fallback uses $C$ or the [reference-held probe](../compiler/precision.md#a-probe-with-no-fractional-refund). No exit creates a rate. Induction up the attempted tree gives the ordinary return inequality in raw unallocated values everywhere. All guard and sibling calculations of the paired trial still apply with $s_i=E_i$. The fresh range $d\theta/100$ exceeds $\sigma^{325}$. No other precision exponent needs to change.

In [the compiler entrance](../compiler/entrances.md), put $g_j=0$ and $w=1$. The actual table itself is the unspent table. Virtual corrections are still used. At every restore point their functions lie in the span of $1$ and at most one entrance statistic. After a successful renewal they are constants. The plan's physical lead follows directly in the unallocated piece's units. Dropping just the virtual corrections gives the high-rank entrance. The [ballot round](../compiler/ballots.md#one-round) now has no payment colors and always uses main rate $1/2$. Its initial direct pass has $O(k)$ moments.

For the [ordinary and offer attempts](../compiler/common.md#one-prepared-base), the base grants have rates
$$
 b_j=z_j+(1-\textstyle\sum_l z_l-x)/k .
$$
Including ordinary constant reserves, there are at most two basis functions. Offers add the one snapshot statistic. After the unused union rejoins the late pass, the rates there use the base span restricted to $Y$ and one extra indicator of the unused union. An absolute bound of four suffices in all passes, regardless of how many indicator runs were recorded.

Consequently the [original one-color lemma](../../manuscript/sections/app5.tex#L260-L292) applies with bounded dimension throughout. The compiler's menu, recovery and list calculations still have their separate obligations.

## Physical query accounting

The latest mark, three earliest marks, host swaps and reading the selected failed suffix require $O(k)$ individual queries beyond published endpoints. Direct rounding uses at most three readers and 15 moments, hence $O(\log(1/p))=O(\log N)$ cuts and internal queries. Publish all resulting new endpoints in $O(k\log N)$ more queries. Every requested prefix is in a recorded ordered piece, including disconnected payout pools. Reuse the recorded mark on plateaus and the starting point for zero. A mark with tied position retains an actual attaining reader. Whole components of zero value in one measure can have positive value in another. Neither the mark inequalities nor the sample estimates identify such values.

At the enclosing audits, keep the disbursements and selected host swaps as special physical grants with public endpoints, or include them in the appropriate private pools. The retained unallocated account stays outside those pools. Each failed-withdrawal exit adds $O(1+\log N)$ public logical runs to the old $E$, since the incoming $D$ consists of a bounded number of ordered intervals. A continuing predecessor has only its ordinary tail. Thus a retained return has $O((H+1)(1+\log N))$ such runs beyond its inherited measured seams. Every selected adversarial comparison can be split at those boundaries. The additional list work, ancestor readings and publication per generating launch are bounded by $O(k(H+1)^{O(1)}(1+\log N)^{O(1)})$, inside the [small additive launch allowance](../compiler/queries.md#summing-the-attempts). The earlier polynomial bound defining $P$ absorbs the additional logarithms by the same choice of the absolute exponent. Rejected trials pay their own charges. Failed compensation still ends in division or significant restoration, so neither scheduling nor the graph payment count changes.

## R1 comparison to the compiler candidate

| Item | Change |
|---|---|
| `I.density` | Retire its remaining two-piece and compiler uses. There is no effective account anywhere in the trial. |
| `I.rates` | Retire both uses. Every pending real award is an actual piece. The virtual base rates are explicit formulas local to the compiler. |
| `A.batch` | Remove this compiler addition. Use the manuscript's one-color method. |
| `P.exceptional` | Remove the exceptional-label case and its proposed extension. There is no large span and no additional depth cost. The ordinary success and failure count uses `P.privateBlock` and `P.restart`. |
| `A.refund`, `P.refund` | Keep a rule and a proof for physical replacement after failure. The three grants and sample replace fractional reimbursement. |
| `A.moment`, `P.moment`, `I.host`, `I.near`, `A.screen` | Extend to the three-reader sample, abandoned working slot and four tested indicators. Remove the exceptional refund uses of the moment rules only. |

This gives four working points relative to the compiler. A separate charge for proving the universal prefix and sample compatible would cost one. Compensation, its failure branch, the intact source, the comparison transfer and the price, graph and matching arguments remain.

## Reproduction

Run `python3 proposals/physical/check_refunds.py` from the project root. The [exact arithmetic checks](check_refunds.py) use 896 synthetic piecewise-constant profiles at the failed-withdrawal interface. They exercise 29,568 comparisons, including 334 profiles using two backup positions, 300 with a zero $D$ value and positive $Z$ in the same row, and 448 where a different legal plateau choice changes a reading. Across three choices of tail per profile the tests give 1,228 measured exits, 564 mixed-null exits and 896 restorations. The fixtures supply colors satisfying the rounded moment inequalities, including arbitrary readings outside the named rows. They do not execute the underlying moment solver or the full protocol.
