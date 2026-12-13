# One division pays its own bill

**Historical variant.** This explains the [prescribed fixtures](check_prescribed.py). For the later formulation see [common reserve](common.md) and [the compiler overview](README.md).

**Local result.** Eliminate the compiler's call on a prescribed child. On a class-budget overrun, keep the entire population together and abandon the proposed partition. The restart offers create a new fractional target on one smaller common residue, with the same agents and the same open graph. Each such target has a large minority. The next overrun must be still larger. Only one physical division is ever returned and its own minority pays for all the attempts.

This version retains the two offer families and ordinary cleanup. It uses the [ordinary physical compiler](../../manuscript/sections/app5.tex#L636-L773), the [batch rounding argument](../two-child/division.md#audit-of-common-rounding) and the existing [high-rank exit](../../manuscript/sections/app3.tex#L398-L426). It requires no modification to the approximation subroutine. Its hypotheses concern the genuine compiler, where any valid population division suffices. It supplies no method for honoring an externally required partition. The manuscript already allows changing the partition at high rank.

## One contract

Keep $k$ fixed throughout an invocation, $N=1000k$, and one restore point for the current physical residue $U$. Use $v_i(U)=1$ in a positive row. Null rows keep their actual favorite labels. There are $p$ positive agents. Return immediately in the all-null case. Use the original direct rounding for a bounded population.

The two inputs at each pass are the standard [fractional target and the separate unspent allocation](../../manuscript/sections/app5.tex#L63-L84) on $U$.

- The target proposes a proper split, margin $\beta$, and unallocated rate at least $\beta$. The ordinary preparation makes it supported inside its positive parts. Keep a frozen null group separate.
- On the same open graph the unspent allocation has a matching $M_0$ and refund rates $a_j$ leaving $w=1-\sum_j a_j\ge r_*>0$. In row $i$ write $E_i=\int_U w\,dv_i$. The unspent matching after refunds has shortfall at most $\epsilon_0 E_i$ with $\epsilon_0\le N^{-8}$. Use the manuscript's tighter bound whenever supplied. The number of labels with refund rates is $O(H+1)$. A positive label in this fallback is a label held by a positive agent under $M_0$. These are the labels used on an overrun.
- Retain all previously installed deletions. Every open edge, including an unmarked comparison crossing proposed components, is a rival until paid. Do not delete edges because of a provisional partition.

Require the same lower bound $\beta\ge\Lambda^{15}$ for every target at this population size. It holds initially by the choice of $\Lambda$ and subsequently by construction. Use each target’s actual margin for its ordinary preparation. The only change of physical residue occurs on a successful restart offer pass. It makes the next unspent allocation refund-free. The first pass may have unmoved fractions, so supporting the unspent allocation directly in **effective units** matters.

## Precision and control

Use $P_0=L_0(k+2)$, $\Lambda=P_0^{-D_0}$ as in the [compiler parameters](../../manuscript/sections/app5.tex#L650-L666), with $L_0$ sufficiently large. Fix **once for the entire invocation**, including all changes of residue,

$$
 \gamma=\frac{\Lambda^{15}}{P_0^3},\qquad
 \eta=\gamma\Lambda^{10},\qquad \delta=\Lambda^5\eta,\qquad g=\Lambda^3\eta .
$$

The smaller $\gamma$ fits all original preparation inequalities. Use the supplied $r_*$ for the whole invocation, even on a subsequent refund-free piece. Let $a_0$ bound the prefix-separation exponent as [in the original proof](../../manuscript/sections/app5.tex#L346-L361). Choose $D_0$ large enough that

$$
 \Lambda<P_0^{-a_0-8},\quad \Lambda^{15}\le P_0^{-b_0},\quad 2k\Lambda\le r_*/8,\quad
 16k^2\Lambda^{10}\le\min(1/4,N^{-12},\tau_{\rm next}/10).
$$

Here $P_0^{-b_0}$ is the initial absolute margin lower bound, and $\tau_{\rm next}$ can be the strongest child tolerance, including a factor for the summed allowance. All precision exponents are absolute. In particular, each change of $U$ reuses exactly these normalized parameters. No lower bound for an inherited statistic is used on the new piece. The logical-atom bound below explains why $a_0$ need not grow with $D_0$.

1. Start each new target with one ordinary class on the positive rows and budget $8(s+1)$, where $s=k-|C|$ for a largest proposed positive part $C$. Attempt its standard rounding with group reserves of rate $\gamma$ and ordinary tolerance $\eta$. On success deliver the proposed division. The supported internal errors are at most $2\eta$, the actual reserves have values in $[\gamma-\eta,\gamma+\eta]$ in positive rows, and the outside margins exceed $20\gamma-2\eta$. No child receives a prescription.
2. Retain a class refinement on every failed moment test. At an overrun with $t$ ordinary classes on this $U$, choose one designated positive row in **each** class. Raise the budget to $2t$, restore the current unspent allocation, and attempt the restart construction below. On another overrun on this same $U$, reinstate that restore point, update all designations and repeat. Preserve the ordinary partition across these attempts. Null agents never need a representative.
3. Throughout, before the next cut stop if ordinary plus designated count reaches $k^{0.95}$. Use the high-rank exit on the current restore point. There are at least $k^{0.95}/2$ distinct ordinary classes, all positive. This also covers the cutoff reached just by naming the designations. Empty or incomplete attempts commit no cake.
4. When the restart and cleanup succeed, keep the actual grants and replace $U$ by the one reserve $W$. Clear all designations and class data. Use the freshly proved ordinary target and unspent allocation below in step 1. No agent has left, no edge has been removed, and no pending partition survives from the preceding residue.

Ordinary preparation, the high-rank alternative and the bounded cutoff are the existing routines. Taking $\gamma$ smaller only shrinks the reserve debited from the ordinary spare. The stricter per-moment accuracies remain absolute inverse powers in the current piece. A prescribed child is never constructed, even at the cutoff.

## Restart on the unspent allocation

An overrun implies $t>8(s+1)$ at its first occurrence on this piece. In particular there are at least two designated positive rows. Compute the [separating statistic](../../manuscript/sections/app5.tex#L683-L703) $Q$ from the prefix tests. Its designated normalized means differ by at least $d=\eta/P_0^{a_0+7}>\Lambda\eta$. Let $c$ be the midpoint of a central gap of the designated means. At least $\lfloor t/2\rfloor$ lie on each side at distance at least $d/2$.

Discard **all** proposed awards and price shifts of the old fractional target. Its old $C$ and $\beta$ have no further use. On the positive labels maximize and support the table

$$
 B_{ij}=\frac{A_{ij}+\int_U a_j\,dv_i}{E_i}
$$

over the open positive subgraph. The old matching $M_0$ restricted there is feasible. By the [assignment price bound](../../manuscript/sections/app5.tex#L49-L52) an optimum has shortfall at most $k\epsilon_0$ and nonnegative supporting prices $u_j$ with sum at most $k^2\epsilon_0<1/8$. Extend $u_j$ by zero on null labels. Define

$$
 b_j=a_j+w\left(u_j+\frac{\mathbf 1_{\{j\text{ positive}\}}}{8k}\right)+\frac{Z}{k},
 \qquad Z=w\left(1-\sum_j u_j-\frac{p}{8k}\right)-\gamma-2p\Lambda .
$$

Take the following colors together.

- Each label has a base grant of rate $b_j$.
- The common reserve $W$ has rate $\gamma$.
- There are $p$ offers of each sign, with rates $\Lambda(1\pm(Q-c)/4)$.

The rates sum to one pointwise. They are nonnegative since $Z\ge 3w/4-\gamma-2p\Lambda\ge0$. They have span $O(H+1)$ from the refunds, $1,w,Q$ and no other functions. The positive base matching is supported exactly on the positive labels before rounding. For every open null rival, the planned positive advantage is at least $E_i(1/(8k)-k\epsilon_0)\ge r_*/(9k)$. For any given row the gain of all other rows over their old labels is at most $(k-1)\epsilon_0$, and the old null rival was ahead by at most $\epsilon_0$. The uniform balance term cancels.

Round by the same representative routine with tolerances $\eta,\delta$ in $U$ units. The following arguments concern the actual rounded colors only. For each positive agent rescale its readings by $c_i=\gamma/v_i(W)$, where $1-2\Lambda^{10}\le c_i\le 1+2\Lambda^{10}$. Dividing these scaled units by $\gamma$ gives the next piece's normalized units.

## The true supported target on the common reserve

In each offer family separately solve the complete assignment problem between its $p$ offers and all $p$ positive agents, using scaled values. Give the offers subtractive support prices with minimum zero. This follows by negating additive prices and shifting by a common amount. A holder of a priced offer can compare to a zero-price one, so each price is at most $4\eta$, the within-family spread in any row. The best net value lies between the zero-price offer's raw value and the largest raw value.

Consequently, in a designated row the difference between the two best net values is within $4\delta$ of $c_i\Lambda(\int_U Q\,dv_i-c)/2$. At least $\lfloor t/2\rfloor$ have difference greater than $g$, and as many below $-g$, since $(1-2\Lambda^{10})\Lambda d/4-4\delta>g$. Shift the plus prices by the midpoint of a longest open interval of $[-g,g]$ containing no net difference of any positive row. Each row selects its assigned offer in its preferred family. The chosen offers are distinct, and every positive row prefers its own net offer to **every** selected offer of the other family by at least $g/(p+1)$. Denote the resulting prices by $h$. Their total range is at most $4\eta+g$.

Perform the [ordinary cleanup](../../manuscript/sections/app5.tex#L720-L744) of the unselected union, with equal rate $1/k$ to every base label, using the same representative partition and original $U$ units. Failed tests count toward step 2. The supports are used only after cleanup succeeds. In scaled units, the actual base plus cleanup matching has shortfall at most $8\eta$ on the positive subgraph. Maximize this table again on that graph and let $d_j$ be additive support prices in $[0,8k\eta]$. Attach each positive agent's selected offer to its newly matched label $j$ and write $h(j)$ for its offer price. Translate $d_j-h(j)$ to minimum zero over the positive labels, giving prices $\pi_j$ with

$$
 0\le\pi_j\le(8k+6)\eta .
$$

Keep the null labels priced at zero. The scaled base support and net offer support now add exactly. On $W$ set the rate of each positive label to $\pi_j/\gamma$. The matching is supported on positive labels, with cross-family advantage at least

$$
 \frac{g}{(p+1)\gamma}=\frac{\Lambda^{13}}{p+1}>4\Lambda^{15}
$$

in $W$ units. Against an open null rival the raw base advantage was at least $r_*/(9k)$ before rounding. Rounding and cleanup together lose at most $4\eta$ in $U$ units, the new base rematch loses at most $16k\eta$ more, and adding a selected offer and a nonnegative price to a positive label only helps. This leaves at least $r_*/(10k)$, well above $4\Lambda^{15}v_i(W)$. Each null row still has an actual favorite and values all new pieces at zero.

Thus the target on $W$ has spare at least $1-k(8k+6)\Lambda^{10}\ge3/4$, parameter $\beta'=\Lambda^{15}$, and groups given by the two selected signs and any frozen nulls. Without paying its prices, the physical matching has shortfall at most $(8k+6)\Lambda^{10}$ in $W$ units. It supplies the new unspent allocation with no promised rates. No old edge protection has been weakened, since all grants come from the old residue. Every positive row values $W$ positively and every null row remains null.

This construction uses actual supports on the next piece to obtain the margin. Simply restricting $Q$ to $W$ has no comparable guarantee, as the [small-density example](../two-child/division.md#two-failed-shortcuts) shows.

## Cost and termination

List all triggering class counts $t_1,t_2,\ldots$ in chronological order, including those on different residues. At the next overrun on the same $U$ the count exceeds $2t_i$. After a successful restart the new largest positive part leaves at least $\lfloor t_i/2\rfloor$ agents outside it. Hence the next triggering count exceeds $8(\lfloor t_i/2\rfloor+1)> 2t_i$ even though the class partition was reset. The counts never exceed $k$. There are $O(\log(2k))$ overrun attempts in total. A failed rounding test splits at least one ordinary class and at most doubles the number of classes. On one piece these classes persist through cleanup and repeated attempts, so all attempts terminate. A successful restart changes $U$ only after an overrun.

Let $a$ be the minority of the **actual** physical division, counting the agents outside the largest returned group including any frozen group. The sum of peak representative counts over attempts is $O(a)$.

- At ordinary success with a largest positive group, the final count is at most $8(a+1)$. The previous triggering count, if any, is at most $2a+1$. Each earlier attempt ending at an overrun had at most twice its triggering count in representatives, and a successful offer attempt used at most $3t_i$. Sum the geometric series.
- If the frozen null group is largest at ordinary success, then $a=p$. No restart can occur in this situation. An initial budget exceeds $k$ and at most $p$ positive representatives occur. After any restart one has $p>k/2$, and in fact the null count is below $t_i/8$ while both positive signs have size at least $\lfloor t_i/2\rfloor$. So no later successful target has a largest null group.
- At a high-rank stop the preceding counts sum to $O(k^{0.95})$. An abrupt crossing by refinement or designation changes the count by at most a constant factor. The ordinary classes supply $\Omega(k^{0.95})$ positive rows on each side of a central gap, so the actual minority pays even when a null group is the largest.

The [batch cost](../two-child/division.md#audit-of-common-rounding) applies per attempt. For peak count $R$ and width $b=\lceil k^{1/40}\rceil$, successful batches cost $O(k^2R)$, including the cleanup. Failed batches cost $O(kbR^2)$ because every failed batch increases the ordinary-class count. Before high rank $bR=O(k)$, hence both costs fit $O(k^2R)$. A final crossing test is paid at its preceding count. The charge for all low-rank work is $O(k^2a)$. The high-rank routine retains its $O(k^{2.95}+ke)$ bound with $e$ newly closed incidences.

At each change of $U$ the physical endpoints of $W$ were already published. Its new fractional prices are constant and its refunds vanish. Even counting every formerly published endpoint as a seam adds at most $O(k^2\log(2k))$ here, by the batch publication counts. Within the same piece each prefix statistic uses at most $k-1$ tests. The polynomial bound on logical atoms is therefore unchanged up to an absolute exponent. First bound the exponent by counting a constant number of blocks per batch, then fix $D_0$. The resulting block constant is absorbed by increasing the large-population cutoff. Arbitrary plateaus and seams are handled by the [ordered-piece conventions](../../manuscript/sections/app5.tex#L8-L20). All readings in this argument are individual queries.

There is only one population division to charge. It owes nothing to a previous population and leaves no charge to a future one. The [phase sum](../../manuscript/sections/app4.tex#L229-L248) applies directly. The certificate injection only uses the final matching and the actual descendants' subgraphs, so an abandoned partition contributes nothing.

## Combining the replacements

The proof above describes the standalone change. In the combined version insert these two substitutions.

1. Use the [growing list and running statistic](rounding.md) on the current $U$. Replace each ordinary class count by the list length and each set of designations by the list snapshot at the restart. The snapshot counts only once in the stopping rule. The statistic used to price the offers stays fixed during the attempt. On the next overrun take a new snapshot. Use $d=\eta/P_0^9$ and $D_0>10$. This eliminates dependence on a prefix exponent. The class-count doubling upper bound still holds since a failure increases the list length by exactly one. The same geometric lower bound follows from the budgets even after changing $U$.
2. On a high-rank stop take the latest running statistic on the **current** unspent account and use [the ballot rounds](ballots.md). The initial input has density $w\ge r_*$ and at most $O(H+1)$ refund labels. After a successful restart the new density is one and the actual normalized shortfall is at most $N^{-12}$, below the $N^{-8}$ demanded here. The latest statistic has physical gap at least $d/(k+1)$ and its finite cell values were already read. Both sides have at least $\lfloor k^{0.95}/2\rfloor$ positive agents. The ballot cost $O(k^{2.95}+ke)$ therefore fits the actual minority charge above. Every frozen label is excluded from the option construction.

## R1 assessment

The substantive change is the **absence of a prescribed child contract**. After an overrun this procedure may discard the first split entirely, regroups across all its parts, continues on the same graph, and pays its bill at the first actual split. No child needs to solve a prescribed division before returning to the main protocol. This removes the designated-restart consumer of `R.prescribed`, including references in the [bounded cases](../two-child/leaves.md), [initialization](../../manuscript/sections/app3.tex#L15-L30), and [physical charge](../../manuscript/sections/app3.tex#L434-L457). A loop implementing the original split and then the original child call would not earn that credit.

For conservative accounting keep `A.prescribe` and `I.prescribed` as the quantitative construction and progress promise of the new internal target. Keep `A.menu`, `A.cleanup`, `B.menu`, `P.menu`, `P.restart` and the budget, statistic and representative duties. The new base preparation reuses the effective price and [positive-label grant](../../manuscript/sections/app5.tex#L115-L121) already used for null splits. The geometric charge uses the same growth argument on one ledger. On that convention the gain is **one role**, conditional on the stated interfaces. If restarting on the full unspent allocation is counted as a distinct new rule, charge it against this gain. No proof of the high-rank algorithm or other unchanged modules is claimed here.

## Finite checks

[The rational examples](check_prescribed.py) test selected claims separately from the large-population trigger. There are 168 small offer tables with varying reserve scales, sparse graphs, tied ordinary scores and possible null labels. They test 1,365 outside comparisons and include 16 changes of matching in the actual base rematch. The script also generates 8,000 abstract budget histories with ordinary and high-rank exits, including histories with ten overruns. These are local tests of the formulas. They do not simulate complete cake-cutting executions.
