# What changes in the cubic protocol?

[Sorted market loop](README.md) · [Graph load proposal](../loads/README.md) · [Two ballot calls](../../protocol/division.md#ballot-exit)

**Recommendation.** For fixed precision, take the deterministic [sorting argument alone](#sorting-alone). It removes simultaneous concentration and the search over cyclic offsets. The single market loop is useful when the required accuracy exponent grows. It removes a binary recursion inside each market, but adds a pending piece to the state. It does not remove a recursive role across the whole protocol.

## Both ballot calls

Use the physical parent with no unpaid refunds. Keep the same statistic, ballot arms, accuracy $\epsilon$, tail $\rho$ and guard $h$ as in the [ballot proof](../compiler/ballots.md#why-the-market-entrance-and-every-exit-work). All values in this paragraph are in current positive-row units. Choose a fixed exponent $b$ with $k^{-b}\le\epsilon$, possible since all parameters are bounded below by fixed inverse powers of $k$.

* **Fixed labels.** The main cake is worth at least $1/2-\epsilon$ in every row. The initial shortfall after posting the row maximum at each mixed label is at most $N^{-8}+\alpha+\epsilon\le3N^{-8}(1/2-\epsilon)$, where $N=1000k$ and $\alpha=N^{-12}$. The loop uses only the supplied open graph. Keep both arms of each pair out of its bank. After the final matching, the holder gets her preferred arm and realizes the post. Any observer sees at most the post. In each selected row opposing the holder the reduction exceeds $h$.
* **Unused arms and pool.** From empty holdings use complete comparisons on the positive buyers. The bank includes every unused arm and is worth at least $1/3$ to each buyer, even in the round with no mixed label. A buyer's award is worth at least $1/(3k)-\epsilon$ by summing her comparisons with all the awards. Attach it to her actual winning label in the first call. Even if the main allocation changed her label, the comparison to her original matched label costs at most $\epsilon$ in the posted table. That original holding was within $N^{-8}$ of any open frozen rival. The pool therefore covers all frozen comparisons and the tail. A frozen buyer sees zero additional value.

On remaining positive comparisons the two absolute errors sum to at most $2\epsilon$. In opposing selected rows the lead exceeds $h-2\epsilon>\rho+\epsilon$. Thus the old closures, repeated rounds, drift estimate on the statistic and final child accuracies apply. No stage fixes the winner before the first market ends. [Fixing a provisional winner](../physical/pricing.md#can-the-reserve-keep-a-fixed-winner) would require a stronger theorem.

### A lower threshold for the expensive exit

Write $B$ here for the **list cutoff** in physical division. With the sorted loop, for $L=\lceil\log_2(2k)\rceil$ one may take
$$
 B=\lceil k^{5/6}\rceil L
$$
above a sufficiently large fixed population cutoff. Keep $B=\lceil k^{19/20}\rceil$ if no parameter change is wanted. There are at most $1+\lfloor k/B\rfloor$ ballot rounds. Thus their total market bill at fixed precision is
$$
 O\big((1+k/B)k^{8/3}L^2\big)=O(k^2B)
$$
since $B\le k$ and $B^2\ge k^{5/3}L^2$. The direct passes also fit. The [private blocks](../compiler/ballots.md#charging-individual-queries) still allow $B$ designated readers per side since $B\,2^{\lfloor\log_2(k)/100\rfloor}=O(k)$. Each still-mixed label loses $B$ readers, and each label has at most one short final losing side. If $e$ comparisons close, their bill is $O(ke+k^2B)$. The number of rounds is at most $k+1$, which suffices for the original drift estimate with $\epsilon=\rho\Gamma\tau/(100N^8)$.

The geometric overrun argument below threshold uses the peak list size, with no lower bound on the cutoff. At the high exit there are still at least $\lfloor B/2\rfloor$ positive readers on each side. Thus the number $s$ outside the largest child is $\Omega(B)$, including when a frozen group is largest. The cost stays $O(k^2s+ke)$ and the [dyadic sum](../loads/README.md#global-sum) is unchanged. In particular the market and list portion of the high exit can be bounded by $O(k^{17/6} L)$ in addition to the separate $O(ke)$ charge. This improves a local exponent, with the same conditional $O(n^3)$ guarantee overall.

### Precision for other uses

The [four-payment construction](../credits/sizes.md#precision-with-a-fixed-allocator) needs $b=O(1+k^{1/4})$. The loop applies directly, including with $2k$ as size parameter and a complete graph of sign copies. Its market cost is $O(k^{35/12}\log^2(2k))$, within the original $k^{2.95}$ budget. This removes the separate repeated fixed-precision wrapper in that experiment. It uses the **original** list cutoff. The smaller threshold above is for ballots only. The same calculation at three payment decisions would give $O(k^3\log^2(2k))$, insufficient here.

## Sorting alone

At fixed precision one can keep the [two recursive calls of the feasibility solver](../credits/market.md#actual-algorithm), using just the new order of each stack. This is a separate option without a pending piece.

Normalize the supplied values once on the initial bank. Use those measures for $W$ throughout this market tree. In every node, including a fresh allocation from empty holdings, sort by decreasing $W(C)/p_C$. A buyer null on that node contributes zero on all its cells. At a null-only bank allocate arbitrarily. Keep the [feasibility solver's parameters](../credits/market.md#keep-the-stacks-and-the-two-reserves), in particular $a=1/(10^5\lfloor k^{1/100}\rfloor)$ and $P=o(a)$. Reprice only the reserved suffixes $R$. Send the other unused portion $L'$ to the independent call. The proof of the grant test uses the same owner entitlements, so neither the aggregate order nor an observer's potentially large fraction on $R$ changes that proof.

The two children together have $W(R)+W(L')\le7a W(B)$ by the sorted suffix argument. Across all leaves at depth $d$, the total $W$ is at most $k(7a)^d$. For any one observer the two solution errors add under attachment by winner, including when she is null on one child. Terminal error at a leaf is at most twice her value there. Thus the total error in her original units is at most $2k(7a)^d$. Taking $d=\lceil100(b+2)\rceil$ suffices since $7a\le k^{-1/100}$. At fixed $b$ there are constantly many nodes, so the cost remains $O(k^{2.69}\log(2k))$. Use the original ballot cutoff for this option. Renormalizing $W$ at each node would break the summation.

## Scoring

Both substitutions start with [graph loads](../loads/accounting.md). All five counts refer to the exact protocol. The existing feasibility test's disputed branch saving is included **once**.

| Version | Rules | Branches | Roles | Handoffs | Proofs | Total |
|---|---:|---:|---:|---:|---:|---:|
| Graph loads | 50 | 27 | 4 | 24 | 70 | 175 |
| Sorted stacks with two calls | 50 | 26 | 4 | 24 | 70 | 174 |
| Sorted stacks with the delayed remainder | 51 | 26 | 4 | 25 | 70 | 176 |

- **Shared.** The new order replaces how `A.reserveGrid` chooses the suffix. The deterministic average inequality and utility bound retain `P.reserveGrid`. Keep the price correction proof and all rounding calls. A single feasibility test replaces the explicit ratio-dependent choice. Restoring `B.spend` for the implicit choice of whether to split a cell gives 175 and 177 respectively. Sorting is a proof simplification within an existing obligation. The 174 reading ties the earlier [market test](../credits/README.md#r1-comparisons).
- **Two calls.** Keep the whole original recursive account, including `P.binary`. The aggregate order uses the input measures without changing them in the descendants.
- **Delayed remainder.** Retire `P.binary`. Charge the delay rule, the promise about the pending piece and the contraction argument, one each under A, I and P. Keep the reserve role and the grid handoff. Even after the internal branch disappears, the second ballot still needs the independent allocation, the by-buyer attachment and the sum of the two errors. The gain from the pool still protects frozen comparisons.

E1 stays **(3, 2, 4)** in both versions. The [trial and global accounts](../../rubric/entanglement/loads.md) are untouched. The list still survives failed rounding and the offer exit can still restart on a smaller real bank. There is no new instruction to a daughter group or inherited population scale. The market potential is local to one invocation.

Run `python3 proposals/market/check_ledger.py` for both counts or add `--json loop` or `--json binary` to emit the individual R1 changes. The [numerical checks](check.py) are separate from the scorer.
