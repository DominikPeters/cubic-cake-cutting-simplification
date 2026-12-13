# A grant order using only the parent partition

**Result.** The [two-child schedule](../two-child/schedule.md) can dispense with the common refinement of all live partitions. Every ordinary pass needs only its **immediate parent's frozen partition**, plus a destination for the reserved payment pass. After each private recut, grants are ordered for the next parent in just the same way. Older tests see only public grants and newly cut quotas.

This gives a local proof of the physical launch bound, including conversions, failed tests and speculative work. It assumes the fixed schedule, the stated local placement and settlement procedures, and the [recorded true-residue convention](../../manuscript/sections/app3.tex#L193-L215). Its scope ends at the handoff to the division compiler. It does not prove the returned graph progress or the cost of compiling a division.

## The one-level rule

Use the [entry-private labels](../../manuscript/sections/app2.tex#L270-L304) **after** substitution, frozen separately at each launching entrance. A block contains all labels private to one modeled class. Put the rest in a single public block. Let $P$ be the parent's partition, the same for both children of a layout, and $Q$ the partition formed by the current launch for its own children. A genuine root takes $P$ to be one public block. Write $p(P),p(Q)$ for their numbers of private blocks.

1. Order every ordinary pass by $P$. Within blocks any fixed order works. For the [sliding-boundary withdrawal](../two-child/audience.md#withdrawal-by-sliding-boundaries) put the block containing the destination last and the destination last in its block. Apply the same grouping to the original home backups before promotion. Use two passes, one per backup index, or consecutive pieces for each label. Apply it also to bases, payments, the terminal solution and the final calibration grants.
2. Each child applies this rule with the partition $Q$ of this launch. At the stop of a layout, [pool the ordinary working-slot grants](../../manuscript/sections/app6.tex#L1091-L1098) in each private block of $Q$, excluding old holdings and the held account. Special pieces can remain separate if their boundaries already have all the required readings. Preserve each label's private quota in its common modeled measure. Recut each pool in **$P$ order**, without consulting an older partition.
3. Read each block boundary in all active real measures. Do the same for new slot, tail and held-region ends, for promoted and public **physical pieces**, and for selected special moves. Keep ordinary ends inside a block local to their actual readers. Price marks, individual converted debits, exploratory bisections and unused candidate cuts stay local. In particular, evaluating every reader's conversion mark in every other reader would be too expensive.

The block order concerns recipients on the actual cut piece. It imposes no restriction on the enumeration of possible assignments. A slot starts from a fixed entrance copy. A second child uses the first child's fixed holdings and actual remaining tail. It does not repeat the first child's grant cuts. A rejected alternative may be abandoned with all its private marks.

### Proof of the boundary bound

Every private block of $P$ lies wholly inside a single private block of $Q$. Its readers can only disappear between entrances and the surviving readers' classes can only merge. Every label still has a reader by the matching. At the last level the modeled class contains everyone. If a launch exits before forming $Q$, it has no working-slot pool to recut.

A new ordinary pass has at most $1+p(P)$ block runs. Across **all** the newly recut pools the total number of nonempty block runs in recipient order is at most

$$
 p(P)+p(Q).
$$

Indeed, every private block of $P$ contributes to at most one pool. The public block of $P$ contributes to at most one run in each pool. Empty grants skip positions. If a final remainder has value zero in the common measure, append it to the last quota as in the original rule, including when all quotas are zero. Its actual value in another measure can be positive.

Consider an ordinary interior end created in a pass. If the two adjacent labels belong to the same private block of $P$, it disappears at the parent pool before the parent's incoming test. A recut that happens to use that geometric point again is charged for its own new endpoint. If the labels are public in $P$, they were public at every older enclosing entrance. Thus the labels of any run still individually visible to an older audit have no further private boundary to expose. This proves the rule inductively. It also covers the first child's awards when a subsequent child stops with a measured division and comparisons are reinstated. The test uses the parent's original entry readers for that pool.

Previously public component seams do not generate additional queries. To recut, traverse each pool in the inherited cake order, joining adjacent portions of the same block. All its run extremes are public by construction, including any interruptions due to special pieces. The interior ends of the original individual grants can be forgotten on this traversal. One quota may span many runs, but consecutive quotas cross each inherited seam at most once. Only their new extreme endpoints require individual readings. This argument also applies if a public piece is pooled in its entirety.

## Query accounting

Let $K/2<k\le K$ in a large phase, $D=1024$, $A_j=K^2/D^j$, $d_j=\lfloor K/D^j\rfloor$, $L=\lceil\log_2(2K)\rceil$ and $H=\lceil\log_2 L\rceil$. The terminal level is $H+1$. A launch at scale $j$ has $m=\min(k,\lceil K/D^{j-1}\rceil)$ comparison pairs. Thus $km=O(A_{j-1})$ and $D^H\le(2L)^{10}$. Bounded populations run the fixed-cost cutoff.

At the genuine launch all frozen incidences number $O(A_{j-1})$ by direct entry. Otherwise [the parent's public labels](../../manuscript/sections/app4.tex#L95-L100) have at most $101 K d_{j-1}$ incidences in its entry graph. Between any older frozen graph and this one's entrance there are at most $HK$ additional incidences. At every live ancestor a completed first sibling can precede the current path only after fewer than $K$ deletions. A large first continuation, a division or a completion ends that layout. The other layout restarts from the same frozen graph. Since $HK=o(A_H)$, every still-visible set of ordinary public labels has total audience $O(A_{j-1})$ in each older audit, regardless of any later large deletion. This is precisely where the stopping rule matters.

Locally let $a_\ell$ count distinct incoming measures required at label $\ell$. A parent-private label needs only its own class measure on new cake. Old numerical values can differ within that class. Thus $\sum_\ell a_\ell=O(A_{j-1})$. For the common destination $d$, $k a_d$ fits this same bound. A genuine entrance uses minimum degree and an enclosed entrance uses the first parent-private label with $a_d=1$. Its ordinary grants disappear into a quota before an older individual test. No weighted choice of a representative is needed.

| Operation | Individual query cost and reuse |
|---|---|
| Ordinary pass or private recut | A bounded number of new endpoints per label in each participating test. The sum of audiences is $O(A_{j-1})$ per level. Each receiving audit can also ask for the corresponding modeled readings, at most a constant factor. |
| [Backups and promotion](../../manuscript/sections/app5.tex#L850-L912) | Two home backups cost $O(\sum_\ell a_\ell+k a_d)$ for their home and destination readers, including the two calibration marks per available reading. At most $200m$ promotions and their replacements cause $O(m)$ interruptions to the old home runs. Publish their ends. |
| [Two arms and placement](../two-child/placement.md#5-query-and-case-audit) | The physical stock and the possible front and back debits take $O(km)$, using the same debit mark for a given arm, slot and valuation. The threshold bits must be fixed before placing fronts. The shifted posting, its new optimum and every hypothetical signed or movable table use those recorded values. Only the selected swaps are physical. |
| [Reserve and compensation](../two-child/audience.md) | Read all original grants once for the attainer. Each suffix has only the two adjacent label audiences, totaling at most $2\sum_\ell a_\ell$. Shifted boundaries keep the original block order. On failure publish the selected suffix and its original end before switching to the source host. A bounded number of host or backup swaps adds $O(k)$ per operation. |
| [Private fitting and direct prices](../two-child/prices.md#mark-the-two-slots) | Old values are known. In a class of size $h$ each of at most $2h+\min(k-1,h^2)$ prefix amounts needs one mark and at most one new modeled reading per slot. The modeled class merges the whole incoming class. Summing gives $O(k^{3/2})$. Public edge deficits cost one bounded conversion per actual edge. Older audits use their own prices. |
| [Angle diagnostics](../two-child/settlement.md#one-fixed-probe-instead-of-opposite-layout-records) | One physical probe and the selected signed arms cost $O(k)$ to publish. The $16k$ repeated probe terms are used once for a minimizing angle per layout. Nominations use just one extra term per tested row. |
| [Failed payments and settlements](../two-child/settlement.md#significant-grant-pass) | The grant pass uses its own frozen audiences. At most one selected grant or tail needs a further all-row test. A restored account reuses its original values. |

### Ordered intervals, probes and plateaus

Keep each genuine input as one ordered sequence of previously measured components. A logical run can contain arbitrarily many of these components. Store prefix readings at real cuts and locate a strictly interior target by adding already known component masses. Then one [individual Robertson–Webb cut](../../manuscript/sections/prelim.tex#L16-L25) suffices. For zero, total or a cumulative boundary use the recorded end. For an interior plateau remember the **actual reply**. Reuse it for the same mark, even when another reply has identical cutting value. If a selected mark becomes part of a new residue or of an exposed run, evaluate that endpoint in all needed rows. Never infer a second row's value from the first row's equality.

For the private fit, equal residues modulo $w$ use the same point. Distinct residues order every legal reply monotonically. For a positive potential difference $y<4w$ with start and end residues $s,r$, the representation uses $\lfloor y/w\rfloor+\mathbf 1_{s>r}\le4$ whole copies in signed-prefix form and the two prefix terms for $r,s$. In every modeled measure the physical representation is nonnegative. If $s=r$ its circular portion is empty. These facts justify the prefix reuse even when a plateau is valued by a different reader.

A paid tail can stay in one logical run by putting a largest reference run last, as in [the payment lemma](../../manuscript/sections/app5.tex#L168-L183). Treat inherited physical seams inside it as already known. A continuing child therefore leaves a single tail restriction. Only the last stopping child can pass a measured account farther up. Successive refunds add a bounded number of runs apiece and the held piece stays outside all private pools. The fixed probe, the failed suffix and the two restored hosts all have recorded ends. Thus the held regions and their rate changes have $O(H+1)$ logical runs along a return, regardless of the number of old physical components. The two-reader rounding in [the transfer test](../two-child/settlement.md#one-transfer-test) starts with the constant-rate runs and adds $O(\log(1/\nu))$ bisections. Its unselected endpoints serve only those two readers.

For [signed-list alignment](../../manuscript/sections/app5.tex#L207-L229) split terms at *logical* run changes, so that overlap cancellation is done on intervals in the same ambient slot order. An ordinary end is used a bounded number of times per reader at each live test. Select the worst violation by valuation using numerical entries first. Scan the corresponding lists only for those selected comparisons. A quota split across old vacancies may generate extra terms, but each old run boundary is crossed at most once by a pass. Charge each such crossing to the source boundary at most once per live level and layout, up to a constant for the comparison types. A boundary can cost $O(k)$ at a level when all readers use the same grant. The number of new such boundaries created by the launch is $O(m+p(P)+p(Q)+1)$, including its public stock. Discarded trials pay their own charges. Across the complete attempted subtree of a genuine launch there are $O(4^H)=O(L^2)$ launches. Even the loose bound of $O(K^2)$ ordinary list terms per generating launch and receiving audit, plus the preceding seam and logarithmic terms, gives an absolute polynomial bound on the length of each individual list. This suffices for the transfer coefficient and does not replace the sharper query count.

### Summing the attempts

The block count at a dense level $b$ is at most $K/d_b$ since each nonsingleton class contains at least $d_b$ agents and a matching-covered entrance with $k>1$ has no degree-one label. The terminal level adds just one private block. Thus the block terms cost $O(k(1+D^H))$ per level. The $O(k^{3/2})$ mark cost, this block term and $k(H+1)^{O(1)}(1+\log K)^{O(1)}$ scalar and selected-probe costs are all $O(A_H)$ above an absolute cutoff. Large stock and incidence terms have only the $j$ local and older audiences. In particular one need not multiply $km$ or $A_{j-1}$ by $H$ at a shallow launch.

For some fixed $r$, all charges assigned to a launch at $j$ now fit $O((j+2)^r A_{j-1})$. Its complete attempted subtree has cost at most

$$
 C K^2 D^{1-j}\sum_{s=0}^{H+1-j}(4/D)^s (j+s+2)^r
 =O(K^2 D^{1-j}(j+2)^r)
 =O(K^2 2^{1-j}).
$$

Here there are two layouts and at most two children in each. This is exactly the hypothesis needed by [the accepted-path calculation](../two-child/schedule.md#counting-retained-payments) for $O(K^3)$ trial work in a phase. No appeal to the progress of a rejected layout is involved.

## Why the frozen partition matters

An implementation that groups by **newly** private labels in a second child can lose the small boundary count. Here is a graph family for the local interface. It does not assert reachability of the whole preceding history.

Take $k=K$ divisible by ten, $b=H$ large, $d=d_b$ and $g=700d<K/2$. Divide the matched row-label pairs into two equal cyclic groups. Every fifth label in each group, starting with the second one, is light. At each other label include its own row and the previous $g-1$ rows in cyclic order. At a light label include its own row, its predecessor and one fixed row of the opposite group. After contracting the diagonal matching the graph contains two directed cycles with links both ways. Thus the graph is connected and matching-covered. Its edge count $(4K/5)g+3K/5$ lies between $500A_b$ and $500A_{b-1}$ for sufficiently large $K$. Each row sees $4g/5$ heavy neighbors. Consecutive heavy labels within each group share readers and no heavy label crosses between groups, giving exactly two selected classes. All their heavy labels are private, and the light labels are public.

Delete the foreign edge of every light label except the first light label of each group. This costs $K/5-2<K$ deletions. Both cycles and both directions of connection survive. In each group all but one light label are newly private in the incoming classes. Sorting the second child's grants by those new private blocks and then by cyclic index produces $2(K/5-2)+3$ runs of the original partition, including the one public run. Putting a designated destination last within a block changes the count by only a constant. Publishing all these block changes would cost $\Theta(K^2)$ instead of $O(A_H)$. Sorting by the **parent's frozen partition** has just three runs.

## Accounting

The change removes the need to form or transmit any partition product. It retains the grant-order rule `A.blocks`, its proof `P.blocks`, the pooling and endpoint contracts, and `P.drift` for earlier deleted incidences. I assign **zero extra R1 points**. Both uses of `A.deputy` remain covered by the destination and withdrawal arguments.
