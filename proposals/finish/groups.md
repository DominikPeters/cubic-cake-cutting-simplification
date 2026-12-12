# Finish many groups in one allocation

**Result.** A single equal-value grid, an assignment of its whole cells and one pass of trims suffice for exact completion on a class with arbitrarily many repeated directions. The number of directions can grow with the population. There is no lower bound on the absolute size of the valuation differences. Pairs of buyers can have different preferences even within their group.

1. It suffices to balance the **average** score of each group when assigning cells to groups. In a second step sort a group's cells by its own score. The difference in own scores within the group then costs at most one cell range, independently of how many cells each buyer gets.
2. Every group can trim just its own awards. Other groups only see their rivals' awards shrink. The cutter's group takes all the trimmings. Only the extra value going to that group needs an estimate.

For bounded concentration, angular gap bounded away from zero, bounded relative valuations of trims, and comparable strengths of the active directions, the individual query cost on exact rays is
$$
 O\left(k^2\left(\min\{d+1,\log(2k)\}+\frac{R}{m}\right)\right)
 \ \le\ O(k^3),
$$
where $d$ is the rank of the directions, $m\ge1$ is the number of readers agreeing with the cutter on the pieces used, and $R$ counts active buyers in groups of size at least two. The hypotheses below apply to the grid actually measured. The algorithm is deterministic and may use exhaustive finite searches. It starts from empty holdings, or holdings tied in every row. It needs no smaller envy-free allocation as a subroutine.

## Physical procedure

Normalize the $k$ positive readers to total one. The cutter $\mu$ makes a grid of $N=kq$ consecutive equal-value cells. Read every boundary publicly. Use the usual rule for known seams, including ties and plateaus. A reader with zero total on the whole instance can receive nothing. An all-null instance finishes immediately.

Identify a cutter group of size $m$ whose members value every cell equally. Divide the remaining active readers into groups. Singleton groups are allowed.

1. Assign $q$ whole cells per label. Choose an assignment giving every active reader a lead over other groups, with a small spread among the labels of that reader's own group. The existence proof below uses only recorded data.
2. In every active group, produce envy-free subsets of its provisional awards, one surviving subset per original award. Each buyer must reach at least her value of the **least** provisional award in that group. Keep the trims together in $Y$.
3. Divide $Y$ into $m$ equal parts by $\mu$ and add one part to each cutter label. If $Y$ is $\mu$-null, give all of it to one cutter label. Verify every comparison on the final pieces.

The following choices implement step 2.

* For a singleton simply keep the award.
* For two buyers, the first trims the better of the two awards to tie the other in her measure. The second chooses and the first keeps the other. The second can always choose the untouched award, so both have the required lower bound. No relation between their measures on any subcell is needed.
* For three buyers use [two rounds of marks](triples.md). At least one award remains whole, giving the required minimum by envy-freeness. There is no assumption on preferences between cuts.
* For repeated readers, trim to the common minimum. More generally use the [ordered trim lemma](ray.md#an-ordered-trimming-lemma) if members of the group lie on one ray from $\mu$. The strongest reader is the other endpoint of that group's ray. The coefficients and their order are read from the grid. The affine relation is used on the actual prefixes in this sufficient condition.

For other groups [a more general certificate](certificate.md) gives a sufficient pretest on the actual pieces and an option for arbitrary preferences with an additional query charge. In particular a group can agree on the public cells and disagree on everything subsequently revealed.

One may run the ordered procedure for a proposed order and verify the result from the actual table. No input promise is needed to accept a success. The ordered version uses private readings in the current cutter, the reference $\mu$ and the endpoint reader, keeping prefixes on each original award. Only the final prefix per award needs publication. Its current value in the next cutter's measure can be read from the moving boundary and the already public original cells. Thus all local cuts together use $O(k^2)$ individual queries including final verification. The grid costs $O(k^2q)$.

## A certificate on actual pieces

Write $P_j$ for the initial awards. For each active reader $i$ in a group $G$, put
$$
 M_i=\min_{j\in G} v_i(P_j),\qquad
 D_i=\max_{j\in G} v_i(P_j)-M_i,\qquad
 b_i=M_i-\max_{h\notin G}v_i(P_h).
$$
If the local minimum and envy conditions hold, $b_i\ge0$, and each cutter gift is worth at most $b_i$ to each active $i$, all active comparisons hold. The cutter readers need only value their own shares at least as much as every other award. This follows when they agree with $\mu$ on the initial grid and the shares of $Y$. It also follows by checking the actual awards. Every surviving active award is a subset of its original $q$ cells.

For a quantitative bound let $I$ be the active buyers in nonsingleton groups, so $R=|I|$. For each $i\in I$, denote by $Y_i$ all material trimmed from the original award whose surviving part she finally holds. Then $v_i(Y_i)\le D_i$. The following two bounds on the actual pieces suffice, with any $K\ge1$.
$$
 \mu(Y_i)\le K v_i(Y_i)\quad(i\in I),\qquad
 v_h(Z)\le K\mu(Z)
 \quad\text{for every active }h\text{ and each cutter gift } Z .
 \tag{1}
$$
For example they follow from $K^{-1}\mu\le v_i\le K\mu$ on all subsets, an optional stronger hypothesis. Each cutter gift costs an active observer at most $K^2\sum_{i\in I}D_i/m$. Thus the actual certificate holds if this is at most $\min_i b_i$. A successful allocation need not meet this conservative estimate.

## A grid condition guaranteeing the margins

For each active reader $i$ define the strength $r_i$ and direction $z_i$ from the measured cells,
$$
 a_{it}=N v_i(C_t)-1,\qquad
 r_i^2=N^{-1}\sum_t a_{it}^2,\qquad z_{it}=a_{it}/r_i .
$$
Rows with $r_i=0$ are in the cutter group in this theorem. If all are there, any equal-count assignment works. Each active group $G$ has a center $w_G$ of mean zero and mean square one. The cutter group's center is zero. Write $d$ for the rank of the centers. For $L\ge1$ and $0<g\le1$, assume
$$
 \lVert w_G\rVert_\infty\le L,\qquad
 N^{-1} w_G\cdot w_H\le1-g\quad(G\ne H\text{ active}),\qquad
 \lVert z_i-w_G\rVert_\infty\le\eta_i\le g/(16L)\quad(i\in G).
 \tag{2}
$$
For exact rays take $\eta_i=0$. For pairs one can use one member as center. Suppose
$$
 q\ge \min\left\{\frac{96(d+1)L^2}{g},\
                   \frac{4096 L^4}{g^2}\log(16k^2)\right\}.
 \tag{3}
$$
Then some equal-count whole-cell assignment has
$$
 b_i\ge\frac{r_i g}{8kL},\qquad
 D_i\le\frac{2r_i}{k}\left(\frac{L}{q}+\eta_i\right)
 \quad\text{for all active readers}.
 \tag{4}
$$
Combining with (1), the following condition suffices for completion, with $r_{\min}$ the least positive strength,
$$
 16 K^2 L\sum_{i\in I}r_i\left(\frac{L}{q}+\eta_i\right)
 \le m g r_{\min}.
 \tag{5}
$$
For exact rays, (5) requires just
$$
 q\ge\frac{16 K^2 L^2}{mg}\sum_{i\in I}\frac{r_i}{r_{\min}} .
$$
The same order applies with $\eta_i\le L/q$ if the constant is doubled and the local rule still holds. No minimum gap between successive strengths on a ray is used.

For a group without a certified internal rule, (4) alone gives no release. Agreement of normalized deviations on public cells does not imply agreement after a cut. For exact affine rays the grouping and order follow by testing positive proportionality of the measured deviations. For groups of size two or three use a given grouping or search over eligible groupings. For a mixed promise use a supplied grouping or one identified by the separated centers. The grid search can maximize $\min_i b_i-K^2\sum_{i\in I}D_i/m$ over assignments for the chosen grouping, using raw quantities only. Under uniform density bounds and correct local rules this suffices. Only one physical trial is charged here. The probability estimates are used solely to show existence.

## Proof of the grid condition

First assign cells to groups. Write $n_G=|G|$ and $\bar w=k^{-1}\sum_G n_G w_G$. Use fractions
$$
 F_{tG}=\frac{n_G}{k}\left(1+\frac{w_{Gt}-\bar w_t}{2L}\right).
$$
They are nonnegative with row sums one and column sums $qn_G$. Per recipient the fractional score for center $w_H$ in group $G$ is $\sum_t w_{Ht}F_{tG}/n_G$. For active $H$, its own group beats each other group by at least $qg/(2L)$ in this score, by subtraction and (2).

Put $b=qg/(16L)$. Seek an integral selection of $qn_G$ cells per group changing each group mean for each center by at most $b$. Next sort a group's cells by its own center, form successive blocks of $n_G$ cells, and give one cell per block to each recipient in the group. Seek permutations with every recipient's score for each center within $b$ of the group mean.

**For the group's own center, the spread is at most $2L$ for every choice of permutations.** The sum of the block ranges telescopes to at most the full range. This is the reason for the particular sort order.

### Using the rank of the centers

For the first term of (3), use [the transportation rounding argument](cost.md) on the columns for groups. The argument with prescribed counts $q$ works verbatim with integer counts $qn_G$. At most $2d+2$ fractional entries remain in a column when its equations are dropped. Thus the error per recipient in any group mean is at most $(2d+2)L/n_G\le b$. For the second step use the [recursive halving argument](cost.md#balance-the-rest-with-an-error-independent-of-their-number) on all the sorted blocks in this group. When splitting a group in two, preserve the count from each block, with at most $2d$ fractional decisions to round at each split. The successive errors in the mean sum to at most $6dL\le b$ along any path. Both stages are numerical.

### Without a rank bound

For the second term of (3), use [alternating-cycle rounding](../parallel/exact.md#rounding-without-changing-the-cell-counts) on cells and groups with their integer totals. For one column $G$, a nonnegative part $x$ of $w_H$ or $-w_H$, and $|\theta|L\le1$, the rounded indicators $X$ satisfy
$$
 \mathbb E\exp\left(\theta\sum_t x_t(X_{tG}-F_{tG})\right)
 \le\exp\left(\theta^2\sum_t F_{tG}x_t^2\right)
 \le\exp(\theta^2 qn_G L^2).
$$
On a cycle the product of the exponential factors in the cited proof is concave in the signed increment at the two entries of this column. Randomizing to preserve the mean and using $e^y\le1+y+y^2$ for $|y|\le1$ gives the display. Take $|\theta|=g/(64L^3)$ and test error $n_G b/2$ in each direction on each of the two parts. Each probability is at most $\exp(-qn_Gg^2/(4096L^4))$. The union over at most $4k^2$ tests has probability at most $1/4$.

For the second step use independent uniform permutations across blocks. For each label and center the score has expectation the group mean. A centered summand has magnitude at most $2L$ and variance at most $L^2$. Using the same exponential inequality at $|\theta|=g/(32L^3)$ gives error at least $b$ in either specified direction with probability at most $\exp(-qg^2/(1024 L^4))$. A union over $2k^2$ tests leaves a successful choice. These estimates also cover the cutter group, where the sort order is arbitrary.

### Return to physical units

Each score differs from its fractional target by at most $2b$. An active center prefers every own-group label to every foreign one by at least $qg/(2L)-4b=qg/(4L)$. Replacing the center with $z_i$ loses at most $2q\eta_i$ in a comparison. Within a group the spread is at most $2L+2q\eta_i$. Multiply by $r_i/(kq)$ to obtain (4).

## What this buys and where it stops

The [earlier grid theorem](../parallel/exact.md#exact-allocation-from-separated-directions-on-a-measured-grid) excludes even one pair of coincident active directions. Here the number of groups, the group sizes and the number of different positive strengths can all grow. For one direction there is a [sharper deterministic construction](free.md#a-scale-free-alternative-when-more-cuts-are-allowed). For a common payment region but very different rankings of the initial awards, [the price approach](sliver.md) may succeed instead.

Conditions (1), (2) and (5) matter. Concentrated deviations, costly trimmings, a reader with extremely small relative strength or a large cluster with no internal trimming order may defeat the proof. A terminal success can afford $q=O(k)$. A failed cubic trial cannot be repeated at every child under the same accounting. One trial at the root followed by the existing protocol preserves its conditional cubic bound and retains that entire fallback.

[Finite checks](check_groups.py) test the assignment and composition on explicit grids and check the error estimates. They do not establish the existence estimates for arbitrary growing populations.
