# The comparison test after physical settlement

## Counted version

The most useful immediate consequence of [settling with physical pieces](refunds.md) concerns the *next* comparison, including the comparison after two successive children. The [earlier transfer](../two-child/settlement.md#one-transfer-test) uses a two-measure rounding of a signed function on the held piece, plus a strictly positive buffer. Only a constant fraction is needed now. In the scored version keep the existing direct two-row rounding step. For positive $t=t_{h+1}$ round a single fraction $2t+\nu/2$ of $E$ to error $\nu/4$ in each of the two measures, normalized separately on $E$. The fraction is below one. An empty or null restriction contributes zero and can be omitted. For a completion use the empty interval. In either row $z$ the resulting piece $Y$ in a nonterminal comparison satisfies
$$
 2t z(E)\le z(Y)\le(2t+\nu)z(E).
$$
Append one copy to the favorable list and $2b$ copies of $E$ to the adverse list. This preserves the modeled bound and overstates the adjusted incoming advantage by at most $\nu v(E)$. Thus the original worst-edge selection, alignment and estimate (2) apply literally. In particular, $\nu$ is not subtracted twice. The rule also handles $m(E)=0<v(E)$ or the reverse. Keep the existing accuracy schedule here.

## Optional one-interval version

This alternative replaces the positive buffer with a one-sided choice. It uses the old lighter-half construction in a simpler setting.

Choose the initial accuracy to be the largest power of two at most $N^{-T}$, equivalently $\tau_0=2^{-\lceil T\log_2 N\rceil}$. Keep $t_h=8^{-h}\tau_0$. This only tightens upper bounds. The lower bound $t_h\ge N^{-T-1}/2$ leaves the [precision margins](../compiler/precision.md#a-simultaneous-choice-of-tolerances) intact for $B>T+40$. Use this same tolerance in the incoming tests, fresh payments, compiler outputs and genuine restarts. In particular, choose the compiler's fixed exponent to meet the tightened target on every possible child. The power can be chosen by integer doubling.

For one incoming valuation, select the worst adjusted entrance comparison on the actual recut holdings as before. In the chosen edge let $A$ be the posted assigned advantage **before** the term on the held piece $E$. Let $b$ be the installation bit. Write $m$ for the modeled measure, $v$ for the incoming one, and $t=t_{h+1}$. In modeled units the [two-child bound](../two-child/settlement.md#two-successive-children) reads
$$
 A_m-2b\,m(E)+2t\,m(E)\ge0.
$$
The coefficient $2t$ is a reciprocal power of two. There are no signed refund terms.

Start with $Y=E$. Repeat $\log_2(1/(2t))$ times. Halve the current $Y$ by $m$ and keep a half that $v$ values less, breaking ties by order. If $m(Y)=0$ use the empty set. For terminal completion with $t=0$ use the empty set directly. This gives one consecutive interval in the ordered $E$, with
$$
 m(Y)=2t\,m(E),\qquad v(Y)\le 2t\,v(E).
$$
Every admissible cut answer has the required modeled half-value. When the incoming row is null on the interval, both halves work. Repeated halving acts on the retained piece, so no arbitrary choice of an inverse on a valuation plateau is involved.

Append one copy of $Y$ to the favorable list and $2b$ copies of $E$ to the adverse list. This preserves the modeled inequality exactly. In the incoming row the listed advantage is **at most** the desired adjusted advantage. A positive true violation therefore appears with at least the same magnitude in the list. The usual one-sided price bound, clipping and [equal-reference alignment](../../manuscript/sections/app5.tex#L207-L229) give
$$
 A_v \ge (2b-2t)v(E)-P\widehat D_i.
$$
The maximum was taken before halving using the actual $2t\,v(E)$, so proving the bound on the selected edge controls every edge in this incoming valuation. The selected modeled edge only has to satisfy its own inequality. The arguments for physical realization of the posts and host movement are unchanged.

This sets the comparison loss $\nu$ to zero in all downstream estimates. The older displayed bounds with a positive $\nu$ remain valid as weaker bounds. No physical grant is cut out of $E$ by this test. Each selected comparison needs $O(\log N)$ private marks and readings on recorded pieces. The interval contributes at most two new boundaries before splitting at public logical seams. Only the ends of an exposed witness need publication. This fits the same [launch accounting](../compiler/queries.md#query-accounting). It applies on discarded paths too.

Retain the comparison rule and list argument in full. Retire their use of two-row moment approximation. The general moment lemma still serves [physical repayment](refunds.md), small populations, ballots and the market. This option brings back both `A.dyadic` and `P.dyadic` even though the construction runs only once per chosen comparison. The [dyadic overlay](dyadic.json) charges both, reducing either score by two.
