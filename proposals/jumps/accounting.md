# Paying for jumps and auditing a batch

[Schedule and notation](README.md#the-schedule) · [Pivot lemma](exchange.md) · [Checks](checks.md)

The proof below works for any increasing list of powers of two
$$
 1=x_0<x_1<\cdots<x_R\le 2L,\qquad L=\log_2(2K).
$$
Take $w_j=1/x_j$, $u_j=K/x_j^4$, $d_j=u_{j+1}$ for $j<R$ and $d_R=1$. A positive real problem starts at the first qualifying index $r$ or at $R$. The list is fixed by $K$ throughout the band. For the depth-zero case take just $x_0=1$.

**General bound.** Put
$$
 F(K)=1+\sum_{j<R}\frac{1+\log_2 x_{j+1}}{x_j}+\frac L{x_R}.
$$
A whole band path costs $O(K^3 F(K))$ individual queries. In particular the [growing schedule](README.md) has $F(K)=O(1)$.

## What to count

Use [marked certificates](../certificates/README.md#what-is-counted) with these parameters. At index $j$ mark a forest of edges at labels of degree at least $d_j$. Choose at most $3k-2$ other edges $A$ completing it to a connected matching-covered spanning subgraph. For edges outside $A$ let $n_\ell$ count those at label $\ell$, $m_i'$ those at reader $i$ whose label has degree at least **$u_j$ in the graph**, and $v$ the total. The prime distinguishes the reader count from the stock size. Use $l_j=L$ for $j<R$ and $l_R=1$. Set

$$
 \begin{aligned}
 Q_j(G,A)&=\prod_\ell(1+n_\ell/d_j)^{l_j}
          \prod_i(1+m_i'/d_j)^{l_j} (1+v/(Kd_j))^{K l_j},\\
 Z_j(G)&=\sum_{A,\mathcal F}(2K)^{3|\mathcal F|}Q_j(G,A),\\
 \Phi_K(G)&=\sum_{j=0}^R \frac{w_j}{l_j}\log_2 Z_j(G).
 \end{aligned}
$$

Here $\mathcal F$ denotes the forest. We separate the reader threshold from the blank multiplicities and use just one slot per vertex and $K$ common slots at the terminal index. Minimize $\prod_{j=0}^R Z_j(G')^{(x_R/x_j)(L/l_j)}$ on continuing candidates. This uses rational arithmetic with integer exponents.

The [forest extension](../certificates/README.md#a-retained-forest-connects-the-old-heavy-edges) still works. At fixed graph moving an edge from unmarked to marked only increases sample choices. Deleting graph edges cannot create new choices. Each pair has weight apart from its colors at most $(1+K/d_j)^{3K l_j}$. There are at most $K^{O(K)}$ pairs including colors and at least one uncolored completion with empty forest. Thus

$$
 0\le\Phi_K(G)\le O(K)\sum_j \frac{1+\log_2(1+K/d_j)}{x_j}
 = O(K F(K)).
$$

The $K^{O(K)}$ choices of edges and colors cost $O(K)$ after division by $L$ at a dense index, and $O(KL)$ at the terminal index, absorbed by the term for $d_R=1$. At dense indices $K/d_j=x_{j+1}^4$. This is the cost of enlarging the jumps.

## How much does a local payment earn?

Restore deleted edges one by one from a continuing subgraph back to its entrance $G$ on the same vertices. All intermediate graphs are covered. In each old certificate the new edge is outside its unmarked part, so all the [sample insertion estimates](../certificates/README.md#restoring-an-edge-always-adds-choices) work with the indicated denominators. The following are separate lower bounds on the **same** decrease. Only one need apply.

1. **Relative losses.** At a label of entrance degree $s\ge d_j$ each restored edge multiplies its label factor by at least $(1+1/(d_j+s))^{l_j}$. Other factors can only increase. The resulting drop in $\Phi_K$ is at least a constant times $w_j$ times the sum of fractions lost at such labels. This includes a label that loses heavy status.
2. **Absolute losses.** Each edge earns $\Omega(w_j K/(Kd_j+e))$ by the common slots, with $e$ the number of entrance edges. At index zero this is always $\Omega(1/K)$. At a genuine dense entrance $e>500Kd_j$, so $\Omega(p)$ losses for $p=\lfloor e/(500K)\rfloor$ suffice for $\Omega(w_j)$. At genuine terminal entry $k\le e\le500K u_R$, $\min(m_R,\Delta_{\max})=\Omega(e/K)$, where $\Delta_{\max}\ge e/k$ is maximum reader degree. The terminal placement supplies that many losses and $d_R=1$ gives the same conclusion.
3. **Enclosed public losses.** The batch launched at index $j$ has the [public-label bound](README.md#skipping-additional-levels) with threshold $u_j$, including after any preceding siblings. Inspect a restored public edge immediately after insertion. If its label has degree below $u_j$, its label slots gain a factor at least $(1+1/(2u_j))^{l_j}$. Otherwise its reader has at most $100u_j$ eligible neighbors including private ones. The reader slots gain a factor of at least $(1+1/(101u_j))^{l_j}$. Hence $\Omega(m_j)$ public losses pay $\Omega(w_j)$.
4. **Signed and movable alternatives.** At a dense index the [pivot lemma](exchange.md) supplies a split, a large sum of fractions or weight retention at most $K^{-1/2}$ at index $j$. The last case earns at least $w_j(\log_2 K)/(2L)$. The movable case uses the corresponding protected-edge version. At terminal depth the [two signs](../compiler/progress.md#remaining-cases-and-composition) share no surviving matching. One successor has at most half the weight at index $R$, earning $w_R$ because $l_R=1$.

A surviving public incidence was already public just after the parent's substitution. Degrees can only fall, so the reader test at that entrance supplies the bound in step 3 even when an insertion has just pushed the label over the threshold. A test that counted public neighbors alone would miss the private edges contributing to the same sample factor.

## Is one audit enough?

Fix one layout and one incoming modeled row. Let $t=t_{h+1}$ be the tolerance shared by all its children. Use [the physical contract](../../protocol/README.md#state-and-contract), with no outstanding refund rates. A continued child supplies the next child with the required tolerance on its actual tail. No later child tightens the accuracy. A noncontinuing child ends this batch.

Consider an edge deleted when the row valued the then remaining cake at $T$. The label then matched to this row witnessed a lead of at least $(2-t)T$. If that witness disappears before the last child, follow it to the label matched at its own deletion. This replacement loses no value, since the deletion lead is nonnegative. A label can only gain while held. Repeat until a witness survives to the last return. The final matched value is at least the original witness's value at its creation minus $ts$, where $s$ is the value of the last residue. Only the **final** open comparison can cost this tolerance. The deleted rival can have gained at most $T-s$ in total. Before recutting, the resulting lead is at least
$$
 (2-t)T-(T-s)-ts=(1-t)(T+s)\ge(2-2t)s .
$$
The last child's own edges already meet the tighter bound, and surviving edges have shortfall at most $ts$. For a measured or null return one can reinstate the batch's original graph with bits zero. At completion use $s=0$. No division on modeled measures acts on the genuine population.

Every private block of the frozen partition still has a common modeled measure. Pool all its new grants and restore the per-label quotas once. The modeled comparisons above are unchanged on all entrance edges, including deletions. The actual incoming comparisons are checked on the recut pieces. This supplies exactly the $2t$ allowance of the [paired audit](../two-child/settlement.md#one-transfer-test) for a batch of arbitrary length.

## From local drops to a real continuation

At a local replacement the available drop at index $j$ is $\Omega(w_j)$ by the estimates above, including a private payment of $k$ deletions by index zero. The minimizer inherits this bound. Split priority, a failed payment and a finish require no continuing graph. All retained graph changes are verified on the true incoming holdings.

Induct up a trial. If the batch stops on $K$ losses, the common slots at zero give a constant. Otherwise a retained continuation must have consumed **all** $b_{j\ell}$ siblings at index $\ell$. Each one supplies $\Omega(w_\ell)$. Their changes telescope, with
$$
 b_{j\ell}w_\ell=w_j.
$$
Thus a genuine continuation starting at $r$ earns $\Omega(1/x_r)$. The constant is uniform in the depth since the full batch gives equality and a local replacement restarts the estimate at that index.

## Paying for all attempted work

Use the [immediate parent ordering](../compiler/queries.md#the-one-level-rule). Write $A_j=K u_j=K^2/x_j^4$. The local accounting is as follows.

* A genuine start at $j$ has $e\le500 A_j$. In an enclosed call the public incidences after the parent substitution number at most $101 A_j$. Each other label has one incoming measure. The destination for stock has minimum degree at a real start and is parent-private at an enclosed start.
* The batch stops on **cumulative** loss. Before any later sibling there have been fewer than $K$ deletions in its batch. Over all live ancestors this adds at most $RK=o(A_R)$ incidences to any earlier audience. A terminal or dividing return triggers no later sibling. Discarded layouts restart from the saved entrance.
* An ordinary pass is ordered by the parent's frozen partition. Its private internal endpoints disappear when the batch is pooled. Public endpoints are read at the necessary older levels. Each generating pass pays for its own public readings and any later audit that can still see them. The number of generations they can cross is at most $j+1$. Each special boundary needs at most $O(k)$ readings per such audit. As in the [query table](../compiler/queries.md#query-accounting), there are $O(m_j)$ stock boundaries and $O(1+(2L)^4)$ block boundaries per pass. Every nonsingleton modeled class was created with at least $u_R$ readers, or is the terminal class. No new cut is required to add up the private quotas of successive siblings.
* The price fitting, extra conversions, selected diagnostics and rounding costs $O(K^{3/2}+K\,\operatorname{polylog}K)$ per launch apart from the same incidence and boundary charges. The two sign choices use a recorded pair of arms. Changing the pivot needs no new marks. Only the winner is paid. For cumulative list lengths and runs there are at most $O(L^2)$ launches as shown below. Only the final stopped child can pass a measured account. Earlier continuing children pass a single paid tail or a retained descendant's tail. No new run from a discarded attempt must be published. The [precision bounds](../compiler/precision.md#a-simultaneous-choice-of-tolerances) therefore still apply since $R\le\lceil\log_2(2L)\rceil$ and $8^{R+1}\le N$ above the cutoff.

For some fixed $c$ the charge per generating launch, including its enclosing audiences, is $O((j+2)^c A_j)$. A batch at one level can have many siblings but a given endpoint is charged by its own launch and enclosing audits. Subsequent siblings receive the existing numerical holdings and the tail. They do not reread the earlier grants.

At index $j$ the number of attempted launches starting from one root at $r$ is at most $2^{j-r}x_j/x_r$. To see this even with skips, remove the two-layout multiplicity by giving each launch mass $x_r/x_j$ times $2^{-h}$ at actual depth $h$. A launch distributes at most its own mass to children over both layouts. The nodes with one index form an antichain, and $h\le j-r$. Since $2^j\le x_j\le2L$ this also gives $O(L^2)$ nodes overall by geometric summation. The entire attempted cost is at most
$$
 O\left(\frac{K^2}{x_r}\sum_{j\ge r}
             \frac{2^{j-r}(j+2)^c}{x_j^3}\right)
 =O(K^2/x_r)
$$
since $x_j\ge2^j$. This counts unsuccessful placements, abandoned work and both layouts.

## Global sum and choice of depth

On each dyadic path the continuation drops and the [padded division drops](../certificates/README.md#through-divisions-without-coverage) telescope. Child restriction preserves all old sample choices, including the reader eligibility threshold. At index zero each disappearing edge earns $\Omega(1/K)$ in the padded graphs. The additive $O(K^2)$ cost of a split and the $O(k^2 a)$ population bill are unchanged. This gives $O(K^3 F(K))$ on a path for every list specified above.

For the growing schedule $\log_2 x_{j+1}\le\sqrt{x_j}$ for $j\ge1$. Its sum is bounded by the convergent series in $x_j^{-1/2}$, the first jump costs an absolute constant, and $L/x_R\le1$. Thus $F(K)=O(1)$. Charging $O(K^2)$ to each of more than $K/2$ members entering the path and summing halving scales gives **$O(n^3)$**.

For a fixed positive number $R$ of layers take $x_R=2^{\lceil\log_2 L\rceil}$. Working backwards choose $x_j$ for $1\le j<R$ as the power of two rounding $\log_2 x_{j+1}$ up. For sufficiently large $K$ these increase strictly. Every term except the first is bounded by a constant. The first is of order $1+\log_2 x_1$. Thus zero, one and two layers respectively give total bounds
$$
 O(n^3\log(2n)),\qquad
 O(n^3(1+\log\log(2n))),\qquad
 O(n^3(1+\log\log\log(2n)))
$$
above the fixed cutoffs. In general the factor is $O_R(1+\log^{(R+1)}(2n))$. Use monotonicity of these factors for smaller bands and absorb bounded sizes. Conversely a bounded $F(K)$ in this estimate forces $x_R=\Omega(L)$ while every bounded $x_j$ forces bounded $x_{j+1}$. Starting at $x_0=1$ this is impossible for a fixed number of layers. The obstruction applies to this estimate alone. A different progress argument might allow fixed depth.
