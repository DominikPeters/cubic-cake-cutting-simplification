# All unused arms can be allocated together at the end

**Physical result for every high-rank entrance.** A run of $t$ rounds needs $t+1$ calls to the approximate allocator in place of $2t$. The extra call takes a higher precision exponent and uses the [one-reserve chain](../two-child/division.md). The Robertson–Webb order remains the same. This observation also works for the [fixed single ballot](../compiler/ballots.md) without a projection, a counter or a new selection rule.

There is a subtlety. The union of the unused options is huge compared with the last tail. An early deletion cannot be justified by saying that all future cake lies in the tail. The argument below follows the value obtained by **the final holder** through changes of ownership.

## Procedure

Use the physical half rates and scales of [the ballot verification](schedule.md#physical-verification-for-either-schedule), or the original fixed-batch parameters with the same small accuracy. Fix $0<\epsilon<1$ throughout the run. In each round $r=1,\ldots,t$ on $V_r$, use the usual main allocation with the maximum posts. Give each option winner her actual choices. Put the **entire independent pool and all unused arms** into a common pile $C$ and do nothing with them yet. Continue on $V_{r+1}$, the small tail. A positive row remains positive throughout. Keep the positive graph only, recording each designated deletion provisionally without spending any of its charge on another trial. Frozen labels receive nothing. Run at least one round and continue until purity. No other branch needs to test the provisional deletions.

Apply the chain once from empty holdings on $C$ to the complete set of positive buyers. Require absolute error at most $\epsilon\,v_i(V_t)$ in every row. Attach the awards by buyer to the **last** matching. Certify the recorded deletions and frozen comparisons. Make the ordinary final two-color split on $V_{t+1}$.

## Why early losses survive

Let $H_{ir}$ be row $i$'s value for its current winning label immediately after the main grant and choices of round $r$, excluding the common pile. Write $H_{i0}$ for its original matched value. All values in this proof use the original units. The preceding matched edge was still open at the beginning of each main call. Its label only gains. Therefore
$$
 H_{ir}\ge H_{i,r-1}-\epsilon v_i(V_r).
$$
The open shortfall is at most $\epsilon v_i(V_r)$, so subsequent active calls have the required entrance in the smaller units. No provisional deletion is a current matched edge. All positive allocations outside $C$ and $V_{r+1}$ are fixed after round $r$.

A designated rival label in round $r$ trails $H_{ir}$ by more than $(h-\epsilon)v_i(V_r)$. Its later gains before attachment are at most $v_i(V_{r+1})$. The new winning value can fall by at most $\epsilon\sum_{\ell=r+1}^t v_i(V_\ell)$. The final common-pile award to the reader trails the award attached to **any** other label by at most $\epsilon v_i(V_t)$. Consequently after attachment her margin over this rival exceeds
$$
 [h-(t+1)\epsilon-(\rho+\epsilon)]v_i(V_r)>2v_i(V_{t+1}).
$$
Here $t\le k+1$, $\rho=h/N$ and the market accuracy is as in the schedule. The last matching itself supplies every witness. This also pays for all future additions to these labels.

The first independent pool gives $C$ value at least $v_i(V_1)/3$ in every positive row. Summing the last call's complete comparisons gives an own award of at least $v_i(V_1)/(3k)-\epsilon v_i(V_t)$. Relative to a frozen rival this covers the initial $N^{-8}v_i(V_1)$ deficit, the $t$ possible main errors and twice the final tail. Null rows still hold favorites. A surviving positive comparison now has error at most $2\epsilon v_i(V_t)$ as required. The argument for earlier closures outside the high-rank run is unchanged because all of $C$ belonged to the original residue. After the last matching there is no conditional witness and no debt to carry to a child.

## Precision and accounting

In each positive row $v_i(C)\le v_i(V_1)$ and $v_i(V_t)\ge(\rho-\epsilon)^{t-1}v_i(V_1)$. Choose the least positive integer $L$ with
$$
 k^{-L}\le\epsilon(\rho-\epsilon)^{t-1}.
$$
This takes $O(t+1)$ for inverse-polynomial parameters. The final chain costs $O((1+L)k^{2.76}\log(2k))$ by the explicit depth bound in its proof. Its grid cap, split precision and whole-cell operations per level are independent of $L$. All members of $C$ are recorded ordered pieces. Public seam readings and the ordinary rules for flat answers still apply. The $t$ fixed-precision main calls cost the same order altogether. Thus the original $O(k^2b+ke)$ estimate holds, including for the fixed batch at $b=\Theta(k^{19/20})$. No repeated allocation or premature billing of a provisional closure is needed.

An exponential dependence on $L$ in the old binary market bound would not justify this step. The new form still has an independent complete allocation, still attaches by buyer and still needs an accuracy proof. Top-level call count alone overstates the improvement. No last use of the independent role is removed.
