# When can a genuine trial skip every recursive call?

**Alternative with an extra potential term.** For a simpler rule using just the existing score see [Try the terminal procedure first](direct-first.md). This version also protects the edges of small cuts, even when losing them would preserve matching coverage.

There is a test on the open graph alone that lets us go straight to the single-representative terminal procedure. It covers sparse graphs, graphs in which the high-degree labels connect all readers, and dense groups joined by a few edges. In particular it covers the [three-reader corner](corner.md) for arbitrary valuations and inherited holdings satisfying the entrance contract. It also covers the [sparse certificate example](../loads/limits.md#certificates-can-be-the-only-large-term).

The cost bound is amortized. A single call might delete just one comparison. **All qualifying calls together cost $O(n^3)$**, including when other genuine calls use the [graph load proposal](../loads/README.md). As there, the result assumes the local physical lemmas, including stock, verification, payment and division. We need no new assumptions on legal marks, ties or zero values.

A [dense core with small groups](satellite.md) shows why the current argument still needs a fallback. We remove speculative recursion from qualifying calls only. The two competing placements and recursion on physically separated populations remain.

## The graph test

Use the [local size bands](../loads/README.md#three-edits). At a genuine positive connected matching-covered entrance let $k$ count readers and $e$ open edges. Round $k$ up to a power of two $K$, put $L=\lceil\log_2(2K)\rceil$, and keep the direct solver below the fixed cutoff. For larger populations use the following rules.

1. If $e\le K^2/L$, go straight to the terminal procedure.
2. Otherwise take the ordinary entry level $j$ with $D=1024$, $H=\lceil\log_2 L\rceil$. This is the first $j\le H$ with $e>500K^2/D^j$. It exists since $D^H\ge L^{10}$. Write
   $$z=D^{j-1},\qquad d=\lfloor K/(Dz)\rfloor,\qquad b=32\sqrt z.$$
   Call labels with at least $d$ readers heavy. The number $b$ is an integer.
3. On all reader and label vertices choose a partition $\pi$ minimizing
   $$B_b(G)=\min_\pi\left[b(2K-\#\pi)+\#\{\text{edges crossing }\pi\}\right].$$
   Pad the two sides to $K$ with isolates. Among minimizers take the most parts and break remaining ties deterministically. Build a graph $J$ of **all edges at heavy labels and all edges crossing $\pi$**. If every reader lies in one connected component of $J$, go straight to the terminal procedure. Unused labels need not belong to that component.
4. Otherwise use the existing trial. There is an [optional extension for exceptional labels](exceptional.md).

This test only inspects the genuine entrance. A trial launched inside a model keeps the parent protocol unchanged. Finite enumeration suffices for the partition. The Robertson–Webb count allows this arithmetic.

**Why these edges?** Deleting a crossing edge decreases $B_b$ by at least one. Evaluate the old partition on the new graph. Every cut of size at most $b$ lies entirely among the crossing edges. Indeed, if a part straddles that cut, splitting it costs at most $b$ crossing edges and saves $b$ in the first term, contrary to the choice of partition. Thus we can also use the simpler sufficient test with just the heavy labels and edges in known small cuts. This includes every edge at a vertex of degree at most $b$. Even a link between two high-degree vertices can qualify.

**Corner example.** In [the corner graph](corner.md) the ordinary labels are heavy, and every reader sees the anchor (called $b$ in that example). The new test passes even after removing the exceptional reader's anchor edge, since the two degree-two labels connect that reader to the others. No assignment to the exceptional labels has been prescribed. The [earlier sparse example](../loads/limits.md#certificates-can-be-the-only-large-term) enters in step 1 for all sufficiently large sizes.

## What actually runs

Keep the [terminal stock, conversions, two direct completions, audits and settlement](../../protocol/trial.md). Use a maximum-degree reference, one common modeled measure on each working slot, and
$$
 m=\lceil e/k\rceil
$$
comparison pairs. Do not invoke `Trial` on either slot. At the genuine entrance there are singleton incoming classes and no private label when $k>1$. The common modeled table is solved by the direct supporting-price formula. There is no retained sequence of modeled successors.

Use [the actual signed scores](../direct-support/funding.md#use-the-physical-scores). At a nonsparse entrance use a heavy pivot minimizing its score range on the **original** incident readers, breaking ties in the fixed order. At sparse entry use any pivot. Compare both orders against **every** other label, including light labels, and keep the base. All positions are eligible at a terminal launch. The hypothetical orders use the same recorded readings. Retain the existing neutral, comparable and fine placement alternatives and the [common support cutoff](../direct-support/support.md#all-uses).

Prefer a splitting candidate. Otherwise maximize the following score for a candidate with successor $G'$ and $e'$ remaining edges, omitting the last term on sparse entry.
$$
 S(G,G')=\frac{e-e'}{\lceil\sqrt e\rceil}
       +\frac1L\log_2\frac{C(G)}{C(G')}
       +\frac{R_j(G)-R_j(G')+B_b(G)-B_b(G')}{z}.
$$
Here $R_j$ is graphic rank on the edges at heavy labels, recomputed with threshold $d$ on each graph. $C$ counts [sparse certificates](../../manuscript/sections/app5.tex#L185-L201). Clear rational denominators and compare integer powers. Execute one physical payment. A failure still restores the saved allocation and returns its measured division. All paid slacks and witness guards are unchanged.

## Cost and progress

The [terminal audience estimate](../loads/README.md#genuine-terminal-cost) gives
$$
 Q=O(e+km+K^{3/2})=O(e+K^{3/2}).
$$
There is no cost for an ancestor. The panel, promoted pieces, arm readings and special boundaries cost $O(km+k)$. Ordinary grants use their actual incidences, with a minimum-degree destination. The price marks and additive search work fit $O(K^{3/2})$. The panel comparisons and packing need $1\le m\le k$ and the terminal placement gives $\Omega(\min(m,\Delta))$ losses or a split, where $\Delta$ is maximum reader degree. Here $\Delta\ge e/k$. No dense head selection or movable placement is used.

**Claim.** Every continuation on the direct route scores at least a constant times
$$
 \gamma=e/K^2+K^{-1/2}.
$$
This is exactly what is needed to pay $Q$ at rate $K^2$ per unit. Below we prove existence of an affordable candidate. Its score lower-bounds the maximizing score even if another alternative wins.

- [Terminal placement](../../manuscript/sections/app6.tex#L1006-L1023) deletes $\Omega(e/k)$ edges. The first term gives $\Omega(\sqrt e/K)=\Omega(\gamma)$ since $K/2<k\le e\le K^2$. Any payment deleting $k$ edges suffices too.
- On a sparse entrance the [two signs at a terminal exchange](../compiler/progress.md#remaining-cases-and-composition) give disjoint surviving certificate sets, hence a loss of at least half in one order. This pays because $\gamma=O(1/L)$.
- On a nonsparse entrance $e\le500K^2/z$ and $z<500L$, so $\gamma=O(1/z)$. A single rank or partition unit therefore suffices. Also $d=\Omega(K/z)$ and a loss of order $d$ suffices by the first term. It remains to prove the signed case.

### Nonsparse signed case

Write $g>0$ for the lower bound on the signed range, $R=g/(1600(k+1))$ and $\Lambda=R/(10^6(k+1)^4)$. Use the [exchange comparison](../compiler/progress.md#common-comparison-for-both-signs) with matching-weight errors at most $\rho\le\Lambda$. On a continuation every surviving edge extends to a matching losing at most $k\Lambda$ on its table, by [raw support](../direct-support/support.md#why-it-works). If any candidate fails connected matching coverage we already have the splitting option.

**Wide pivot.** When the smallest heavy range is at least $R$, apply the [wide signed argument](../compiler/progress.md#all-eligible-labels-have-range-at-least-r) to the heavy labels only. There is a reader with at least $100d$ heavy neighbors since light labels account for at most $kd$ of the more than $500K^2/(Dz)$ incidences. The wide proof needs that reader, the two orders, and large ranges on the eligible heads. It does not require that the heavy graph connect all rows. If no candidate deletes $\lfloor d/1000\rfloor$ edges there, some candidate retains at most $O(k/d^2)\le K^{-1/2}$ of the certificates above a fixed cutoff. Either outcome pays.

#### Narrow pivot

Split the reader scores at a largest gap, of width at least $g/k$. Let $G_0$ be the base successor. Unless the base already pays, it retains every crossing edge and has unchanged heavy rank. Since its heavy graph is a subgraph of the old one, it keeps every old heavy component connected. Thus the surviving heavy edges together with the original crossing edges still connect all readers. A label $f$ sees both colors in that union. It differs from the pivot $h$ because the pivot range is below $R$.

We can eliminate either color at $f$. Take a base-surviving matching $P$ through the color we want to keep and the sign favoring it. Against **any** entrance matching through the opposite color at $f$, the gain at $f$ is at least $g/k$, the pivot costs less than $R$, the base loss of $P$ is at most $k\Lambda$ and the two installation errors cost at most $2\rho$. The opposing matching therefore loses at least
$$
 g/k-R-k\Lambda-2\rho>k\Lambda.
$$
This excludes the entire opposite color, including incidences absent in $G_0$ that might otherwise return.

If $f$ is still heavy, exclude the more numerous color of its original readers. Both colors have a surviving witness, so this removes at least $d/2$ edges. At a light $f$ in the union, exclude the color of a crossing edge. This loses one unit of $B_b$. The claim follows.

## A single cubic sum, including the fallback

Along each [dyadic population path](../loads/README.md#global-sum) use
$$
 \Psi_K(G)=\Phi_K(G)+
    \sum_{j=1}^{H}\frac{B_{32\sqrt{z_j}}(G)}{z_j},
    \qquad z_j=D^{j-1},
$$
where $\Phi_K$ is the [graph load potential](../loads/README.md#cost-of-an-entire-trial). Every added term is monotone under deletion, including restriction to a child padded with isolates. Taking the one-part partition gives $B_b\le2Kb$, so the added sum is at most $64K\sum_{j\ge1}D^{-(j-1)/2}=O(K)$.

On a direct continuation its decrease dominates the score up to an absolute factor. This uses the [pool insertion inequality](../loads/README.md#one-account-for-all-deletions) for absolute losses and $w_j=2^{1-j}\ge1/z_j$ for heavy rank. On a fallback continuation the original $\Phi_K$ bound still holds. Thus a whole trial of either kind costs $O(K^2)$ times the drop. At dividing or finishing nodes charge the attempted work at $O(K^2)$ per exit and use the existing [division sum](../loads/README.md#global-sum), including load losses at division. No trial changes $K$ internally and no graph needs to remember a partition. This proves the claimed conditional cubic bound.

## Trying the direct step before falling back

There is also a version that uses the actual readings. At an entrance failing the graph test, run the direct step first, saving the original state. Keep a finish or division. Keep a guarded continuation if its score satisfies
$$
 S(G,G')\ \ge\ e/K^2+1/\lceil\sqrt K\rceil .
$$
Otherwise discard the attempt and run the original graph load trial on the **saved entrance**. This option requires no comparison with an unknown asymptotic constant. The graph test itself remains sufficient without this extra acceptance check.

The only new bill is the rejected attempt. Such an entrance is nonsparse. The attempted cost is
$$
 O(K^2\gamma)=O(K^2/z)\subseteq O(K^2w_j).
$$
A fallback continuation already pays $\Omega(w_j)$ in potential at this dense level. A fallback exit still costs $O(K^2)$ in total before division. Restoration reuses the [frozen pieces and readings](../../protocol/README.md#state-and-contract), including the original order of the residue. There is no need to publish discarded endpoints as additional boundaries. No progress from the rejected attempt is counted.

For example, at the [dense core with small groups](satellite.md), the graph test fails regardless of the scores. Change the local signal by putting the high scores on half the core readers other than $u$, and zero elsewhere. Keep the constant base and zero errors, with $g>k\Lambda$ and $g>ks_*$. Against any heavy pivot choose another core label. A matching within squares can give the plus position a high reader and the minus position a low reader. On a continuation every opposite incidence disappears at both labels since its matching loss is at least $g$. This removes at least $c$ edges, one for each core reader. The first score term alone is at least $1-o(1)$ while the required threshold tends to $1/4$. The decision can thus differ on the very same graph.

## Scope

A qualifying trial avoids T2 and T3 of [E1](../../rubric/entanglement/README.md#trial) and still has T1. The unrestricted combination retains both modeled recursion and the extra graph test. It earns no whole-protocol retirement. The partition estimate adds proof work and might itself deserve a separate global charge. There is no change to the R1 ledger or E1 table.

For independent checks see the [graph tests](check_bypass.py), [exceptional-label extension](exceptional.md) and [remaining obstruction](satellite.md). All query counts allow unrestricted computation. In particular enumerating partitions and certificates could be extremely expensive.
