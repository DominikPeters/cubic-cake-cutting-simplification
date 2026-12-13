# Doubling the number of majority readers

**Conditional result.** Suppose a [physical ballot entrance](../compiler/ballots.md) has two separated groups of positive readers $A,B$, with
$$
 b\le |B|\le2b,\qquad |A|\ge b,\qquad b=\lceil k^{19/20}\rceil .
$$
Here $k$ counts the whole population including frozen pairs. One may interchange the signs of the statistic. This note takes the small side as given. A gap with two large sides alone does not ensure the hypothesis.

One can finish within $O(1+\log(k/b))$ rounds, charging $O(k^2 b+ke)$ individual queries for $e$ actual closures. This preserves the two approximate allocations per round. It reduces how many rounds use them. The graph lower bounds below show that the round count is sharp for a precise model of sparse binary tests, even when any [directed cut](../physical/directed.md) will do. They give no general Robertson–Webb lower bound.

## Physical schedule

Use the original positive gap $\Gamma$ and the [physical version](../physical/refunds.md) of the ballot protocol. Give $A$ the high sign by replacing $Q$ by $1-Q$ if necessary. In round $t=0,1,\ldots$ set $q_t=2^t b$. At each mixed positive label:

1. Take the first $\min(q_t,a)$ open readers in $A$, where $a$ is their current number. Divide this list into consecutive blocks of at most $b$ readers each.
2. For each block make a separate pair of options. Test its block and **every** open reader in $B$ at this label. Make all pairs in the round on the same stock $T$. For $m$ pairs in total, their rates on $T$ are $(1\pm(Q-c)/2)/(2m)$ with the same midpoint $c$ as in the original rule. With no pairs put $T$ into the independent pool.
3. Post the **sum** of the pairwise maxima at the label, in every positive row. The eventual winner chooses a favorite from every pair there. Keep the two original approximate allocations and put every unchosen option into the independent pool. In the first round make the usual grants even if the labels are already pure, to settle the frozen comparisons.

Set $m_* = k\lceil k/b\rceil$ and use $h=\alpha\Gamma/(100m_*)$ in place of the old $h$ everywhere, including $\rho=h/N$ and the accuracy derived from it. Here $N=1000k$ and $\alpha=N^{-12}$. There are at most $m_*$ pairs in a round. Ask for the same option accuracy $\alpha\Gamma/(96m)$ in normalized stock units at the designated readers. Every tested preference has the required sign and margin at least $\alpha\Gamma/(48m)>h$ in the current residue units. These estimates follow by the [same gap calculation](../compiler/ballots.md#making-a-ballot). All the tolerances remain fixed inverse powers up to constants. The total post is at most the value of the stock because the options are disjoint. A single opposite choice at a label costs a tested rival at least $h$ relative to the post. Every other realized option is worth at most its own post. Thus the original accuracy, frozen, closure and reserve arguments still apply, including on ties outside the tested audiences.

If any block at a label chooses high, all the open $B$ comparisons there are removed. Otherwise all the tested $A$ comparisons there are removed. Therefore a label still mixed after round $t$ has lost at least $q_t$ distinct $A$ comparisons in that round. A pure label stays pure. A label mixed at the start of round $t$ has lost at least $(2^t-1)b$ previous incidences there. The procedure stops within $\lceil\log_2(1+k/b)\rceil$ rounds, counting the mandatory first round. At that time even the original two-way partition works. No proportional gift lemma is needed.

## Query accounting

At a mixed label in round $t$ there are at most $q_t$ majority appearances and at most $2b\cdot 2^t=2q_t$ minority appearances. If $T_j$ is its final round, the total there is less than $6q_{T_j}$, while previous genuine losses at that label cover at least $q_{T_j}-b$. Thus even a last large attempt that closes only one comparison is funded. The total number of appearances is $O(kb+e)$. Each option needs its mass in at most $3b$ rows. The [private-block bound](../../manuscript/sections/app5.tex#L315-L333) costs $O(k)$ per appearance for a fixed number of blocks with $\ell=\max(1,\lfloor\log_2(k)/100\rfloor)$ levels. All selected option endpoints and all other labels' values at them are public. Every later use is on a recorded ordered piece.

At the fixed exponents the remaining cost is
$$
 O\left((k^2+k^{2.76})\log(2k)(1+\log(k/b))\right)=o(k^2 b).
$$
For comparison, a fixed-size test per mixed label permitted $\Theta(k/b)$ rounds by its progress estimate. If the approximate allocator were replaced by any solver of cost $O(k^{2+\theta}\log^c(2k))$ with fixed $\theta<19/20$, the new charge would still fit. More generally the same proof at $b=\lceil k^\xi\rceil$ works whenever $\max(0,\theta)<\xi<1$, using a smaller private-block exponent if needed. This is a local statement about the ballot input. The surrounding algorithm must supply the minority and its own cost proof separately. No market obligation retires on account of this schedule.

## Why one predetermined stock of partial tests can fail

Consider the following certificate model on a complete open graph with $k$ readers, $k$ labels, $b$ exceptional readers and $k-b$ ordinary readers, where $b=o(k)$. A test at a label records a strict bit for each of some readers there. At a given test all recorded ordinary readers agree. The exceptional bits are unrestricted. This includes all tests using thresholds of one statistic when all ordinary readers have the same mean. The exceptional readers can have distinct, separated means.

Choose all tests before learning a bijection of readers to labels. The holder at each label determines the bits there, subject only to her own records. An unrecorded holder can favor either alternative. Remove every reader disagreeing with at least one certified bit at that label. All other comparisons can survive. Count one appearance for each recorded reader at each test. The requested guarantee is a cut after contracting the matching with no surviving comparison in one direction, even if the partition and the direction are chosen afterwards.

**One-round lower bound.** With fewer than $(k-2b+1)(k-2b)$ appearances, some legal outcome is strongly connected. This holds regardless of how many tests or how many readers per test are permitted.

Indeed at least $2b$ labels omit at least $b+1$ ordinary readers from **all** their tests. Otherwise at least $k-2b+1$ labels each record at least $k-2b$ ordinary readers. Assign $b$ of the cheap labels to the exceptional readers $i$. Assign the other $b$ labels $j_i$ to distinct ordinary readers $u_i$ unrecorded there, possible greedily. At $j_i$ choose the bits of $i$ wherever specified. The free holder $u_i$ can agree with them. Assign the remaining labels to the ordinary core, choosing the common ordinary bits there. Use any holder-compatible bits at the exceptional readers' labels.

The core is complete. For each $i$, some core reader is unrecorded at the label of $i$, since only $b$ ordinary readers are outside the core. Thus the core reaches $i$, reader $i$ reaches $u_i$, and $u_i$ reaches the core. A strong component contains all $k$ pairs. Pruning edges outside perfect matchings has no effect, since every edge lies on an alternating cycle or belongs to the matching.

In a different outcome for the same tests all ordinary holders can choose the common ordinary bits. At most $2kb$ losses occur, since an edge with two ordinary ends survives. Thus a single batch satisfying a uniform appearance budget $O(kb+e)$ on **every** outcome cannot reach the necessary quadratic count. For fixed opposite bits on the two groups the quadratic order is attainable. At every label test the entire exceptional group against each successive block of at most $b$ ordinary readers. Every potential pair of opposite-group holders disagrees on some common test. The total is $O(k^2)$ even though the guaranteed losses need only be $O(kb)$.

### What the physical values can say

For ordinary fixed threshold tests these records can be consistent with a true supported numerical table. For each pair $t$ allocate total mass $2c_t$ in every row, with the whole stock small. At a tested reader of statistic mean $q_i$ use the two planned masses $c_t(1\pm(q_i-c)/2)$. At untested readers use two equal masses, except that a free holder can receive a slight strict preference for the chosen bit. The sums stay unchanged. One may use a binary statistic and, in each row, put the fraction $q_i\in[1/3,2/3]$ of each of these masses on the first half. This realizes the statistic and masses by positive piecewise constant densities. For the ordinary readers take one common mean. The exceptional means can be spaced on the opposite side.

Start with tied fixed holdings. Let $P_{ij}$ be the resulting sum of posts and $M(i)$ the adversarial label. For a common main piece value $m_0$, take the numerical main grants to have row values
$$
 X_{ij}=\frac{m_0+\sum_\ell P_{i\ell}-z}{k}-P_{ij}
           +z\,\mathbf1_{j=M(i)} .
$$
Choose $m_0$ large enough relative to $k$ times the stock, and $z>0$ smaller than the value of the remaining tail. The grants are positive, sum to $m_0$ and make the post-plus-grant favorite unique. The unchosen stock and second pool can give identical grants in each row by subdividing each piece proportionally in all rows. All surviving comparisons now trail by at most $z$, less than the tail, while the actual matching has no shortfall. The physical realization uses no assumption that a particular cutting algorithm actually returns this table. It tests the implications of the stated numerical guarantees.

## A matching round lower bound under the appearance budget

Restrict to common group bits, $|B|=b=o(k)$. Allow a new set of tests after observing each previous outcome. Within a round commit all tests before knowing the new matching and its choices. The winner must use a surviving edge. The game stops upon a directed cut. Suppose on every completed history the total number of appearances is at most $C(kb+e)$ for an absolute $C$, where $e$ counts distinct lost edges. The worst case requires $\Omega_C(\log(k/b))$ rounds. The upper bound above therefore has the right order in this game.

Fix $\lfloor k/2\rfloor$ core labels. Always orient these to $A$. All remaining labels form the initial reservoir. At an active reservoir label orient every test to $B$ as long as that would leave the cumulative number of lost $A$ readers there at most $\lfloor k/4\rfloor$. Otherwise switch that label permanently to $A$ **before** the current tests take effect. A switched label keeps its surviving $A$ readers. The threshold counts the union of previously lost and presently targeted $A$ readers.

As long as more than $b$ labels remain active after these choices, the choices are legal and give a strongly connected graph:

- Assign $b$ active labels to $B$. Each has every $B$ reader. Greedily assign the other noncore labels to distinct surviving $A$ readers. Each has at least $k-b-\lfloor k/4\rfloor>\lceil k/2\rceil$ such readers for large $k$. At an active label any assigned $A$ reader was untested in the current round, so can choose the $B$ bits. Complete the matching on the core.
- Every $A$ reader reaches every core label, and the core reaches every noncore label by its large remaining $A$ audience. Each $B$ reader reaches an active label assigned to $A$. This proves strong connectivity and excludes matching-based pruning.

For any history just before a round, let $L$ be the cumulative earlier appearances and $L'$ those committed in that round. There is also a **cheap** possible answer to the current tests. Orient exactly $b$ of the previously active labels to $B$ and all others to $A$. Match those $b$ labels to $B$ and assign the others to $A$ as above. Every within-group surviving edge extends to a matching. For group $A$, fix the required edge first, then greedily fill the noncore labels and finish on the complete core. Group $B$ is complete. Further losses, including pruning, cost at most $2kb$ incidences. If necessary continue answering in these same groups. There can be no further internal losses and the total lost count is at most $L+2kb$ including earlier rounds. Because the current tests were committed before the answer,
$$
 L+L'\le C(3kb+L).
$$
This bound applies even in the round in which the reservoir would fall to $b$ or fewer. Thus after $t$ rounds the sum of appearances is at most $3kb(1+C)^t$, by induction or the geometric series. Switching all but $b$ reservoir labels would have required more than $\lfloor k/4\rfloor$ appearances at each switched label, hence $\Omega(k^2)$ in total. Until then the strong outcome is available, proving the bound.

These are restrictions on guarantees based on the partial records and uncontrolled rematching. The appearance budget is a sufficient accounting convention for private blocks. It is not a lower bound on the actual cost of every way of learning the bits. A market enforcing a particular winner, extra measured slack, dependence across labels or adaptive queries within a round can change the game.

## A related query obstruction for actual pairs

A different shortcut would test only $b$ labels but use a broad audience at each. Even a free common price at each pair need not make that affordable. Here is a consequence of the [option lower bound](../physical/signs.md#audiences-chosen-after-the-queries) with its cardinalities changed.

Let $b\to\infty$ with $b=o(k)$, $a>1$ and $0<\beta<1/2$ fixed. Require $b$ pairs with the first options separately disjoint and the second options separately disjoint. On each pair with difference $\psi_j$ allow an arbitrary price $p_j$. Of the $k-b$ high readers, at least a fraction $1/2+\beta$ must value $\psi_j$ at least $p_j$. At least one of the $b$ low readers must value it at most $p_j-\Gamma k^{-a}$. The protocol may choose all these audiences after its queries. For $\Gamma=k^{-2}$ some profiles require $\Omega_{a,\beta}(k^2 b\log k)$ individual queries.

Use the same two-half coded construction and Gaussian matrix from the cited proof with $m=\lfloor(k-b)/2\rfloor$, $d=\lfloor\beta m/100\rfloor$. The $m$ pairs here are both high, with densities specified by measures $\mu+\Gamma\rho\pm\lambda F_i V$, $\lambda=k^{-7/4}$, and the possible extra high reader has measure $\mu+\Gamma\rho$. The lows are public $\mu-t_\ell\rho$ with distinct $t_\ell\in[\Gamma,2\Gamma]$ including $\Gamma$. All means, update rules, erasures and density bounds meet the same estimates. The low means alone give a list of $b$ inverse-polynomially separated values if the $t_\ell$ are evenly spaced. With $x=\rho\psi_j$, averaging one complete high pair and comparing to a qualifying low gives
$$
 x\ge k^{-a}/3,\qquad
 |\lambda F_i(V\psi_j)|\le \mu\psi_j+\Gamma x-p_j\le3\Gamma x
$$
for each complete pair in the audience. There are at least $\beta m$ such pairs. Property 2 of the matrix therefore gives $\|V\psi_j\|_2=O_\beta(k^{-1/4})x$, even without projecting away any common scalar. The variance and binary-term proof now applies unchanged through the relative approximation for one half per option. It uses only an inverse-power lower bound on $x$ and separate disjointness. At least $b/2$ option pairs use the same half. In each pair of auxiliary intervals on that half, at least $b/2-4$ options avoid the special root terms. They need $\Omega_a(b\log k)$ ordinary binary terms in total. There are $\Omega_\beta(k)$ such interval pairs. This costs $\Omega_{a,\beta}(kb\log k)$ subdivisions and $\Omega_{a,\beta}(k^2 b\log k)$ queries.

For example, consider one precomputed pair per label where **only low-to-high losses** are counted. The intended certificate keeps all high-reader arcs live. A low row loses at an oriented high label only when the high alternative is chosen and that row has the displayed opposing margin. Require a directed split for every matching, with a high holder free to favor the low arm if it has strictly higher net value. If even one label has no qualifying low or has a high reader strictly preferring the low arm, assign that label to a high reader forcing no low loss there. Every low row then reaches a high holder and the whole graph stays strong. Consequently every label needs a qualifying low and all $k-b$ highs weakly favoring the high arm. Counting a linear number of options in the preceding proof gives $\Omega(k^3\log k)$ queries for this universal requirement. The lower bound does not apply to a general directed split, to small audiences, or to a construction that controls the matching.

[Finite checks](check_minority.mjs) exercise the one-round graphs, the adaptive answers, and the doubling budget. They do not prove the asymptotic statements.
