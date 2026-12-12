# A shorter route through the cubic cake-cutting protocol

**Research comparison · 11 December 2026 · Frozen inventory v1**

The proposal removes **53** listed items and introduces **18**. Its estimated reduction is **35 net items**. The largest saving comes from changing what an invocation must return. It reports a final graph and a matching witnessing the missing edges. No receiver needs the order of paid batches, a weight for a discarded trial, or a prediction of which run will win.

**Status.** This is a conditional mathematical result relative to the working revision. The accessible [source tree](https://github.com/YQL-Skorpion/cubic-EF-cake-cutting-slop/tree/7e35f195a8dedc1ef86242293a5941fb7af4c7f9) is earlier. The revised full paper and patch were unavailable. The reference is the 228-item design inventory and its stated interfaces. The arguments below establish the substitutions under the inputs listed here. The comparison still needs a case-by-case reconciliation with that revision. The baseline stays frozen. None of the alternative ideas in the appendices contributes to the score.

| Dimension | Frozen | Removed | Added | Candidate | Reduction |
|---|---:|---:|---:|---:|---:|
| Rules | 71 | 20 | 5 | 56 | 15 |
| Branches | 42 | 10 | 1 | 33 | 9 |
| Recursive roles | 5 | 0 | 0 | 5 | 0 |
| Handoffs | 29 | 4 | 2 | 27 | 2 |
| Arguments | 81 | 19 | 10 | 72 | 9 |

One point is one net retired inventory item. The scalar is a target for this pass. The five columns are the primary comparison. No column increases overall. An item still used in a single legal case remains fully charged. A shorter proof of the same inference earns zero.

| Section and change | Rules | Branches | Child roles | Handoffs | Arguments | Net saved |
|---|---:|---:|---:|---:|---:|---:|
| 1 · Trial schedule, simultaneous deletion and path transfers | 4 | 1 | 0 | 3 | 3 | **11** |
| 2 · Shared prefix prices | 2 | 1 | 0 | 0 | 1 | **4** |
| 3 · One settlement, numerical front bonuses | 2 | 2 | 0 | -1 | 1 | **4** |
| 4 · Common refund, share screen and two-row rounding | 2 | 1 | 0 | 0 | 1 | **4** |
| 5 · One exchange selector and the fixed-pivot proof | 2 | 2 | 0 | 0 | 1 | **5** |
| 6 · Posted choices in comparable stock | 1 | 0 | 0 | 0 | 1 | **2** |
| 7 · Uniform batching and reserve division | 1 | 0 | 0 | 0 | 1 | **2** |
| 8 · Uniform small populations | 1 | 2 | 0 | 0 | 0 | **3** |

A negative saving charges a new obligation. Section 3 pays for a stronger accuracy handoff. Sections 1 and 3 both change the use of the path for transfers. It earns a single deletion. The machine-readable ledger gives the affected cases and the surviving or new items used to cover them.

## What the proposal assumes

We seek a deterministic complete allocation of the full cake with exact envy-freeness for arbitrary finite nonnegative nonatomic valuations and every legal answer to a Robertson–Webb cut. The bound is on individual evaluations and cuts in the worst case, even in abandoned experiments. Finite computation on returned values is free. All ties except the oracle's legal choice of cut point have fixed deterministic orders.

The candidate uses these interfaces from the revised design.

1. **Open comparisons and prices.** An open edge joins an agent to a fixed bundle label. A matching assigns every agent one label. An old witness beats its closed rival by enough to cover all possible additions to that rival. A fresh payment on an affordable true table can close all its requested edges of loss above an inverse-polynomial threshold, with a guard of at least thirty tail values and any prescribed inverse-polynomial next accuracy. On a failed reading it exposes a fresh measured difference on a saved affordable account.
2. **Classes and selection.** A modeled class shares a named measure on new cake. Old holdings may differ. Merge whole incoming classes at dense launches. Connect through heavy labels and whole incoming classes. Select a component if a reader has sufficiently many heavy neighbors. Suppression therefore bounds every individual heavy degree in that component. The caller retains its entrance graph for the entire test. This version has no unresolved intermediate component interruption.
3. **Physical layouts.** At most two working slots use disjoint working cake. Each keeps the requisite hosts of the other intact. The terminal model uses a single representative. The prior placement lemmas give the local outcomes in §1, including the full preceding-public batch at the enclosed terminal level. All legal exchange tables in §5 are computable from recorded readings before performing one chosen payment. The opposite-layout interval test uses the calibration residue itself as the scale. Earlier versions with additional preliminary calibrations have different dependencies.
4. **Records and division.** Ordered pieces keep their endpoint readings. Private grants can be pooled and recut to their exact modeled totals, excluding the held piece. The local reading bound in §1 includes the cost of readings by ancestors. Only genuine divisions are physically compiled. The unchanged division interface pays $O(k^2s)$ per split with $s$ agents outside the largest child, plus $O(k)$ per separately closed edge. A prescribed split may also pay the immediately preceding compilation cost.
5. **Unchanged obligations.** Retain null and plateau cases, stock construction, transfer-error diagnosis, supported prices, the true old-price payment, private pooling, uniform precision, the original high-rank allocator with both children and the prescribed-division mechanism. No special valuation promise or randomization enters.

The [original paper](https://hexagonmath.org/2612.00180v2) and its [physical primitives](https://github.com/YQL-Skorpion/cubic-EF-cake-cutting-slop/blob/7e35f195a8dedc1ef86242293a5941fb7af4c7f9/latex/sections/app5.tex), [trial tests](https://github.com/YQL-Skorpion/cubic-EF-cake-cutting-slop/blob/7e35f195a8dedc1ef86242293a5941fb7af4c7f9/latex/sections/app6.tex) and [precision analysis](https://github.com/YQL-Skorpion/cubic-EF-cake-cutting-slop/blob/7e35f195a8dedc1ef86242293a5941fb7af4c7f9/latex/sections/app3.tex) give the terminology and unchanged local procedures. Section references to app files below use that source tree.

## 1. Fixed pairs and a graph potential

### What runs

Fix a phase with initial population $K$, current size $K/2<k\le K$, and $e$ open incidences. Let $D>1000$ be a sufficiently large absolute integer meeting the local dense degree separations. Set
$$
 T_j=D^j,\quad A_j=K^2/T_j,\quad d_j=\lfloor K/T_j\rfloor,\quad
 m_j=\lceil K/T_j\rceil,\quad
 H=\min\{h\ge1:2^h\ge L_K^2\}.
$$
Here $L_K=\lceil\log_2(2K)\rceil$. Use the existing bounded-population rule below an absolute cutoff. The first genuine dense level is the least $j\le H$ with $e>501A_j$. Use the genuine terminal level $H+1$ if none qualifies. An enclosed child uses the next level. Changing the direct bound from 500 to 501 supplies harmless slack.

Run the two disjoint physical trials of the paired verification from the same saved entrance, without testing the first one for early acceptance. Each dense trial runs one child. If it continues after deleting fewer than $K$ edges, run a second child on the resulting tail. Otherwise stop that trial. The second result always stops the trial. Continue to honor the original setup failures, null rows, graph divisions, completions and audit replacements. Keep the existing terminal model.

A payment names its full verified deletion set. A continuing child communicates its remaining graph, matching, paid table and tail. Its caller can identify the exact missing incidences by subtracting that graph from its saved graph. The ancestor verifies this entire set together in its incoming valuations. A successful lift removes this set simultaneously. A replacement removes only the verified local set. No batch order or interior graph is a message. Neither speculative results nor graph pruning without witnesses remove actual rivals.

### Why either trial can win

In the published paper, app6.tex 722–1025 tests the pair and constructs the return, whereas 1028–1092 tests an ordinary result in advance for scheduling purposes. The paired test compares stopped layouts with different possible lengths. Its comparisons require each trial's account, matching, physical grants and recorded marks. The winning layout comes from the discrepancy attainer or from an allowed fixed choice, with the other hosts available intact. The reserve, transfer, measured settlement, signed exchange, private-price and ordinary payment tests never use the failure of the early test as a numerical hypothesis. The saved full table needed for direct calibration in app2.tex 223 is still obtained by grant and private-quota recovery in app6.tex 1118–1122. No payment is tested twice to predict an alternative's result.

A queried cut does not consume cake. Keep the chosen physical pieces from each layout using the existing endpoint convention, including legal replies on plateaus. Each new calculation uses only the values and endpoints actually obtained. Neither matching tie choices nor cut replies have to reproduce an earlier preliminary payment. If either trial fails a setup test already giving a division on the untouched entrance, use it immediately. Otherwise the two trials use the separate pieces of the paired interface. A failed paired payment still restores its prescribed account. The cost proof pays for both trials whatever the oracle replies.

In particular, an ordinary continuing lift has either at least $K$ verified deletions, or it contains two consecutive continuing child results. A continuation after a single child with fewer deletions can only be a separately paid local replacement. No such child is classified as an ordinary lift. This conclusion relies on the working revision's whole-class mergers in lieu of the historical live component interruptions.

### Density and stale readers

For any live ancestor and descendant launch, all edges already lost along the current branch were lost by earlier first children of slots that proceeded to their second child. Each such child removed fewer than $K$ edges. At most $H$ slots are active ancestors, so the difference is at most $HK$. The entrance is restored before starting a competing trial. A large first result can end the current trial, with no descendant launched after that result in that trial.

Here $H=O(\log\log K)$, $T_H$ is a fixed power of $\log(2K)$ up to constants and $HK=o(A_H)$. Thus every enclosed dense launch from a genuine entrance $s$ has more than $500A_s\ge500A_j$ edges. The same difference bounds old incidence readings at labels public to a predecessor. In particular the total incidence bound $O(A_{j-1})$ on those labels grows by at most $HK$ in any earlier audience, still $O(A_{j-1})$. Each private label remains inside a common modeled class until pooled, by the whole-class merger rule and deletion-only graphs. A preceding private label retains a reader because a continuing graph has a matching. No cap on a newly verified payment is required.

### Paying for every attempt

Keep the other reading conventions of app4.tex 88–158 and app6.tex 1137–1222. The preceding argument replaces the bound for stale incidences. The degree ratio is fixed, the logarithm of the common refinement size is $O(H(1+\log T_H))$, and at most $1+4+\cdots+4^H$ nodes can be attempted per genuine invocation. Both the refinement and the attempt count are $K^{o(1)}$. The §2 price representation requires at most $K^{3/2+o(1)}$ marks. The separate endpoint, scalar, signed-list and precision overheads $K^{1+o(1)}$ fit the smallest allowance. As before, the local bill including its share of enclosing readings is at most $B(j)K^2/D^{j-1}$ for a fixed polynomial $B$. All precision choices use the same upper-height order and local tolerances.

Let $W_j=CK^2/8^{j-1}$. Choose $C$ so the local bill is at most $W_j/2$, possible because $D>8$. There are at most four attempted children, of total bill at most $4W_{j+1}=W_j/2$ by downward induction. Thus $W_j$ pays for the entire call, including every discarded trial and descendant. Physical compilation of real divisions remains separately charged.

### The event guarantees and their cost

The following local guarantees suffice. They state exactly where the candidate depends on the working revision.

* Every new continuing dense payment at level $j$ closes $\Omega(d_j)$ distinct direct or preceding-public edges, closes at least $k$ arbitrary edges, strictly lowers the individual heavy-graph rank at that level, or retains a fraction at most $K^{-c}$ of the spanning certificates for a fixed $c>0$.
* At a preceding dense snapshot, a public label is either light or belongs to a suppressed heavy component. Each reader in a suppressed component has at most $C_0 d$ incident heavy labels at that cutoff, for a fixed $C_0$, since one reader of high heavy degree would have selected the component. This is the revised selection rule. The original average-density test alone is insufficient.
* At terminal depth a genuine continuing comparison placement closes $\Omega(\min(m_H,e/K))$ edges, and an enclosed comparison placement closes $\Omega(m_H)$ preceding-public edges or more. For this latter guarantee use a common private mate. At the first heavy predecessor there are private labels. A surviving such label still has a reader by the matching, and its remaining readers use one common measure. A front with both threshold bits is preceding-public. Splitting blocks at these fronts either separates the graph or closes one distinct public incidence per processed pair in aggregate. Terminal exchanges shrink the certificate count by a constant factor. Payments of $k$ edges are allowed here too.
* A certificate specifies a perfect matching and a connected spanning matching-covered subgraph containing it with at most $2(k-1)$ extra edges. The matching-covered certificate count $C(G)$ obeys $1\le C(G)\le\exp(O(K\log(2K)))$. Deletions do not increase it, and at a real division each continuing matching-covered descendant has count at most the last matching-covered parent's count. These are the existing certificate guarantees. We use this monotonicity only between matching-covered graph states.

Write $R_j(G)$ for the rank of the graph of individual incidences at heavy labels, retaining departed vertices as isolates. It is nonincreasing under edge and population loss and at most $2K$. Write $h_b(i)$ for the number of heavy labels adjacent to reader $i$ in $G$ at the fixed phase cutoff $d_b$. For each $1\le j\le H+1$, put
$$
 U_j(G)=\min(e,501A_{j-1})
 +\sum_\ell\min(\deg_G(\ell),d_{j-1})
 +\sum_i\min(h_{j-1}(i),C_0 d_{j-1}).
$$
Each term is nonincreasing. At a genuine level-$j$ launch, the first term sees all edges by the direct entry rule, including $j=1$. For a preceding-public deletion, if its label is now light at the preceding cutoff, the second term sees its loss. Otherwise it was heavy at the predecessor, and that component was suppressed. Its reader had small heavy degree there. This degree can only decrease, so the third term sees the edge loss. For a batch, split its deleted edges by the two alternatives at the start of the batch. Within each group their contributions add, also when some labels become light during the batch. Thus the drop in $U_j$ dominates the number of eligible deletions in a batch. This proves the required public-incidence bound directly from graph states, with no enrollment history.

Take $R_j$ to be the graphic rank, the number of vertices minus the number of connected components including isolates. With all logarithms in base two, set
$$
 l_j=2^{\lceil(j-1)/2\rceil},\qquad X_j=A_{j-1}2^{-l_j},
$$
$$
 V(G)=\frac{e}{K}+\frac{\log_2 C(G)}{L_K}
 +\sum_{j=1}^{H}2^{1-j}R_j(G)
 +\sum_{j=1}^{H+1}2^{1-j}K\log_2\left(1+\frac{U_j(G)}{X_j}\right).
$$

All terms are nonnegative and nonincreasing as the graph shrinks within a phase. At a genuine split compare the last matching-covered graph with the next matching-covered continuing descendant. For the certificate term, contract chosen descendant matchings and then contract their respective subgraphs. Connect the parts by one in-tree and one out-tree of the strongly connected quotient. This extends the tuple to a parent certificate, injecting the choices by restriction.

For all $j$, $U_j=O(\min(K d_{j-1},e))$. Each logarithm in the final sum is $O(1+l_j)$. As $\sum_j 2^{1-j}(1+l_j)$ converges, the whole potential is $O(K)$. Compare potential values by clearing the rational denominators of the coefficients, expressing a rational additive term as a multiple of $\log_2 2$, and comparing products of integer powers of positive rationals. This is finite exact arithmetic, possibly very expensive.

**One calculation for all batch sizes.** Every batch described above loses $\Omega(\min(d_{j-1},e/K))$ eligible edges. In a dense launch use the fixed degree ratio. In a genuine terminal launch use the maximum-degree bound. In an enclosed terminal launch use the common mate. At a dense launch $A_{j-1}=DA_j=O(e)$. At a terminal launch $X_{H+1}\le K/2\le e$ since $l_{H+1}\ge L_K$. Thus $X_j+U_j=O(\min(Kd_{j-1},e))$ in either case. For the entry and exit values $U,U'$,
$$
 K\log_2\frac{X_j+U}{X_j+U'}\ \ge\ K\,\frac{U-U'}{X_j+U}=\Omega(1).
$$
Other local outcomes also give the required drop of order $2^{1-j}$. A rank loss drops the rank term for its own level. A polynomial certificate decrease gives a constant drop, and a constant factor at terminal gives order $1/L_K\ge2^{-H}$. A payment of at least $k$ edges contributes at least $1/2$ from the first term.

**Induction on the return graph.** Fix a common sufficiently small absolute $a>0$. A continuing invocation at depth $j$ decreases $V$ by at least $a2^{1-j}$. The local results above include all replacements. A verified lift of at least $K$ missing edges pays directly. Every other ordinary lift passes two consecutive child outcomes. The two drops of at least $a2^{-j}$ telescope because the final graph after verification is exactly the second child's graph. Only this proof sees the intermediate graph. A division or completion does not launch another child on that trial.

For a genuine entry at level $s$ this pays $W_s\le (C/a)K^2\Delta V$, including all rejected work. The potential range gives $O(K^3)$ per phase. Real divisions and completions occur at most $O(K)$ times in the phase, each with $O(K^2)$ launch cost. Separately charge $O(K^2)$ per departing minority agent for compilation, and $O(k)$ per independently closed comparison. A minority agent leaves its phase at most once. Summing phase sizes cubed costs at most $4n^3/3$ by charging each agent squared sizes of its successively halving phases. Each named edge closes once. Hence the total remains $O(n^3)$, with no logarithmic factor.

### A path replaces the transfer-tree optimization

Order the labels by the existing common-refinement grant order and move the discrepancy-reserve host $d$ to the last position. This breaks at most one block into two runs. In a nonempty compensation test let $q$ be the reserve attainer. For $i=1,\ldots,k-1$ cut from the original payment grant of the label in position $i$ a prefix worth $i v_q(R)/k$ to $q$ and offer it to position $i+1$. Each target fits by the existing reserve cap. The prefixes come from distinct grants, and none depends on an earlier incoming transfer. Apply the same two-endpoint test as in app5.tex 977–997, which permits any rooted tree. A failed test retains the same two intact hosts, reserve and failed piece, and invokes the original refund or restoration test.

On success, in every tested reader's units a transfer differs from its target by at most $3\theta(c+v(R))$. A label has at most two incident path transfers. Its net cost is $v(R)/k$ within $6\theta(c+v(R))$, including the last label with outgoing withdrawal $R$. There is no error amplification with path length because all cuts use the original grants. Each label is read at at most two transfer edges per audience. Within each refinement block this sums to at most twice the contributing incidence counts. The $O(B_*+1)$ interblock transfers can have all-row readings as before. A backup destination may still be chosen of minimum degree at a genuine launch. At an enclosed launch use the preceding-private common destination. Its readers share the same incoming measure and its working grant is pooled before an earlier individual audience can see it. No optimization over deputies of several graphs is used for either purpose.

## 2. Shared prefixes for private prices

This replaces the four-cycle search, interpolation and radix corrections with one numerical optimization. It preserves the old-price loss guarantee for every installed table, including tables constructed after seeing both experimental layouts. It leaves the private-price payment on the small-tail branch in place.

### Construction

Use the shifted fixed scores $A_{i\ell}$ in the common normalized entrance units of an incoming class $H$ of $h$ agents. Let $M_i$ be the largest open score and set $x_{i\ell}=M_i-A_{i\ell}\ge0$. The specified matching has zero deficits after the existing shift. At most $h$ labels are private to $H$ by the entrance perfect matching. In particular the private incidence count is at most $h^2$.

Prepare both working pieces and retain their measured sizes. Work separately for each working piece $W$ of common incoming value $w=\mu(W)>0$. The existing entrance tests handle a nonpositive or badly sized piece first. For every private edge $e$ set
$$
 x'_e=\min(x_e,4w),\qquad d=2h+\min(k,h^2).
$$
Choose $t_0=0$, $0\le t_1,\ldots,t_d\le w$, and for each edge indices $a_e,b_e\in\{0,\ldots,d\}$ and $q_e\in\{0,1,2,3,4\}$. Minimize
$$
 b_{H,W}=\min\max_e (x'_e-y_e),\qquad
 y_e=q_e w+t_{a_e}-t_{b_e},\qquad 0\le y_e\le x'_e,
 \qquad y_e=4w\ \text{if }x_e\ge 4w.
$$
Use 0 for the maximum over an empty set. The minimum is attained. For fixed discrete choices it is a compact linear optimization, the discrete menu is finite, and 0 on ordinary edges together with four whole copies on clipped edges is feasible. Choose the first optimum by fixed order and lexicographic minimization of the bounded coordinates. No value queries enter this numerical search.

Use $b_H=\max_W b_{H,W}$ in the original cap, discrepancy demands and error budget. If it exceeds the entrance cap, the payment proof below already applies on the original account without launching a child. Here the two working pieces can be measured before this check. On the chosen working piece, the upper score uses deficit $y_e$ for $x_e<4w$ and retains the exact deficit for $x_e\ge4w$, clipping the latter only for physical conversion. This keeps the true-to-upper score error in $[0,b_H]$ everywhere. It preserves every original maximum and every zero-deficit matching edge. Keep the selected child's matching at verification, using that trial's own upper table. Neither test compares two different upper tables as if they agreed.

### Physical realization

Mark each distinct prefix value $t$ once on $W$ in $\mu$, using the existing endpoint convention for 0 and $w$. Reuse its mark wherever it occurs. The new representative valuation $\sigma$ reads the same prefix, denoted $P_t$. Post
$$
 q_e \sigma(W)+\sigma(P_{t_{a_e}})-\sigma(P_{t_{b_e}}).
$$
This signed list is physically exact in $\mu$. It is nonnegative in $\sigma$: if $q_e=0$, the condition $y_e\ge0$ gives $t_{a_e}\ge t_{b_e}$. If $q_e\ge1$, the subtracted prefix fits the whole slot. Equal prefix targets use the same recorded mark, and unequal targets are correctly ordered under every legal cut reply. For a formal zero with $q_e=1$ and $t_{a_e}-t_{b_e}=-w$, the convention for 0 and $w$ also gives actual zero. Equivalently one may choose the empty expression on all zero targets.

The absolute conversion error is bounded by the sum of at most six ordinary raw prefix errors. A failed raw check is the usual measured discrepancy on the original residue. The signed-list comparison sees only these prefixes and ordinary copies. No fractional coefficient or precision-dependent rounding is used. The number of prefix marks over all classes per slot is at most
$$
 \sum_H(2h+\min(k,h^2))\le 2k+k\sqrt{k},
$$
since $\min(k,h^2)\le h\sqrt{k}$. This fits every allowance of the fixed-pair scheduler. The ordering of precision choices is unchanged up to absolute constants.

### Why the error pays for itself

Suppose $b_H>0$. Take a working piece attaining its maximum and use the corresponding $w$ and $x'_e$. On every actual table allowed for a private payment,
$$
 A'_{i\ell}=(A_{i\ell}+r_i+c_\ell)/\lambda,\qquad\lambda>0.
$$
The common incoming valuation makes every entry increment at a private label a column increment. Let $u_i,p_\ell$ be any supporting row and column prices with slacks $s_{i\ell}=u_i-p_\ell-A'_{i\ell}\ge0$. Then
$$
 x_{i\ell}-\lambda s_{i\ell}
       =(M_i+r_i-\lambda u_i)-(-c_\ell-\lambda p_\ell)=z_i-z_\ell .
$$
If fewer than $k$ edges had $\lambda s_e\ge b_H$, keep those exceptional deficits exact. On every other edge with $x_e<4w$ prescribe $y_e=\max(0,z_i-z_\ell)$. Then $0\le y_e\le x_e$ and $x_e-y_e<b_H$. On every clipped edge prescribe $y_e=4w$.

These values have a feasible representation in the optimization. Take as anchors the residues modulo $w$ of all $z_i,z_\ell$, using at most $2h$ slots. If $0<z_i-z_\ell<4w$, then
$$
 z_i-z_\ell=(\lfloor z_i/w\rfloor-\lfloor z_\ell/w\rfloor)w
           +(z_i\bmod w)-(z_\ell\bmod w),
$$
where the parenthesized integer is between 0 and 4. An exceptional unclipped edge can use the single additional anchor $x_e\bmod w$ with the other endpoint 0 and ordinary whole copies. Clipped edges and zero targets need no further anchors. At most $\min(k,h^2)$ extra anchors suffice. The unbounded floors are existential in this proof and never computed by the protocol.

The prescribed maximum residual is strictly below $b_H=b_{H,W}$, contradicting optimality. At least $k$ edges therefore have actual supporting slack, and hence assignment loss, at least $b_H/\lambda$.  For $b_H=0$ there is no positive error to fund. All subsequent audit tests may use the original private-error inequalities unchanged.

## 3. One settlement for every significant return

Here $C$ is the new calibration cake and $c_i=v_i(C)$. Write $E$ for the returned piece, $r$ for its effective residual density after earlier refunds, $s_i=\int_E r\,dv_i$ and $R_i=v_i(R)$ for the value of the discrepancy reserve if present. The incoming errors $\widehat D_i$ include the applicable private-price and aligned-list discrepancies. The polynomial $P$ bounds the number and coefficients of terms charged against them. All normalized shortfall statements concern the best open rival minus the row's designated score, taking the positive part and dividing by the effective unspent value where positive.

A paid new deletion still needs the original supporting-price payment. A child whose residual piece has significant value has already obtained its own witnesses. Its caller need only dispose of its own calibration cake and bound the loss of the child's guard.

### Numerical front bonuses

Keep the front maxima, back minima, threshold selections, and fixed post prices of the fine neutral branch. Retain $p_\ell$ as the numerical bias associated with the orientation of front $\ell$. Do not promise a fractional fee on $C$ in an unspent account at any point. Use the value $p_\ell c_i$ in the posted comparison and in successful settlement only. In particular all raw and effective shares, intake densities, measured-division statistics and refunds use **all** of $C$. The two-removed-piece rule takes no physical fees and uses the full available union $C\sqcup R\sqcup Q$. There is no release operation.

Here are the distinct uses to check.

- The actual table without the bias worsens any individual shortfall by at most $pc_i$, where $p=\sum p_\ell\le kq/4$. Before a new refund the unspent effective value is at least $c_i$. After a two-piece refund it is at least $\theta c_i/2$. Thus the added aggregate relative error is at most $2kp/\theta$, inside the existing allowance $4kp/\theta$ for release. Any new one-interval refund in the opposite-layout design must either be in the nonneutral branch where $p=0$ or satisfy the same lower bound on the surviving calibration value. No term is added in a row null on the unspent account. The minimum-share host argument continues to work using the enlarged available union in the refund lemma, with minimizers recomputed for those actual shares. When the refund share screen passes, the estimate $D_i^*\le2d_*s_i/\Delta$ now uses $D_i^*=c_i+R_i+v_i(Q)$. This is at least as strong as the bound needed on $c_i$.
- Use these raw accounts for every new statistic and every payment failure. A nonconstant statistic is already on the final density, with no later release or recentring step. Measured settlement failure uses exactly this raw account. On a successful significant lift the bias is realized by the tested grants, so the $pc_i$ term is **absent** from the fine $E_i$-relative estimate. Retain the virtual table through this estimate. This distinction is necessary because the significant threshold can be smaller than $p$.
- In a small-tail signed exchange and at any other bare-table payment, use the existing estimate already including the cost $pc_i$ of forgetting a bias. In the neutral calibrated branch, normalize by $c_i$. Comparing the indicated matching with any other matching, the sum of the fixed numerical column biases is the same. Thus the marked assignment loss proven in the virtual table also holds in the true table. The total support estimate uses the $pc_i$ shortfall bound exactly as in the source. The old-price and calibrated-error tests are otherwise unchanged.

A generic density-change lemma is still needed elsewhere for genuine refunds. No deletion of that lemma is claimed. The removed steps are the special release of promises, its case, and its separate argument.

### Common grant test

At a significant held piece $E$, restore the layout before discrepancy reserve withdrawals or compensating transfers. Undo provisional host moves and removed-piece refunds from that failed test, if any. Keep old refunds only on $E$. The new calibration piece $C$ can be the direct two-component piece $U$ when that rule is used. All values below are in the caller's incoming valuations. Keep every entrance rival in the test.

Use the measured-child settlement of app3.tex at **all** significant exits. Cut $C$ into consecutive grants $L_\ell$ of reference fractions $\alpha_\ell=p_\ell+(1-p)/k$, where $p_\ell$ are the front biases already chosen for the physical orientations, $p=\sum_\ell p_\ell$, and missing biases are zero. Test
$$
|v_i(L_\ell)-\alpha_\ell c_i|\le \delta(E_i+c_i),
\qquad E_i=v_i(E),\quad c_i=v_i(C)
$$
on every open entrance incidence. Use a positive reference on $C$ when one exists and otherwise assign $C$ arbitrarily. On failure take the affordable unspent account on $E\sqcup C$ and use the statistic $(1+\mathbf 1_{L_\ell}-\alpha_\ell\mathbf 1_C)/2$. Its range before the ordinary density conversion is at least $\delta/2$, since the reference reader gets exactly the specified fraction. On success keep the child’s physical $E$, prior refund rates and matching. Retain the final graph for a graph or continuing proposal, or its inherited statistic for a measured proposal. No second assignment-loss payment or new tail is needed.

Keep the matching selected in the modeled table. Section 2 bounds the loss on each unclipped entry. Charging the assigned entry's error to the existing discrepancy suffices since overestimating a rival is conservative. This pointwise transfer also applies to the true nomination check in §4. Do not use old-price approximations from a different trial.

### Invariants and precision

Keep the manuscript's individual entrance tolerance $\tau_0=N^{-T}$ for all depths, with $N=1000k$, and its aggregate unspent tolerance $a_j=8^{-j}N^{-A}$ for divisions. Use the stricter aggregate tolerance
$$
b_j=8^{-j}\tau_0
$$
for *continuations*. This is just tighter calibration of the existing aggregate budget on an output already required to meet both the entrance and unspent conditions. It is not imposed at a raw entrance. No division at a raw entrance is asked to improve its input error for free. Continuing outputs of ordinary fresh positive-tail payments (including payments originating at the terminal stage) use per-row next tolerance at most $b_j/k$. Their existing guard of thirty suffices. No new precision condition is required of terminal completions. Require an output guard at depth $j$ of
$$
G_j=4+j/(H+1)
$$
times the held value for witnessed deletions in continuing and graph returns.

These choices can precede all the stock and audit thresholds. Here is one explicit refinement of the order in app3.tex, with $\ll$ indicating a sufficiently large fixed extra inverse power of $N$.

1. Fix $A,T$ and the ordinary input conditions as there. Above an absolute cutoff $8^{H+1}\le N$, so $b=\tau_0/N$ is a common lower bound for the $b_j$ and for $a_j$. Fix a polynomial $P$ covering all list constants, increasing its exponent for a fixed polynomial number of terms if needed. The logarithm of every final inverse-power accuracy contributes only a constant multiple of $\log N$ and hence is absorbed by a fixed extra polynomial factor above the cutoff.
2. Set compensation precision $\theta\ll b/(k^5P)$, preserving all smaller bounds required in the previous design. Choose the ordinary bottom-stage output tolerances as above, then fix a global density floor $r_*$ below the bottom floor, $\theta/4$, and any other local floor of an adjoined component prescribed before the significance decisions. Section 4 gives a constant floor for the one-interval input. In particular the *continuation* proof below uses $r=1$ throughout and needs no new density bound.
3. Put $\epsilon=b/(10^4 k^3)$. Choose signed-list error $\nu\ll\epsilon r_*$, and small-bite parameter $d_*\ll\epsilon\theta r_* /(1+P)$. Keep the measured-child bounds of app3.tex as well. Fix comparable and preliminary significance levels as there, lowering them if needed. For each branch with a fixed significance level $e_*$ take $1/K_{\rm tax}\ll \epsilon e_* r_* /(1+P)$. For comparable and fixed branches first choose $q$ small enough for the existing trigger inequalities and $k^2 q\ll b\theta$. For neutral fine stock choose $e_{*,N}$ after $q$ as in app3.tex, then $e_{\rm back}\ll\epsilon e_{*,N} r_*/k$. Follow the existing order for the remaining fine branches with their own $K_{\rm tax}$ and triggers, near-stock tolerance and entrance measurement threshold. The choice of $q$ never depends on a later neutral significance level. A virtual front bias may greatly exceed that level. It cancels on successful settlement rather than entering that error estimate.
4. Finally choose
$$
\delta\ll\min_{\rm branches}\{\epsilon e_*r_*,\,\epsilon r_*/(1+4d_*/\theta)\}
$$
and the original settlement precision bound, whichever is stricter. Fresh ordinary payments receive their own final reading accuracy as in the payment lemma with next tolerance $b_j/k$. None of these choices requests a bound on the gap of any inherited measurement. A failed settlement has a new physical gap at least $\delta/2$ before density conversion, and at least $\delta r_*/4$ on an account with density floor $r_*$. A failed fresh payment still has inverse-polynomial accuracy because the supported slack and the reciprocal logical run count are fixed inverse powers. Consequently every *new* gap has an absolute inverse-power lower bound before the division compiler's accuracies are set. The compiler can request that every true child reenter at $\tau_0$ as before.

The only dependency on $b_j$ in a successful lift is the already verified child's actual aggregate shortfall, plus the present independently chosen additive errors. Specifically, if $s_i=\int_Er\,dv_i$ and the successful-reserve significant test applies, then $E_i\ge e_*(E_i+c_i+R_i)$ and
$$
\frac{\nu E_i+P\widehat D_i+k e_{\rm back}c_i}{s_i}
\le\frac{\nu+P/(K_{\rm tax}e_*)+k e_{\rm back}/e_*}{r_*}.
$$
Only the neutral branch has the back error. If a failed transfer had small removed share, all temporary moves are undone. The old bound $D_i^*\le 2d_*s_i/\Delta$ with $\Delta\ge\theta/2$ controls both $R_i$ and $c_i$ (up to a factor two). The additive transfer, old-price and back errors are then bounded by $\nu/r_*+4d_*(P/K_{\rm tax}+2k e_{\rm back})/\theta$ in $s_i$ units. Any retained $O(e_0)c_i$ allowance on restoration also fits. These bounds are much smaller than $\epsilon$. Crossing zero-valued rows does not necessitate division by zero. Handle effective nulls before paying. In either significant branch every remaining positive row has $s_i>0$. A modeled null return would have a named incoming representative null on $E$, impossible in this branch after the null exits.

The actual orientation plus the virtual front bias gives the posted matched score and bounds every rival up to the recorded back error. Each successful grant has error at most $\delta(E_i+c_i)$ relative to that bias plus the common fraction. The extra common fraction cancels. In the first branch $(E_i+c_i)/s_i\le(1+1/e_*)/r_*$, and in the second it is at most $1/r_*+8d_*/\theta$. Our choice bounds the resulting additive error by $O(\epsilon)$ in each row. Keep the assignment by the pointwise guarantee of §2. The sum of actual relative shortfalls after settlement is at most $b_{j+1}+O(k\epsilon)<b_j$ for a continuation and at most $a_{j+1}+O(k\epsilon)<a_j$ for a division. In this inequality the inherited term is never multiplied by the size of its class. It is exactly the sum of the child's individual allowances. The new continuation thus meets the original next entrance tolerance. In a measured return $E,r$ and the two named incoming representative measures are unchanged, so the witnessed means survive exactly.

### Direct guard verification

For a continuing or graph proposal no old refunds remain on $E$. Consider an earlier deletion at the child level, with positive one-row lead at least $G_{j+1}\sigma_i(T)$ over the deleted rival on the then-held tail $T$. Subsequent grants to that rival lie in $T\setminus E$, because the later trial stages only spend an unallocated subset of the current tail. Therefore the same physical witness still has lead at least
$$
G_{j+1}\sigma_i(T)-\sigma_i(T\setminus E)\ge G_{j+1}\sigma_i(E).
$$
If the witness was itself individually retired, follow the time-increasing chain. The additional comparisons have nonnegative lead. A graph exit retains every unwitnessed cross-component incidence among its rivals. The final matching on these surviving rivals loses at most $a_{j+1}\sigma_i(E)$. Thus the signed-list test can use $G_{j+1}-a_{j+1}$ in place of sixteen, within its coefficient bound of twenty.

Private pooling is done after computing this combined modeled inequality and before incoming verification. For every entrance edge to a pooled label, its reader uses the common representative measure of that entrance class. Each label's aggregate addition in that measure is preserved exactly by recutting its quota, including for entrance edges provisionally deleted later. Old holdings are excluded, $E$ is untouched, and no reader outside the class has an entrance incidence to that private label. Zero quotas and a final reference-null remainder preserve those equalities. No intermediate physical containment claim is made after this recut. Only the final modeled table and $E$ are used, and the incoming test is run on the actual recut layout. Earlier permanent guards outside the entrance graph are unaffected because all pooled grants lie inside the residue those guards already cover.

At a continuing or graph lift $s_i=E_i$. The combined loss against an individually retired rival is bounded by $2a_{j+1}+O(k\epsilon)$ in $E_i$ units, less than $1/(H+1)$ above the bounded cutoff. In particular, $G_{j+1}-2a_{j+1}-O(k\epsilon)\ge G_j$. The resulting matching survives the entire deletion and is a simultaneous witness for every removed entrance edge. No edge-order reconstruction is needed. When a second child returns a measured proposal instead, all its grants and possible refunds lie inside the first child's tail. Each previously retired rival can receive at most that tail, so the final unspent comparison on the full entrance remains affordable. An inherited completion has empty $E$ and cannot reach the positive significant case.

Successful settlement leaves $E$ and its statistic exactly as received. The old two named representatives remain among the incoming readers and retain their normalized means. If an enclosing audit also settles successfully, there is no multiplicative loss to that gap. A failing enclosing audit gives a fresh gap. The extra grant pass uses the same ordered audiences as the existing measured settlement. Only the endpoints of a selected failed grant need promotion to all rows.

## 4. Two common tests replace special procedures

### Signed comparisons using existing moment rounding

**Two-row rounding for signed transfer.** In the notation of the signed-list comparison, assume
$$
\mu(L)-\mu(R)+\int_E (g-a)\,d\mu\ge0,
\qquad |g|\le1,\quad |a|\le20 .
$$
For $0<\xi\le1/2$ apply the existing two-color moment primitive on $E$ with target rate $(g-a+21+\xi/2)/43$ on color one, its complement on color two, and two mass moments on color one in $\mu,v$, normalized by their own totals on $E$ when positive. The target is in $[0,1]$. Use error $\xi/172$ and denote the first assigned piece by $Y$. For each measure $\omega$,
$$
 \frac{\xi}{4}\omega(E)
 \le 43\omega(Y)-21\omega(E)-\int_E(g-a)\,d\omega
 \le\frac{3\xi}{4}\omega(E).
$$
This holds trivially for a zero-total row. Append 43 copies of $Y$ to the favorable list and 21 copies of $E$ to the adverse list. The favorable modeled comparison persists. The true comparison is overstated by at most $\xi v(E)$, so the unchanged list-alignment lemma supplies the required witness. Retain the explicit reference-null test against the empty interval when called for. The rounding instance has two readers, two moments and constant private block length, hence $O(\log(1/\xi))$ new endpoints. Use ordinary coarse intervals given by the old rates. There are $O(c_E+\log(1/\xi))$ final runs when $c_E$ counts the old ordered runs. Old seams retain their readings. No intermediate switching or bisection endpoint need be public to all agents. As before, only the selected witness is promoted. If a common private reader supplies many individual agent rows, the signed-list operation still runs only on the worst comparison per type for that reader. This removes dyadic low-window computation from signed comparisons, and the interval test below avoids the old high/low comparator for angles.

### One refund rule

The inputs are a saved layout with old held piece $E$ and effective values $s_i$, free calibration piece $C$, and at most two disjoint removable intervals $X,Y$ in separate intact eligible hosts of this layout. An absent interval is empty and needs no host. Use
$$
D_i=c_i+v_i(X)+v_i(Y),\quad x_i=v_i(X)/D_i,\quad y_i=v_i(Y)/D_i
$$
on rows with $D_i>0$. Let $\gamma$ be the larger coordinate range and $\Delta=1-\min x-\min y$. Use the case only when $\gamma>0$. Transfer each host to the matched label of a minimizer of its coordinate using the usual whole-host swap. Distinct positions at the same label work if necessary. Remove the indicated pieces and give the two labels their minimum fractions on $C\sqcup X\sqcup Y$. The holder of each position recovers exactly its removed value, every rival receives at most the value lost there, and the whole-host moves have the ordinary near-stock cost. Zero-$D_i$ rows see no removed-piece changes. Since $x_i+y_i\le1$, $\Delta\ge\gamma$.

Use the same share screen on all refunded layouts. Set $U_i=s_i+\Delta D_i$ and $z_i=\Delta D_i/U_i$ after handling true null rows. Test the normalized means $z,zx,zy$ of the new region and its two removed intervals. Use zero products when $D_i=0$. A range of at least a fixed threshold $\kappa$ returns its indicator as a measured outcome. Choose $\kappa$ below $d_* \gamma_{\min}/4$ where $\gamma_{\min}$ is the smallest guaranteed coordinate range of these two input types. Choose this final screen tolerance after both ranges are known, independently of the earlier trigger thresholds. These indicators can be included in the existing share screens. The successful compensation screen on $E,C,R$ retains its density conversion and may use the smaller tolerance too.

Here is why a pass always warrants restoration. If some $z_i\ge d_*$ and the first range is below $\kappa$, all $z_i\ge 3d_*/4$. The product belonging to the coordinate of range $\gamma$ then has range at least $3d_*\gamma/4-\operatorname{osc}(z)\ge d_*\gamma/2$, which fails the screen. Thus a pass implies all $z_i<d_*$, so $D_i\le 2d_*s_i/\Delta$ for $d_*\le1/2$. Undo the transfers and restore the tested hosts. Settle the significant child as in §3. There is no independent decision based on the size of the failed bite. A completion with empty held piece cannot yield a positive passing account.

The needed error contract is that the undistributed physical shortfalls, above the child allowance and signed-list accuracy on $E$, are bounded by a sufficiently small fixed multiple of $D_i$, and that $\Delta$ is bounded below independently of the post-stock angle threshold.

- Failed compensation gives $X=R$ and $Y$ the failed bite, in the restored source layout. The attainer has $y-wx=0$ and the failing reader has $|y-wx|>\theta$ for $0<w\le1$. Thus $\gamma>\theta/2$ and $\Delta\ge\theta/2$. The old bound $\widehat D_i\le R_i/K_{\rm tax}$ and $c_i\le D_i$ give the input error contract.
- A recorded discrepancy on slot $W_a$ uses $X$ inside that slot, $Y=\varnothing$, in the opposite layout with its discrepancy reserve and transfers undone. Its starting condition is the calibrated bound **on both trials' comparison errors**, $\widehat D_i\le C_0t c_i$. Here $C_0$ absorbs the fixed constants of that branch. This follows from taking the maximum over the two trials before building the common reserve, then the untriggered attainer bound and share screen, exactly as in the calibrated-exit estimate. If the reserve is empty, these errors vanish. The opposite layout has a valid unspent comparison irrespective of whether its own orientations yielded nice nominations. In this branch there are no front fees. Hence the input error contract holds with $c_i\le D_i$, choosing $kP C_0t$ and the whole-host error much smaller than the available summed allowance. The significant restoration uses the same inequality and $c_i\le2d_*s_i/\Delta$. No bound on the opposite held piece is assumed before this refund test.

On a passed interval screen the opposite trial may be the accepted one. It satisfies the same one-large-child or two-complete-children condition as either original trial. Its short prefix cannot be counted as a full pair.

### How to supply the second input without a new density dependency

Write $r$ for the representative of the angle class, $c_r>0$, $\sigma=v_r$ on the working slot, and $v_i$ for the incoming witness with $c_i>0$. Only normalize when the relevant calibration rows are positive. It suffices to find one interval $X$ such that
$$
\frac{v_i(X)}{c_i}\ge a,\qquad \frac{\sigma(X)}{c_r}\le a/8,
\qquad 0<a\le1
$$
or the same inequalities with the two rows interchanged. Then $\min x\le a/8\le1/8$, $\Delta=1-\min x\ge7/8$, and $\gamma\ge a/(1+a)-a/8\ge3a/8$. These inequalities allow equality at the stated comparison thresholds. A gap of order $a$ does not enter the density floor.

At conversion, the two debit marks on $W_a$ delimit an interval of incoming value at least $e_{\rm in}c_i$. If its representative value is below $u c_r$ with $u\le e_{\rm in}/8$, the condition holds with $a=e_{\rm in}$. Nonunique legal marks of zero representative difference are harmless. Otherwise orient the matched cycles by enumeration in the representative table, giving the usual nominated edges when the held share is small. This uses $C$ itself as the scale and the small-held hypothesis in the representative row.

For a failed nomination, test the raw matched-minus-rival comparison in the realized angle layout prior to any optional rematch. A one-sided upper table with absolute entrywise error charged to $\widehat D_i$ suffices. Clip rivals conservatively. In the absence of front fees, the favorable and adverse interval lists $L,R$ for that raw comparison satisfy
$$
\sigma(L)-\sigma(R)\ge s c_r,\qquad
v_i(L)-v_i(R)\le h c_i+P\widehat D_i .
$$
Here $s$ is the existing lower bound on a nominated modeled advantage, for instance $u/(8k)$ after allowing for a sufficiently small held value. The test fails if the raw true advantage is below $h c_i$. In the calibrated branch the total raw excess over the posted maxima, plus charged old-price errors, is bounded by $O(k(e_*+P C_0t))$ in calibration units and can be taken much smaller than $h$. Here the same matching is kept, so these bounds suffice directly.

Run the ordinary list alignment on the worst such comparison per incoming measure, including this test in the diagnosed equal-reference differences **before** selecting the common reserve. Match segments of equal $\sigma$-value, leaving favorable surplus fragments. Reference-null adverse pieces can be paired with empties. Let $M\ge1$ be a common polynomial bound on the number of surplus fragments and the loss for all equal-reference pairs, including the factor for canceling overlaps. In particular the incoming sum of the favorable surplus fragments is at most $h c_i+(P+M)\widehat D_i$. Their representative sum is at least $s c_r$. Select one ordinary interval fragment of representative value at least $s c_r/M$. With
$$
a=s/M,\qquad h\le a/16,\qquad (P+M)C_0t\le a/16,
$$
its incoming value is at most $a c_i/8$ at a calibrated exit. This supplies precisely the reversed pair of inequalities above. A fragment may be selected before the reserve outcome is known, because the test giving the lower bound on its representative value already holds. The incoming upper bound is only needed if one reaches the calibrated exit. If the modeled held share is too large to nominate, calibration of that particular layout is impossible and no nomination is needed there. When raw held-share screening is used to decide whether to run the nomination test, perform it independently on each stopped trial and include every applicable result in the maximum.

Choose $M$ before the thresholds as for the signed-list bound. Choose $h$ after $u,s,M$ and before $e_{*,D}$, taking the latter sufficiently small for the nomination and class-sum errors. Choose the trigger $t$ after $K_{\rm tax}$ and $h$, then the near-stock movement tolerance and raw measurement threshold. All quantities are fixed inverse powers or fixed polynomial bounds. The opposite-layout width $\gamma$ can be much smaller than $\theta$. Only the *new measured gap* depends on $\gamma$, while the usable density in the new region is at least $7/8$. Settlement and earlier precision choices therefore do not use that new width. Existing guards, trial counts, candidate-layout counts and endpoint audiences suffice. One failed nomination per incoming valuation on each stopped layout and the usual one selected adverse interval read on all rows are enough. If a list that was already truncated at a clipped rival is used, its incoming comparison is a lower bound on the true advantage, which is exactly the direction needed for the failed-advantage upper estimate.

## 5. One exchange rule and a fixed pivot

This replaces the wide-range median-path argument and the single-head counting proof of the research baseline. The protocol can test all allowed tables in a fixed order, choose a splitting successor if available, and otherwise choose one maximizing the graph potential drop. This proof uses medians and one fixed pivot without making them algorithm inputs.

### Interface and tolerances

The $k$-by-$k$ entrance graph is connected and matching-covered, every edge lying in a perfect matching. Let $K/2<k\le K$ in the current phase, $d=\lfloor K/T\rfloor$ with $T$ at most a fixed power of $\log(2K)$, and $q_0=\lfloor d/1000\rfloor$. Increase the bounded-population cutoff so $q_0\ge1$ and all large-population inequalities below hold. A candidate table is evaluated by computing its optimal assignment value and the loss of every edge. Call its survivor graph the edges with loss less than the given threshold $\lambda$. Every retained edge has a full witnessing matching of loss below $\lambda$, whose edges all survive. Thus the survivor graph has a perfect matching and every edge extends within it. Every matching in it loses at most $k\lambda$ in the candidate table, by summing nonnegative supported slacks. A disconnected survivor graph is an allowed division once the corresponding physical payment succeeds. A failed physical payment uses the usual saved account and yields a measured division.

Use precisely the connected sparse certificates counted in §1. When a fixed certificate survives a family of candidates, intersect the survivor edge sets to get $I$. The graph $I$ is connected and matching-covered, and in fact every edge $i h$ of the original graph extends to a matching using only edges of $I$ elsewhere. Indeed, any nonempty proper set of rows in a connected matching-covered graph has more neighbors than rows. Equality would force every matching to use those labels only for these rows, so by eligibility of all edges that set would be a component. Apply the strict inequality first to the common certificate after deleting row $i$ and label $h$. Hall's condition holds on the remaining rows. Adjoining $i h$ gives the required matching. This also proves the assertion about $I$ and applies even if the inserted edge is absent from $I$.

Throughout let $R>0$ be a known inverse-polynomial lower bound on the signal needed in the particular application. In the signed case $R$ is the lower bound on the range at each wide label. In the movable case take $R=g_0$, the guaranteed maximum absolute signal. It suffices to choose
$$
 \gamma=R/(100k),\qquad
 \lambda,\ \eta_0,\ \rho \ \le\ R/(10^6(k+1)^4).
$$
Here $\eta_0$ is the base-test loss threshold and $\rho$ bounds the error of a whole matching in each idealized candidate. Keep the thresholds inverse polynomial. One may further shrink the base threshold and home-piece errors to meet the existing stricter requirements. The price-raising and grant tolerances are then set from the smaller loss threshold. The exchange signal and top-up witness are guaranteed by parameters chosen before these physical backup errors, so the change costs only a fixed power in precision. In particular the initial shortfall needed for affordability is independent of the final loss threshold.

### Shared calculation on three neighbors

Let $J$ be a set of labels in a connected matching-covered graph $I$. Consider an arbitrary row vector $z$ on their readers. Suppose that for every $j,l\in J$ the values
$$
 z_{M[j]}-z_{M[l]}
$$
have range at most $L$ over perfect matchings $M$ of $I$. Here $M[j]$ is the row receiving label $j$. If a row $x$ reads three or more labels of $J$, then **each such label has reader range at most $2kL$ in $I$**.

To see this, fix such a label $j$ and any other reader $p$ there. A connected matching-covered graph remains connected after deleting one label. In fact every remaining component has a neighbor of the deleted label and a matching using the corresponding edge, so its rows outnumber its labels by exactly one. The total excess is one. In $I-j$, follow a simple path from $p$ to $x$ and stop at the first label adjacent to $x$. Close the cycle using that adjacency and $x,j,p$. The cycle omits at least one other neighbor $l$ of $x$ in $J$. In the table with column $z$ at $j$, column $-z$ at $l$ and zeros elsewhere, every matching loses at most $L$. Each edge extends to such a matching, hence its supported slack is at most $L$. Alternating sums cancel row and column potentials, so the cycle sum has absolute value at most $kL$. This sum is $\pm(z_p-z_x)$ because $l$ is absent. Varying $p$ proves the bound.

In particular suppose the physical alternatives indexed by $j\in J$ satisfy
$$
 a_j(M)=F(M)+z_{M[j]}+c_j+e_j(M),\qquad |e_j(M)|\le \rho
$$
for a common function $F$ and constants $c_j$. If a certificate survives for a subset $S\subseteq J$, all matchings in its intersection graph $I$ have loss at most $k\lambda$ in each table. Subtraction of two tables proves the range hypothesis on $S$ with $L=2k\lambda+4\rho$. Write $\Delta=2kL$. The chosen precision implies $\Delta+k\eta_0+k\lambda+2\rho<\gamma/2$.

Assume each candidate deletes fewer than $q_0$ edges from the union of the designated heavy labels. Otherwise take the ordinary bulk outcome. The intersection is missing fewer than $q_0|S|$ such edges. More than half of $S$ lose at most $2q_0$ edges there. If $|S|>4k/(d-2q_0)$ then these labels have total surviving degree greater than $2k$, so some reader $x$ sees at least three of them. One obtains a label $j\in S$ with at most $2q_0$ missing original edges and surviving score range at most $\Delta$. We show this is impossible in both applications.

### Private signed exchanges with all heavy labels wide

Consider the selected group and its eligible heavy labels $J_0$, each private in the new model. We need $|J_0|=\Omega(d)$ and a score range at least $R$ at each. The baseline selection by a reader of high heavy degree supplies these labels. For an enclosed call a preceding-private label has identical scores in its incoming common measure, including the payment-residue normalization. Every wide label is therefore preceding-public. At a genuine call all are eligible for bulk charges.

The signed exchange at distinct private labels $j,h$ is available with both signs. Its matching weight, up to an additive placement constant, is
$$
 a(M)+y_{M[j]}-y_{M[h]}+e_{jh}(M),
 \qquad y=z\text{ or }-z,\quad |e_{jh}(M)|\le \rho .
$$
Form the base survivor graph $G_0$ of $a$ at threshold $\eta_0$. We may assume it is connected and has lost fewer than $q_0$ eligible heavy incidences. All its matchings have base weight at least $W(a)-k\eta_0$. Call a heavy label clean if it has lost no edge at all. At least $|J_0|-q_0$ are clean, still $\Omega(d)$ with the source constants. Choose **any** clean pivot $h$ and a median $m_j$ of the original scores at every clean label $j$. With an even number of readers use the midpoint of the two middle scores.

A clean partner $j\ne h$ is bad if for every matching of $G_0$
$$
 \big|(z_{M[j]}-m_j)-(z_{M[h]}-m_h)\big|<\gamma.
$$
Thus on any two bad partners the difference of their holder scores has range at most $4\gamma$ over matchings of $G_0$. The shared calculation on $G_0$ shows that a row seeing three bad partners forces range at most $8k\gamma<R$ at each, impossible by cleanliness. There are at most $2k/d$ bad partners by degree counting. At least $\Omega(d)$ other partners admit a witness for the same sign $y$, since $k/d=o(d)$. Denote that set by $J$. Taking the correspondingly signed medians $\mu$, for every $j\in J$ there is a matching $P_j$ of $G_0$ with
$$
 y_{P_j[j]}-y_{P_j[h]}\ge \mu_j-\mu_h+\gamma .
$$
Each of these exchanges has the common form above with $F(M)=a(M)-y_{M[h]}$ and moving scores $y$.

Suppose the shared calculation produced a nearly flat surviving label $j\in S$ in $I$. At least half its original readers were at or below $\mu_j$, and it lost at most $2q_0<d/2$. Therefore every surviving reader there has score at most $\mu_j+\Delta$. At the fixed pivot $h$, the **individual** survivor graph $G_j$ has lost fewer than $q_0<d/2$ readers, and has a surviving edge $i h$ with $y_i\ge\mu_h$. Insert this edge into a matching $M$ with all other edges in $I$, by the Hall argument above. This argument does not need a surviving pivot median in the full intersection. The matching belongs to $G_j$ and receives at most
$$
 W(a)+\mu_j+\Delta-\mu_h+\rho
$$
apart from the common constant. The witness $P_j$ receives at least
$$
 W(a)-k\eta_0+\mu_j-\mu_h+\gamma-\rho .
$$
The difference exceeds $k\lambda$, contradicting the loss bound for $M$. The witness need not survive payment and $I$ need not be contained in $G_0$.

### A single movable piece

The physical top-up routine supplies $\Omega(d)$ heavy heads $J$. For every head, at least $d/2$ original nonpendant readers have $|z_i|\le e_{\rm in}$ with $e_{\rm in}\le R/100$. Every pendant reader's heavy edge is protected by rank. The largest $|z_i|$ at any head is $g\ge R$, attained at a protected edge $p f$. The offered placements have the common form with $F(M)=a(M)$ given by the physical baseline with the designated movable position valued as its near mate. No test or payment in this virtual baseline is assumed. The near backup errors give $\rho\le2\eta$ for each matching.

Assume no candidate divides or pays a bulk batch or removes a protected edge. The last exclusion follows whenever rank does not decrease because removing a vertex's only heavy edge strictly lowers graph rank. Thus every protected edge is present in every survivor graph. If the shared calculation produced $j\in S$ with small range in $I$, it still has a nonpendant reader there since $2q_0<d/2$. Every protected reader at $j$ then has absolute score at most $e_{\rm in}+\Delta$. All original nonpendant readers there satisfy the stronger bound $e_{\rm in}$. Hence **every original reader** of $j$ has absolute score at most $u=e_{\rm in}+\Delta<g/20$. In particular $j\ne f$.

Every matching $M$ of the individual survivor graph $G_j$ now has
$$
 a(M)\ge W(a)-k\lambda-2u-2\rho.
$$
Indeed, compare in the $j$-table with a base maximizer. The protected edge $p f$ has a matching in $G_j$. At least one nonpendant edge at $f$ also has a matching there, since fewer than $q_0$ heavy edges are lost. If $z_p=g$ use the former cheap matching in the $f$-table. It beats every matching with a nonpendant reader at $f$ by at least
$$
 g-e_{\rm in}-k\lambda-2u-4\rho>\lambda .
$$
This would pay at least $d/2$ edges. If $z_p=-g$, the cheap nonpendant matching beats every matching using $p f$ by the same amount, forcing rank loss. Both contradict the assumptions. This comparison is a proof in terms of an arbitrary surviving $j$. No search for a nearly constant head is required.

### Consequence and accounting

In each application a fixed certificate survives at most $4k/(d-2q_0)$ of the designated $\Omega(d)$ alternatives. Double counting over those alternatives gives one survivor fraction $O(k/d^2)=O(T^2/K)\le K^{-1/2}$ for sufficiently large phases. This is exactly the earlier strong-decrease charge. A splitting successor or a failed payment retains its own earlier treatment. The protocol may simply select the best allowed outcome by its potential drop, with deterministic ties. Only the selected physical payment is executed. The truth of the other alternatives uses recorded table values, known whole-host errors and assignment calculations.

A signed table with a nearly flat mate can still be justified by the original color-gap proof, and terminal exchanges by the full-population mate argument below. All signed choices, including these, lie in the same enumeration over the base and all distinct eligible pairs with both signs. The new proof has no path counting theorem and no median triples. It keeps the three-neighbor cycle argument, a common-certificate count, the upper-side pivot edge argument using strict Hall, and the one-sided protected extreme inference. All target-specific proof obligations are counted even though the physical selector can be uniform. In particular choosing a single pivot for the proof gives no license to restrict the executable selector to that pivot when a wide-range hypothesis may fail.

### Remaining signed cases under the identical selector

Use a positive lower bound $g$ on the overall signed range in the selected modeled group and set $R=g/(100k)$ in the signed estimates. Its raw scale is set by the existing trigger and share bounds. Use the same loss thresholds and error tolerance for every signed request, including both orders of each distinct pair. The base table is also an allowed request. The preceding argument applies if every relevant heavy label has score range at least $R$.

At dense depth assume some heavy label $h$ has range below $R$. Choose a widest consecutive gap between occupied values in the selected group. Its width is at least $g/k$. Color readers by sides of that gap. Every incoming class has a common score and hence a single color. The selected group was connected by heavy incidences and whole incoming classes. If the base test pays a rank loss in the individual heavy incidence graph or divides the population, the desired event exists. Otherwise each original component of this incidence graph remains connected, since deletions alone cannot coarsen its partition and any refinement would strictly lower rank. Departures are retained as isolates in this assertion. Therefore connectivity through the incoming classes persists. Some heavy label $j$ retains both colors. It differs from $h$. Since the two colors disagree in their incoming measures, $j$ is eligible for a direct or preceding-public charge. Sign the scores $y$ so that the smaller original color class at $j$ has higher score. Choose a base-surviving matching assigning $j$ to a reader of that color. Relative to that matching, any matching assigning $j$ to the other color loses at least
$$
 g/k-R-k\eta_0-2\rho>\lambda
$$
in the $j,h$ exchange. The mate term costs at most its original range $R$. This exposes at least half the original reader set at $j$.

At the terminal all labels are private to the single modeled group. If the base test does not divide or complete, choose a mixed label $j$ of its connected survivor graph for the same gap. Sign $y$ to favor the side at $j$ represented by fewer of the original certificates' marked matchings, breaking ties deterministically. Choose a matching of the base survivor graph with a favored holder at $j$ and take as $h$ the label it assigns to a global minimizer of $y$. That label differs from $j$. The same displayed bound holds with zero mate cost, because no matching can give $h$ a lower-scoring holder. Every certificate whose marked matching used the opposite color at $j$ is destroyed, at least half of them. This uses the availability of both signs at every label pair. It gives a common comparison inequality with the dense flat case, though the reason a good mate exists differs.

All these are proofs that some allowed request succeeds on the numerical table. No executable branch need ask which proof applies. It suffices to maximize the same graph potential decrease over the base and all private ordered pairs for a funded signed case, or over the eligible heads for a movable piece, after giving priority to a splitting survivor. No tie affects the guaranteed lower bound.

For the comparable case make the exponent $C_6$ in $t_C=N^{C_6}q$ large enough **before** choosing $q$ to put the whole-matching movement error $O(kq)$ below the bound on $\rho$ when $g$ is a constant multiple of $t_C$. For the fine case choose the stock diameter after the signal thresholds as in §3. The possible change in inverse-polynomial losses affects the terminal payment accuracy. No inherited gap is an input to that accuracy.

## 6. A posted-choice proof also covers comparable stock

Use the neutral-back construction already needed for fine stock. In comparable stock run the trials with their fixed orientations. At the calibrated exit the entire background table in the true residue units is known. Each selected pair's score $z_i=P_i-Q_i$ has a gap. Pick its midpoint $c$ at distance at least $\alpha$ from all scores, with both signs of $z_i-c$ represented. Use absolute neutrality $|z_i|\le b$ on every reader at the chosen back, with $b\le\alpha/(8m)$ for at most $m$ selected pairs. The reference has score zero. This tightening costs a polynomial factor in the alternative angle test, where lack of an absolute neutral back supplies a reader disagreeing with the reference by more than $b$. Choose threshold sites by the existing block-splitting rule. A mixed front and its back are distinct. At an enclosed level the common-measure destination has score zero.

**One common choice rule.** At the front post $\max(P_i,Q_i+c)$ and at the back post $\min(P_i,Q_i)$. Add these to the background and find an optimal matching on that single numerical table. Put the preferred arm of the actual holder at the front. Put the other at the back. Add $c$ numerically to the realized front column when $Q$ went to the front. This is only an accounting column in a complete matching. It can be negative here and it is never promised on physical cake.

For any matching the credited realized weight is at most its posted weight plus $mb$, with an additional loss of $\alpha$ for even one wrong front bit. The selected matching attains at least its posted weight since every one of its fronts attains its post and the backs cannot lose. The numerical column contributions are identical over all complete matchings. It follows that an edge with the wrong bit has actual loss at least $\alpha-mb$. This is the existing posted-front inequality at zero posted-table optimality error. In fine stock the same inequality allows the sum of posted shortfalls, which the calibrated gap test bounds below the available separation.

Consequently the block count still gives the same number of distinct losses or the same color division. Reorientation changes a row by at most $O(mq)$ in comparable stock, already allowed for supporting the actual payment. The preswap account stays available for a failed reading. The choice of a threshold and whether enough neutral mates exist remain charged. Joint maximization over orientations and matchings, with its separate toggle proof, disappears.

## 7. A common rounding routine for division

The argument uses the low-rank compiler of the reference manuscript, app5 §§C.1.5, C.2.1 and C.2.4, and the exceptional-label amendment in app3 §B.5. The pass takes all recorded rates in their ordinary order. It handles an arbitrary set of rate vectors whose total span is at most a constant times $k^{1/40}$. Nothing about prices, labels, menus or refunds enters the pass. In particular no individual label is singled out to round first.

### One moment primitive for every call

Use the manuscript's few-switch theorem, including its finite implementation for constant densities. An instance with $D$ scalar moments and a finite ordered list of recorded coarse intervals is first given surrogate densities that are constant on each coarse interval, with its exact recorded masses. The existing theorem provides an assignment preserving all surrogate moments, using only positive-rate colors on each interval and at most $2D$ changes inside intervals. Freeze intervals without an interior change. On an interval with changes restore each color's fraction of the surrogate length as a rate. All moments are preserved for true measures because the moment weights are constant and the recorded cell masses are exact. A cell with $q\ge1$ changes has at most $q+1\le2q$ active colors. Thus at most $2D$ cells and at most $4D$ cell-color incidences remain active.

In each private block bisect each remaining cell for $\ell$ levels using the weighted median of the active readers' half-value marks. Active readers are the union of rows constrained for a remaining color on that cell. At least half the parent weight values either chosen side at at most half the parent value in its own row, so each side has at most $3/4$ the parent aggregate active mass. Ties, zero rows and clipped plateau replies cause no change. A parent with no active mass needs no split. Run the same few-switch theorem with the parent cells as coarse intervals, the measured leaves supplying constant surrogate densities, and unchanged parent rates. Freeze runs of whole leaves between switch leaves. On each switch leaf keep the fractional surrogate lengths. Their moments again agree exactly with the target and the same $2D,4D$ bounds apply. Read all exposed run boundaries and switch-leaf endpoints publicly, as well as retaining the previous public parent endpoints. There is no additional public charge for adjacent internal leaves in a frozen run.

With at most $s$ constrained rows per color, at most $R$ distinct constrained rows and $a$ blocks, the bound is
$$
O\left(a(kD+sD2^\ell)\right)
$$
individual queries. Final arbitrary choices among still-allowed colors alter any normalized moment by at most $2DR(3/4)^{a\ell}$. This argument needs no polytope vertex, rank count of fractional coordinates, or repeated vertex computations. For direct rounding set $s\le k,\ell=1$ and choose $a$ for the desired accuracy. This gives the same $O(kD\log(2kD/\epsilon))$ estimate for small populations, market boundary cells, high-rank reserve and refund initialization, and all other direct uses. For the low-rank pass take $\ell=\max(1,\lfloor\log_2(k)/100\rfloor)$. At inverse polynomial accuracy, a constant number of blocks suffices and each costs $O(kD)$ when $R<k^{.95}$.

### Batches with one continuation color

Let $m=O(k)$ rates on a public partition sum to one. Let their span have dimension $d=O(k^{1/40})$. The previous $d=O(H+1)$ bound is more than enough, including refunds, effective-density terms and any two restart families. Indeed the number of terms in the one expression for each rate is immaterial once the joint rank bound holds. Use a fixed order and process successive batches of $b=\lceil k^{1/40}\rceil$ colors. The underlying multi-color moment primitive already allows arbitrary sets of colors.

At a step $J$ is the remaining list, $L$ its first batch, $K=J\setminus L$, and $F_B=\sum_{j\in B}f_j$. Define $h_j^B=f_j/F_B$ where positive and $1/|B|$ at a zero denominator. Give the batch colors rates $h_j^J$, and if $K\ne\varnothing$ include one continuation color with rate $p=\sum_{j\in K}h_j^J$. Then
$$
p h_j^K=h_j^J\qquad (j\in K)
$$
also when one or both denominators vanish. In each representative row impose one unweighted mass moment for each batch color. For the continuation color impose the moments weighted by a maximum-determinant basis of the functions $h_j^K$. At most $d+1$ functions are needed because the common denominator and its zero-set extension add at most one dimension. The usual determinant exchange gives coefficients of absolute value at most one. No continuation moments are needed for the final batch.

Require error at most $e_o=\eta/[2m(d+2)]$ per moment in ordinary rows and $e_f=\delta/[2m(d+2)]$ in designated rows, using the baseline accuracies. Run the moment primitive to $e_f/4$ in representative and designated rows. Test all public moments and refine the ordinary partition by an empty prefix gap on any failure, exactly as in C.2.1. Retry only that batch. A failure still concerns a single bounded step function tested in one row and its representative. Thus it yields the same prefix witness by summation by parts. Successful batch colors are frozen. For any remaining label the displayed identity bounds the change of its target by $(d+1)e_o$, or $(d+1)e_f$ in a designated row. Over at most $m$ steps the accumulated error plus the label's final mass error is within the original $\eta,\delta$ bounds.

For each representative count $R<k^{.95}$, the total constraint count per batch is $D=O(bR)$. Up to a final representative budget $R_*$, each attempt uses $O(k/b)$ successful batches, including menu cleanup if needed. The successive budget bounds sum to $O(R_*)$ by doubling. The ordinary classes persist, so there are $O(R_*)$ failed batches in total. If the first budget exceeds the number of active rows, use the actual attained maximum instead. The total is
$$
O\left(k b R_*(k/b+R_*)\right)=O(k^2R_*),
$$
because $bR_*=O(k^{.975})$. At the high-rank threshold take the maximum just before the final failing call. All exposed endpoints are still polynomially many and projection on the original piece uses the old recorded seams. Consequently all ordinary and designated prefix-gap and high-rank trigger proofs retain absolute inverse-polynomial exponents. Increasing the absolute exponent used for counting logical atoms, if necessary, occurs before selecting the accuracy exponent.

### Final reserve in a high-rank split

In the final round take the unallocated reserve and use two colors, one for each positive side. Use constant rates $1/2$ and impose one moment per positive row for the first color with accuracy $1/8$ in reserve units. Each side receives value at least $3/8$ for every positive reader. All closed comparisons were already protected against the entire reserve. Use the original terminal accuracy with sufficient constant slack, for example choose $\epsilon\le \rho\tau_{\rm next}/(40k)$ in the high-rank round. An old error of $3\epsilon$ divided by $(3/8)(\rho-\epsilon)$ is then below $\tau_{\rm next}$. The high-rank cutoff already allows $O(k^2\log k)$ work here. Leave frozen null readers under the existing rule. This replaces the last proportional allocation and pooling by side.

The small refund count, individual rate records, representative failure tests, the protected restart, the menu, approximate allocation on two child pieces and the rank-sensitive cost arguments all remain. The main comparison uses the established restart cleanup. Appendix A treats a separate proposal for it.

## 8. Bounded populations

Use the existing bounded-population genuine terminal invocation with m=k and bounded direct compilation also at populations of one and two. Preserve the priority of prescribed divisions, null handling and graphs lacking matching coverage. This observation requires the revision's terminal procedure with an opposite-sign mate on the cycle, including cycles through every label.

For one positive row the unique matching exists. Every full stock piece has the same value, and the median cutoff is empty by the convention for zero targets. The entrance credit and old matched deficit are zero. The sole representative equals the incoming reader. The terminal construction assigns the working piece to the only label, there are no discrepancies or fees, and its empty held set and empty calibration residue give the ordinary all-null completion. A statistic of positive range and a nonconstant pair never arise. No expression using a gap among two distinct rows is evaluated. Equal values on different physical intervals and arbitrary plateaus do not change these facts. The all-zero initial population still uses the original null rule.

For two positive rows a matching-covered entrance is necessarily the complete bipartite graph on two rows and two labels. Its nonconstant pair has reader-score range equal to the full range at both labels. For either of its designated angles the cycle through the angle is the four-edge cycle. The ordinary terminal path-pairing procedure supplies it directly. With two designated heads the two terminals are at the same remaining row, hence their connecting path has length zero. With only one designated head the other head is reachable at that same row. The two alternating differences on the cycle have opposite sign, so toggling the pair with its mate at the other label changes the alternating weight by twice the absolute row difference. The usual orientation and loss proof is unchanged. The two labels likewise provide both opposite positions in the funded terminal exchange. A path transfer consists of one transfer with weight one half. Two distinct intact hosts can still be moved to the two labels or occupy two positions at one label, since the stock supplies two backups per label and the ordinary refund rule uses distinct positions. No numerical tolerance requires a third agent. A paid deletion leaves no connected matching-covered graph with these two agents and two labels, so it leads to the existing component division. A measured or null division is compiled directly under the bounded-population rule. There is no separate action for a specific population size in this construction.

Apply this policy at every population entry and solver leaf, including the terminal step of the division tree. It supersedes the explicit singleton and two-person outputs in app3, app4, app5 and app6. Use one sufficiently large parameter bound for the bounded range and allow one active label in the terminal empty-calibration case. A separate market call with one positive buyer can run the unchanged market rule with the original parameter $k$, one unit of demand and the same depth bound. Zero participating buyers are covered by the retained null convention. The proof uses the general terminal rule even in cases where the old direct cut would have been cheaper.

## 9. Checks, uncertainty and adoption criteria

### Scope of the estimate

One use of a lemma anywhere still costs its entire item. For example, $P_{\rm head}$ still has to establish the protected-extreme conclusion in §5. The graph rank is still computed and its loss still requires a proof. Conditional on the parent interfaces, the terminal common mate, guarded payments, recorded endpoints, simultaneous verification, and the two signed options in every permitted placement give a single all-input argument. Changing any one of these hypotheses requires rechecking the affected rows.

Before adoption check the following against the revised manuscript.

1. Confirm that no earlier monitored split or one-child prefix can produce a short ordinary return. Verify the heavy-degree criterion for each suppressed row. Confirm the preceding-private destination survives on every enclosed launch.
2. Check the entire set of recorded edges after pooling against each actual incoming reader. In particular, verify the held-piece and opposite-slot host geometry, the two-slot discrepancy maximum, and the calibration inequalities used in §§3–4.
3. Check that all trial placement candidates enumerated in §5 use recorded values only and that the measured failures are on the stated affordable account. Confirm the whole-matching error constants with the chosen tolerances. Check every one- and two-person entry, including prescribed divisions.
4. Review the cost of all discarded work and direct compiler calls. The added moment test is private to a pair of measures. Publishing every exploratory endpoint globally could lose the cubic bound.

### Sensitivity to the definitions

The frozen interpretation gives **35**. For a more demanding reading, add one further unit for each of the following choices.

- Count path routing separately from the existing transfer operation.
- Charge formation of signed prefix expressions separately from the construction of the optimizing table.
- Split the size proof from the prefix realization proof.
- Count the moment buffer as a new proof in addition to the existing signed-list argument.
- Retain a separate handoff for the per-edge witness even when the terminal matching supplies the same witness for every deleted edge of a reader.

These five extra charges give **30**. An additional independent charge for the batch cost proof or the two-reader terminal case would take this below 30. The stress test is illustrative. The target is sensitive to classification and to any unrecorded use. The weights of items within a dimension need not be equal in human effort. The proposal can use considerably more offline computation, especially for price optimization and candidate enumeration. The result is about conceptual obligations and the worst-case query order.

### Finite regression checks

Run the following commands in the directory containing the supplied scorer, JSON proposal and tests.

~~~sh
python3 cubic_simplicity.py --test
python3 cubic_simplicity.py cubic-pass30.json
python3 cubic-pass30-checks.py
~~~

The checks exercise 140,943 dual-to-prefix arithmetic examples, 37,044 refund coordinate cases, 5,000 posted-choice examples, 786,432 three-agent predecessor and deletion chains, and all 6,785 connected matching-covered labeled four-by-four graphs. The latter include 108,560 Hall insertion checks and 1,572,168 three-neighbor bounds with ternary scores. These are local checks. They cannot prove a statement about arbitrary nonatomic valuations or omitted branches.

### Machine-readable inventory

The accompanying change file is tied to inventory fingerprint `582df3624e4eb8a6ba472590d5fd76df210418df569fadd021555e451dd800cb`. Its status is `conditional`. The checker excludes it from reviewed results. The ID lists below are exhaustive for this comparison. The JSON gives each item’s uses, replacements and rationale.

**Rules**

- Removed (20) `A.scales`, `A.quota`, `A.early`, `A.cap`, `A.replay`, `A.deputy`, `A.cycles`, `A.skeleton`, `A.grid`, `A.install`, `A.release`, `A.opposite`, `A.dyadic`, `A.median`, `A.simple`, `A.signs`, `A.joint`, `A.exceptional`, `A.proportional`, `A.short`.
- Added (5) `A.fixedratio`, `A.twocalls`, `A.expression`, `A.best`, `A.batch`.

**Branches**

- Removed (10) `B.early`, `B.cap`, `B.store`, `B.measured`, `B.fee`, `B.bite`, `B.range`, `B.pendant`, `B.two`, `B.single`.
- Added (1) `B.big`.

**Handoffs**

- Removed (4) `I.weight`, `I.memo`, `I.winner`, `I.list`.
- Added (2) `I.two`, `I.accuracy`.

**Arguments**

- Removed (19) `P.early`, `P.overshoot`, `P.reject`, `P.product`, `P.cap`, `P.lastPublic`, `P.size`, `P.grid`, `P.cycles`, `P.install`, `P.release`, `P.opposite`, `P.dyadic`, `P.median`, `P.path`, `P.half`, `P.count`, `P.joint`, `P.exceptional`.
- Added (10) `P.all`, `P.split`, `P.scale`, `P.realize`, `P.anchor`, `P.direct`, `P.fragment`, `P.sharedcount`, `P.bad`, `P.insert`.

The five recursive roles are unchanged. The checks also retain the partial-use records for `I.budget`, `I.stat`, `I.fees` and `P.cycle`. The scorer’s factor of 1.9 comes from 19 arguments removed for ten added. This is the tightest ratio across dimensions with additions. At that relative cost, the proof advantage alone vanishes.

## Appendix A. A possible extra saving at restart

This independent variant is outside the comparison. The advantage is that every prepared offer is used. The new quantile proof needs its own audit against the restart interface.

The unused menu can be cleared by the same supported assignment operation used for the offers. No additional physical rounding is necessary. The key choice is the center of the offers, which must leave a feasible number of high and low pieces in the unchosen set.

### Inputs

In §C.2.4 write $p$ for the number of positive agents, $C$ for the largest positive group, $s=k-|C|$, and $t$ for the designated readers in $C$. At an overrun the ordinary class count exceeds $8(s+1)$, hence $t>7s+8$. Use the same $Q,\Lambda,\gamma_0,\eta=\Lambda^{10}\gamma_0,\delta=\Lambda^5\eta$, and separating distance $d=\eta/P_0^{a_0+7}>\Lambda\eta$. Denote the normalized means by $Q_i$. Distinct designated readers differ by at least $d$. Put $g=\Lambda^3\eta$. The proof only needs $\Lambda\le1/100$, which follows by taking the existing absolute parameters large enough.

Choose $c$ to be a median of **all positive** $Q_i$. In the ordinary pass round the two existing families, each with $p$ pieces, at rates $\Lambda(1\pm(Q-c)/4)$. Their sum is still the constant $2p\Lambda$. Use the same first supported matching separately on each family, in the same scaled units as the manuscript. Specifically scale each positive row by $c_i=\gamma_0/v_i(W_{G(i)})$, normalizing the whole parent piece to one before this scaling. Then $|c_i-1|\le2\Lambda^{10}$. Prices in each family have minimum zero and range at most $4\eta$, by the common fractional target.

For each row let $w_i$ be her best net high value minus her best net low value before the common family shift. Let $z_i=\Lambda(Q_i-c)/2$. The net value of each family is between its zero-price piece's raw value and its largest raw value. Hence
$$
|w_i-c_i z_i|\le 4\eta,\qquad
|w_i-c_i z_i|\le4\delta\quad\text{for designated rows}.
$$

### A single choice of shift

Set
$$
H=\#\{i:z_i>20\eta\},\quad L=\#\{i:z_i<-20\eta\},\quad
q=\max\{H,L,\lfloor t/2\rfloor\}.
$$
All three counts are at most $p/2$. Sort $w_{(1)}\le\cdots\le w_{(p)}$ and use the interval
$$
J=[w_{(q)},w_{(p-q+1)}]\cap[-30\eta,30\eta].
$$
Shift all high-family prices upward by the midpoint of a widest interval in $J$ containing no $w_i$ in its interior. Each reader takes her assigned offer in the preferred family.

The width of $J$ is at least $2g$. If $q=H$, the $H$ strong high rows have $w_i>15\eta$, while the at least $p/2$ rows with $z_i\le0$ have $w_i\le4\eta$. Hence $J$ contains $[6\eta,8\eta]$. The negative counterpart holds if $q=L$. In the remaining case, $H,L<q=\lfloor t/2\rfloor$. In the ordered designated list of ideal differences take entries of ranks $q$ and $q+1$. Both are in $[-20\eta,20\eta]$, and their gap is at least $\Lambda d/2$. If $x$ is their midpoint, at least $q$ designated rows on each side have true net values outside $(x-g,x+g)$ on the respective sides. Indeed the ideal distance is at least $\Lambda d/4>\Lambda^2\eta/4$. The error at either boundary is at most $40\Lambda^{10}\eta+4\delta$, and for more extreme ideal values the same one-sided bounds follow from the positive scaling factors in $[1-2\Lambda^{10},1+2\Lambda^{10}]$. Thus $[x-g,x+g]\subseteq J$.

The selected shift gives a net cross-family advantage of at least $g/(p+1)$ in every positive row. If $m$ agents take high, both $m$ and $p-m$ are at least $q$. In $C$ both signs occur at least $\lfloor t/2\rfloor-s\ge t/4$ times, sufficient for the next division charge.

### Clearing all remaining offers

There are $p-m$ unchosen high pieces and $m$ unchosen low pieces. These numbers cover respectively all $H$ and all $L$ strong rows. For the proof, assign strong rows an unchosen piece of their sign, then complete the bijection arbitrarily. A strong row's shortfall in this auxiliary table is at most $4\eta$, since every own-sign piece beats every opposite-sign piece. A nonstrong row's shortfall is at most $2\cdot20\eta+4\eta$, by the bounds on scaling and the two physical rounding errors. Accordingly the price lemma gives a maximum-weight bijection of all remaining offers to all positive agents and subtractive support of range at most $44k\eta$. This is the second offer each agent receives. It requires no new value or cut query, because the offer endpoints are public. There is no requirement that it have the opposite sign to her first one.

Rematch each positive group's base labels with their base awards only, in the scaled table. The former designated matching of labels has shortfall at most $4\eta$, so the optimal matching loses at most $4k\eta$ against each row's best base label and has additive support of range at most $4k\eta$. Attach both offers of each agent to that agent's rematched label. Within each group take the base additive prices less both sets of offer prices, then translate the sum to minimum zero. The combined range is at most $(48k+34)\eta\le 100k\eta$, since the first offer prices have range at most $34\eta$ after the shift. All three separate supports hold simultaneously in the true physical values. The first offer adds at least $g/(p+1)$ on comparisons with any holder who selected the other first family. This remains true even if that holder chose a different original label during the base rematch.

Across positive groups, the two supported offer allocations are global. Their aggregate raw loss is therefore at most $(44k+34)\eta$ in scaled units against any outside holder. The original cross margin loses at most $2\eta$ for base rounding, $4k\eta$ for the base rematch and these offer-price ranges, with a conversion factor at most two back to original units. The total loss is less than $2\gamma_0$. Null labels receive no offers and null valuations see no change. Every original cross margin thus retains the required protection. Within each group, the physical shortfall in child units is at most $100k\Lambda^{10}$. The same prescribed plan now uses the combined prices on $W_C$. Its spare is at least $3/4$, and its cross-family gap in child units is at least
$$
g/((p+1)\gamma_0)=\Lambda^{13}/(p+1)>4\Lambda^{15}.
$$
All child bounds and the charge to a next division of minority $\Omega(t)$ follow with the original choice of absolute parameters.

### Scope of the deletion

The schedule creates exactly the same number of offers as before. The unchosen union is never recut, so a physical stage and its possible failures are gone, including for prescribed plans where the offer scale is larger than the reserve margin. The global offer assignments all use the preexisting supported matching primitive. The base rematching, the prescribed follow-on, the price shift and the designated accuracy remain necessary in this proof. Under the frozen scorecard A.cleanup includes both physical redistribution and a base rematch. A strict comparison must preserve the base-rematch use under A.support and price the new quantile and complementary-capacity argument. The structural gain is the lost physical pass. There is no justification for declaring the entire restart or every cleanup-related proof item deleted.

### Why a reserve alone does not reset the scale

An appealing replacement for the menu is to preserve a detected prefix statistic and a uniform reserve in a designated row, then use the same statistic to prescribe the next split. This need not amplify a small normalized discrepancy. On $[0,1]$, put $\mu=dx$ and $d\nu=(1+z h)dx$, where $0<z<1/2$ and $h$ is one on the left half and minus one on the right. The half-prefix discrepancy is $z/2$. On every positive common restriction or common nonnegative density the likelihood ratio of the two renormalized measures lies in $[(1-z)/(1+z),(1+z)/(1-z)]$. Every statistic in $[0,1]$ therefore has discrepancy at most $2z/(1-z)$. The example permits as many distinct designated rows as desired by interpolating the coefficient of $h$. A failed test can have discrepancy on the scale of the ordinary accuracy $\eta=\Lambda^{10}\gamma_0$, where $\gamma_0=\beta/P_0^3$ depends on the incoming margin. Restriction alone gives no uniform gain of order $1/\gamma_0$. Repeated budget overruns can then carry the previous margin into the next precision exponent. This refutes the proposed amplification argument, without ruling out other constructions using the previous physical holdings.

## Appendix B. What prevents removing the second layout

Here is a local obstruction to the specific strategy of retaining only the active assignment and looking exclusively outside it for the intact signed witness. It does not preclude a different one-trial protocol that repartitions the active assignment.

Use a terminal comparison graph containing two readers of one label, for instance a connected bipartite cycle on $k\ge3$ agents and labels. Take a zero fixed table and a uniform representative distinct from the two readers. Let all full stock pieces, all fixed base grants and all other reserved grants have their reference values. In the equal-stock case $C$ is empty. Suppose the terminal modeled slot $W$ of mass $F$ pays equal consecutive reference grants of mass $F/k$ to the labels. On $W$ perturb the two readers identically, increasing the density relative to reference by $\varepsilon>0$ on the final half of the common label's grant, and decreasing it by $\varepsilon/(k-1)$ on the final half of every other grant. The entire first half of the first grant stays uniform. All old deficits are zero and each ordinary cap debit of the pristine layout is at most $O(k\delta_{\rm raw})<F/(2k)$, so its conversion prefix is unchanged. Thus the representative slot still sees equal total postings at each label. Outside $W$ their densities equal the reference density. All full-stock and base values still agree. The perturbation can be arbitrarily small, in particular below every fixed absolute entrance-measurement tolerance on the finitely many cuts of this local trial.

The modeled outcome is a completion, so $E=\varnothing$. Both perturbed readers strictly prefer the same label in the true table. Rematching cannot give both a favorite. No equal-reference pair lying wholly outside $W$ has any signed discrepancy in these rows. The only working host containing the disagreement has already been physically divided among the labels. The ordinary whole-host exchange needs that host intact. Omitting the other layout while keeping these rules therefore leaves no ordinary acceptance, positive calibration payment or untouched source host in this local state. The manuscript's opposite slot supplies exactly this missing host. The example concerns the trial interface. It leaves reachability from a specific initialization open.

## Appendix C. A failed cost argument for a flatter protocol

Consider running ordinary stages directly in the true valuations and charging every stage at the current graph cost. Suppose one funded pair allows retention of either color at any mixed label of a cheap matching-covered graph. To keep the whole flat design cubic, a dense phase needs only O(K) costly single-pair calls. A proposed strategy starts with high-degree labels and grows their reach through inexpensive connectors. This note tests the combinatorial accounting behind that strategy.

### A precise obstruction

A position has K labels and K readers. Each label has a set of eligible readers. Every edge lies in a perfect matching and the graph is connected. At least a constant fraction of all possible edges remain. There is a designated heavy degree cutoff and the tiny cutoff is 2.

* Let H consist of the readers in the heavy-label component after closing through all **currently** tiny labels. There is just one such component in the example.
* The coloring is constant on H and on every tiny label. At a mixed label touching H, retain the color minimizing the total size of the H components represented among its readers. Thus the retained side has no H reader. With fixed connectors the removed weight cannot regenerate at that label.
* Additional monotone edge deletions may intervene. They represent other verified work, without modeling any valuation query. Their total number in this construction is O(K).

For this rule there are connected matching-covered histories requiring Ω(K²) steps **irrespective of which eligible label is selected**. A second adaptive history forces Ω(K log K) eligible steps even if every chosen label must lose exactly half its readers. In both histories every allowed choice of a label works for the adversary.

This obstructs only the proposed accounting lemma. A lower bound for cake cutting would require much more. It does not force an algorithm to make the indicated extra deletions or to prefer the unrepresented side. It does not assume that the signed exchange cannot retire additional edges.

### Construction

Take h = 2^m with m ≥ 2. Every index names a row and a label. Denote a label's reader set by N. Form a complete core C of 16h indices, with two distinct members a and b. Form h leaves U, and h/2 − 1 probe indices X. For each probe x create one intermediary y(x). For each w in W = U ∪ X create a return pair q(w), g(w). Finally create two indices p and z. All names are distinct. Thus K = 21h − 2. The cutoff 2h is a constant fraction of K.

For core labels put N(c) = C, except that N(a) also contains every g(w). For the remaining labels use the following sets, where u₀ is one fixed leaf.

| Label | Initial readers |
|---|---|
| p | p, a, b |
| z | z, p, q(u₀) |
| y(x) | y(x), a, b |
| x | x, y(x), p |
| g(w) | g(w), q(w), a |
| q(w) | q(w), w, p |
| u in U | all U, all X, z |

Activating x erases b at y(x) and p at x. These two changed labels now have degree two. No other change except a signed color restriction at a leaf is needed. Throughout, each leaf retains its assigned owner and z and has degree at least three. The balanced example may permute owners of unprocessed, identical leaf labels. Therefore the only heavy labels are the core labels, and the tiny labels are exactly the pairs y(x), x for activated x. The set H consists of C, all g(w), and all activated x and corresponding y(x).

To see matching coverage, number the leaf labels by their current owners and contract every diagonal matching edge. An incidence of reader i at label j gives an arc i → j. The core reaches p and then z, and z reaches all leaves. It reaches every y(x) and hence every x. It reaches each q(w) via p, and subsequently g(w). Conversely every w reaches q(w), then g(w), then a, and all other indices have a path to one of these or the core. Strong connectivity puts each nondiagonal edge on a directed cycle. Rotating the diagonal matching along that cycle extends the edge. These paths hold after every operation specified below.

### The forced history

Activate probes one at a time. Give bit 1 to z, all leaves and all inactive probes, and bit 0 to everyone else. The heavy and tiny components have bit 0. All other labels touching H except leaf labels are monochromatic. Every leaf not yet processed in this wave mixes because it still sees the newly activated probe. It sees no other bit-0 reader. The prescribed side is bit 1, so the restriction deletes just that probe, regardless of the selected leaf. The h leaves must all be processed before there is no eligible mixed label. Repeat with the next activation.

There are exactly h(h/2 − 1) restrictions with only h − 2 extra deletions. In particular, the weight of each leaf falls from the full size of H to zero in every wave and regenerates at the next activation.

### An exactly balanced history

Partition X into disjoint groups Xₗ of size 2^(ℓ−2), ℓ = 2, …, m. The sum of these sizes is h/2 − 1. Use waves from m down to 2. At wave ℓ activate Xₗ together.

Order the h leaf rows and divide them into consecutive blocks of s = 2^ℓ leaves. Initially in this wave each block has s interchangeable labels with reader set its entire block, the probes in groups 2 through ℓ and z. The degree is s + s/2. This is true at the first wave by construction.

Before each step give bit 1 to z and all inactive probes. In every block with any unprocessed labels, give bit 1 to its first half of leaf rows if fewer than s/2 labels from that block have been processed, and to its second half otherwise. Everyone else receives bit 0. Again H and the tiny labels are monochromatic. The eligible labels are exactly the pending leaf labels. Each sees all of Xₗ and is mixed. Whichever label is chosen, retaining the prescribed side leaves the selected half-block, z and groups 2 through ℓ−1, exactly 3s/4 readers.

Assign the selected label to an as yet unassigned owner of that half. Such an owner exists by the half-block switching rule. Permit an arbitrary matching of the still pending labels to the other unused owners in their block. Since all those pending labels have the same full block as leaf neighbors, these matching updates keep every previous assignment and the graph argument above applies. At the end of the wave each half has s/2 labels with exactly its required reader set. This proves the next wave's initial description and the degree lower bound of three at the final wave.

There are h(m−1) restrictions with the same h − 2 extra deletions. The complete 16h core guarantees Θ(K²) incidences throughout. Billing every step the prevailing number of edges gives Ω(K³ log K) even in this balanced history.

### Consequences

For static tiny labels the old contact-weight proof is unaffected. With dynamic tiny labels a single fresh path to the core can make all h leaf labels costly again. Neither counting activations nor counting individual losses of contact separately proves a cubic bound. A replacement needs to exploit some further property of the physical protocol, the freedom to retain a different color, the choice of a different eligible label, or a cheaper way to verify a whole wave. No retirements against the five baseline dimensions follow from this obstruction.

The finite checker check_pass30_global.py implements both histories and checks the diagonal matching, strong connectivity, the current heavy and tiny closures, the eligible labels and the losses after each move. The algebraic argument above covers arbitrary h.
