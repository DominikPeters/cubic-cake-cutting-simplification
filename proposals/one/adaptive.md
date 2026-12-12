# An adaptive release with two arbitrary outside readers

The [preset partitions obstruction](repricing.md#why-a-predetermined-menu-cannot-finish-the-job) fails as soon as we use the conflicting readers to place new boundaries. In fact the following construction gives **zero** shortfall on the entire obstructing family, including arbitrary concentration or null regions on the spare. It uses $O(k)$ individual queries beyond the existing table. There is no recursive trial on this spare.

The strongest version handles **two completely different outside measures** with at most one transfer after the reference cuts. The two readers have three options. If they both insist on the same one, move cake out of it until the first reader becomes indifferent. A choice of which of the two ordinary grants the core sees is essential. A second version handles any number of outsiders using one common measure.

## Scope

Use the [mixed graph](exchange.md#frozen-entrance), allowing group $X$ to have $a\ge2$ members and $a$ labels $B_X^1,\ldots,B_X^a$. Group $Y$ still has two. There are $k-a-2$ core readers and $k-a-4$ heavy labels. For a dense example take $d>\max(6,a+1)$ and $100d\le k-a-4$. The local result uses only the following incidence and fixed-value data, given **after** returning the whole working piece to the common destination and freeing the new spare $V$.

* Every core reader sees every heavy label. The only extra incidences are those of $r$ at $L_X,L_Y,B_X^1,B_Y^1$, of $i$ at $L_X,L_Y$, of $j$ at $L_Y$, and of $i'$ at $L_X$.
* Each member of group $Z$ sees $L_Z$ and every $B_Z$ label, for $Z=X,Y$.
* After subtracting row constants the only nonzero entries are $\varepsilon_0$ at $L_Z$ for each member of $Z$, and $\delta_0,-\delta_0+\tau$ at $L_X,L_Y$ for $i$. Assume $0<\tau<\delta_0<\varepsilon_0<F/(2k)$. The example permits this regime with arbitrarily small $u_0/\varepsilon_0$.
* Every core and $Y$ reader values the spare by $\mu$. When $a=2$, allow two arbitrary measures $\nu_1,\nu_2$ in $X$. For larger $a$ use one common outside measure $\nu$. Every measure is nonatomic and values $V$ at $F$. No density comparison is needed.

The last assumption is a sufficient condition. To try the construction use the named outside readers and one reference for the core, then verify the resulting actual matching on the required incidences, just as in [the spare pass](repricing.md#one-ordinary-pass). A protocol need never decide equality of two measures. When there are additional disagreements, a failed check gives no permission to install the changes.

## Construction

Set
$$
 h=\frac{F-(a+2)\varepsilon_0+\delta_0}{k},\qquad b=h+\varepsilon_0.
$$
These choices give $h>\delta_0$, $b>F/k$, and the following initial reference budget exactly exhausts $V$.

| What to cut | $\mu$-value |
|---|---:|
| One grant per heavy label | $h$ each |
| An initial grant $L$ for $L_X$ | $h-\delta_0$ |
| A grant for $L_Y$ | $h$ |
| Two grants for the $B_Y$ labels | $b$ each |
| A pool $P$ for the $B_X$ labels | $ab$ |

Choose $P$ first. Cut $V$ into $k$ consecutive parts of equal $\mu$-value. Read their values in the first outside measure ($\nu_1$ or $\nu$) and take a cyclic run of $a$ consecutive parts with largest sum. Some run has value at least $aF/k$ by averaging the $k$ sums. Extend that run forward to $\mu$-value $ab$, then make the remaining reference grants on the complement. Work with recorded intervals, including any null stretches. The preliminary cell ends can now be forgotten. The pool wraps at most once.

## Two readers with unrelated valuations

Split $P$ by $\mu$ into grants $A,D$ of value $b$ each. Their eventual names $B_X^1,B_X^2$ can be chosen at the end because both outside readers see both grants and their two fixed offsets coincide. In each of the two rows the scores of the three options are
$$
 \nu_s(A),\quad \nu_s(D),\quad T_s=\varepsilon_0+\nu_s(L).
$$
If there are distinct favorites, match the two readers to them. Otherwise they must have the same **unique** favorite $J$. Call the remaining ordinary grant with largest $\nu_1$-value $D'$, breaking ties by order. Let $O$ be the third option. Write $w_s$ for the three displayed scores in row $s$.

Move a prefix from $J$ to $D'$. Have each reader mark on $J$ the target
$$
 d_s=\min\{(w_s(J)-w_s(D'))/2,\ w_s(J)-w_s(O)\}.
$$
Ignore infeasible targets and take the earliest attained mark. The first difference decreases by twice the value moved and the second by exactly that value.

* If $J$ is ordinary, both targets fit since $w_s(J)=\nu_s(J)$ and all three scores are nonnegative.
* If $J=L$, then $\nu_1(D')\ge\nu_1(P)/2\ge F/k>\varepsilon_0$. Therefore $w_1(J)-w_1(D')<\nu_1(L)$ and the first mark fits.

For each reader the value moved is at most its target. This holds even for an infeasible mark, since the whole source is worth less than that target. Both still maximize at $J$, and an attaining reader can take a different favorite. Give the remaining $J$ to the other reader.

The transfer only needs one attaining reader to be indifferent. No strict ordering of cut positions for equal masses is used. This supplies two distinct favorite options, and exactly one of the following completions.

| Options taken by $X$ | Visible $B_X^1$ | Assignment of remaining light labels |
|---|---|---|
| Both ordinary grants | Show the smaller by $\mu$ | $i$ takes $L_X$, $r$ takes $B_Y^1$, and $Y$ takes $L_Y,B_Y^2$ |
| $L_X$ and one ordinary grant | Show the unused ordinary grant | $r$ takes $B_X^1$, $j$ takes $L_Y$, and $Y$ takes both $B_Y$ labels |

All remaining core readers take heavy labels. In the first row $L$ has stayed intact and the two ordinary grants still have total $\mu$-mass $2b$. The visible one has at most $b$. In the second row the unused ordinary grant has at least $b$. Indeed a shrunken ordinary favorite is always taken by an outside reader. When $L$ shrinks, both ordinary grants have at least their original mass. These are exactly the inequalities needed by $r$. In the first row $i$ gets value $h$ at $L_X$. In the second row $i$ gets $h$ at a heavy label, and $L_X$ is worth at most $h$ to it. Every $Y$ option is worth $b$ to its own group and all other matched core readers obtain favorites of value $h$.

The transfer also allows reader-specific fixed offsets at $L$, provided the ordinary offsets are equal within each outside row and at least one target fits. Subtract the common ordinary offset before computing $w_s$. The only transfer comparison uses differences of scores. The proof uses just two facts about the remaining graph. Whenever both ordinary grants are occupied, the exterior has a favorite matching with $L_X$ at its initial reference value and the visible grant worth at most $b$. Whenever $L_X$ is occupied by an outsider, the exterior has a favorite matching taking the visible grant at value at least $b$, with $L_X$ no larger than initially. Thus the local transfer also works with other exteriors providing these two guarantees. If different exterior readers compare the visible grant in unrelated measures, checking those guarantees is a genuine additional problem.

## A group with a common measure

Divide $P$ into $a$ pieces of equal $\nu$-value $m=\nu(P)/a$. Let $t=\varepsilon_0+\nu(L)$ be the value to $X$ of receiving $L_X$ with its initial grant. We have $m\ge F/k>\varepsilon_0$. The $\mu$-values of the $a$ pieces average $b$.

### If $m\ge t$

Put a piece of **minimum** $\mu$-value at $B_X^1$ and distribute the others to the remaining $B_X$ labels. Match the $X$ readers to those labels. Keep $L$ at $L_X$. Assign $i$ to $L_X$, $r$ to $B_Y^1$, and the $Y$ readers to $L_Y,B_Y^2$. All other core readers take heavy labels.

Every member of $X$ receives a favorite. Each $Y$ option has total value $b$. Reader $r$ sees at most $b$ at $B_X^1$ and receives $b$. Reader $i$ values $L_X$ at exactly $h$ after the old offset. All other options for an ordinary core reader have value at most $h$.

### If $m<t$

Put a piece of **maximum** $\mu$-value at $B_X^1$ and leave it unchanged. Match $r$ to that label. For each other $B_X$ label, move from $L$ an additional piece of $\nu$-value
$$
 \Delta=(t-m)/a .
$$
These disjoint cuts exist because $t-m=\nu(L)+\varepsilon_0-m<\nu(L)$. Assign the remainder to $L_X$. The $a$ members of $X$ now take $L_X$ and the $a-1$ other $B_X$ labels. Assign $j$ to $L_Y$, the $Y$ readers to both $B_Y$ labels and the other core readers to heavy labels.

In $X$ the occupied options all have value $t-(a-1)\Delta=m+\Delta$, exceeding the value $m$ at $B_X^1$. Reader $r$ receives at least $b$, covering $B_Y^1$ as well. The other $B_X$ labels need no core upper bound, since **no core reader sees them**. Shrinking $L$ can only reduce its appeal to $i$ and $i'$. In particular $i$ compares its heavy grant of $h$ with at most $(h-\delta_0)+\delta_0=h$ and $h-\delta_0+\tau<h$. Reader $j$ receives $h$ and both $Y$ readers receive $b$.

## Consequence and limits

Every grant is physical and the matched entries are exact favorites on the frozen graph. All assertions use weak inequalities at ties and only actual values of marked intervals. Neither inverse uniqueness nor positive density is used. With the entire working slot free, [the two signed orders](repricing.md#signed-progress-on-the-new-base) apply on $B=C\sqcup R$ as before. Freeing the host solves a local problem. The global protocol still needs to pay any selected graph change.

The auxiliary run and grant construction takes $O(k+a)$ marks and evaluations on recorded pieces. At most three distinct readers are needed for the cuts. In a trial with no promises on the other measures, check every affected incidence using its own recorded value. The ordinary pass on the complement keeps the original block order. The two parts of the pool, its redistribution and the transfers from $L$ require $O(a+1)$ extra exposed ends, within $O(m_j)$ in the stated dense case since $a<d_j$. Publish those ends if necessary. The temporary $k$ equal cells need only two readers and are never passed as separate grants to an older audit. Thus the shortcut has the same launch allowance.

With $a=2$ this includes every two-reader perturbation in the finite-menu argument. For $a>2$ the second proof uses a common outside valuation. The pair argument relies on the fact that failure to match two readers to favorites forces a single common strict favorite. Larger groups can have more complicated deficiencies. If the core reads additional labels, taking the minimum no longer bounds every visible offer, and augmenting the other grants can break the core inequalities. With [one extra core incidence](visibility.md), fixed exterior grants can force unbounded precision costs. An [alternative redistribution](surplus.md) solves that example using the remaining pool. The result neither assumes that the entire mixed example occurs in the full protocol nor proves that general mixed inputs admit this repair.

[Exact checks](check_adaptive.py) exercise both assignments, discontinuous densities, cyclic runs, ties, empty-value regions and alternative legal replies on plateaus.
