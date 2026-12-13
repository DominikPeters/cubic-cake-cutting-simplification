# Private prices from an additive lower bound

An incoming class has one measure on new cake and possibly different values for old holdings. At a label all of whose open readers are in that class, new assignments add the same column value to each reader. This observation determines both what to approximate and when the error can pay for progress.

The [earlier proposal](../pass30/report.md#L118-L142) searched over encodings for each working slot. Here the search uses only the old table, once for both slots. No numerical approximation algorithm is required. It suffices to solve ordinary finite systems of difference constraints. The procedure can be very expensive in arithmetic.

## Fit once

Use the [shifted entrance scores](../../manuscript/sections/app3.tex#L32-L50) $A$ with attainable row maxima $M_i$ at the selected matching. For one incoming class of size $h$, let $E$ be its private edges, with deficits $x_{i\ell}=M_i-A_{i\ell}\ge0$. There are at most $h$ such labels by the entrance matching. Keep $k$ as the size of the whole current population.

Choose potentials $z_i,z_\ell$ and at most $k-1$ exceptional edges $S$ minimizing $b\ge0$ subject to

$$
0\le x_{i\ell}-(z_i-z_\ell) \quad(i\ell\in E),
\qquad x_{i\ell}-(z_i-z_\ell)\le b\quad(i\ell\in E\setminus S).
$$

Equivalently, minimize the $k$th largest nonnegative residual, padding by zeros. The zero potentials are feasible with a sufficiently large $b$. For a deterministic implementation enumerate $S$ and take the first minimizer in a fixed order. For fixed $S$, put a length $x_{i\ell}$ arc from label to reader and, off $S$, a length $b-x_{i\ell}$ arc back. Every nonempty directed cycle uses a reverse arc. The minimum $b$ is the maximum of zero and the finitely many lower bounds from nonnegative simple-cycle lengths. Add a zero-length source arc to each vertex and use shortest distances as potentials. This includes empty graphs, missing incidences, ties and fewer than $k$ edges. In the last case taking every edge exceptional shows $b=0$ is feasible.

Post the deficit $y=x$ on the exceptions and $y=\max(0,z_i-z_\ell)$ elsewhere. Then $0\le y\le x$ and $x-y\le b$. In particular all shifted matched deficits remain zero. Unclipped posted scores are **upper** bounds on the actual scores.

## Why the error buys progress

For any actual table on the **full frozen entrance graph** with private entries $(A_{i\ell}+r_i+c_\ell)/\lambda$, $\lambda>0$ common to the class, let $s_{i\ell}$ be optimal support slacks. By [the support convention](../../manuscript/sections/prelim.tex#L72-L105) the matrix $x_{i\ell}-\lambda s_{i\ell}$ is a row term plus a column term. It is a feasible additive lower bound on $x$. If $b>0$, there must be at least $k$ private edges with $\lambda s_{i\ell}\ge b$. Otherwise putting all those edges in $S$ would give a strictly smaller feasible error. Each of those edges has assignment loss at least its slack by summing nonnegative slacks on a matching.

This proof applies separately at the entrance and on the actual payment residue. The numerical caps and estimates are absent from those actual tables. The entrance credit shift is itself a column term. All readers in the class have the same normalization, physical new-grant values and credit values on the private columns, even after pooling, compensation or giving away the tiny held piece.

## Large errors need an explicit exit

Fix a positive inverse-power constant $\delta_{\rm cap}$ below the smallest permitted private error in [the reserve construction](../../manuscript/sections/app1.tex#L159-L163), including the slack for all tax multipliers and host sizes. Choose it after fixing the tolerances. If any $b>\delta_{\rm cap}$, immediately apply the [ordinary payment](../../manuscript/sections/app5.tex#L168-L183) to the untouched entrance with $k$ private slacks of at least $\delta_{\rm cap}$. Use the original supporting vector $p^0$ on the unshifted entrance table. Its slacks are exactly the shifted deficits and its total is at most $k^3\tau_0<1/4$. Save the **supplied** unshifted matching for failure. Success yields either a split or $k>K/2$ actual removals. Failure yields a fresh measured return on the untouched cake. The payment uses the same distinct audiences as a local payment, with per-row accuracy at most $t_h$ of [the return contract](settlement.md), where this subscript denotes nesting depth.

The early test is a real branch. The variational definition gives a **lower** bound on any eligible maximum error. Replacing the optimum by the smaller of itself and a prescribed cap would invalidate the guarantee. For example, in a complete $8$ by $8$ private table with zero diagonal, let $x_{i\ell}=1$ when the two indices have opposite parity and zero otherwise. Partition the rows and columns into consecutive pairs. The resulting 16 disjoint four-cycles have alternating sum of magnitude 2. Seven exceptions cannot touch them all. On an untouched cycle the residuals are nonnegative with the same alternating sum, so the optimum is at least 1. Zero potentials attain 1. This is a test of the pricing interface, without a claim of reachability in a cake execution.

## Mark the two slots

After all [size and positivity checks](../../manuscript/sections/app6.tex#L437-L489), work on a slot $W$ of incoming value $w>0$. Use the following representations only for conversion and signed-list comparison.

- For $x\ge4w$ use exactly four copies of the slot. For $x<4w$ use $y$. This makes the unconverted difference to the true deficit one-sided and at most $b$ on the unclipped edges. A four-copy edge cannot be matched by a stopped result. The [original clipping argument](../../manuscript/sections/app6.tex#L470-L481) applies against the shifted matched zero. In modeled units the four copies cost $4\sigma(W)$, the shifted favorite has setup debit below $\sigma(W)/4$, and all subsequent grants and refunds at the clipped label add at most $\sigma(W)$. Even the two-child tolerance cannot bridge that gap. For an earlier deletion its full comparison only improves on restoring a larger true rival deficit.
- Mark each row and label potential modulo $w$ in $[0,w)$ and the remainders of the exceptional deficits below $4w$. Include zero. Quotients of arbitrary size can be determined by doubling and binary search with finite arithmetic and no queries. Equal residues share a mark. For a positive potential difference below $4w$, take a forward circular interval from the label mark to the row mark and enough whole copies of $W$ to reach that difference. Use the empty interval between equal residues. An exceptional deficit uses its prefix and whole copies. Zero uses nothing.
- Use [recorded endpoints and the usual ordered-piece conventions](../../manuscript/sections/app5.tex#L6-L20). Different target values order all legal cut replies. A wrapped interval uses a suffix and a prefix. Each expression is nonnegative in every measure and exact in the incoming measure. In signed-prefix form it uses at most four whole copies and two prefix terms. Apply the original conversion check to the whole and each distinct prefix at one sixth of the allowed error. On passing, the triangle inequality gives the required conversion accuracy. A failure is an ordinary measured discrepancy by the original test. The same marks realize the posted and representative operands in [the audit](../../manuscript/sections/app6.tex#L643-L676). A positive wrap need never be decided from a physical position on a plateau.

There are at most $2h+\min(k-1,h^2)$ nontrivial marks per class per slot. Summing uses $\min(k,h^2)\le h\sqrt k$ and $\sum h=k$. Thus the total is $O(k^{3/2})$, within the [launch budget](schedule.md) even at the last depth. In fact every nonsingleton incoming class was formed at a heavy component of size at least $d_H$, so for the fixed schedule there are only $O(K/d_H)$ nonsingletons. This gives $O(K\log^{10}(2K))$ marks for large phases. Public deficits retain their ordinary direct conversion. No ancestor needs these local marks again. It uses its own old table and physical grant readings [as before](../../manuscript/sections/app6.tex#L1164-L1166).

## Small errors and last uses

Use the common $b$ of the class in the discrepancy maximum over both layouts. A price attainer can use either as source, with the opposite layout available for compensation and no signed extension. On a small held piece, in the notation of [the private payment](../../manuscript/sections/app1.tex#L233-L251), a triggered $y_*=b/B_{i^*}\ge\chi c_{i^*}/B_{i^*}$ gives $y_*\ge(1-2e_*)/(\chi^{-1}+K_{\rm tax})$. Apply the slack proof above with $\lambda=B_{i^*}$ to get $k$ edges with slack at least $y_*$. Use the true affordable table and saved matching before the payment. A failed trigger gives the same share control as in the signed branch. The proof handles a zero optimum with no special price attainer when all demands vanish.

This replaces the [cycle, skeleton and digit procedure](../../manuscript/sections/app1.tex#L165-L213) on every slot. Keep the conversion, clipping, price-error promise, reserve demand and small-tail private payment. Charge the additive fit, its realization, the residual argument and the early payment test. A stricter count additionally separates circular-interval decoding and the mark bound. The fee-free posting change affects the actual column values, with no change to the additive hypothesis.
