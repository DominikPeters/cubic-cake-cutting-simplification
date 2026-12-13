# A cubic bound from the two endpoint graphs

**Proposal relative to [direct support](../../protocol/README.md).** At a real continuation let $G,G'$ be the open graphs before and after the entire trial. The new bound on **all** its queries, including discarded attempts, is
$$
 Q \le c_0 K^2\bigl(\Phi_K(G)-\Phi_K(G')\bigr),
 \qquad 0\le\Phi_K(G)=O(K).
$$
The scale $K$ is determined by the current population. Neither endpoint needs a record of the modeled graphs, previously public comparisons or an ancestor's population. The proof of this local inequality still has to inspect the children. The proof summing it over the real execution can forget them.

This applies to unrestricted inputs under the [working draft's local hypotheses](../../protocol/README.md#review-status). We replace its scheduling parameters, score and global accounting as specified below. We retain its stock, settlement, progress alternatives and division bounds. No claim of an independent proof of those lemmas is intended.

## Three edits

1. Call `Solve(state)`. At size $k$ compute $K=2^{\lceil\log_2 k\rceil}$. Every real child starts afresh. Keep $K$ fixed inside the trial on this population. Use the existing bounded procedure below a fixed cutoff chosen on $K$. Above it keep
   $D=1024$, $L=\lceil\log_2(2K)\rceil$, $H=\lceil\log_2 L\rceil$, $d_j=\lfloor K/D^j\rfloor$, $w_j=2^{1-j}$ and $A_j=K^2/D^j$. Take the first $j\le H$ with $e>500A_j$, else $H+1$, where $e$ is the current edge count. Use the same [two children per layout](../two-child/schedule.md#replacement-instructions).
2. At each large launch use the following number of comparison pairs, taking $e$ at that launch.
   $$m=\min\{k,\lceil K/D^{j-1}\rceil,\,2\lceil\sqrt e\rceil\}.$$
   Only a genuine terminal launch can be affected. This keeps the cost of a sparse placement commensurate with the number of comparisons it can eliminate.
3. Keep [the candidate family, split priority, payment and tie order](../direct-support/settlement.md#otherwise-make-one-payment). Among continuing candidates maximize
   $$
   S_j(G,G')=w_j\left(\frac{p}{d_j}+R_j(G)-R_j(G')\right)
        +\frac1L\log_2\frac{C(G)}{C(G')}
        +\frac{e-e'}{\lceil\sqrt e\rceil}.
   $$
   Here $e'$ counts surviving edges and $p$ counts losses at labels public in the **incoming** classes. $R_j$ is the graphic rank of all edges at labels of degree at least $d_j$, with individual readers as vertices. Use this definition through $H+1$. $C$ counts [sparse certificates](../../manuscript/sections/app5.tex#L185-L201). Use the [bounded convention](../../protocol/trial.md#settlement) for small sizes. The last term replaces both previous edge-count terms. Integer powers suffice for exact comparison after clearing rational denominators. The potential below is used only in the proof.

**Why a square root?** At a genuine terminal entrance with $e$ open edges, a placement might close only order $e/K$ of them. Giving each closure weight $1/\lceil\sqrt e\rceil$ buys order $\sqrt e/K$ of a full quadratic trial. That pays for order $K\sqrt e$ queries, just enough to read order $\sqrt e$ comparison pairs in all rows. The cap and the new score are meant to be used together.

## One account for all deletions

Give each open edge to its reader, its label or a common pool. For an assignment let $a_v$ be the number given to vertex $v$ and $b$ the number in the pool. Allow isolated vertices to pad each side to $K$. Define

$$
 F_K(G)=\max\left\{
    \sum_v (a_v/K)^{1/10}+K(b/K^2)^{1/10}
 \right\}
$$

over all such assignments. Each edge occurs once. The maximum exists, is monotone under inclusion and is at most $3K$. An assignment need never be stored or passed to a child. The exponent comes from $D^{1/10}=2$.

**Claim.** If a level-$j$ launch changes $G$ to a subgraph $G'$ with $u=e-e'$ losses, of which $p$ are incoming-public, then
$$
 F_K(G)-F_K(G')\ \ge\ c\left(\frac{u}{\lceil\sqrt e\rceil}+\frac{w_jp}{d_j}\right) \tag{1}
$$
for an absolute $c>0$. The first term holds for any subgraph, including across division.

**Proof.** Start with a maximizing assignment on $G'$ and insert missing edges in any order. When a count increases to $s$, the increase in $s^{1/10}$ is at least $s^{-9/10}/10$ by concavity, including at $s=1$.

- Put every insertion in the pool. Each earns at least
  $$\frac1{10K}(K^2/e)^{9/10}\ \ge\ \frac1{10\sqrt e}$$
  since $e\le K^2$. At **genuine** entry $e\le500 A_{j-1}$, also at $j=1$. Thus each earns $\Omega(D^{9(j-1)/10}/K)=\Omega(w_j/d_j)$. Here and below the cutoff ensures $d_j\ge K/(2D^j)$ even at the terminal level.
- For an **enclosed** launch, start over on $G'$ and restore the $p$ edges first. Set $t=d_{j-1}$. At the immediately enclosing entrance, a label now public was either light (degree below $t$) or heavy in an unselected component. A heavy label in a selected component would still be private because edges only disappear and classes only merge. In the latter public case its reader had fewer than $100t$ heavy neighbors. These are [local properties of that entrance](../../manuscript/sections/app2.tex#L272-L285), valid also for the second child.
- Restore such an edge to a light label by giving it to that label. At a heavy label give the edge to its reader if the reader owns fewer than $100t$ edges. Otherwise the reader owns an edge to a label that was light at the enclosing entrance. Move one such edge to its label and give the new edge to the reader. The reader's load stays fixed. In every case one vertex count increases by one to at most $100t$ and all other counts are unchanged. This earns at least
  $$\frac1{10K}\left(\frac K{100t}\right)^{9/10}=\Omega(w_j/d_j).$$
  All intermediate graphs are subgraphs of that same entrance. Put any remaining edges in the pool.

Both constructions lower-bound the same maximum difference. Their maximum is at least half their sum. This proves (1). In particular, no union of exposed incidences over time has to be estimated.

## Cost of an entire trial

On connected matching-covered graphs use
$$
 \Phi_K(G)= F_K(G)+\sum_{j=1}^{H+1}w_jR_j(G)+L^{-1}\log_2 C(G).
$$
The rank sum is at most $4K$. A certificate has a matching and at most $2(k-1)$ other edges, so the logarithm of the count is $O(K\log K)$ before division by $L$. All terms are nonnegative. Under deletion on a fixed population, heavy labels can only disappear, and every surviving certificate was an original certificate. By (1) the potential drop dominates the score up to an absolute factor.

### Which launches change?

Every genuine dense entrance at level $j$ has $e>500K^2/D^j$, so $2\sqrt e\ge K/D^{j-1}$ since $4\cdot500>D$. For an enclosed launch at $j$ its genuine ancestor entered at some $i<j$. There have been at most $HK$ deletions before this launch on its live path, including on abandoned attempts. This follows from the [first-child stopping rule](../two-child/schedule.md#paying-for-every-attempt). Thus $e>500 A_i-HK\ge A_{j-1}$ above the cutoff, as $HK=o(A_H)$. Again $2\sqrt e\ge K/D^{j-1}$. In particular an enclosed terminal still has its full public batch.

For a genuine **dense** launch the [attempted subtree estimate](../compiler/queries.md#summing-the-attempts) therefore remains $O(K^2w_j)$. It uses only $K/2<k\le K$, the level bounds, and the immediate audience estimates. At one substitution with threshold $t$ the light labels have fewer than $Kt$ incidences and unselected readers have fewer than $100Kt$ heavy incidences. This suffices for that audience estimate. No count across genuine invocations is used.

### Genuine terminal cost

At direct terminal entry $k\le e\le500 A_H$. Write $r=\sqrt e/K$. The cost of both alternatives, including a failed payment, is $O(K^2 r)$. Here are the details of the refinement of the [reading proof](../compiler/queries.md#query-accounting).

| Work | Bound in individual queries |
|---|---|
| Panel, promotions, arm and debit readings, all-row special endpoints | $O(km+k)$, since the [stock construction](../direct-support/stock.md#one-constructor) is linear in $m$ apart from the home backups |
| Home backups, base, modeled solution, recuts, suffixes and payment | $O(e+k)$ ordinary incidence readings per pass. A minimum-degree destination costs at most $k(e/k)$ even if used by every label. There is no ancestor, one public block before substitution and one common class after it. |
| Marking old deficits, alignment, diagnostics, reserve tests and rounding | $O(e+km+K^{3/2})$. Public deficits cost a bounded number of marks per edge. The general private mark bound is $O(K^{3/2})$. Crossing the $O(m+1)$ special boundaries costs at most $O(km+k)$ per pass. The additive $K$ times fixed powers of logarithms in the reading proof fit $O(K^{3/2})$. |

There are a bounded number of passes and no modeled descendants. The estimates sum to $O(K\sqrt e)$ because $m\le 2\lceil\sqrt e\rceil$, $e\le K^2$ and $e\ge k>K/2$. No change in tolerance is needed. The panel exclusions and promotions use $m$ itself, the debit and placement bounds use $m\le k$, and the [terminal packing argument](../../manuscript/sections/app6.tex#L1006-L1023) allows any such positive $m$. The dense supply of heads is never requested on this path.

### Why the paid successor suffices

Use the [local alternatives before selection](../direct-support/settlement.md#proof-that-some-candidate-suffices) and [ordinary support](../direct-support/support.md#why-it-works). A failed payment or a splitting successor ends the layout. The following bounds apply to **continuations**.

- At dense depth a public batch of order $d_j$, a rank drop, a polynomial certificate decrease or at least $k$ individual losses gives $S_j=\Omega(w_j)$. At enclosed terminal depth the public batch still has size at least $d_j$. A constant fractional certificate loss suffices there since $w_{H+1}\le1/L$.
- At a genuine terminal, $\min(m,\Delta)=\Omega(e/K)$, where $\Delta\ge e/k$ is maximum reader degree. Indeed $e\le500K^2/D^H$, $k\ge e/K$ and $\sqrt e\ge e/K$. Thus [terminal placement](../../manuscript/sections/app6.tex#L1006-L1023) gives $\Omega(e/K)$ losses, worth $\Omega(r)$ in the last term alone. A constant fractional certificate loss also suffices, since $r\le\sqrt{500}\,D^{-H/2}\le\sqrt{500}/L^5$. Any private payment of $k$ edges suffices as well.

These are lower bounds for an available candidate. The score maximizer inherits the bound even if it wins for a different reason. Early private payments satisfy it directly. At terminal depth the modeled tail is empty, so there is no additional retained continuation to handle.

Induct up **one** trial. For every modeled continuation at level $j$ the drop in $\Phi_K$ is $\Omega(w_j)$. The preceding cases handle local replacements. A retained first child alone has at least $K$ losses, worth a constant by (1). Otherwise the retained graph goes through two successive continuing children. Their potential drops telescope, and $2w_{j+1}=w_j$. This uses the [full guard on both returns](../../protocol/trial.md#stopping-and-auditing). The same argument handles a genuine dense continuation. The genuine terminal bound is instead $\Omega(r)$. Combining these lower bounds with the two attempted costs proves the displayed endpoint inequality.

## Global sum

Group real populations by their computed power of two $K$. A node has at most one child in the same band $(K/2,K]$. Follow these links to form paths. The paths exist for the analysis even when the first node has size strictly less than $K$.

On a path the potential cannot increase through division. The continuing child's graph is a restriction, so its loads extend to the parent and its heavy rank can only fall. For certificates use the [tree injection](../../manuscript/sections/app5.tex#L185-L201) from the last connected matching-covered state to the next such state, skipping any intervening divisions. The other groups can be completed to singleton matched pairs for the injection. A failed-coverage graph needs no logarithm. If a path starts outside coverage, start the certificate sum at its first covered state.

The [physical division bill](../../protocol/division.md#cost) is $O(k^2 a+k u)$ with $a$ outside the largest actual child and $u$ newly closed comparisons. For a continuing child those $u$ edges disappear before it resumes. On a last split charge down to the empty graph. By (1), $K^2$ times the load decrease pays the $ku$ part. Thus continuation costs and these surcharges telescope together to $O(K^3)$ per path. The load term is defined on every graph, so its decreases on the skipped portions are available for division alone.

There are at most $O(K)$ finishing or dividing roots along a path, each costing $O(K^2)$ before physical division. Each nonfinal split loses $a$ members from the path and a final split has $a\le K$. Hence $\sum a\le2K$, enough for the remaining bills. Charge $O(K^2)$ to each of the more than $K/2$ members starting the path. For each member successive path scales at least halve. Summing the geometric series proves $O(n^3)$ overall. Bounded populations use the unchanged finite solver. Termination also follows directly from strict graph loss on continuations and strict size loss on division. Only the numerical selection and stock multiplicity change within trials, so the [witness argument](../../protocol/README.md#state-and-contract) still supplies exact complete envy-freeness under the stated hypotheses.

## Where can we omit the recursive children?

The [direct trial](../flat/bypass.md) extends the terminal cost estimate to arbitrary density and adds a partition term to this potential. The same cubic sum then allows direct trials on sparse graphs and on graphs where monitored edges connect the readers, with this proposal as the fallback. See the [small groups example](../flat/satellite.md) for a limit of that extension.

## Review

**An independent check on the sparse change.** Keep the old [first-exposure and retained-path argument](../two-child/schedule.md#counting-retained-payments) for a moment. On that decreasing graph path,
$$
\frac{e-e'}{\lceil\sqrt e\rceil}
\le (\sqrt e-\sqrt{e'})\frac{\sqrt e+\sqrt{e'}}{\sqrt e}
\le 2(\sqrt e-\sqrt{e'}).
$$
This sums to at most $2K$ and also dominates $(e-e')/K$. Thus the cap and the new score already work with the old exposure argument, using the genuine terminal weight $r$ proved above. The load proof additionally removes the need to expose any of that path to the global sum.

The earlier [potential proposal](../pass30/report.md#L80-L110) already used endpoint graphs but smoothed several counts at every depth. Here the single load maximization covers all scales, needs no evaluation by the protocol and pays division surcharges too.

[Two local examples](limits.md) show why this proof still needs both rank and certificates. The second gives a sparse graph on which every signed order leaves the heavy ranks fixed and deletes at most sixteen edges, but two opposite orders have disjoint surviving matchings.

See the [E1 worksheet](../../rubric/entanglement/loads.md), [R1 comparison](accounting.md) and [finite checks](accounting.md#checks).
