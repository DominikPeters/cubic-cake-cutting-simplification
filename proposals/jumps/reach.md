# A direct trial on graphs reached from dense components

[Jump schedule](README.md) · [Small-group obstruction](../flat/satellite.md) · [Checks](checks.md#reach-test)

**Result.** A genuine trial needs no speculative children if the graph test below succeeds. It succeeds on the entire [dense core with small groups](../flat/satellite.md#graph-and-signal), with arbitrary admissible holdings and valuations. On the old local obstruction every signed order lost only $O(s)$ comparisons in a block of $s$ readers. The new payment for one such order can be a constant even for $s=o(\log K)$. The result applies **at the tested entrance**. The test can fail after further deletions.

The idea is to charge the loss of access through a label. A label may have just one reader from a group of a thousand. Losing that one incidence can cut the label off from all thousand readers. We must show that the lost access was real, survives comparison with the other signed order and stays lost at future trials.

## The test

Use the same dyadic population band $K/2<k\le K$ and $L=\log_2(2K)$ as in the [schedule](README.md). Take the bounded solver below its cutoff. At a genuine positive, connected, matching-covered entrance with $e$ edges, use the terminal procedure directly for $e\le K^2/L$. Otherwise set
$$
 s=\lfloor\log_2(K^2/e)\rfloor,\qquad
 \alpha_s=2^{-s},\qquad d=\alpha_s K/1024,\qquad
 b_s=4\cdot 2^{\lceil s/2\rceil}.
$$
Thus $\alpha_s K^2/2<e\le\alpha_s K^2$. The threshold $d$ is integral and at least $K/(1024L)$ above the fixed cutoff. Any positive absolute integer can replace the factor four if used consistently in the count.

Start with the singleton partition $\pi_0$ of the readers. In round $h=1,\ldots,b_s$ use the following simultaneous updates.

1. At each label $f$ form $S_h(f)$, the union of the parts of $\pi_{h-1}$ containing a reader incident to $f$. Call $f$ active if $|S_h(f)|\ge d$.
2. Join the readers at each active label, taking the transitive closure together with $\pi_{h-1}$ to get $\pi_h$.

**Pass if all readers join.** Round one forms the usual heavy components. In later rounds any label touching a part of size at least $d$ is active. Thus a bounded number of steps from a heavy component can suffice even where no other label has high degree. This is a calculation on the entrance graph. Neither the partitions nor the unions prescribe new valuations.

On a pass run the [direct terminal procedure](../flat/bypass.md#what-actually-runs) with $m=\lceil e/k\rceil$. In the nonsparse signed family choose an originally heavy pivot of minimum score range and offer both orders against **every** other label, including light labels. At sparse entrances keep the terminal pivot. Use the augmented count below, still preferring division and paying only the winner. On a failed graph test use the [jump schedule](README.md) with that same augmented count. Recompute the test after every real continuation. No failed attempt or change to the physical division procedure is needed.

### A bounded-diameter corollary

Join two readers in an ordinary graph if they see any common open label. Let $D$ be its diameter. On a nonsparse entrance there is a heavy label, since $e>512Kd$. All of its readers join in round one. Each later round absorbs every neighbor of the part containing those readers. Thus **$D+1\le b_s$ suffices**. A more generous test uses the maximum distance to any one first-round part of size at least $d$, minimized over the choices of that part.

In particular, for any fixed $D_0$, using the prefactor $D_0+1$ in $b_s$ removes all speculative calls on an execution in which every genuine trial entrance has diameter at most $D_0$. The constant in the cubic bound can depend on $D_0$. The graph can have small degree and there can be many low-degree labels. A bound at the initial entrance alone is insufficient since deleting comparisons can increase distances.

## Count access without keeping a history

Compute the following terms for **every** integer $0\le s\le\lfloor\log_2 L\rfloor$ and every round through $b_s$, regardless of the actual density and whether a trial is direct. Continue the partition calculation through the last round even if all readers join earlier. At a fixed $K$ only the graph changes.

Under subgraph restriction each $\pi_h$ refines its previous counterpart, in the sense that every new part lies inside an old part. This follows by induction. The union at each label can only shrink, activation can only be lost and every new join was possible before. Activity is increasing in the round number for a fixed graph. Consequently $\pi_h$ is precisely connectivity on the readers using **all incidences of the labels active at round $h$**.

For each $s,h$ take the [marked count](../certificates/README.md#what-is-counted) with this choice of active edges in place of heavy ones. Keep the same forest $\mathcal F$, colors, and at most $3k-2$ unmarked completion edges $A$. Give each label $L$ slots sampling the readers of **$S_h(f)$**, except the readers of its own unmarked edges. Use $d$ blank choices per slot. There are no reader or common slots in this additional factor. With $a_f$ the degree of $f$ in $A$, this gives
$$
 V_{sh}(G)=\sum_{A,\mathcal F}(2K)^{3|\mathcal F|}
       \prod_f\left(1+\frac{|S_h(f)|-a_f}{d}\right)^L.
$$

Add the following to the [jump potential](accounting.md#what-to-count), also when scoring continuing candidates.
$$
 \frac1L\sum_s\alpha_s\sum_{h=1}^{b_s}\log_2 V_{sh}(G).
$$
Rational coefficients again give exact comparisons by clearing denominators and taking integer powers.

* **Size.** Each logarithm is $O(KL(1+s))$ by the same sparse encoding and $K/d=1024\cdot2^s$. The whole addition is $O(K)$ since $\sum_s 2^{-s}b_s(1+s)<\infty$.
* **Survival.** For fixed $A,\mathcal F$ every slot count is monotone. The [extension proof](../certificates/README.md#a-retained-forest-connects-the-old-heavy-edges) works unchanged. Moving an incidence from unmarked to marked preserves all available options. A graph retaining at least a $K^{-1/2}$ share of $V_{sh}$ has a forest connecting the endpoints of all originally active edges at round $h$. Therefore its partition at that round is unchanged.
* **Division.** In the [restriction injection](../certificates/README.md#through-divisions-without-coverage) no unmarked edges are added within the child, but extra unmarked edges may touch a child label from **outside**. Each such edge removes only a departed reader from that label's enlarged sample set. All child options still exist. Marks remain eligible by monotonicity, and each added label contributes a normalized factor of at least one. Thus the same restriction and padding argument applies.

## Why direct work is paid

The [terminal query estimate](../flat/direct-first.md#why-even-a-discarded-attempt-is-affordable) with this stock is $O(e+K^{3/2})$. On a nonsparse entrance it suffices to earn $\Omega(\alpha_s)$ on a continuation. A placement removes $\Omega(e/K)$ edges or splits. The [ordinary index-zero slots](accounting.md#how-much-does-a-local-payment-earn) pay $\Omega(1/K)$ per deletion. Private payments losing $k$ edges also suffice. At sparse entrances $O(e+K^{3/2})$ fits $O(K^2/L)$ and a terminal exchange earns at least $1/L$ at index zero since two orders have disjoint matching families.

It remains to handle a nonsparse signed exchange. Let $g$ bound the full score range from below, let $R_0=g/[1600(k+1)]$, and take the usual matching tolerance $\Lambda$ and installation error $\rho$. We may assume all the candidates continue.

**Wide pivot.** If every originally heavy label has range at least $R_0$, use the [wide argument](../compiler/progress.md#all-eligible-labels-have-range-at-least-r) on just those labels. There is a reader with at least $100d$ heavy neighbors since $e>512Kd$. The proof only needs that supply. Either a candidate loses at least $\lfloor d/1000\rfloor$ edges or some candidate retains a fraction $O(k/d^2)\le K^{-1/2}$ of the index-zero certificates. For the latter count use the same intersection and sum the entrance weights of all surviving marked subgraphs, as in [the weighted argument](../certificates/README.md#why-the-selected-graph-pays-for-the-trial). Either pays.

**Narrow pivot.** The original range at the pivot is below $R_0$. Split the scores at a largest gap, at least $g/k$. Take the **first** round $h$ in which some part contains both colors in the entrance graph $G$. Such a round exists by the test. Every part of $\pi_{h-1}(G)$ is monochromatic.

Let $G_0$ be the base successor. If $V_{sh}(G_0)<K^{-1/2}V_{sh}(G)$, the base earns $\Omega(\alpha_s)$ already. Otherwise $\pi_h(G_0)=\pi_h(G)$. The preceding partition of $G_0$ still consists of monochromatic parts by refinement. So some label $f$ active at this round in $G_0$ has **actual surviving readers** of both colors. It is distinct from the pivot. In $G$ it satisfies $|S_h(f)|\ge d$.

Choose the color containing at least half of the readers of $S_h(f)$ in **the entrance**. Favor the other color at $f$. A base-surviving matching through a reader of that other color beats every entrance matching using the targeted color there by at least
$$
 g/k-R_0-k\Lambda-2\rho>k\Lambda
$$
on the chosen sign table. This is the [two-position comparison](../flat/bypass.md#narrow-pivot). It excludes even targeted readers absent from $G_0$ who might have returned under the perturbation. Thus the paid candidate graph $G'$ for this order has no incidence of the targeted color at $f$.

The key point is that **whole earlier parts** of $G$ are monochromatic. Every part of $\pi_{h-1}(G')$ is contained in one of them. Hence even if other edges return relative to $G_0$,
$$
 |S_h^{G'}(f)|\le |S_h^G(f)|/2 .
$$
Writing $z=|S_h^G(f)|$, each surviving pair loses a factor at this label bounded above by
$$
 \left(\frac{d+z/2-a_f}{d+z-a_f}\right)^L
 \le (3/4)^L
$$
since $z\ge d$ and $a_f\le z/2$. All other factors are nonincreasing. Summing over the surviving pairs gives $V_{sh}(G')\le(3/4)^L V_{sh}(G)$. The resulting potential decrease is at least $\alpha_s\log_2(4/3)$.

The chosen minimizer inherits an available bound, and a failed physical payment is a measured exit. Nonqualifying trials still have all the lower bounds from the jump schedule since the added terms are monotone. A finish or split costs $O(K^2)$ before physical division. The [same cubic sum](accounting.md#global-sum-and-choice-of-depth) now covers arbitrary interleavings of the two procedures under the existing local assumptions.

## Examples and remaining obstruction

In the [small-group graph](../flat/satellite.md#graph-and-signal) the core joins in round one. The core reader $u$ sees **every** light block label, so all readers join by round two. For the specified signal the high readers are confined to one small block. Favoring a high reader at one mixed label cuts off the low core reader and therefore the whole core from that label's round-two set. The old edge count at the label can be tiny. The new count certifies a quadratic direct step. The same argument works when every light label has just one reader in a large first-round component, with distinct such readers allowed.

This does not guarantee another pass on the next graph. Consider instead a complete core with a long chain of small complete blocks, each joined to the next by one edge in each direction, and no other links. The graph is connected and matching-covered by contracting the internal diagonal matching. Above the cutoff only the core is initially heavy. Activity can travel only a bounded distance down the chain in each round. With a core of half the population, the allowed number of rounds stays bounded even as the chain grows. This shows why the test can fail. It gives no lower bound on actual cake-cutting queries.

A second limitation comes from the [repeated scan game](../physical/global.md). Replacing every attempted modeled batch by a quadratic direct trial with only a two-position exchange would need a new argument using the physical construction or restrictions on future graphs. The example there already excludes an unrestricted cubic sum from the old local outcomes alone. The direct route skips T2 and T3 on a qualifying call. The full fallback keeps them.
