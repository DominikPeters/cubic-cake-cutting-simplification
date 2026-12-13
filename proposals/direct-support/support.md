# Pay directly on ordinary supporting prices

In the [physical version](../physical/README.md#how-to-compose-the-physical-version) no remaining payment has to enforce a prescribed list regardless of division. Delete the forcing step in [the price lemma](../../manuscript/sections/prelim.tex#L72-L108). Keep its price bound, dual cancellation and the component test.

## Payment

Let $h>0$ be a candidate's former **assignment loss** threshold on a physical table $A$ with $k$ rows. Use the first optimum $M$ and ordinary minimal nonnegative supporting prices $p$ on the entire current graph $G$. Set

$$
s_{i\ell}=A_{iM(i)}+p_{M(i)}-A_{i\ell}-p_\ell,\qquad
G'=\{i\ell\in G:s_{i\ell}<h/k\}.
$$

1. Use $G'$ as the candidate successor. Give priority to any candidate whose successor fails [matching coverage](../../manuscript/sections/app5.tex#L54-L61). Use the existing score and tie order otherwise. Include the base whenever it is an actual alternative.
2. Pay only the winner, using $p$ unchanged. Apply the [physical reading test](../../manuscript/sections/app5.tex#L168-L183) on the full entrance audience with supported slack $h/k$ on the complement of $G'$. On failure restore the usual saved holdings, matching and residue. No candidate change or split is installed.
3. On success keep precisely $G'$ and $M$. A graph failing coverage gives the usual component division, proposed only if enclosed. Leave all cross-component edges of $G'$ open until physically protected. Otherwise continue on $G'$.

A tie at $h/k$ is a deletion. Every edge of $M$ survives. All affordability estimates hold with the entry perturbation set to zero. The lower bounds on paid slack, tail, failed reading gap and next accuracy remain unchanged. The null and completion rules precede normalization.

## Why it works

For every perfect matching $Q$ of $G'$, [dual cancellation](../../manuscript/sections/prelim.tex#L83-L93) gives

$$
 W(A)-A(Q)=\sum_i s_{iQ(i)} < k(h/k)=h .
$$

If a surviving **edge** is needed, either the component test stops the call or that edge belongs to such a $Q$. Thus on a continuation the new graph is contained in the old loss-below-$h$ graph.

For example, with all comparisons open take rows $(0,0)$ and $(-1,0)$, and $h=1$. Prices are zero. The first off-diagonal has loss one and slack zero. The other off-diagonal disappears. The survivor is connected but fails coverage. Contracting the diagonal yields two strong components. Discarding the remaining cross comparison, or testing only ordinary connectivity, would invalidate the change. The [existing graph entrance](../compiler/entrances.md#obtaining-the-invariant-at-a-genuine-entrance) handles exactly this directed case.

## All uses

| Consumer | What survives |
|---|---|
| [Neutral placement](../two-child/placement.md#at-the-calibrated-exit-only) | Keep the adjusted optimization for orientation. Use the actual unadjusted physical table for support. With $h=\kappa$ no wrong-bit edge can survive a continuation. The same count or monochromatic split follows. |
| [Angles](../two-child/settlement.md#one-fixed-probe-instead-of-opposite-layout-records) | A nomination excludes every matching through its edge by the proved gap. Use $h$ at or below that gap. All nominations disappear on a continuation. Distinctness, publicity and backup proofs still apply, also at terminal depth. |
| [Signed and movable families](../compiler/progress.md) | Take $h=\Lambda$ on each actual candidate. Absent a splitting candidate, every successor has coverage and every matching in it loses less than $\Lambda$, stronger than the previous $k\Lambda$. The narrow-subgraph, sign, flat, extreme and certificate proofs apply directly. Never pay the fictitious movable base. |
| [Private fits](prices.md#a-second-change-conditional-on-raw-support) | Both price exits already have $k$ large ordinary slacks on the unchanged table. Use the original entrance support at the immediate exit and the actual account support at the later one. The edge count is available in the score. |
| [Significant returns](../two-child/settlement.md#significant-grant-pass) including [restoration](../physical/refunds.md) | The common physical grant pass preserves the entire stopped graph change by direct row inequalities. Never select a smaller set at a lift. The older verification payment in the standalone schedule would still need forcing and is excluded. |
| Other exits and inherited uses | Payment failures, setup failures, measured and null returns, terminal completion, entrance credits, division corrections and market calls have no prescribed-edge forcing step. |

For a uniform implementation use $s_*=\sigma^{320}$ at **every** fresh payment in the combined version. The [precision bounds](../compiler/precision.md#bounds-for-every-population) give $s_*\le h/k$ at every loss-based use, and at most the guaranteed slack at either private use. Replace the test above by $s_{i\ell}<s_*$ and pay the complement with slack guarantee $s_*$. The same strict matching inequality applies. This removes even the need to supply the different loss thresholds to the payment routine. Keep them in the proof.

## Cost and scope

For the original score and the score including all deletions, a covered new graph at a given table scores at least as well as the former graph. Publicity uses the frozen entrance. Deleting edges can only lower the heavy rank and the certificate count. If the old graph failed coverage then the smaller one containing $M$ does too by contraction. This is a local comparison. The two executions can have different subsequent histories.

No cut or evaluation is added. Apply the [attempted and retained charges](../two-child/schedule.md) to actual graph changes, including large first continuations. Every installed deletion carries the old thirty-tail guard at a fresh payment and the transferred inequality at a lift. Deleting a low-loss comparison never qualifies it as public without the original publicity condition.

Remove A.raise and P.raise at both fresh and verification uses. Keep A.support, A.pay, A.components, B.split, P.price, P.dual, P.component and all guard and progress proofs. The displayed inequality uses the existing summation of slacks with a changed threshold. A stricter count separates the use of coverage to pass from matchings to edges. No extra saving is claimed for ceasing to compute individual assignment losses. See the [finite checks](check_support.py).
