# A cubic protocol with direct support

**Working manuscript · 175 obligations under R1.** This draft fixes one version of the protocol and gives a conditional composition argument. The two technical chapters specify the [trial](trial.md) and [physical division](division.md). They use local lemmas from the linked sources. The [live inventory](obligations.md) lists all the charges. No new retirement is claimed.

The [graph load proposal](../proposals/loads/README.md) gives an alternative cost proof with fewer dependencies. Its three edits change the choice of scale, the number of comparison pairs and the local score. This chapter keeps the direct-support version for comparison.

**Question.** Given $n$ finite nonnegative nonatomic measures on $[0,1]$, produce a partition into bundles $X_i$ with $v_i(X_i)\ge v_i(X_j)$ for all $i,j$. Bundles can be disconnected. Count each cut and evaluation for each person separately, including work later discarded. Arithmetic and finite enumeration are free. All orders used to resolve ties are fixed in advance.

The key distinction is between learning that a division is possible and carrying it out. A trial can report two readers who disagree on the value of part of the residue. The outer procedure can use that disagreement to create two groups. If implementing those groups proves expensive, the very failures of implementation supply evidence for a better balanced split. Only after the groups have physical protection does the population decrease.

## State and contract

Keep $k$ labelled bundles of fixed cake, a disjoint ordered residue $U$, a bipartite graph $G$ of open reader–label comparisons, the fixed values $A_{ij}$ on its edges and a perfect matching $M$. The bundles and residue exhaust the current cake. The matching can change. At a genuine call the readers use their own measures. In a modeled call an entry of $A$ can be a numerical score and readers may share measures on the new cake.

For an invocation at nesting depth $h$ put $N=1000k$, $t_h=8^{-h}N^{-T}$ with $T$ fixed as in [the trial](trial.md). For every edge of the entrance graph require on return

$$
 A'_{iM'(i)}-A'_{ij}\ \ge\ (2b_{ij}-t_h)v_i(U').
$$

Here primes refer to the returned state. The bit is one exactly for a newly closed edge. At entrance the same inequality holds with bits zero. A reader null on the residue therefore has an exact favorite. All quantities in this inequality use the caller's units. A modeled call is always checked again in the incoming measures before its changes can become real.

| Result | What the caller gets |
|---|---|
| Complete | The residue is exhausted and the matching gives open favorites. |
| Continue | A smaller connected matching-covered graph and a guarded matching. Every retained deletion is included. |
| Graph division | A matching but no connected matching-covered graph. Keep all surviving comparisons, even across proposed groups. |
| Null or measured division | The entrance graph, bits zero, a matching and a physical residue. Either some but not all rows are null or a recorded indicator separates normalized positive rows by at least $\sigma^{325}$ in range. |

A graph is matching-covered here when every edge extends to a perfect matching. Closed comparisons have witnesses. A newly closed rival can gain at most $v_i(U')$, less than the guard if the value is positive. Its witness label can only gain. If that witness later closes, follow its successor. Times increase strictly. Cross-group witnesses must cover the entire rival group's future cake. Thus when execution ends, a favorite among open labels is a favorite among all labels. This is the [witness argument](../manuscript/sections/app5.tex#L22-L38).

## Execution

Evaluate total values. Assign empty bundles to zero-total readers and omit them. If everyone is null give the cake to one reader. Start the positive population with empty bundles, the complete graph and an arbitrary matching. Each phase begins at size $K$ and follows the unique child larger than $K/2$ while one exists. Other children start new phases.

```text
Solve(state, K)
    repeat
        if every row is null on U
            distribute U arbitrarily and finish with M
        if some row is null or G is disconnected or lacks matching coverage
            result ← the corresponding division input, with nullity first
        else
            result ← Trial(state, entry level for G, depth 0)
        if result is complete
            return the assigned bundles
        if result continues
            state ← the whole verified successor
            continue
        children ← Divide(result)
        for each unfinished child of size c
            Solve(child, K if 2c > K else c)
        return the union of the completed assignments
```

Every real invocation resets $h=0$, even when entering at a sparse scale. Only the trial invokes a deeper modeled trial. It never runs `Divide` within a model. `Divide` sees the genuine physical return, with no promise against future cake. It can change the intended partition before making any recursive call. A frozen null group is finished. Bounded sizes use the terminal trial and direct rounding for a proper division. A terminal singleton exhausts its slot and has no discrepancy. See the [small cases](../proposals/two-child/leaves.md#coverage-at-one-and-two).

**Ordered pieces.** Store the actual queried endpoints and their required audience readings. Traverse an ordered union by summing known component values, making one interior cut when necessary. Use the start for zero and recorded ends for cumulative targets. Reuse identical marks. A plateau can have positive value to another reader. Account for its actual contents and publish new boundaries where an argument needs them. Every restoration reuses the saved pieces. See [endpoint accounting](../proposals/compiler/queries.md).

## Why the composition would be cubic

Assume the trial's local transfer, progress and audience estimates and the division chapter's rounding and market lemmas. The following gives the global implication of those assumptions.

For a large phase set $D=1024$, $L=\lceil\log_2(2K)\rceil$, $H=\lceil\log_2 L\rceil$, $d_j=\lfloor K/D^j\rfloor$, $w_j=2^{1-j}$. Enter at the first $1\le j\le H$ with more than $500K^2/D^j$ edges, otherwise at $H+1$. At bounded size use the direct terminal convention. The fixed cutoff makes even the last dense degree large since $D^H\le(2L)^{10}$.

**Pay for attempts.** At level $j$ the [local reading bound](../proposals/compiler/queries.md) is $O(K^2(j+2)^rD^{1-j})$ for fixed $r$. It includes ancestor readings. There are at most four children per attempted node. The geometric sum over depths $s$ is bounded by

$$
 O\left(K^2(j+2)^rD^{1-j}\sum_{s\ge0}(s+1)^r(4/D)^s\right)=O(K^2w_j).
$$

A live ancestor can have at most one earlier sibling result on this path, with fewer than $K$ losses. Thus the difference in the graphs being read is at most $HK=o(K^2/D^H)$ edges. Discarded alternatives are included even if all their graph progress disappears.

**Pay for continuations.** Expand only the retained graph path of each genuine continuation. A local payment is a leaf. A retained single first child with at least $K$ losses is a leaf at its parent's weight. Otherwise a retained continuation has two successive continuing children. Their weights add to the parent's. The leaves therefore sum to the root weight. This argument requires keeping both children's entire graph changes.

For a leaf with edge counts $e,e'$, let $p$ count losses public to the incoming classes. Let $R_j$ be the rank of the graph of incidences at labels of degree at least $d_j$ on the original $2K$ vertices, including isolates. Let $C$ count [sparse certificates](../manuscript/sections/app5.tex#L185-L201), a matching together with a spanning connected matching-covered subgraph using at most $2(k-1)$ additional edges. The local claim is a decrease worth $\Omega(w_j)$ in

$$
 w_j\left(p/d_j+R_j(G)-R_j(G')\right)
 +L^{-1}\log_2\frac{C(G)}{C(G')}
 +(e-e')/K+(K/L)\log_2(e/e').
$$

At fixed depth, [first exposure](../manuscript/sections/app2.tex#L290-L310) bounds total public losses by $O(Kd_{j-1})$. Rank drops sum to at most $2K$ since edges only disappear. Summing over $j$ costs $O(K)$ since degree ratios are bounded and the weights sum to at most two. Certificate logarithms start at $O(K\log K)$ and cannot increase through divisions by the spanning-tree injection. Edge counts decrease along the unique large path, so the remaining terms sum to at most $K+2K\log_2(K)/L$. Together this gives $O(K)$ root weight. Divisions and completions add at most $O(K)$ more. Thus all trials cost $O(K^3)$ per phase.

**Pay for divisions.** If actual child sizes are $k_i$ and $a=k-\max k_i$, then
$$
 k^3-\sum_i k_i^3\ge k^3-k(k-a)^2\ge k^2 a.
$$
This telescopes over the actual division tree, including finished children. Each newly closed reader–label pair is charged at most once and at most $O(n)$ queries. Hence the [division bound](division.md) sums to $O(n^3)$. Finally each agent belongs to phases with successively halved entrance sizes. Charge $K^2$ per member per phase to sum all phase cubes. Bounded-size calls have constant cost per bounded subtree. This proves the conditional bound and termination. The witness argument then gives exact complete envy-freeness.

## Review status

The global argument depends on three especially important interfaces. These are still review tasks for an independent proof.

1. Verify the [trial setup and diagnostics](trial.md) against every stock and graph case, including zero cutoff, surviving uncovered edges and the audience of each mark. The original stock and packing lemmas are imported.
2. Verify the [return inequality](trial.md#settlement) after recutting, including the repayment branch and an earlier sibling's closed rival. Recheck physical endpoint counts on discarded paths.
3. Verify the [division](division.md) against the private rounding and fixed-label market proofs, including the exact inputs on every restart. Precision exponents must be fixed before execution.

The [six accounting objections](../proposals/direct-support/strict.json) concern scoring. Accepting them leaves 181 obligations. They do not settle these proof questions. The [proposed market change](../proposals/credits/market.md) is excluded throughout.
