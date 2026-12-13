# What the directed cut does and does not require

**Result.** There is one class of normalized, strictly positive profiles on which the weaker task has sharp deterministic query complexity $\Theta(k^2)$, whereas the [simultaneous comparison task](../physical/signs.md#statement) for the supplied statistic has sharp complexity $\Theta(k^3\log k)$. In the quadratic upper bound the two sides can both be protected. The expensive requirement in this example is control of the same signs at all pairs before allocation. The winning awards themselves need no such control.

We also give a converse for a stand-alone solver on arbitrary high-rank summaries. The virtual input construction there does not assume any algorithm has produced the summaries during its own earlier work.

## A class with a common means of payment

Take $U=[0,1]$, $S=[0,1/2]$, $T=[1/2,1]$, $Q=\mathbf1_S$, $\Gamma=k^{-2}$. The seam and the readings there are public. Use the following promises for sufficiently large $k$.

- Every normalized density is between $0.99$ and $1.01$ and is constant on $T$.
- There are $\lfloor k/2\rfloor$ high rows with $v_i(S)\ge(1+\Gamma)/2$ and $\lceil k/2\rceil$ low rows with $v_i(S)\le(1-\Gamma)/2$. The actual gap is $\Gamma$.
- At least $k/8$ buyers on each side have constant density on $S$ as well. One such low buyer is identified and can be public.

For the comparison take a complete open graph with tied previous holdings. For the upper bound one can also use any open graph with an entrance matching of shortfall at most $N^{-8}$ in unit-total values, $N=1000k$. The old labels and the new awards are matched separately.

**Why the hard family belongs.** In the [original construction before prices](../physical/signs.md#physical-readers-and-the-comparison-identities) each coded perturbation $P_i$ vanishes on $T$. All later changes are confined to $S$. Its uniform density deviation bound is $o(1)$, including the final transcript-preserving tilt. The $2\lfloor k/8\rfloor$ coded high rows leave more than $k/8$ uncoded high rows, and all low rows are uncoded. These uncoded readers have constant density on both halves. Consequently that lower bound still applies on this class for every fixed $a>1$, even with a public low reader and only the weak high comparisons and this one low margin $\Gamma k^{-a}$. The matching upper bound by direct rounding on this class follows from the same argument there. The lower bound with arbitrary prices and the majority-audience variant use different inputs. No assertion about a common currency in those constructions is needed.

## A quadratic physical division

Use units in which $v_i(T)=1$ in each row. Buyers all agree on the fractions of $T$, so every nonnegative vector of prices summing to at most one can be realized by consecutive portions of $T$. Use $\theta=1/16$, $\Delta=\theta\Gamma/k$ and $r=\Delta/(8(k+1))$.

1. Optimize the old table on the open graph and take nonnegative additive supporting prices $u_j$ of minimum zero. Each price is at most $3kN^{-8}$ by the entrance matching and [the support bound](../../manuscript/sections/app5.tex#L49-L52). The factor three covers the change of units.
2. Divide $S$ into $k$ plus lots of relative length $(1+\theta)/(2k)$ and $k$ minus lots of relative length $(1-\theta)/(2k)$. Use the specified reader as the cutter. Read the resulting boundaries publicly. In units of $T$ **every** lot in every row has value within $1/(16k)$ of $1/(2k)$. Indeed the length formula gives bounds $(1-\theta)0.99/(2k\cdot1.01)$ and $(1+\theta)1.01/(2k\cdot0.99)$. Put $D=1/(8k)$ for the resulting diameter.
3. On each family separately solve a complete maximum-weight assignment to the buyers, with subtractive support prices of minimum zero. Every price is at most $D$, by comparing its holder to a zero-price lot. For each reader let $d_i$ be the best net plus value minus the best net minus value. For each reader with constant density on $S$,
$$
 d_i=\frac{\theta}{k}\frac{v_i(S)}{v_i(T)}.
$$
This follows because all lots within either family have identical values in that row. Thus the constant high readers have $d_i\ge\theta/k+\Delta$ and the constant low readers have $d_i\le\theta/k-\Delta$.

4. Add to every plus price the midpoint of a widest gap left by all $d_i$ in $[\theta/k-\Delta,\theta/k+\Delta]$. Give each buyer her assigned lot of the better net family, at the adjusted price $h_i$. Buyers obtain distinct lots. The selected family supplies the groups, each of size at least $k/8$. Every buyer weakly prefers her own selected lot at these prices to all selected lots. Her lead over the opposite family is at least $\Delta/(k+1)$, including when some of the original net differences tied. The range of the $h_i$ is at most $D+2\theta/k$.
5. Assign the remaining $k$ whole lots by one more complete optimum with subtractive prices $h'_i$ of range at most $D$. Attach each buyer's two lots to her winning old label $j=M(i)$. Translate $u_j-h_i-h'_i$ to common minimum zero on the labels, giving $\pi_j$. Then
$$
 \sum_j\pi_j\le k(3kN^{-8}+2D+2\theta/k)<1/2.
$$
Give each label the actual fraction $\pi_j+(1-r-\sum_\ell\pi_\ell)/k$ of $T$ and retain the fraction $r$ as the unallocated piece.

The physical advantage over any open rival is exactly the sum of the supported advantages on the three assignments. Each is nonnegative, and an opposite-group rival loses at least $8r$ in the first selected lots. This satisfies [the directed criterion](../physical/directed.md) with zero shortfall and a strictly positive reserve. Alternatively assign all of the remainder directly and finish exactly. The $O(k)$ selected endpoints, all read by $k$ buyers, cost $O(k^2)$ individual queries. No reader is required to prefer the same sign at each lot pair. In particular the unlisted readers' eventual group may differ from their supplied side.

The common currency and the spread estimate are real hypotheses here. On arbitrary inputs this rule can be tried as an $O(k^2)$ verified candidate, with a publicly checked final comparison table, tested reserve and group sizes before use. A failed trial must return to the original state without graph credit. This would add a branch to a general solver.

## A matching lower bound even with private probes

For this lower bound use a complete graph, tied old holdings and a deterministic algorithm. Reindex its labels by the returned matching. Let $Y_j$ be the award attached to the label held by $j$, let $W$ be the remainder, and require the following actual comparisons for some nonempty $A,B$ partitioning the buyers, with $0\le s\le1/16$.

$$
 v_i(Y_j)-v_i(Y_i)\le s v_i(W)\quad(\text{all }i,j),\qquad
 v_b(Y_b)-v_b(Y_a)\ge (1-s)v_b(W)\quad (b\in B,\ a\in A).
$$

This includes exact completion with $W$ empty. The small relaxation to $1-s$ includes earlier closures certified by a witness among the available labels. The witness beats the rival by the full remainder and the holder is within the allowed shortfall of the witness. A chain of such closures can be followed to the last surviving witness, applying the shortfall just once. The proof concerns this physical table, with the original comparisons accounted for. It does not impose comparable upper caps on individual grants or require the protocol to realize a particular cut.

**A forced size estimate.** Suppose every density lies in $[1-\alpha,1+\alpha]$ relative to the same probability measure $\mu$, for $0<\alpha\le1/100$. Write $w=\max_i v_i(W)$, $L=\max_j\mu(Y_j)$. Use the reader assigned a smallest award in $\mu$ and compare with a largest one. Also take any crossing pair $b,a$ and add the two comparisons, using the density difference on their two awards. This gives
$$
 (1-\alpha)L\le(1+\alpha)/k+s w,\qquad
 (1-s)\frac{1-\alpha}{1+\alpha}w\le (1-s)v_b(W)\le s w+4\alpha L .
$$
Thus $w\le5\alpha L$, $L\le2/k$ and $w\le10\alpha/k$. In every row $i$, any two awards differ in value by at most $4\alpha L+s w\le10\alpha/k$. Indeed compare them in the holder's row for the worse award and then change rows. The forced near-equalities concern the final awards, without any requirement on what went into making them.

**Input.** Let $\mu$ be length, $k\ge10^4$, $\alpha=3\Gamma$. Start with densities $1+t_i\Gamma$ on $S$, $1-t_i\Gamma$ on $T$, where the $t_i$ are evenly spaced in $[1,2]$ for the high group and $[-2,-1]$ for the low group, endpoints included. Select $d=\lfloor k/4\rfloor$ high rows. Partition $[1/4,1/2]$ into $d$ equal intervals $C_i$, one per selected reader. Add $+\Gamma$ on its first half and $-\Gamma$ on its second half to just its owner. The valuation rank is at least $d$. In fact the mass of its first half less half its total gives a separate signed test on each interval, with excess $\Gamma/(8d)$ in the owner row and zero in every other row. Supply these data, all densities off $J=[0,1/4]$, and even all the unselected readers for free. This is measured high rank with many independent tests. There is no assumption that a particular compiler generated this transcript.

**Private cell argument.** On this initial run at least $1/5$ of the whole length lies in $J$ and is assigned, since $\mu(W)\le w/(1-\alpha)$. At least $k/20$ awards have $J$-length at least $1/(10k)$, by the upper bound $2/k$ on each and by summing the smaller contributions.

For one selected reader $i$, subdivide $J$ at all endpoints of that reader's queries, counting arguments and replies. Each individual probe adds at most two endpoints. Include all public readings of this reader in the count beyond the given data. If there are fewer than $k/40$ cells, choose a large award $Y_j$, $j\ne i$, that never has strict majority in a cell. Such a choice exists since a cell excludes at most one award. On each cell increase this reader's density by $\lambda=1/1000$ on $Y_j$, compensating on the complement by subtracting $\lambda$ times the ratio of these two lengths. The ratio is at most one. Every private cell integral is unchanged. Every evaluation and cut answer survives, since the endpoints are preserved and the density stays strictly positive. All supplied data survive. The profile still belongs to the class, with unchanged constant witnesses and unchanged rank tests.

The deterministic output is unchanged. The reader's own value cannot increase, and the rival gains at least $\lambda/(10k)$. The previous value difference was at most $10\alpha/k$ and the new allowance is at most $2s w\le 1.25\alpha/k$, since the density change is small. This is impossible for the stated $k$. Each of $d$ readers therefore needs at least $(k/40-1)/2$ individual probes. Together with the upper bound this proves the claimed quadratic order.

This separates a supplied-statistic simultaneous comparison from a physical division on this class. It does not separate directed cuts from all sparse ballots, and gives no superquadratic lower bound for either.

## A converse for a stand-alone solver

A measured high rank by itself need not extend to cake of substantial value. The following reduction spells out what a solver using **only the entrance data** would already give on completely arbitrary valuations.

**Hypothesis.** For all sufficiently large $m$ let $c m^{19/20}\le b(m)\le\lfloor m/2\rfloor$ with $c>0$ fixed. Suppose a deterministic directed solver works on *every* recorded ordered piece with $m$ positive-total, nonatomic readers, arbitrary open graph and old table, and a matching of relative open shortfall at most $\tau_m=(1000m)^{-8}$. There are no refunds. The solver gets a recorded bounded statistic separating at least $b(m)$ on each side with inverse-polynomial mean gap. It works for every fixed polynomial exponent in that lower bound, with constants allowed to depend on the exponent. It may also require the independent signed tests constructed below. It accepts zero density on subpieces.

Require the solver to give the [directed interface](../physical/directed.md) at tolerance $\tau_m$ with both sides of size at least $b(m)$, recording all endpoints, or an exact finish. Every closure has to protect the original comparison by a witness that remains available to the reader, with the full still-available value for the rival covered. Assume cost $O(m^2 b(m)+me)$, where only permanently discarded, newly certified incidences count in $e$. The solver can work on induced graphs without inspecting deleted comparisons.

**Consequence.** For each fixed $L>0$, one obtains an $O_L(k^3)$ complete fixed-label allocation with open shortfall at most $k^{-L}$ in each initial unit-total row, with the same matching entrance $\tau_k$ and *no* promised rank, tests or statistic. This has the form of [the approximation problem](../../manuscript/sections/app5.tex#L368-L377) with the smaller entrance constant one. If the solver admits the factor three at the root, so does the consequence. The manuscript already gives a faster approximation bound. The point here is the breadth of the proposed directed subproblem.

**Artificial high rank.** Normalize each reader once in initial units. Fix an integer $H>2L+8$. At a node of size $m\ge\sqrt k$, append $m$ fresh intervals to the recorded residual piece, one per current reader. Each such interval has uniform value $\eta_m=m^{-H}$ to its owner in initial units and zero to everyone else. Keep all ancestral intervals, including earlier grants in the old table. The current unspent total $u_i$ for each reader is positive and at most $1+k k^{-H/2}<2$ for large $k$, since a path has at most $k$ nodes. In these augmented units the entrance shortfall can only improve.

For a concrete statistic, on the union of the fresh intervals prescribe the half rate everywhere. For $j=2,\ldots,m$ take the first half of each interval except that the fraction on interval $j$ is $1/2+u_j/8$. Let $F_j$ be the indicator of this test set minus the half rate on that union, extended by zero. The normalized integral is exactly $\eta_m/8$ for row $j$ and zero otherwise. These are triangular mass failures with every earlier reader exact. Put
$$
 Q=\tfrac12+\sum_{j=2}^m\frac{j-1}{4m^2}F_j.
$$
This takes values in $[0,1]$ and has equally spaced means of gap $\eta_m/(32m^2)$. Split at the median. One can instead stop at any $t\le m$ with $\lfloor t/2\rfloor\ge b(m)$, using just the first $t$ readers in the sum and placing the remaining means with the first. In that case split at the median of the listed means. All seams and test readings are public by arithmetic. This proves a statement about supplied summaries. It does **not** show reachability by the particular vertex choices, failure thresholds or history of the [compiler](../compiler/rounding.md).

**Simulation.** Keep one ordered list of real and virtual components, with all component boundaries measured in the relevant rows. A prefix evaluation at an interior real point uses recorded component sums and one real prefix evaluation. An interval needs at most two such evaluations. To mark a specified value, subtract the measured initial components in the query range until the target component is located, making at most one new evaluation for a partial starting component. A virtual mark is arithmetic. An interior target in a real component takes one ordinary real mark, scaling back to original units. For target zero use the starting point. At equality with the end of a component the recorded seam is a valid answer. If the convention requires the first attaining point, use the first component reaching the target and the corresponding first mark there, including equality. A reply admissible past an endpoint on a plateau can be clipped to the endpoint for arbitrary valid marks. Use a fixed seam convention throughout. Public measurements of new real endpoints are still charged in the original model. Thus disconnected pieces, multiple virtual generations and private probes give only constant overhead per simulated individual query.

**Recursion and error.** Apply the hypothesized solver and, when needed, the directed completion at $\tau_m$. The two children have internal entrance shortfall at most $\tau_m$ times the child's unspent value, with true favorites for null rows. Since each child has fewer buyers this suffices for its next call. Use only internal open edges thereafter. New artificial gifts to a rival could invalidate a past inequality if counted as real. They will be deleted at the end, and no new real cake will enter the tree.

At $m<\sqrt k$ append a final interval of value $k^{-H}$ per owner as above if any row is null. Take additive supporting prices $q_j\ge0$ of minimum zero from an optimum on the remaining graph in current normalized units. Their sum is at most $m^2\tau_m<1$. Use [direct rounding](../../manuscript/sections/app5.tex#L231-L250) with rates $q_j+(1-\sum q_\ell)/m$ on the unspent piece to accuracy $\zeta=k^{-L}/(100k)$ per entry. This yields matching shortfall at most $2\zeta$ in current units, at most $4\zeta$ in initial units. For bounded initial $k$ use this terminal procedure at the root.

Discard all virtual intervals only now. Each terminal open comparison loses at most $k k^{-H/2}$ in initial units from deleting the holder's fictitious value. At a closure its witness already covered all the real cake the rival could subsequently get, as well as that rival's earlier holdings. Deleting its own fictitious value can cost the witness at most the same $k k^{-H/2}$. For a fixed reader trace any closed rival to its available witness label. If that label is later discarded, trace to its next witness. Witnesses may also be followed in the order of closure within a call, since each survives the comparison it certifies. No label can recur once discarded. A terminal open comparison ends the chain, so a conservative bound on the final shortfall is
$$
 k(4\zeta+k k^{-H/2})\le k^{-L}
$$
for sufficiently large $k$. This charges virtual losses even when a witness later changes hands. An exact finish at an internal node uses the same argument with zero terminal rounding error.

**Cost.** If the children have sizes $a,m-a$, then $m^3-a^3-(m-a)^3=3ma(m-a)\ge(3/2)m^2 b(m)$. Exact finishes are charged to their entire cube. Over the tree $\sum me\le k^3$ since each original buyer-label incidence can disappear only once. The $O(m^2\log m)$ directed completion fits the same budget. Direct leaves cost $O_L(\sum m^3\log k)=O_L(k^2\log k)$ since they partition at most $k$ readers and $m^2<k$. This proves the claimed cubic reduction.

Neither the synthetic statistic nor the terminal approximation gives exact envy-freeness by a limiting argument. A solver using extra structure of reachable compiler states, a restricted precision range or particular real refunds need not satisfy this hypothesis.


## Reproducible checks

Run [check_limits.mjs](check_limits.mjs) with Node. The small instances use $\Gamma=1/4096$ to keep even four-reader profiles near uniform. With tied old labels the script enumerates all permutations for each of the three assignments, computes integral supports and tests final physical leads after payment, omitting the common share which cancels. There are 480 runs with 414,720 permutations. In 387 runs at least one buyer changes side from the supplied signs, and 73 runs have net differences strictly inside the search interval. It also checks the compensation arithmetic for cells through size 400 and the cube charge through population 400. These tests check algebra and implementation choices. The query bounds use the proofs above.
