# Making offers with nearly equal readings

This is the preparation used only for [unequal starting holdings](offers.md). The [two-round rule](favorites.md) for a fresh cake has no preparation step.

Suppose $\mu,a,b$ are each normalized to one on the ordered available cake. We want $k$ disjoint lists each worth $1/(2k)$ to $\mu$. Every prefix of any list must differ in value from $\mu$ by at most $1/(192k)$ to both other readers. We count individual queries on an interval, or an ordered piece with the required [seam readings](../compiler/queries.md#ordered-intervals-probes-and-plateaus) already recorded. The order of the pieces within a list can change.

## One ordered list

1. **Small pieces.** For an integer $N$, ask each reader with more than $1/N$ left to mark off $1/N$ from the current front. Cut at the earliest mark and record the piece in all three measures. Stop when every remainder is at most $1/N$, keeping the entire remainder. Each piece is worth at most $1/N$ to each reader, and except possibly the last, at least one sees exactly $1/N$. There are at most $3N+1$ pieces and $O(N)$ queries. The earliest mark works even for different replies on a plateau.
2. **Reorder the pieces.** To a piece $C$ associate
   $$
     x_C=\big(a(C)-\mu(C),\ b(C)-\mu(C)\big).
   $$
   These vectors sum to zero and every coordinate has absolute value at most $1/N$. The elementary argument below orders them with both coordinates of **every partial sum** at most $2/N$ in absolute value.
3. **Include the interior.** A partial piece changes each discrepancy by at most $1/N$. Thus in the new order any prefix has discrepancy at most $3/N$, and any consecutive segment at most $6/N$. This is a guarantee for every actual subcut, including cuts made later by another reader.

Set $N=2048k$. Take $k$ successive lists of $\mu$-value $1/(2k)$ in the new order, leaving the other half for later. The error $6/N$ is smaller than $1/(192k)$. Even the number of pieces per list is bounded by an absolute constant. Its three readings sum to at most $3/(2k)+12/N$. Each complete piece except possibly one contributes at least $1/N$ to this sum, and at most two partial pieces occur at the ends. In this count an inherited recorded seam inside a piece needs no fresh reading.

### The ordering argument

This is the two-dimensional case of the Steinitz lemma. Here is the full proof, specialized to our use. For background see [Eisenbrand and Weismantel](https://arxiv.org/abs/1707.00481).

Build nested sets of pieces by deleting one piece at a time. On a set of size $m\ge2$ keep weights in $[0,1]$ summing to $m-2$ with weighted vector sum zero. Equal weights $(m-2)/m$ work at the start. The **unweighted** sum on that set is the sum with the missing weights, which total two. Each coordinate therefore has absolute value at most $2/N$.

To delete one piece when $m>2$, scale the weights to sum to $m-3$. Maintain this sum and both vector equations. Whenever more than three weights are strictly between zero and one, the corresponding columns $(1,x_C)$ are linearly dependent. Move those weights along a dependence until one reaches a boundary. Repeat until at most three weights are fractional. At least one weight must now be zero. Otherwise the deficit from all ones would be strictly less than three. Delete a zero weight. The surviving weights have the required sum for size $m-1$.

Start the final order with the last two pieces in either order, then put the deleted pieces back in reverse deletion order. Every prefix of length at least two is one of the nested sets. A singleton satisfies the bound directly. With one piece in the original input no ordering is needed. All operations after reading the pieces are finite arithmetic, with fixed choices for ties. The linear bound concerns oracle calls.

## Nested use

Publishing the entire fine grid to all real readers can be too expensive at a deep launch. Here is a version that respects the [parent partition rule](../compiler/queries.md#the-one-level-rule). This section assumes the same recorded inputs, reader access, block bounds and audience accounting as that rule. It concerns placement and query costs for a single attempted solution.

Let $P$ be the frozen parent partition and $p(P)$ its number of private blocks. Set $s=\lceil\sqrt{k}\rceil$. Split the $k$ labels in block order into $\lfloor k/s\rfloor$ nearly equal batches. Each size $h$ lies between $s$ and $2s$. At most $p(P)$ batches meet more than one block.

* First use the ordered-list construction with $N_0=2048s$. Carve consecutive batches of $\mu$-mass $h/(2k)$, leaving half of $V$ for later. Publish the coarse ends. Each of the other measures differs from $\mu$ on a batch by at most $6/(2048s)$, at most $12/2048$ of its mass because $sh\ge k$. All batch totals are positive.
* Inside each batch normalize the three measures there. Use $N_1=2048h$ and cut the entire reordered batch into $h$ lists of equal $\mu$-mass, including all null stretches. The same counting argument gives a constant number of fine pieces per list. In original units the discrepancy of any list prefix is at most
  $$
    \frac{6}{2048s h}
      + \left(1+\frac{12}{2048}\right)\frac{6}{4096 k}
    <\frac1{192k}.
  $$
  The first term is the error in the batch total times the normalized $\mu$-length, at most $1/h$. The second is the within-batch error times the other reader's batch total.
* Publish the ends in batches meeting several blocks. In a batch contained in a single private block, all its ordinary interior ends disappear on pooling. In a public block, each label uses a bounded number of new ends and remains public at older levels. The procedure below makes the exceptional changes visible. Even on a failed attempt only a constant number of construction readers need the internal grid.

### Attaching the remainder

A careless ordering of the first round on the remainder could scatter suffixes among the parent blocks. Instead start the equal piece at label $j$ with **the unused suffix of its own offer**. Its mass is at most $6L$, where $L=1/(12k)$. The average remainder per label is at least $(12-4-1/16)L>6L$, by the upper bound on the marked prefix. Top up the suffixes to this average in parent order from the reserved half, using all of it. These are valid equal pieces for the two-round rule. The reserve may itself have multiple runs, all bounded by the published coarse ends and existing seams.

After fixing the first-round choices including a possible switch, at most two transpositions are needed to put the two exceptional awards at their final labels. Elsewhere the suffix rejoins its prefix. Publish the boundaries of displaced pieces, the trim and the container for the second round. Each comes from a bounded number of fine ends plus known seams. The second round on that container uses ordinary parent order with at most two more transpositions. The last cut and choose needs only a bounded number of new ends. A null remainder can use the same conventions as in [the proof](favorites.md#queries-ties-and-placement).

The total additional public ends are $O(s(1+p(P)))$. With $a_\ell$ the required audience at each label, the cost including the actual checks is
$$
 O\left(k^{3/2}(1+p(P))+\sum_\ell a_\ell\right)
$$
per receiving test. This fits the [local launch bound](../compiler/queries.md#query-accounting) under its polylogarithmic block bound and incidence hypotheses. The number of construction queries before publication and audit is still $O(k)$ since the batch sizes sum to $k$.

The hypothesis that readers agree on an entire measure may be given by a model. On arbitrary input, one may try specified representatives once and check the physical result on the actual required audiences, stopping the attempt if any necessary condition fails. No test of equality of measures is assumed. The calculation does not pay for searching over all pairs of exceptional readers, guarantee success on a mixed slot, or discharge any separate signed payment or progress condition.

[Exact checks](check_preparation.py) exercise the ordering and the two scales. They are separate from the [physical offer checks](check_offers.py).
