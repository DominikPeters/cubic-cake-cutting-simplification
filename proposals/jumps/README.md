# How many nested trials do we need?

**Conditional cubic result.** The speculative depth can be reduced from $O(\log\log n)$ to **$O(\log^* n)$**. Here $\log^*$ counts how many successive base-two logarithms bring a number down to at most one. The execution can skip additional levels on the actual graph. The [dense core with many small groups](../flat/satellite.md), for example, needs at most one layer of speculation with the schedule alone. An optional [test for access through dense groups](reach.md) removes even this last layer there.

The main change is a [stronger signed exchange](exchange.md). Pick a pivot at which the readers **still disagree after the base test**. A sum of lost fractions of label degrees now suffices for progress. This lets a launch use a very low degree threshold even when its own work is expensive. Many cheap terminal calls can then be checked together. The [audit and cost proof](accounting.md) includes the work of both layouts and discarded batches.

The depth is still unbounded. We increase the number of successive calls allowed between audits. This is a partial result towards removing speculative recursion, with the same [local hypotheses](../../protocol/README.md#review-status) as the [marked certificate proposal](../certificates/README.md). No reduction in the total R1 or E1 score is claimed.

**Where can we eliminate speculation completely?** At any entrance passing the [reach test](reach.md#the-test), run just a direct terminal trial. This includes [bounded diameter](reach.md#a-bounded-diameter-corollary) with an appropriate constant in the test. The extra certificate factors for this variant must stay in the score throughout the band, even on calls using the fallback.

## The schedule

Use $K=2^{\lceil\log_2 k\rceil}$ at the current real population and keep it fixed within the trial. Put $L=\log_2(2K)$ and $U=\lceil\log_2 L\rceil$. Below a sufficiently large absolute cutoff use the existing bounded solver. Above it use the following **indices starting at zero**.

Form a sequence of exponents $a_0=0$, $a_1=8$, then
$$
 a_{j+1}=\min\{U,2^{a_j/2}\}
$$
until first reaching $a_R=U$. Take the cutoff large enough that $U\ge8$. Only the last exponent can be odd. The uncapped exponents begin $0,8,16,256,2^{128}$. At index $j$ set

$$
 x_j=2^{a_j},\qquad w_j=1/x_j,\qquad
 u_j=K/x_j^4,\qquad m_j=\min(k,u_j),\qquad
 d_j=\begin{cases}u_{j+1}&j<R,\\1&j=R.\end{cases}
$$

All these population thresholds are integers. In particular $L\le x_R<2L$ and $u_R>K/(2L)^4$. Use the first dense index $j<R$ with $e>500K d_j$ on a genuine entrance with $e$ open comparisons. Use $R$ if none qualifies. In either case $e\le500K u_j$.

At a dense index use $d_j$ to [select classes](../../manuscript/sections/app2.tex#L272-L285). Keep the whole incoming classes together. Each component containing a reader with at least $100d_j$ heavy neighbors substitutes one representative. All others keep their incoming measures. Form $m_j$ stock pairs. The placement at a genuine entrance is specified below.

### One layout at index $j$

1. At $R$ do the [single-measure terminal completion](../../manuscript/sections/app6.tex#L984-L1004) on the working slot. No subtrial is run.
2. At a dense index freeze the partition for the slot. Use child index $\ell=j+1$, or the [largest permitted skip](#skipping-additional-levels) below. Make at most
   $$
   b_{j\ell}=x_\ell/x_j
   $$
   calls at that same index on this layout. The first uses the converted table. Each further call uses the whole preceding continuing result. Stop as soon as a call finishes or proposes a division, or the number of deletions since the start of this layout reaches $K$. Count a deletion only once. Also stop at the allotted number of calls.
3. Pool and recut private grants once for the stopped layout. Use both stopped layouts for the [ordinary audit and settlement](../../protocol/trial.md#stopping-and-auditing). Only an actual retained continuation passes its entire graph change on. The rival layout starts from the original frozen entrance. Increment the depth $h$ by one on entering a batch and keep it fixed for all siblings when choosing the accuracy $t_h$.

The two-child stopping rule is the special case $b_{j\ell}=2$. An algorithm following this schedule needs only the initial graph, current state, slot partition and a counter to run the batch. The earlier individual payments remain part of the recorded cake.

### Skipping additional levels

Call a label public if its entrance readers are in more than one class **after** the substitution at $j$. Take the largest $\ell\in\{j+1,\ldots,R\}$ satisfying

> Each reader who sees a public label of degree at least $u_\ell$ sees at most $100u_\ell$ labels of degree at least $u_\ell$ in total, including private ones.

The immediate next index always works. A $d_j$-heavy public label could only be in an unselected component and each reader there sees fewer than $100d_j$ heavy labels. The test is hereditary for the batch with its classes frozen. Public labels have at most $101K u_\ell$ incidences in total. Count labels below the threshold by column and the rest by row.

If all readers already use one common modeled measure after substitution, choose its required stock reference as the representative when possible. With a single modeled measure one can [finish the model by ordinary supported quotas](../single-trial/exchange.md#a-common-modeled-measure) on each slot. Maintain the original dense placement and progress test at $j$, with an empty modeled tail. This needs no modeled children. Alternatively one can omit this shortcut.

**Example.** In the [small-block graph](../flat/satellite.md#graph-and-signal), the first genuine index is zero for large $K$. Only core labels are heavy. All their readers, including every block exit reader, belong to the selected class. All remaining public labels have degree at most $s+1=O(L^{1/3})<u_R$. Thus the whole middle of the schedule disappears. Each layout runs at most $x_R<2L$ terminal calls before a single audit. This bound holds for arbitrary admissible valuations on this graph. The construction does not depend on guessing which block carries the discrepancies.

## Two local changes

### Genuine stock and placement

The density used for placement can be much higher than $d_j$. At a genuine dense entrance put
$$
 p=\lfloor e/(500K)\rfloor,\qquad d_j\le p\le m_j .
$$
Take a reference reader with at least $100p$ neighbors of degree at least $p$. These exist since lower degrees account for at most $kp$ incidences and $e\ge500Kp$. That reader also qualifies at $d_j$. Use her as the representative of her component. At an enclosed entrance keep the inherited private mate and its own representative.

Use the [genuine placement](../two-child/placement.md#2-precision-nonneutral-cases-and-stock) with the following distinction.

* Choose $12p$ heads of degree at least $p$ at the reference. A pendant is defined by having just one **$d_j$-heavy** incidence. Discard heads with more than $p/2$ pendants before choosing. At most $2K/p=o(p)$ heads are discarded.
* Comparable placements have the required supply of neighbors for $\Omega(p)$ losses. Neutral placements give $\Omega(m_j)$ or a split. In the remaining fine case inspect $\lceil p/2\rceil$ pairs. Keep $p$ movable heads if the nonpendant test allows them. Otherwise choose distinct heads greedily, since each inspected pair offers more than $11p$ angles.
* For [cycle packing](../../manuscript/sections/app2.tex#L97-L106), the second incidence of a nonpendant goes to a $d_j$-heavy label. It reaches a head of the reference or supplies a component of size at least $d_j$ after removal of the reference and its heads. Use all the reference's neighboring labels as heads for this path argument. At most $K/d_j=o(p)$ components can cost one unpaired terminal each. Thus there are still $\Omega(p)$ cycles within the substituted class. Conversion, nominations and payments are unchanged.
* In the movable case $p$ heads suffice for the [one-column calculation](exchange.md#which-hypotheses-matter). The protected edge is the unique $d_j$-heavy incidence of its reader. Every head still has at least half nonpendants. A counted loss at a movable head is on the actual entrance graph.

At a genuine terminal entrance use the original maximum-degree placement. At any enclosed index the common private mate gives the [public batch](../../manuscript/sections/app2.tex#L58-L64) of size $\Omega(m_j)$ or a split. In particular no fine-head selection is needed in enclosed calls. A genuine dense entrance has a private label after substitution, which stays private along the batch by monotonicity and matching coverage.

### Which successor to pay

Keep the physical table, the arm families, the affordability checks, the payment and the tie rule of [direct support](../direct-support/settlement.md#otherwise-make-one-payment). In the dense signed family use the [base-surviving pivot](exchange.md#setup-and-claim). At terminal depth keep the arbitrary pivot. Prefer a split, then minimize the [weighted count](accounting.md#what-to-count) on the surviving graph. The graph score requires only recorded data. All actual payments are checked as before.

## What this achieves

From $a_j\ge8$ the uncapped exponents at least double. After two more uncapped steps the exponent is at least $2^{a_j}$. Thus $R=O(\log^* K)$, even before graph-dependent skips. The worst-case number of pending modeled calls on a stack falls from $O(\log\log K)$ to $O(\log^* K)$. The number of consecutive terminal calls on **one** batch can grow to order $\log K$. The two facts matter separately for assessing simplicity.

The [cost proof](accounting.md) also gives a family of **fixed-depth** versions. With no speculative call the bound is $O(n^3\log(2n))$. One layer gives $O(n^3(1+\log\log(2n)))$. Each further fixed layer takes another logarithm. For the cubic guarantee the proof still uses the growing schedule. The [checks](checks.md) distinguish these statements.
