# Two children per layout, with a direct count of the retained payments

**Result.** The fixed schedule in [the earlier proposal](../pass30/report.md#L53-L114) works under the experimental manuscript's local payment and reading bounds. It needs no global potential evaluated on a graph, no smoothing parameters and no scheduling data sent up the recursion. A binary tree in the proof pays for all the unsuccessful work. This argument also works with the experimental significant-tail payment, independently of whether the proposed cheaper settlement succeeds.

## Replacement instructions

Keep the phase convention, bounded-population routine and payment tests. For a large phase of initial size $K$, set

```math
D=1024,\quad L=\lceil\log_2(2K)\rceil,\quad
H=\lceil\log_2 L\rceil,\quad
A_j=K^2/D^j,\quad d_j=\lfloor K/D^j\rfloor,\quad w_j=2^{1-j}.
```

Keep [the direct entry rule](../../manuscript/sections/app4.tex#L70-L84) with threshold $500 A_j$. A genuine entrance starts at the first qualifying dense level or at $H+1$. Use $\min(k,\lceil K/D^{j-1}\rceil)$ comparison pairs at every level $j$. The last level still uses the [single-representative completion](../../manuscript/sections/app6.tex#L984-L1004). Its $d_{H+1}$ is only a counting parameter. Since $D^H\le (2L)^{10}$, an absolute cutoff suffices for all floor, density, strong-decrease and inverse-power requirements. Increase the cutoff if necessary. This choice can have a very large constant.

Replace [steps 4 and 6 and the cap](../../manuscript/sections/app1.tex#L105-L148) and remove [early testing](../../manuscript/sections/app6.tex#L925-L982).

1. In each dense layout run one level-$j+1$ child. Run exactly one further child at that same level on the returned state if the first continued with fewer than $K$ deletions. Any proposed division or completion stops its layout. A genuine setup exit can still end the invocation before either layout finishes.
2. Run the paired audit on the two stopped layouts, each started at the saved entrance. Take discrepancy demands over **both**, as in [the original audit](../../manuscript/sections/app6.tex#L658-L701). Permit either layout to supply the result.
3. On a continuation keep all verified deletions. Pass the successor graph, matching, actual grants, table and remaining cake. Verify the entire graph difference against the saved entrance. Preserve every unmarked cross-component rival for the division. Never record a numerical candidate's closures after payment failure.

A lift retaining a continuing graph must retain the **whole** graph change of exactly one stopped layout. A local replacement starts from the saved entrance. Keeping a small prefix on either route would invalidate the argument.

## Why no other short continuation occurs

| Case in the manuscript | Effect on the count |
|---|---|
| [Entrance exceptions](../../manuscript/sections/app6.tex#L344-L380), setup failures, measured failures or nullity | Return a division or completion. Enclosed divisions propose data only. |
| [Excessive private error](prices.md#large-errors-need-an-explicit-exit) in the new pricing variant | A successful local payment removes $k$ edges or splits. A failure yields an entrance measurement. |
| [Failed compensation](../../manuscript/sections/app6.tex#L709-L740) | Divide, or restore the source layout and use the significant case. |
| [Significant held piece](../../manuscript/sections/app6.tex#L763-L796) | The sole route that can retain the trial's continuing graph. A failed final grant yields a division. A measured or graph return stays a division. |
| [Small held piece](../../manuscript/sections/app6.tex#L798-L880) | Private-price payment, signed exchange or placement on the frozen entrance, or a stopping result. In the original audit an opposite-layout record can re-enter the significant test. The [fixed probe](settlement.md#one-fixed-probe-instead-of-opposite-layout-records) removes that detour. |
| [Terminal invocation](../../manuscript/sections/app6.tex#L1000-L1058) | Empty modeled residue excludes a significant continuation. Every actual continuation is a fresh payment. |

For an independent implementation keep [the existing significant payment](../../manuscript/sections/app6.tex#L778-L793). The [earlier guards](../../manuscript/sections/app6.tex#L397-L410) cover the union of both children's missing edges. A later child spends only the first child's tail. A marked rival trails a surviving witness by at least 30 old tails before this spending, and at most one old tail can go to that rival. Follow successor witnesses, including through the second child's matching change. The final shortfall costs at most one old tail. This gives the stated 16-tail bound before recutting. Private pooling preserves the modeled values at every entrance incidence. The audit tests the recut physical pieces. The original payment raises all qualifying entries together and can install the entire designated set at once. The surviving matching is common to that set. A measured or null return can drop trial deletions and use the tested entrance account. In the combined variant use [the common row inequality](settlement.md#the-contract) instead. It proves the transferred guard directly across both children.

## Paying for every attempt

A descendant can be preceded along its path by at most one completed first sibling per live ancestor, each with fewer than $K$ deletions. Opposite layouts restart and a division ends the layout. Hence at launch time all earlier live graphs have fewer than $HK=o(A_H)$ extra edges. A large final payment triggers no further descent in its layout. Its own grant tests are charged at its **entrance**, including on a discarded branch.

This replaces the cap argument in [the reading proof](../../manuscript/sections/app6.tex#L1143-L1166). The [private classes and whole-class mergers](../../manuscript/sections/app2.tex#L270-L304) are unchanged. The full attempted tree has at most $1+4+\cdots+4^H=O(L^2)$ nodes. The [common refinement and scalar searches](../../manuscript/sections/app4.tex#L102-L152) still cost $K^{1+o(1)}$ additive work per launch since the block bound has logarithm $O(H^2)$. The original depth-dependent allowance thus still covers the local readings and their enclosing audiences. The [boundary-shift proof](audience.md) gives the combined variant’s ordering and audience bounds. Pooling and endpoint reuse remain essential.

For any genuine invocation at depth $j$, the complete attempted work including its own tests is at most

```math
C K^2\sum_{s=0}^{H+1-j}4^s(j+s+2)^rD^{1-j-s}
=O\!\left(K^2(j+2)^rD^{1-j}\right)=O(K^2w_j).
```

Here $r$ is the fixed exponent of the local reading bound. The first estimate uses $j+s+2\le(j+2)(s+1)$ and $4/D<1$. There is no hypothesis about which trial won, what was discarded, or how early a test failed.

## Counting retained payments

For a genuine continuation expand the execution **in the proof only**. At a retained lift with two continuing children expand both in order. Stop at a local payment or a retained first child with at least $K$ deletions. This gives a full binary tree. The sum of $w_j$ over its leaves equals the genuine root's weight because $2w_{j+1}=w_j$. In chronological order the leaves describe a decreasing graph path between the actual endpoints. All its states are connected and matching-covered. A replacement discards the entire rejected subtree.

The original selectors suffice. For the [common selector](placement.md#3-one-numerical-selector) one can instead prefer a splitting successor and otherwise maximize the **local** score

```math
S_j=w_j\left(\frac{p}{d_j}+R_j(G)-R_j(G')\right)
+\frac{1}{L}\log_2\frac{C(G)}{C(G')}.
```

Here $p$ counts removed edges at labels public for the **incoming** classes, $R_j$ is the [individual heavy rank](../../manuscript/sections/app2.tex#L305-L311), and $C$ counts [sparse certificates](../../manuscript/sections/app5.tex#L185-L201). Clearing rational denominators reduces comparisons to integer powers. The score is used only within a family of already affordable candidate tables. It does not require evaluating alternative physical payments.

Write $e,e'$ for the edge counts. Each retained leaf of depth $j$ satisfies

```math
S_j + \frac{e-e'}K+\frac K L\log_2(e/e')=\Omega(w_j).
```

- A large first result or a private-price payment deletes at least $k>K/2$ edges.
- A dense comparison batch deletes $\Omega(d_j)$ public edges. Every label is incoming-public at a genuine matching-covered entrance with more than one agent. At an enclosed entrance the relevant nonconstant labels are public by [the placement and exchange rules](../../manuscript/sections/app2.tex#L299-L303). A heavy rank drop contributes at least $w_j$. Retention of at most $K^{-1/2}$ of the certificates contributes an absolute constant. Thus an available dense exchange or movable alternative guarantees the requisite **score itself** before maximizing.
- At the last level, an enclosed placement deletes at least $d_{H+1}$ public edges. A [genuine placement](../../manuscript/sections/app6.tex#L1006-L1023) deletes $\Omega(e/K)$ since $e\le500A_H$. A [funded exchange](../../manuscript/sections/app6.tex#L1025-L1057) destroys a constant fraction of certificates, giving the required score itself. Both logarithmic charges suffice since $w_{H+1}\le1/L$.

Sum over the expanded paths of all genuine continuations in the phase. At fixed depth $j$, all public losses together are $O(Kd_{j-1})$ by [first light or suppressed exposure](../../manuscript/sections/app2.tex#L290-L304). This also applies to intermediate graphs in a retained path. Each relevant parent entrance occurs on that path, even for its second child. A genuine launch has at most $500A_{j-1}$ edges, and all later graphs are subgraphs. The rank drops sum to at most $2K$ per depth. Thus the first two score terms sum to $O(K\sum_j w_j)=O(K)$ since $d_{j-1}/d_j\le2D$. Certificate logs telescope across matching-covered states using the division injection, even across intervening non-matching-covered graphs. Their initial numerator is $O(K\log K)$. The two edge terms sum to at most $K+2K\log_2(K)/L$.

Therefore the genuine continuations have total root weight $O(K)$. Genuine divisions and completions add at most $O(K)$ roots. The attempted-work bound gives $O(K^3)$ queries per phase before compilation. Keep [the original compilation and phase sum](../../manuscript/sections/app4.tex#L229-L248), including prescribed divisions, minority charges, disjoint bounded subtrees and separately closed comparisons. This gives worst-case $O(n^3)$ individual queries, conditional on the retained physical lemmas.

## R1 accounting

The first four edits of [the reconstructed comparison](../pass30/change.json#L203-L306) retire 16 items. Charge `A.fixedratio`, `A.twocalls`, `B.big`, `I.two`, `P.all` and `P.split`. Interpret `I.two` as the full retained-path guarantee. The resulting standalone estimate is **10 points saved**. Keep `A.install` and `P.install` when using the original simultaneous payment.

The local score reuses `P.public`, `P.bulk`, `P.rank`, `P.strong` and `P.last`. It needs no additional `P.scale` comparison of smoothed graph potentials. Conservatively retain `P.lastPublic` because the last enclosed placement still draws on the preceding public incidences. Treat a separate charge for combining the score terms as a one-point sensitivity test. Charge `A.best` once if using the common selector. This estimate is independent of `A.deputy`, the compensation path and the candidate's other changes.
