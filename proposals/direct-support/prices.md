# Keep every posted deficit

The [combined version](settlement.md) uses the same signed representation with [numerical calibration terms](funding.md). Its single reserve rule and full score supersede the standalone selector at the end of this note.

This change to [physical 44](../physical/physical.json) saves **one** point. It drops the large-deficit cutoff from every conversion. The separate cap on the *price error* and its early payment stay in force.

## Conversion

Use the [same additive fit](../two-child/prices.md) on the full table. Write $x$ for the shifted deficit and $y$ for its posting. Public edges and private exceptions have $y=x$. Every edge satisfies $0\le y\le x$ and $x-y\le b$, where $b$ is zero for public edges. In particular a shifted matched zero has $y=0$.

Keep the entrance checks and the existing debit conversion. On a working slot $W$ put $w=v(W)>0$ in incoming units. The model measure $m$ also has $m(W)>0$. For any real $z$ write
$$
 z=q_z w+r_z,\qquad q_z=\lfloor z/w\rfloor,\qquad 0\le r_z<w .
$$
Mark the incoming prefix $L(r_z)$ of value $r_z$, with the empty prefix for zero. Share a mark across equal targets. Quotients can be computed even for negative potentials by finite doubling and binary search, with no valuation queries. A whole-slot coefficient is a signed integer in the expression for a score.

* For a direct entry use $q_x W+L(r_x)$.
* For a private potential posting $y=(z_i-z_\ell)_+$ use the same positive part rule as in the fit. A zero posting uses the empty piece. For a positive posting use
$$
 (q_{z_i}-q_{z_\ell})W+L(r_{z_i})-L(r_{z_\ell}).
$$

The expression reads exactly $y$ under $v$ and is nonnegative under every measure. Indeed a positive difference has either a positive whole coefficient covering the subtracted prefix, or equal quotients and increasing residues. Distinct targets order every legal pair of cut replies, including for valuations with plateaus. Every shifted matched zero stays exactly zero.

Keep all setup tests on fixed pieces, debits and individual marks with their former tolerances. A failed test still supplies the measured discrepancy on the untouched account. There is no test or assertion of absolute conversion accuracy on a large old deficit multiplied out. The [entrance estimate](../compiler/precision.md) uses the bound on debits at the shifted favorite and nonnegativity of every rival deficit. Both hold unchanged. A later invocation uses its actual numerical entrance table, shifts afresh and repeats the same construction. No descendant is asked to preserve the accuracy of an old whole coefficient.

## Why every required comparison is short

In a signed comparison add the whole-slot coefficients as signed integers. For example the contribution from the posted old deficits is the rival expression minus the assigned expression. Use the incoming posting in the comparison and restore the true entries in the inequality. If $d$ denotes the rest of the advantage, then
$$
 d-x_{\rm assigned}+x_{\rm rival}
 \ \ge\ d-y_{\rm assigned}+y_{\rm rival}-b .
$$
Thus the ordinary worst-edge selection in true units still works. The same inequality holds for a deleted rival, a raw nomination, a completion and a comparison across an earlier split. No assumption on the size of either deficit enters this step.

The [alignment lemma](../../manuscript/sections/app5.tex#L207-L229) is called only on a signed list $S$ with $m(S)\ge0>v(S)$. A nonnegative incoming list already proves the desired transfer with the usual posting and rounding allowances. No new test is needed. Write
$$
 S=cW+\sum_{j=1}^t s_j L_j,\qquad s_j\in\{-1,1\},
$$
where the $L_j$ are the ordinary interval terms, including at most four deficit prefixes. Count ordinary multiplicities and recorded runs as before. For terms in $W$ alone, the two signs imply
$$
 -t\le c<t
$$
by bounding the remaining sum in absolute value by $t\,m(W)$ and $t\,v(W)$ respectively. This applies even when one measure vanishes on the held piece or on a prefix. If the [raw nomination](../two-child/settlement.md#one-fixed-probe-instead-of-opposite-layout-records) appends its probe $Z$, then $m(Z)\le m(W)$ and $v(Z)\le2v(W)$ by the fixed-host tests. Allow $|c|\le2t$ for these lists. With a numerical term $\alpha C$, the same bound follows immediately from $\alpha\le u$ and the entrance cutoff bound on $C$ in both measures. The separate minimum-angle comparison with a debit interval has no deficit at all. The same argument works for the [stock variant](../physical/stock.md).

Consequently the expanded list passed to alignment has at most $3t$ terms. Each whole slot is one interval in recorded order with its endpoints and both totals known. This changes the linear query charge and the alignment loss by at most a constant factor, absorbed by the existing polynomial margin. Only the net coefficient ever expands. Even two arbitrarily large nearly equal deficits incur this bound. Signed addition of integer coefficients is part of forming the signed comparison. There is no search or change of policy depending on their magnitude.

## Cost and score

Allow a direct mark for every public incidence and for every private exception, including those above the old cutoff. This is already the worst-case allowance. Each private class of size $h$ still uses at most $2h+\min(k-1,h^2)$ marks on a slot. The public incidence bound, private $O(k^{3/2})$ bound, and linear alignment bound therefore keep the existing $O(n^3)$ query recurrence. As with the fit, this is a query claim. Integer sizes need no uniform bit bound.

Remove B.clip for deficit conversion. Replace P.clip by one proof of the signed length bound above at the same cost. Charge all of A.convert, A.compare, P.list and the fit and payment machinery as before. Under R1 the net change is **+1 saved**, taking physical 44 to 45 if used alone. Counting scalar coefficient addition as a separate operation would give zero net savings. No claim is made here to dispense with early payment for a large fitting error.

[Exact arithmetic checks](check_prices.py) exercise signed pricing and transfer including the probe, tiny and zero parts, large quotients, and arbitrarily different model readings. The universal argument is the pair of sign inequalities.

## A second change conditional on raw support

The raw support rule allows **one additional retirement**, independent of the signed length bound. Use the actual optimum and raw supporting slacks for every candidate. A payment at slack threshold $s$ marks every frozen edge with slack at least $s$. Give priority to a successor that lacks matching coverage, using its actual strong components with surviving cross-edges still open. The successor keeps the optimal matching. A failed physical payment restores its saved unspent account as before.

**Entrance.** Keep B.largePrice. A fitting error above $\delta_{\rm cap}$ calls the ordinary payment at slack threshold $\delta_{\rm cap}$ on the unshifted entrance. The [fit proof](../two-child/prices.md#why-the-error-buys-progress) gives at least $k$ slacks above the threshold. Use the original unshifted support and supplied matching for failure as in the [early exit](../two-child/prices.md#large-errors-need-an-explicit-exit).

**Funded exit.** Keep the attainer and the available moves it supplies. Offer the unchanged compensated baseline plus the moves supplied by that witness. The signed move family always contains the baseline and includes both orders of each eligible placement of a supplied pair. With no supplied pair the signed family is the singleton baseline. In particular an error-only witness supplies the empty pair, with no arms to place, so it uses no host, backup, pivot or exchange. There is no substitution of an actual host by a nearby one for an empty placement. This convention concerns absence of an arm pair. A physical interval of zero reference mass can still have positive incoming mass and remains a genuine arm. A winning movable witness supplies the [movable placements](../two-child/movable.md#one-payment-on-the-compensated-account) independently of signed arms. Empty signed arms alone do not authorize dropping those placements.

It suffices to offer moves from the final winner. In a movable layout a winning signed witness supplies range at least $\chi_M/3$ and the signed proof applies on its own. A winning movable witness gives a protected head with magnitude at least $\chi_M/3$ and the movable proof applies on its own. One can equivalently retain the independent movable family whenever available. A private attainer only needs the baseline. Ties use the recorded attainer consistently.

On the full raw account $B$ use the [funded threshold](../compiler/precision.md) $s=\Lambda/k$ in all cases. A private attainer of class $H$ has $b_H/B_H\ge\chi/3$ by [the funded bound](../two-child/settlement.md#small-held-piece), where $B_H$ is that class's common account value. Since $s<\chi/3$, the fit proof gives at least $k$ raw slacks above threshold on the unchanged baseline. All actual new grants at a private label still have one common value in that class. The baseline remains affordable by the previous funded estimate. The proof does not need to identify any specific private incidence for payment.

In the absence of a splitting successor, maximize the common public-edge, total-edge, rank and certificate score among funded candidates. In the [schedule notation](../two-child/schedule.md#counting-retained-payments) this is $S_j+(e-e')/K$, with $e,e'$ the edge counts. The total-edge term already appears in the summed progress bound. The baseline at a winning price signal guarantees at least $k/K>1/2$ and every former guarantee on $S_j$ alone survives. The measured and calibrated exits retain their rules.

Thus no call targets a set of private edges for payment. Remove A.privatePay at **both** uses. Keep B.largePrice, B.price, P.anchor, A.best, A.pay, A.support and the scheduled edge-count term charged. This extra point assumes the common raw selector and ordinary signed move family are adopted. A separate charge for a new policy to select candidates would consume the point, so the version retaining every available movable alternative is conservative.
