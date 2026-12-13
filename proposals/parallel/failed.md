# A forced scalar history where exact completion is cheaper than a directed split

**Result.** There is a single class of strictly positive, almost uniform profiles with a measured entrance and tied earlier holdings on the complete graph. The [ordinary scalar implementation](../physical/scalar.md) reaches the high stop on every one of them if run as specified below. It can use any legal initial vertices of its private rounding routine. Let $B=\lceil k^{19/20}\rceil$ and $b=\lfloor B/16\rfloor$ for sufficiently large $k$. Even with the resulting observations given for free, the worst-case deterministic costs in individual Robertson–Webb queries are as follows.

| Required physical output | Additional queries |
|---|---:|
| Exact complete envy-free division | $\Theta(k^2)$ |
| A [directed split](../physical/directed.md) of minority at least $b$ with a **positive remainder** | $\Theta(k^2 b)$ |

The more expensive lower bound permits choosing the matching, the groups, the direction and the size of the positive remainder, however small. It does not require a prescribed offer, an assignment price, a uniform cap or a specific sign test. The upper bound applies at the usual inverse-polynomial child tolerances. The exact upper bound uses no market, private rounding or numerical prices. It can also run *before* the expensive history.

Thus a high-rank solver that can **finish outright** has a genuine extra freedom. This example proves no lower bound above cubic for envy-free division. It also gives no lower bound on procedures allowed to finish outright beyond the first line of the table.

## A common class for both tasks

Take $k$ buyers, one anchor $0$ and $k-1$ indexed buyers $1,\ldots,k-1$. The initial physical piece is $[0,1]$ with length measure $\mu$. Choose
$$
 t=k^{-4},\qquad \beta=k^{-4},\qquad \delta=\beta t,\qquad \lambda=10^{-3}.
$$
There are $k-1$ consecutive public cells $J_i$ of length $t$ and a final bulk interval $C$ of length $1-(k-1)t$. Give all cell seams, masses and the uniform anchor for free. Work in raw units
$$
 V_0=\mu,\qquad V_i(E)=\mu(E)-\beta\mu(E\cap J_i)\quad(i>0).
$$
Call this unmodified profile the base. The cell $J_i$ is the place where reader $i$ values length slightly less than all other readers. We call it the dent of $i$.

Allow a perturbation of **at most one** nonanchor buyer on **one** initial cell, possibly $C$, by adding any density of absolute value at most $\lambda$ and integral zero there. There is no disclosure of the buyer, cell or perturbation. The same old holdings can be taken to be zero, with every comparison open. Use $V_i$ also for the resulting measures. Row normalization by the common indexed total $1-\delta$ changes no preference. The normalized densities are between $0.99$ and $1.01$. The normalized row rank is $k$, already on the given cells, by subtracting the anchor after undoing the scalings.

The measured statistic $D$ equals one half on the union of the $J_i$ and zero on $C$. Write $T=(k-1)t$. The means in normalized units are $T/2$ at the anchor and $(T-\delta)/(2(1-\delta))$ elsewhere. Their gap is
$$
 \frac{\delta(1-T)}{2(1-\delta)}>\frac{\delta}{4}.
$$
This meets the [measured entrance](../compiler/entrances.md#obtaining-the-invariant-at-a-genuine-entrance) with a singleton side. The contrast used for that entrance is public and all fixed entries are tied. The statement is at this entrance. We do not claim that a particular upstream trial has to create it.

## Actual failed tests

Use the [scalar rule](../physical/scalar.md#realize-two-binary-choices-before-making-grants) with the anchor first in the reader order. Each attempt first splits at rate $D$. On failure retry this same split, or start an offer attempt at overrun with this same first split. Follow the [private-block lemma](../../manuscript/sections/app5.tex#L315-L333) as written, first taking a vertex on the current public cells with just the listed mass constraints, freezing every integral cell, and only refining fractional cells. No extra probes or preprocessing of untouched cells are included. Tests of unlisted rows use the resulting public seams. Arbitrary vertex choices, legal marks and allowed successive refinements of the fractional cells work.

Call an unlisted indexed reader untouched if her cell is still one initial cell and was never refined. At the initial vertex of a trial the columns of all such cells on the listed rows coincide because all foreign masses equal $t$ in raw units. At most one of them is fractional. Otherwise an opposite infinitesimal change of their two fractions preserves every constraint and contradicts extremality. All other untouched cells are frozen whole on one side or the other. No part of $C$ is refined since its requested fraction is zero.

If $Y$ is the chosen part, the anchor ensures $|\mu(Y)-T/2|\le e_f/4$. An untouched reader whose cell is frozen, except possibly the one perturbed reader, has raw mass error
$$
 V_i(Y)-(T-\delta)/2
   =\mu(Y)-T/2-\beta(\mu(Y\cap J_i)-t/2).
$$
Its magnitude is at least $\delta/2-e_f/4$, greater than the ordinary threshold $e_o$ in [the list rule](../compiler/rounding.md#state-on-one-physical-piece). Normalizing can only increase it. Before the high stop fewer than $B$ readers are listed and fewer than $B$ previously untouched cells can have been exposed, leaving such a failure at **every** trial. One reader joins the list at each failure, even on a budget overrun. No attempt completes the first split. The stop therefore follows after $B-1$ failures on this very piece.

**What the archive discloses.** The history can be charged in full to the scalar procedure, but give it to the downstream solver for free. On the base run the number of query endpoints of any one row inside the dent cells during this history is
$$
 O\big(B^2 k^{1/100}\big)=o(kb).
$$
In a trial with $R$ listed rows, a vertex has at most $R$ fractional cells. The block count is constant for the prescribed precision. Each cell gets at most $2^\ell$ leaves with $\ell=\max(1,\lfloor\log_2 k/100\rfloor)$, with a constant number of marks or readings per row per node. Publication and testing add $O(R)$ endpoints per row per trial. Sum over the $B-1$ trials. This count includes private probes. No query endpoint in the interior of $C$ is needed. All transcripts used in the lower bounds below preserve these observations, hence also the selected vertices, newly appended readers and running statistic.

A different protocol may ignore this history or choose different preliminary tests. The lower bounds hold even starting from the original public data, since the private-probe arguments charge each extra probe in the same manner. The assertion about compelled failures is specific to the stated implementation.

## Direct completion with no market

1. Assign the whole dent cells to the $k-1$ indexed labels by a fixed derangement. Fill each label to total length $1/k$ from $C$, using the anchor. Read the boundaries publicly.
2. A regular row, including the anchor, weakly prefers every label except possibly the one with its dent. If any reader sees a value other than the base prediction, there is just one such reader. Give her a true favorite. If nobody deviates the original matching works.
3. Match the remaining readers to the remaining labels avoiding each one's dent. There are at least two remaining readers and the forbidden entries form part of a permutation. Any two rows jointly see all labels, which gives Hall's condition.

All comparisons are exact and the cake is exhausted. The charge is $O(k^2)$ even with publication. In fact only one common inequality is important here. Each regular row sees at most the common filled length at any label and attains it whenever her dent is absent.

**Matching lower bound.** Run an arbitrary deterministic solver on the base and name its awards $Y_i$ by returned owner. For exact completion let $m_i=\mu(Y_i)$. Comparing a smallest holder to a largest gives $\max m_i-\min m_i\le\delta$. Every award has $C$-mass at least $1/k-\delta-T\ge1/(2k)$ for large $k$.

For a given nonanchor reader $h$, subdivide $C$ at every endpoint used in that reader's probes, arguments and replies. There were no interior endpoints there during the history. If there are fewer than $k-1$ subintervals, some $Y_j$, $j\ne h$, has no strict majority on any one of them. Indeed a subinterval can identify at most one strict majority. In every subinterval add $\lambda$ to the density of $h$ on $Y_j$ and subtract the compensating constant on its complement. Its magnitude is at most $\lambda$ by the lack of a majority. This is one admissible perturbation of one row on $C$ and leaves every query answer unchanged. Strict positivity preserves cut responses. The reader's own value cannot rise and the rival gains at least $\lambda/(2k)$, more than the previous lead of at most $2\delta$. This contradicts exactness. Each such reader needs $\Omega(k)$ individual queries.

## A sharp lower bound with a positive remainder

Keep the same base. For any proposed directed split let $Y_i$ again be the actual award held by reader $i$, $W$ the residue, $w=\mu(W)>0$ and $m_i=\mu(Y_i)$. Require for nonempty $A,B'$ partitioning the readers and some $0\le s\le1/16$
$$
 V_i(Y_i)-V_i(Y_j)\ge-s V_i(W)\quad(i,j),\qquad
 V_i(Y_i)-V_i(Y_j)\ge(1-s)V_i(W)\quad(i\in B',\ j\in A).
$$
The relaxed $1-s$ includes a closed edge whose surviving witness beats the rival by the full remaining value and whose current holder trails the witness by at most the allowed error. A chain can be followed before applying this last shortfall. All input comparisons start open. This interface requires physical comparisons on the final table and permits every $w>0$.

For $i>0$ write $x_{ij}=\mu(J_i\cap Y_j)$, and $x_{0j}=0$. For a crossing pair $i\in B',j\in A$ put $d=m_i-m_j$. Adding their two comparisons and dropping own dent terms gives
$$
 \beta(x_{ij}+x_{ji})\ge [(1-s)(1-\beta)-s]w\ge 3w/4.
$$
Separately the reader with the smaller award gives $\beta\max(x_{ij},x_{ji})\ge |d|-s w$. Combining,
$$
 \beta\max(x_{ij},x_{ji})\ge (|d|+w)/8 .
$$
Pick a maximizing positive term $x_{\ell r}$ and call it the donation from dent $\ell$ to label $r$. Different crossing pairs select different ordered pairs $(\ell,r)$.

Rank all labels by length, resolving ties in fixed order. Use crossing pairs with at least one label in the first $\lfloor k/2\rfloor$ **largest** labels. If both groups have at least $b$ buyers then there are at least $\lfloor k/2\rfloor b/2$ such pairs by counting the crossing neighbors of each top label and dividing by two.

For each such pair consider every reader $h$ among the bottom $\lceil k/2\rceil$ holders, excluding the anchor and the two endpoints of the pair. Her own length is at most $\max(m_i,m_j)$. Since $h\ne\ell$, she sees ordinary uniform mass on $J_\ell$, but she might discount a dent in the rival's award. Explicitly her advantage satisfies
$$
 V_h(Y_h)-V_h(Y_r)\le |d|+\beta x_{hr}.
$$

The term $x_{hr}$ could be much larger than the chosen donation. Simply ignoring it would be wrong, especially when $w$ is tiny.

**Replace the donors, keeping the destinations.** For a fixed destination $r$ with $D_r$ selected donations, keep the largest $d_r=\min(D_r,\lfloor k/4\rfloor)$ selected terms. For the $a$th of them in decreasing order, use instead the $a$th largest **actual** $x_{\ell' r}$ among all indexed rows. This replacement can increase but never decrease the size. Distinct kept terms use distinct $(\ell',r)$. Retain the bound $|d|$ of the original crossing pair. A constant fraction of all selected terms is kept, because $D_r\le k-1$.

For any bottom-half observer $h$ outside the first $\lfloor k/4\rfloor$ donor ranks at $r$, excluding the anchor and the endpoints of the original pair, $x_{hr}\le x_{\ell' r}$. There are $\Omega(k)$ such observers. Writing $x=x_{\ell' r}>0$, we get
$$
 V_h(Y_h)-V_h(Y_r)\le |d|+\beta x,\qquad |d|+w\le8\beta x.
$$

Subdivide $J_{\ell'}$ at the probe endpoints of this observer, **including all available history**. If $Y_r$ has no strict majority in any subinterval, use the same density perturbation as for the exact lower bound on this one dent cell and this one observer. The rival gains $\lambda x$, the own value cannot rise and the new allowed shortfall is at most $s(1+\lambda)w$. For large $k$ this is impossible since
$$
 |d|+\beta x+s(1+\lambda)w\le9\beta x<\lambda x .
$$
Every observation, including the measured statistic and the whole path of earlier failed trials, is unchanged. The altered density is still strictly positive and all seam masses persist. In particular this argument does not require the alternative profile to admit the same economic reason for the allocation.

Each surviving donor-destination pair thus requires a majority subinterval for each of $\Omega(k)$ observers. For a fixed observer, pairs with different donors use different dent cells. Pairs with the same donor and different destinations cannot share a majority subinterval. There are $\Omega(kb)$ kept pairs and hence $\Omega(k^2 b)$ subintervals summed over the rows. Subtract the $O(k^2)$ original cells and $o(k^2 b)$ contributions of the entire high history. At most two endpoints per individual query prove the asserted additional lower bound. This is why no fixed lower bound on $w$ is needed, but strict positivity of $w$ matters.

## Physical upper bound for the directed task

Put $a=k-b$. For a required $s>0$ bounded below by a fixed inverse power, set
$$
 w=\frac{\delta}{4a},\qquad M=\frac{1-w}{k}.
$$
Choose any $b$ indexed buyers for $B'$ and let $A$ be the others. Allocate every $J_i$ with $i\in B'$ in $a$ equal lengths among the $A$ holders. Assign every remaining dent whole by a derangement of the indexed $A$ buyers. Top up each label from $C$ to length $M$, leaving a length $w$ there. All top-ups are positive since even the whole combined dent length is less than $M$. Use the anchor to cut lengths and record all endpoints. In the base, every buyer avoids her own dent and reaches value $M$. No rival exceeds this, and each $B'$ buyer beats every $A$ label by $\delta/a=4w$.

Read and check against the predictions in each row on all these intervals. If some measured dent subpiece deviates, the one possibly disturbed cell is known. Exclude its owner from $B'$ and repeat the construction once with a new set of $b$ indexed buyers. Keeping that cell intact restores its exact mass. There can now be no deviations. The number of published cuts in these operations is $O(kb)$, hence the individual cost is $O(k^2 b)$.

If instead some bulk subpiece deviates, we know the unique exceptional reader. Recut $C$ only, treating the prescribed top-ups and the residual length as constant rates relative to $C$. Use [private blocks](../../manuscript/sections/app5.tex#L315-L333) for the anchor and exceptional reader to error $\epsilon=s w/16$ per color in $C$-normalized units. There are $2(k+1)$ moments with two active rows per color. At depth $\lfloor\log_2(k)/100\rfloor$ a constant number of blocks costs $O(k^2)$ including publication. Every other row is uniform on the bulk. Each new value in raw units is within $\epsilon$ of its target. Thus the shortfall is at most $2\epsilon\le s(w-\epsilon)$, and the protected direction retains $4w-2\epsilon>w+\epsilon$. The residue is positive throughout. The choice of $s$ can be the one for [one-way completion](../physical/directed.md).

The construction uses no assumption that a discrepancy can be detected without public readings. If the one possible perturbation is invisible on these pieces, the actual comparisons already pass.

## Robustness to multiple hidden changes

The same bounds hold if up to $b$ indexed readers are disturbed on up to $b$ dent cells, in addition to one possible bulk exception. Allow any pattern inside that submatrix subject to the density bound and preservation of each cell total. The scalar failure count only loses a further $b$ possible witnesses per trial. The lower bounds still hold by restriction to one disturbed entry. Exact completion uses each dent whole, so only the bulk exceptional row can see a different bundle value.

For the directed upper bound, predivide **any $2b$ candidate dent cells** into $a$ equal lengths each and record all the values, at cost $O(k^2 b)$. At least $b$ candidates have the predicted values in every row on every part. Select those $b$ owners for $B'$ and match each chosen cell's parts one to each member of $A$. Use all the other cells whole, including the unsuccessful candidates. Handle a possible bulk perturbation exactly as before. A preliminary failure never counts as an edge deletion.

In fact, for the direct exact completion alone one can drop the limits on hidden changes within the dent cells entirely, provided the public cell totals stay fixed. The fact that none of those cells needs to be split is decisive.

## What this changes

- A history can force a long sequence of real adaptive failures while revealing nothing about the bulk interval. A shortcut using only unions of the recorded pieces cannot solve the positive-tail problem here, even with the option of choosing the groups after all measurements.
- The same negative deviations which force the tests make whole-cell assignment easy. They point to labels a reader should avoid. A practical exact test is to form a small collection of public bundles, read all their outcomes, and check the graph of actual favorites for a perfect matching. The cyclic assignment above proves this works on the specified family. As a general fallback test it would add a branch.
- On arbitrary inputs no promise controls the common bulk or the pattern of measured cell masses. The example establishes the distinction between a directed split and an exact finish, and gives no general retirement under the last-use rule.

[Finite checks](check_failed.py) test the failure magnitudes, the cyclic assignment and arbitrary exceptional favorite, both versions of the directed split, and the donor replacement and perturbation constants. The lower bounds rely on the proof, not on these examples.
