# Division by ordinary scalar splits

The [physical return](refunds.md) changes what a division has to implement. From now on a grant is an actual piece. At entry and on every restart there is no outstanding schedule of promised fractions. This note specializes the [common reserve](../compiler/common.md) to that case. It bypasses the future-color basis, the zero-denominator extensions of that basis, and the need to optimize batch width against the number of earlier levels. This is an implementation of ordinary one-color extraction. Its error and cost arguments are included here.

## The only operation in an ordinary or offer attempt

Use the same positive rows, public endpoints, list, thresholds, initial matching, fixed normalized units on the current unallocated piece $U$, and high-rank stop as in the [online separation proof](../compiler/rounding.md). Given a recorded subpiece $C$ and public step function $0\le f\le1$, seek a subset $Y$ such that
$$
  \left|\mu_i(Y)-\int_C f\,d\mu_i\right|\le e_o
$$
in every positive row. Ask for just this mass to accuracy $e_f/4$ in each listed row, by the [private-block lemma](../../manuscript/sections/app5.tex#L315-L333) with two colors of rates $f,1-f$. The complement has the opposite error. Use normalized units on $C$ if necessary and omit rows null there. With no constraints one can take any recorded cellwise allowed choice. Publish the resulting boundaries and test all rows. A failure uses exactly
$$
 F=\mathbf1_C(\mathbf1_Y-f).
$$
The [online update](../compiler/rounding.md#online-separation-proof) appends a new reader, moves the statistic and retries this split only, subject to the same budget and high-rank tests. No accepted part changes. Discard a whole provisional allocation only at the ordinary overrun or high-rank stop. In particular the offer snapshot stays fixed during retries. Null rows on $U$ still use the original null rules.

## Realize two binary choices before making grants

Write $D$ for the initial measured statistic, taking $D=0$ for constant plans. Write $Q_0$ for the snapshot, taking $Q_0=0$ with no offers. The [entrance corrections](../compiler/entrances.md#obtaining-the-invariant-at-a-genuine-entrance) $z_j$ are affine in $D$. This includes the constant corrections on every renewed piece. With the notation of [the prepared base](../compiler/common.md#one-prepared-base), the rates are
$$
 b_j=z_j+(1-\sum_\ell z_\ell-x)/k,\qquad
 r=\gamma,\qquad f^\pm=\Lambda(1\pm(Q_0-c)/4).
$$
Here $x$ is the total of reserves and offers in the attempt. There is no factor depending on earlier refunds. Every individual rate is affine in one of $D,Q_0$ or constant, lies in $[0,1]$ at both endpoints, and the sum is one for every binary choice. The endpoint assertion follows from the explicit nonnegative corrections and their pointwise cap on $[0,1]$.

1. Split $U$ at rate $D$, using the sets themselves for a recorded indicator. On each side split once at rate $Q_0$. Interpret the two membership bits as values of $D,Q_0$. There are at most four pieces. They can each have many components.
2. In the ordinary attempt, on each piece take each reserve and base grant successively at its constant rate divided by the sum of remaining rates there. Give the last positive color the rest. Skip zero rates. Combine all portions of each color.
3. For offers do this first only for the reserve $W$ and the two offer families on each piece. Choose offers by the original supported assignments on the **actual** combined colors. Continue the same scalar extraction for the base grants on what remains of each piece, with the same rates as if the list had never been interrupted. Include the union $L$ of all unchosen offers as a further piece with equal rates $1/k$ in this base pass. Count the duty to redistribute $L$ in full. It is disjoint from every continuing piece.

Do not erase the list at a change of piece. The new split calls in a late pass have exactly the same failure test, with value zero off the tested piece. At bounded population size direct rounding can still be used, as in the earlier compiler.

## Error without continuation moments

Fix one row. Write $e=e_o$ in any positive row and $e=e_f/4$ for a reader on the list at the beginning of the attempt. The mass of the first bit differs from the intended mean of $D$ by at most $e$. The mass of the second bit differs from the intended mean of $Q_0$ by at most $2e$ by summing its tests on the actual two sides. There is no product of the two variables in any desired rate. Since the slopes have magnitude at most one, the predicted mass of any output before sequential extraction changes by at most $2e$.

On one piece let its original measured mass be $m$, let $s$ be the sum of the remaining fractions, and let its actual remainder have mass $ms+u$. Extracting rate $a$ at conditional fraction $a/s$ with signed error $v$ gives output error $au/s+v$ from $ma$. The next remainder error is $(1-a/s)u-v$. Both have magnitude at most $|u|+e$. This also covers an empty physical remainder. For the last color there is no new error. Hence in one piece each output has error at most the number of colors times $e$, including after the pause to choose the offers. The separate contribution from $L$ differs from its actual mass divided by $k$ by at most $ke$. No claim that $L$ is small is required.

There are at most $3k+1$ colors on each of four pieces and $k$ on $L$. The error from the original target, plus $\mu_i(L)/k$ for a base in the offer attempt, is at most
$$
   (2+4(3k+1)+k)e < 4M^2 e,\qquad M=8(k+1).
$$
Thus every positive reader has ordinary accuracy $\eta$, and every initial list member has fine accuracy $\delta$. The same [offer margin, rematch and renewal](../compiler/common.md#offer-attempt) follow. Later list members only need ordinary accuracy on what was already done. All of these tests use the original normalization on $U$.

## Cost and scope

For a peak of $R$ listed readers one split has at most $R$ moments and at most $R$ active readers per color. Use $\ell=\max(1,\lfloor\log_2(k)/100\rfloor)$ private levels and a constant number of blocks. Up to the stop $R\le\lceil k^{19/20}\rceil$ and $R2^\ell=O(k)$. Each attempt at one split costs $O(kR)$, including all-row publication and testing. At most $3+4(3k+1)+k$ accepted splits and $R$ failures cost $O(k^2R)$, including the failed split triggering an overrun. Since every discontinuity was recorded, extra components of a piece introduce no new readings. Reuse exact seams and the chosen physical endpoints on plateaus.

The [sum of peak list sizes](../compiler/common.md#cost-and-termination) remains $O(a)$ for actual minority $a$. The [high-rank ballot rounds](../compiler/ballots.md) remain necessary in this proposal. They use the private-block lemma with many colors, starting with $w=1$ and no refund colors. Their charge is unchanged. Thus a full invocation retains $O(k^2a+ke')$ for $e'$ newly closed incidences. Neither an extra child contract nor a new precision ladder is used.

**Scope of credit.** This gives a second way to see why the batch addition is unnecessary after [physical settlement](refunds.md). The constant-span one-color proof there also suffices by itself. Count this once. The list, supporting prices, reserve growth, menu, redistribution, private blocks and high-rank fallback all still do work. If the preliminary binary splits are judged a new rule they may be skipped in favor of the ordinary one-color lemma.
