# Try the terminal procedure first

**Preferred version.** Keep the [graph load proposal](../loads/README.md), including its stock size, candidate score $S_j$, potential $\Phi_K$ and proof of the global sum. Change only the launch at a genuine nonterminal entrance. The rule below does not need the [partition potential](bypass.md) or a new graph test in the execution.

The result is conditional on the same [local lemmas](../../protocol/README.md#review-status) as the parent proposal. It removes all speculative recursion on the entrances described below. The proof still uses the fallback on other entrances.

## Rule

At a genuine large entrance with ordinary entry level $j\le H$, put $z=D^{j-1}$ for $D=1024$.

1. Save the entrance and run the [terminal procedure](../../protocol/trial.md#preparing-the-layouts) immediately. Keep $K,j,m,d_j,w_j$ at their **entrance** values for stock and scoring. Use a maximum-degree reference, one modeled measure on each slot, direct completion, both audits and ordinary terminal settlement. For signed exchanges use the first heavy label as pivot and allow every other label as partner.
2. Keep a finish or division. Keep a guarded continuation if
   $$
   S_j(G,G')\ \ge\ \frac{1}{4096z}.
   $$
3. Otherwise abandon this attempt, restore the saved entrance and run the original trial once. Do not apply this rule again inside it.

One can also check the score before paying a nonsplitting winner and skip payment if the score is too small. Restoring the original pieces neither changes the residue order nor requires publishing any abandoned endpoints. Genuine terminal entrances, bounded populations, nullity, division and all enclosed calls keep their original rules.

## Why even a discarded attempt is affordable

Write $e$ for the open edges, $k$ for the population and $K$ for the next power of two, including $k$ itself. At this level
$$
 500K^2/(Dz)< e\le 500K^2/z,\qquad
 m=\min(k,\lceil K/z\rceil,2\lceil\sqrt e\rceil).
$$
The upper estimate also holds at $j=1$. The [terminal reading count](../loads/README.md#genuine-terminal-cost) before simplifying its terms gives
$$
 Q_{\rm direct}=O(e+km+K^{3/2})=O(K^2/z)
$$
since $z$ is at most polylogarithmic. Choose the fixed cutoff large enough that $z^2\le K$ and $d_j\ge2000$ at all such levels. The estimate counts both placements and failed work. The terminal payment and packing arguments only require $1\le m\le k$. The direct solution uses no enclosing grants.

The [same potential decrease](../loads/README.md#why-the-paid-successor-suffices) dominates $S_j$ up to a constant, so an accepted continuation pays for this work. A fallback continuation pays $\Omega(w_j)$ with $w_j=2^{1-j}\ge1/z$. That pays for **both** attempts. At an exit the two costs still total $O(K^2)$ before physical division. Thus the original [sum over real populations](../loads/README.md#global-sum) gives $O(n^3)$ individual queries without another account. No losses from a discarded attempt enter the sum.

## When is the fallback impossible?

Above the fixed cutoff, each of the following is sufficient, with no assumption on the valuations or the previous holdings beyond the ordinary entrance contract.

- **Sparse graph.** $e\le K^2/L$ where $L=\lceil\log_2(2K)\rceil$.
- **Connected readers.** All readers are connected using edges at heavy labels (degree at least $d_j$) and edges that occur in **every** spanning connected matching-covered subgraph. The latter include both edges at any degree-two vertex. Unused labels may be isolated.

An edge is required in this sense exactly when deleting it alone breaks [matching coverage](../../manuscript/sections/app5.tex#L54-L61). A connected matching-covered graph stays so after adding edges on the same vertices. Take one perfect matching, contract it, and observe that the strongly connected digraph stays strongly connected. A degree-one vertex in a nonsingleton graph would force its matched pair to be its own component. This proves the assertion for degree two. In particular the [corner](corner.md) qualifies even after losing the anchor edge.

### Proof

Only continuations matter. If a candidate splits we already have a priority exit, possibly through failed payment. At a genuine covered entrance the incoming classes are singletons and all edges are public. Thus $p=e-e'$ in the [unchanged score](../loads/README.md#three-edits). With $R_j$ the graphic rank at heavy labels and $C$ the certificate count, this gives
$$
 S_j(G,G')=w_j\left(\frac{e-e'}{d_j}+R_j(G)-R_j(G')\right)
 +\frac1L\log_2\frac{C(G)}{C(G')}+\frac{e-e'}{\lceil\sqrt e\rceil}.
$$
Each of the following alone reaches the acceptance threshold.

- At least $\lfloor d_j/1000\rfloor$ losses, since this is at least $d_j/2000$ above the cutoff.
- One unit of heavy rank loss.
- A surviving fraction of certificates at most $K^{-1/2}$, since $\log_2 K/(2L)\ge1/4$.

Here we only need the score of one candidate. Maximizing preserves the lower bound.

**Placement.** Write $d=d_j$ and let $\Delta$ be the maximum reader degree. We have $\Delta\ge e/k>500d$ and $m\ge500d$ since $k>K/2$ and $2\sqrt e\ge K/z$. In the [terminal placement](../../manuscript/sections/app6.tex#L1006-L1023) a threshold placement uses at least $m/4$ neutral pairs and closes at least that many edges or splits. Otherwise there are at least $\min(\lceil m/2\rceil,\Delta)$ designated angles. With no public labels after substitution the [cycle packing proof](../../manuscript/sections/app6.tex#L204-L228) retains at least one ninth, and [orientation and settlement](../direct-support/settlement.md#proof-that-some-candidate-suffices) give distinct losses on at least half of these. Either count exceeds $d/1000$. A payment closing $k$ edges also suffices. There is no modeled tail to continue.

**Sparse signed exchange.** At a genuine terminal level the original rule already applies. Otherwise $e\le K^2/L$ gives $1/L>500/(Dz)$. The [two opposite orders](../compiler/progress.md#remaining-cases-and-composition) have disjoint surviving certificate sets for some partner of the pivot. At most half survive in one of them. Its score is at least $1/L$.

**Connected readers, signed exchange.** Suppose no candidate splits or pays the threshold. Take the actual signed scores and the [common comparison](../compiler/progress.md#common-comparison-for-both-signs), with range at least $g$ and $R=g/[1600(k+1)]$. There is a reader with at least $100d$ heavy neighbors, since light labels account for fewer than $kd$ edges. If every heavy label has range at least $R$, the [wide argument](../compiler/progress.md#all-eligible-labels-have-range-at-least-r) on just the heavy partners gives the required losses or certificate drop. It uses the common reader, with no connectivity hypothesis on the heavy graph.

Otherwise apply [inequality (2)](../compiler/progress.md#at-least-one-eligible-label-has-range-below-r) to the heavy pivot. Its proof only needs one narrow heavy label and fewer than $d/1000$ losses per order. The base successor preserves all heavy components by rank equality and contains every required edge by coverage. Therefore the **surviving** union still connects the readers.

Split the scores at a largest gap, of width at least $g/k$. Some label $f$ of that union has surviving readers on both sides. Inequality (2) puts all surviving pivot readers on one side. At $f$ choose a base matching through either color and the order favoring it. The same [signed comparison](../compiler/progress.md#at-least-one-eligible-label-has-range-below-r) excludes *every* incidence of the opposite color at $f$. The inequality uses the base loss of each opposing matching, so even an edge absent in the base cannot return on that side. This step needs a surviving matching through the favored color, with no degree assumption on $f$.

If $f$ is heavy, exclude its more numerous color, removing at least $d/2$ edges. Otherwise the union at $f$ consists solely of required edges. Excluding either color breaks matching coverage. Both conclusions contradict the hypothesis. This proves the claim.

**A slightly stronger criterion.** In the connected-reader test one may include any edge $a$ such that $G-a$ stays covered but $S_j(G,G-a)\ge 1/(4096z)$. Every covered successor omitting $a$ pays at least this much by monotonicity on the fixed population. Thus the base must retain it, and removing it at a light label would also suffice. Neither criterion needs to be computed.

## What can still trigger a retry?

The argument also localizes the obstruction when the reader test fails. A retry requires a funded signed exchange on a nonsparse graph. All candidates preserve matching coverage and heavy rank. At least one heavy label has narrow range, since otherwise the wide argument pays. Split the scores at a largest gap as above. In the base successor **each heavy component is on one side of that gap**. Every label joining the two sides there is light and has fewer than $2d_j/1000$ original readers. Indeed, favor the less frequent original color using a surviving witness. The opposite color disappears and even this order fails the threshold. Neither side can contain a required edge at such a label, since the other order can exclude it. Thus a retry needs a discrepancy carried across very small labels whose individual edges can be lost while preserving coverage.

## What this saves

On qualifying calls the direct step still uses a witness from one placement on the other (T1). It has no recursive call in a model (T2) and no second use of a provisional tail (T3). A [signal confined to a small block](satellite.md) still defeats the local proof. There $p=O(s)$, $d_2=\Theta(K)$, and the entire original score tends to zero at fixed $z=1024$. The unrestricted rule retains both recursive dependencies and adds a retry. It has no claimed whole-protocol saving.

The [partition version](bypass.md) can guarantee more calls in advance using an extra term. The [finite checks](check_bypass.py) test the graph implications of both arguments. They do not simulate the physical protocol.
