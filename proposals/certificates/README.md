# One certificate count for continuing trials

**Cubic proposal.** Given a choice of continuing graphs, take the one with the fewest surviving certificates. Each certificate has a forest of marked heavy edges, a few more edges that make the union connected and matching-covered, and samples of open comparisons. The marks make a loss of heavy connectivity expensive. The samples make even an ordinary edge deletion worth something. The same count pays for the two signed orders, including at terminal depth.

This replaces the selection rule and the global proof of the [endpoint proposal](../loads/README.md). Its local cake operations and query estimates are unchanged. In particular the cubic conclusion still assumes the [working draft's local lemmas](../../protocol/README.md#review-status). The simplification concerns which facts the proof must track across trials. The new count is expensive to compute, and the construction of the certificates is more involved.

## Protocol change

Keep the [size bands, launch levels and panel cap](../loads/README.md#three-edits). In a large real problem of size $k$ set

$$
 K=2^{\lceil\log_2 k\rceil},\quad D=1024,\quad
 L=\log_2(2K),\quad H=\lceil\log_2 L\rceil,\quad
 t_j=K/D^{j-1},\quad d_j=\max(1,t_j/D),\quad w_j=2^{1-j}.
$$

The trial uses the first $j\le H$ with $e>500K^2/D^j$ for $e$ open edges, or terminal level $H+1$ if none exists. Count at **all** scales $j=1,\ldots,J$ with $t_j\ge1$. Only the count uses the additional scales beyond $H+1$. The fixed cutoff ensures $t_{H+1}\ge D$. All thresholds are integers since $K$ and $D$ are powers of two.

Keep the [candidate family, split priority, payment and tie order](../direct-support/settlement.md#otherwise-make-one-payment). Wherever we compare continuing candidates, **minimize**

$$
 \mathcal Z_K(G')=\prod_{j=1}^{J}Z_j(G')^{2^{J-j}}
$$

on their successor graphs. Use the same rule at every depth. Early exits and the stopping rule on the first child stay in force. Use the [old bounded solver](../../protocol/trial.md#settlement) below the cutoff. The count uses recorded comparisons and finite rational arithmetic only. In the proof write

$$
 \Phi_K(G)=\frac{\log_2\mathcal Z_K(G)}{2^{J-1}L}
 =\frac1L\sum_{j=1}^{J}w_j\log_2 Z_j(G).
$$

## What is counted

Let $G$ be a connected, matching-covered bipartite graph with $k$ readers and $k$ labels. Every edge lies in a perfect matching. A label is heavy at scale $j$ if its degree in **$G$** is at least $d_j$.

1. Choose a forest $F$ of undirected edges at heavy labels, possibly empty. Give each marked edge one of $(2K)^3$ colors.
2. Choose up to $3k-2$ additional, unmarked edges $A$ disjoint from $F$ such that **$A\cup F$** is connected, spanning and matching-covered.
3. Sample with replacement from $G\setminus A$. The marked edges are still available. Write $n_\ell$ for the number of edges of $G\setminus A$ at label $\ell$, $m_i$ for the number at reader $i$ **whose label has degree at least $t_j$ in $G$**, and $u$ for the total number outside. Use $L$ slots per label and per reader, and $KL$ common slots. Each slot can sample one of the corresponding edges or be blank in one of $t_j,t_j,Kt_j$ ways respectively.

Normalize by the number of all-blank choices. This gives

$$
 \begin{aligned}
 Q_j(G,A)&=\prod_\ell(1+n_\ell/t_j)^L
   \prod_i(1+m_i/t_j)^L (1+u/(Kt_j))^{KL},\\
 Z_j(G)&=\sum_{A,F}(2K)^{3|F|}Q_j(G,A).
 \end{aligned}
$$

One can pad to $K$ vertices on each side with blank slots only. The normalization is then fixed throughout the band. Even on a complete three-by-three graph with $F$ empty, a six-cycle as $A$ gives strictly more sample choices than the same cycle with one extra unmarked edge. With nonempty $F$ the permissible completions $A$ also depend on which edges were marked.

**Size and monotonicity.** Contract a perfect matching, directing each remaining edge from its reader's pair to its label's pair. The contracted graph is strongly connected by alternating cycles and connectivity. Expanding an in-tree and an out-tree together with the matching gives a connected matching-covered core of at most $3k-2$ edges. Any spanning supergraph of a core is also connected and matching-covered, since each extra arc lies on a directed cycle.

In particular $Z_j\ge1$ by taking a core with $F$ empty. Since $|F|\le 2k-1$, at most $5k-3$ edges specify the union. There are $K^{O(K)}$ choices of a subgraph, marks and colors. Each has sample weight at most $(1+K/t_j)^{3KL}$. Thus $\log_2 Z_j=O(KL(1+j))$, giving **$0\le\Phi_K=O(K)$** by geometric summation. Deleting edges at fixed population can only remove choices, including eligibility for marks and samples. This bound on the count will suffice for the entire path of real trials.

## What a small decrease guarantees

### A retained forest connects the old heavy edges

Call a pair $(A,F)$ good if every heavy edge of $G$ has its endpoints joined in $F$. A bad pair can be extended. Choose the first heavy edge $x$ joining different trees in a fixed order. Replace $(A,F)$ by

$$
 (A\setminus\{x\},F\cup\{x\}).
$$

The forest gains one mark. The union only grows, so it stays connected and matching-covered. The unmarked set can only shrink, so **all sample choices survive**. Given the image pair, identify the new mark and specify whether it was previously unmarked or absent. There are fewer than $4K$ preimages. The new pair weighs at least $(2K)^3$ times the old. Summing over bad pairs, the fraction of bad weight is at most

$$
 4K/(2K)^3=1/(2K^2)<K^{-1/2}.
$$

If $Z_j(G')\ge K^{-1/2} Z_j(G)$ for a continuing subgraph $G'$, **one good entrance forest survives** with all its marked edges still heavy there. Indeed each surviving pair has at most its entrance weight. Every originally heavy label therefore stays heavy, and the endpoints of each old heavy edge remain joined by heavy edges. In particular a reader's only heavy incidence must survive. The proof needs this fact separately for each successor and never transports a chosen forest to a later trial.

### Restoring an edge always adds choices

Let $G'\subseteq G$ have the same population with both graphs connected and matching-covered. Insert missing edges one by one. All intermediate graphs contain $G'$ and are therefore covered. For every existing pair the inserted edge is outside $A$. At scale $j$ the common slots alone multiply its weight by at least

$$
 (1+1/(Kt_j+e))^{KL},\qquad e=|E(G)|.
$$

Other options can only increase. Thus for $e\le500Kt_j$ each insertion earns $\Omega(1/t_j)$ in $(\log_2 Z_j)/L$. Two consequences will be useful.

* **Ordinary losses.** Take the last $j$ with $t_j\ge\max(1,e/K)$. Then $t_j<D\max(1,e/K)\le 2D e/K$ since $e\ge k>K/2$. Each loss earns $\Omega(w_j/t_j)$ in $\Phi_K$. As $w_j=(t_j/K)^{1/10}$, this gives $w_j/t_j=\Omega(K^{4/5}e^{-9/10})=\Omega(1/\sqrt e)$ since $e\le K^2$.
* **Public losses at launch level $j$.** At genuine entry $e\le500Kt_j$, so the common slots pay $\Omega(w_j/d_j)$ per loss, with an absolute factor depending on $D$. At an enclosed entrance use $t_j=d_{j-1}$. A label public in the incoming classes was light at the immediately enclosing entrance or heavy in an unselected component. In the second case the reader then had fewer than $100t_j$ heavy neighbors. These are the [immediate substitution bounds](../../manuscript/sections/app2.tex#L272-L285). Selected heavy labels would still be private, because classes only merge and edges only disappear.

For the enclosed case inspect each restored public edge **after** insertion. If its label has degree below $t_j$, the label slots gain a factor at least $(1+1/(2t_j))^L$. Otherwise the label was already heavy in the enclosing graph. The reader still has at most $100t_j$ such neighbors since every intermediate graph is a subgraph of that entrance. Its reader slots gain at least $(1+1/(101t_j))^L$, including when this very insertion makes the label eligible. Either gain pays $\Omega(w_j/d_j)$. This uses no information about when the edge first became public.

In particular, for $v$ losses including $p$ incoming-public losses,

$$
 \Phi_K(G)-\Phi_K(G')\ \ge\ c\left(
       \frac{v}{\sqrt e}+\frac{w_jp}{d_j}\right).
$$

The maximum of the two lower bounds suffices, at a cost of a factor two.

## Why the selected graph pays for the trial

Use the [local alternatives before selection](../direct-support/settlement.md#proof-that-some-candidate-suffices) and the [ordinary support argument](../direct-support/support.md#why-it-works). Splits take priority. Consider a family with only continuing alternatives. At dense level $j$ any decrease to a fraction at most $K^{-1/2}$ of $Z_j$ earns at least $w_j(\log_2 K)/(2L)=\Omega(w_j)$. If this never happens, apply the retained forest conclusion to each relevant successor, including the base when offered.

* **Small range.** In the [pivot proof](../compiler/progress.md#at-least-one-eligible-label-has-range-below-r) the only use of rank is that heavy paths still connect the original components in the base graph and their labels are still heavy. The retained forest gives both. The incoming classes are monochromatic, so some heavy label still sees both colors. The pivot estimate excludes the pivot itself. The favorable order at the mixed label then loses at least $d_j/2$ public incidences, unless an earlier order already lost the required batch.
* **Wide range.** Use the [intersection proof](../compiler/progress.md#all-eligible-labels-have-range-at-least-r) with a fixed pair $(A,F)$. Every intersection of successors retaining it contains $A\cup F$, hence is connected and matching-covered. Write $d=d_j$ and $q=\lfloor d/1000\rfloor$. Unless a batch of $q$ losses is already available, a pair can survive at most $4k/(d-2q)$ nonnarrow heads of one sign. Indeed, for $s$ such heads the intersection loses fewer than $sq$ incidences there. More than half the heads keep a strict majority and at least $d-2q$ readers. Total degree above $2k$ at those heads forces a shared triple, which the cycle inequality makes narrow. Now sum **entrance weights** of pairs, since a surviving pair's weight can only fall. If there are $d$ nonnarrow heads, some successor keeps a fraction at most $4k/[d(d-2q)]<K^{-1/2}$ of $Z_j$, since $j\le H$ and $D^H=O(L^{10})$. Otherwise the three clean partners narrow for both signs yield the original contradiction.
* **Movable piece.** In the [one-column proof](../compiler/progress.md#remaining-cases-and-composition) the intersection must keep the protected incidences. Each is its reader's sole heavy edge. The forest conclusion keeps each in every successor, hence in their intersection. The same weighted count applies. The common numerical base here need never be a candidate.
* **Terminal exchange.** The [opposite orders](../compiler/progress.md#remaining-cases-and-composition) have no common surviving perfect matching. No $A\cup F$ can survive in both. Adding the two successor weights at **scale one** thus gives at most $Z_1(G)$. One order earns at least $1/L$ in $\Phi_K$. Using the first scale here avoids paying a second logarithmic factor.

All dense public batches are of order $d_j$ and earn $\Omega(w_j)$ by insertion. The same holds for the [enclosed terminal batch](../loads/README.md#why-the-paid-successor-suffices), where also $1/L\ge w_{H+1}$. At a genuine terminal set $r=\sqrt e/K$. The capped placement gives $\Omega(e/K)$ ordinary losses, worth $\Omega(r)$, or the exchange gives $1/L\ge r/\sqrt{500}$ since $r\le\sqrt{500}D^{-H/2}$. A private payment of $k$ losses always earns a constant. These are existence arguments. Minimizing $\mathcal Z_K$ obtains at least the proved drop even when a different candidate wins.

Induct within one trial as in the [two-child schedule](../two-child/schedule.md#paying-for-every-attempt). A first child retained alone loses at least $K$ edges, worth a constant. Two successive continuing children telescope with $2w_{j+1}=w_j$. The [caller checks all retained closures](../../protocol/trial.md#stopping-and-auditing). Thus a continuing genuine dense invocation earns $\Omega(w_j)$ and a genuine terminal earns $\Omega(r)$. The [attempted cost bounds](../loads/README.md#which-launches-change), including both layouts and abandoned work, are $O(K^2w_j)$ and $O(K^2r)$ respectively. We obtain

$$
 \text{queries on a real continuation}
 \le c_0 K^2\big(\Phi_K(G)-\Phi_K(G')\big).
$$

## Through divisions without coverage

In a size band $(K/2,K]$ follow the unique child in the band while one exists. The [physical cost](../../protocol/division.md#cost) is $O(k^2 a+kv)$, with $a$ readers outside the largest child and $v$ newly closed comparisons. We need to charge the second term even if several successive division inputs have no connected matching-covered subgraph. The following construction is only for analysis.

**Restriction.** Let $B$ be a connected matching-covered graph on $b$ pairs. Suppose a connected matching-covered graph $C$ on $c$ surviving pairs is a subgraph and $B$ contains a matching of the departed pairs among themselves. Then $\Phi_K(B)\ge\Phi_K(C)$ at the same scale $K$. Extend the unmarked part $A$ of any child pair $(A,F)$ by the departed matching. Contract $C$ to one vertex and each departed pair to another. The quotient is strongly connected by contracting a perfect matching of $C$ together with the departed matching in $B$, then contracting the child. Add representatives of an in-tree and an out-tree. The result is connected and matching-covered, since $A\cup F$ itself is strongly connected after contracting its matching. We added at most $3(b-c)$ unmarked edges, giving at most $3c-2+3(b-c)=3b-2$ in total.

No new edge lies inside $C$'s vertex sets. Restriction recovers $A$ and all the child's marks. They are still eligible. All child sample choices outside $A$ remain available with at least the same normalized weight. This proves the inequality separately for every $Z_j$, extending the [tree injection](../../manuscript/sections/app5.tex#L185-L201).

**Intervening divisions.** Start at the last connected matching-covered graph $B$ before a stretch of divisions. Stop at the first such graph $C$ reached on the path after a division, or at path end. If the path begins without coverage use a virtual complete graph at its initial size. A trial returning a graph for division can delete edges on the way to the first split. Include these deletions in the stretch.

Fix a core of $B$ with at most $3b-2$ edges. If $C$ exists, add a matching of the departed pairs. It exists in $B$ by taking the open matchings of the groups released off the path at the successive divisions. Labels and readers persist, and open edges only disappear. Call the union $T$, so $|T|\le4K$. For each graph $X$ along the stretch use

$$
 \widehat X=T\cup X
$$

on **all** the starting vertices, keeping only the path child's open edges in $X$ after a split. At a final split with no such child take $X=\varnothing$. These padded graphs start at $B$, decrease by inclusion and remain connected and matching-covered. At the end $\Phi_K(T\cup C)\ge\Phi_K(C)$ by restriction, so the ordinary count can resume. If the path ends we only need nonnegativity. A virtual start can discard any extra edges when it enters the actual graph.

For one division at least $(v-4K)_+$ of its newly closed edges disappear even in the padded graphs. Common slots at $j=1$ therefore give

$$
 \Delta\Phi_K\ge c_1 (v-4K)_+/K,\qquad
 kv\le O\big(K^2(1+\Delta\Phi_K)\big).
$$

The additive allowance is spent once per actual split. This handles arbitrary lengths of uncovered stretches without summing a separate ledger of distinct closed pairs.

## Cubic sum

A path starts with $\Phi_K=O(K)$. The decreases for real continuations and padded divisions telescope together. There are at most $O(K)$ finishes or divisions along the path, each with at most $O(K^2)$ trial and additive overhead. Each nonfinal split removes $a$ people from the path and a last split has $a\le K$, so $\sum a\le 2K$. All costs on the path are $O(K^3)$. Charge $O(K^2)$ to each of its more than $K/2$ starting members. Successive bands for one person at least halve. This gives **$O(n^3)$ individual queries**. Below the fixed cutoff a bounded problem costs a constant.

A real continuation strictly decreases the graph and a division decreases the population. The [witness and completion argument](../../protocol/README.md#state-and-contract) is unchanged, since the new rule only chooses among candidates already eligible for the same payment and audit. The result is conditional on precisely those local guarantees and cost estimates. Nothing here removes speculative children, repeated physical splits or the fixed-label market solver.

See the [score and checks](accounting.md) and the [E1 worksheet](../../rubric/entanglement/certificates.md).
