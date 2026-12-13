# Whole offers with no second cutting pass

An [offer attempt](../compiler/common.md#offer-attempt) can give **two whole offers to each positive buyer**. Round the reserve, base and all offers together, before making any allocation decision on them. No offered cake ever returns to the cutters. The complication is that unchosen offers can have a large relative price when one family is scarce. Limiting the strength of the offer signal on the **central span** of the observed means suffices. Extreme means can remain arbitrarily far outside that span.

This is an optional substitution under [physical returns](refunds.md). It retains assignment, a common reserve, the online list, geometric restarts and the [high-rank exit](../compiler/ballots.md). The resulting number of queries is unchanged. No additional R1 saving is presumed here.

## One choice of signal

Use the [same scales and tolerances](../compiler/common.md#precision-and-control) throughout. At an offer trigger let $p$ be the number of positive readers, $t\ge2$ the number on the snapshot list, $r=\lfloor t/2\rfloor$, and $q_i=\int Q_0\,d\mu_i$ the means of the snapshot, in ordinary $U$ units. Write $q_{(j)}$ for their order statistics over **all** positive readers. Set
$$
 R=q_{(p-r+1)}-q_{(r)},\quad B=\gamma\Lambda^3,\quad
 s=\min\left(1,\frac{B}{\Lambda R}\right),\quad
 e_i=\begin{cases}\delta&i\text{ on the snapshot list},\\ \eta&\text{otherwise}.\end{cases}
$$
Each side of the central listed gap contains at least $r$ listed readers. Thus $R\ge d>0$. Take the first midpoint $c$ of a consecutive gap of all or of listed means, in fixed order, certifying at least $r$ readers of each sign by
$$
  \pm\Lambda s(q_i-c)\ \ge\ 16(e_i+g).
$$
Use the ordinary bases with $x=\gamma+2p\Lambda$, one reserve $W$ at rate $\gamma$, and $p$ offers of each rate
$$
 f^\pm=\Lambda\big(1\pm s(Q_0-c)/4\big).
$$
The rates are positive and their total contribution is still $2p\Lambda$. Every permitted $c$ lies in $[q_{(r)},q_{(p-r+1)}]$.

**Existence.** When $s=1$, the central listed gap certifies its two sides since $\Lambda d/2>16(\delta+g)$. When $s<1$, a largest full gap between the two central order statistics is at least $R/p$. At its midpoint even ordinary readers on both sides qualify, since $B/(2p)>16(\eta+g)$. Both inequalities follow from $d=\eta/P_0^9$, $\eta=\gamma\Lambda^{10}$, $\delta=\Lambda^5\eta$, $g=\Lambda^3\eta$ and $\Lambda=P_0^{-D_0}$, $D_0>10$. In both cases
$$
 \Lambda s R\le B.
$$

Round all $k+2p+1$ colors together using [ordinary scalar splits](scalar.md), omitting the unselected union there. Keep the same list, stopping priorities and attempt budgets. During the attempt do not change these rates if the list grows. Every color is accurate to $e_i$ in $U$ units. No label needs fine accuracy for a reader first listed after the snapshot.

## Allocation of the whole pieces

Scale each positive row by $a_i=\gamma/\mu_i(W)$ as in the [original attempt](../compiler/common.md#offer-attempt). Thus $1/2\le a_i\le2$, each row values $W$ at $\gamma$, and a physical offer of sign $\pm$ has scaled value within $2e_i$ of
$$
 A_i^\pm=a_i\Lambda(1\pm s(q_i-c)/4).
$$
Use additive support on labels and subtractive support on offers, all in these scaled units.

1. Put the base grants at their specified labels. Optimize on the positive graph with these actual holdings and compute nonnegative additive support $u_j$. As in [the true base rematch](../compiler/common.md#the-true-supported-target-on-the-common-reserve), the prepared matching had at most $4\eta$ shortfall in each positive row, so $0\le u_j\le4k\eta$. Frozen pairs stay fixed. No common term from unchosen offers is needed in this calculation.
2. Use the [two complete assignments](../compiler/common.md#choosing-one-offer-per-positive-agent) to all positive buyers, one assignment per family. Normalize each family's minimum subtractive price to zero. Every price is at most $4\eta$ since a holder can compare against the zero-priced item. For each buyer each best net value lies within $2e_i$ of $A_i^\pm$ by the same comparison. Thus each certified buyer's signed net difference is at least $16(e_i+g)/4-4e_i>g$. Shift all plus prices by the midpoint of a widest gap in $[-g,g]$ left by the net differences. Give each buyer her assigned offer of the preferred family. Each sign has at least $r$ buyers, every buyer is supported against all selected offers, and the net lead over every selected offer of the opposite sign is at least $g/(p+1)$. The price $h$ of a selected offer has spread at most $4\eta+g$ across the selection.
3. Assign the remaining $p$ whole offers to these buyers by a single complete optimum with subtractive prices $h'$. Within each family all $h'$ differ by at most $4\eta$. **Both families still have at least $r$ offers.** Some remaining plus offer $j$ goes to a reader with $q_i\le q_{(p-r+1)}$, since fewer than $r$ readers are strictly above that value. Against any remaining minus offer $\ell$, support gives
$$
 h'_j-h'_\ell
 \le a_i\Lambda s(q_i-c)/2+4\eta\le B+4\eta .
$$
   Thus every plus price exceeds every minus price by at most $B+8\eta$. Likewise a remaining minus holder with $q_i\ge q_{(r)}$ gives the reverse bound. In particular the spread of $h'$ is at most $B+8\eta$. This comparison needs no upper bound on the full range of the means.

Attach each buyer's **two** offers to her winning base label. For each positive label $j$, translate $u_j-h_j-h'_j$ to common minimum zero on those labels, obtaining $\pi_j$. Set $\pi_j=0$ on frozen labels. On $W$ use constant correction rates $\pi_j/\gamma$. Their total is at most
$$
 \frac{k\big((4k+12)\eta+g+B\big)}{\gamma}
 = k\big((4k+12)\Lambda^{10}+\Lambda^{13}+\Lambda^3\big)\le N^{-12}.
$$
Against a positive rival the corrected advantage is the sum of three true supported advantages. The first offer supplies the strict gain over the other sign, and the second offer cannot cancel it. In $W$ units the resulting strict gain is at least $g/((p+1)\gamma)>4\Lambda^{15}$. Against frozen rivals the [old rematch loss](../compiler/common.md#the-true-supported-target-on-the-common-reserve) of at most $(2+8k)\eta$ in $U$ units still applies. Both actual offers and the translated correction only help the positive holder. A frozen reader sees no change. All offers, base grants and $W$ form one partition of $U$, including any components of zero value. First-offer signs give the new groups. There are at least $r$ buyers of either sign even with ties in either optimum. The old [cost and termination proof](../compiler/common.md#cost-and-termination) applies without modification.

Equivalently, the numerical part may search all positive matchings, all assignments of pairs of whole offers and all two-group partitions of the required size for this same bounded support. The construction proves success. Merely changing to such an enumeration earns no proof credit.

## Trade-off

This removes all dependence of later cuts on offer assignment. It also works if the first numerical rematch is computed after the two complete offer assignments, since their graphs do not use the fixed labels. The new full assignment costs no queries. The only extra computation before rounding is the choice of signal from publicly measured snapshot means. Physical recovery at a failed attempt still just restores the whole previous piece. The high-rank routine has a different problem, with unselected rows lacking even ordinary accuracy, so this construction does not eliminate its independent market.

In the original R1 interpretation, `A.cleanup` covers redistribution and rematching. Both duties survive in numerical form. Keep it charged under the last-use rule. Moreover a separate charge for the quantile bound on the new support spread would *cost* one point. This variant is useful when having a single pass is worth that trade. [Local checks](check_whole.py) cover the inequalities, price orientation and whole-piece comparisons, including adverse central ties and extreme outliers.

