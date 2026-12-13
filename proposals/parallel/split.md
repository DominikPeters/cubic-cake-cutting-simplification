# A single round of separating choices at high rank

**Claim.** There is a substitute for the [iterated high-rank ballots](../compiler/ballots.md) under the physical compiler's assumptions. It uses at most one round in which a winner chooses among options at a label. It makes a bounded number of calls to the [ordinary variable-precision allocator](../../manuscript/sections/app5.tex#L368-L377), with fixed precision exponents. For the high-rank part the bill is $O(k^2 b)$ at the minority $b$ obtained, **without billing any deleted edge**. The whole physical protocol retains its conditional worst-case $O(n^3)$ individual Robertson–Webb bound. This is a proof proposal. The reduction in repeated calls comes with substantial new proof work.

The construction probes market utilities as soon as the ordinary list reaches $\lceil k^{.91}\rceil$. Variation in their ratios can create a split where only a small set of comparisons needs extra attention. Concentrated ratios permit transferring prices directly. A separate bounded list pays for difficult cuts on exceptional rows.

## 1. Probe on the unchanged residue

Take the [physical compiler](../physical/README.md#how-to-compose-the-physical-version), with all genuine refunds paid. Normalize positive rows on the current unspent $U$. The restored matching on the old holdings has shortfall at most $(1000k)^{-10}$ on open comparisons. Frozen rows have actual favorites. Let $0<\tau\le 1$ be a common lower bound for the child tolerances. Write $b_0=\lceil k^{.91}\rceil,\ B=\lceil k^{.95}\rceil$ and $p$ for the positive population. Use the usual bounded-size cutoff. All ties have a fixed order.

Move the ordinary high stop down to $b_0$, taking priority over a simultaneous budget overrun. Restore the actual entrance immediately and **complete a split on this residue**. The [running statistic](../compiler/rounding.md#two-consumers-of-the-statistic) at this stop supplies a gap $\Gamma_0=d/(k+1)$ with at least $\lfloor b_0/2\rfloor$ positives on each side. In particular $p\ge b_0$. Take a fixed integer $C_1\ge100$ so large that $\Gamma_0/4$ and $\tau$ are both at least $k^{-C_1/10}$. Set $C_2=100(C_1+100)$.

Partition the entire $U$ into two recorded pieces $G_1,G_2$ at equal rates, preserving their masses and the $G_2$ statistic moment to $\Gamma_0/1000$ by direct rounding. Each piece has value between $1/3$ and $2/3$. On $G_2$ the same two sets retain gap at least $\Gamma_0/2$ in normalized units. For $j=1,2$ measure the first $L_0=400C_j$ transitions of [the nested grids](bank.md#the-measured-markets) on $G_j$. No stack is paid out at this stage.

* If either bank has a transition among these with at least $\lceil k^{.94}\rceil$ departures from its median ratio larger than $k^{-C_j}$, take the first such bank for section 3 with $C=C_j$. This trigger implies $p\ge\lceil k^{.94}\rceil$, which suffices for the median and scale bounds.
* Otherwise take the aligned construction in section 2. First make offers on $G_2$ and payments on $G_1$ at precision $C_1$. If the exceptional boundary list there reaches $B$, restore everything and swap the uses of the two pieces. Make fresh offers on $G_1$ and pay on the already measured $G_2$ at precision $C_2$. Exactly one restart of this kind is possible.

In each branch first construct disjoint bonus awards for the buyers, with complete positive comparisons and a small genuine tail $W$. Use the ordinary main allocation on the old labels and the rest of the cake only **after** constructing these awards. Section 4 gives the composition.

## 2. If the ratios stayed concentrated

For an aligned attempt write $C$ for its precision exponent and $\Gamma\ge k^{-C/10}$ for its normalized offer-bank gap, using $\Gamma\ge\Gamma_0/2$ initially. Let $R=b_0$ in the first attempt and $R=B$ in the second. The two lists on the offer bank contain at least $\lfloor R/2\rfloor$ readers apiece.

Use
$$
 \alpha=k^{-20},\qquad w=k^{-C/2},\qquad \epsilon=k^{-C}.
$$
On the offer bank make an offer stock of rate $\alpha$, tail $W$ of rate $w$ and the remainder for the main allocation. Require mass errors at most $\epsilon$ and preserve the stock's $Q$ moment to that accuracy, in offer-bank units. Thus $w/5\le v_i(W)\le w$ and $v_i(\text{stock})\ge\alpha/5$ in $U$ units. Each stock mean changes by at most $2\epsilon/(\alpha-\epsilon)<\Gamma/8$. Use $z$ the original gap midpoint.

Make $p$ offers of each rate $(1\pm(Q-z)/2)/(2p)$ on the stock, to accuracy $\Gamma/(1000p)$ in stock units in the same $\Omega(R)$ designated readers of each sign, taking equal counts at most $R$. Use [private blocks](../../manuscript/sections/app5.tex#L315-L333) with $\max(1,\lfloor\log_2(k)/100\rfloor)$ levels and a sufficiently large fixed number of blocks. Every designated buyer prefers every item of the correct sign to every item of the other sign by at least $\Gamma/(8p)$ in stock units.

Value all the offers in units $u_i^0$ of the first payment market, converting that utility to the same $U$ units as the offers. It lies in $[1/(4k),1]$. Thus the [two-slot lemma](cycle.md#a-two-slot-lemma) applies with $g=\alpha\Gamma/(100p)$. It gives one bundle per buyer, subtractive prices $h_i$ and a partition with $\Omega(R)$ buyers per side with margin at least $g/[2(p+1)(p-1)]$ in these units. The prices can be translated to minimum zero. Each individual offer is worth at most $5k\alpha$ in any row in payment units, so the bundle price spread is at most $10k\alpha$ by comparison to a zero-price bundle. This is below $a/20$ for $a=10^{-5}k^{-.01}$.

Start with the bundles as grants and $-h_i$ as additive credits on the buyers' columns. Apply the [scalar transfer](bank.md#scalar-transfer-on-an-aligned-pair) with $\delta=\gamma=k^{-C}$ over the $L_0$ aligned transitions. Assign to the same buyer throughout. The loss from all approximate comparisons and dropping terminal credits is at most $10L_0 P k^{-C}+2\lambda^{L_0}\le 2\epsilon$ in $U$ units for sufficiently large $k$. The cross advantage in those units before the loss was at least $g/[8k(p+1)(p-1)]>10 w$. The first payment gives each holder at least $1/(9k)$ in $U$ units. The physical bonus is the whole bundle and all retained payments. Nothing is due from the unallocated remainder.

### Paying exceptional boundaries and handling the only restart

At a whole prefix there is no physical error. All fractional requests in an aligned attempt are known in advance since the debit transferred depends on the nominal spend. There are $O_C(k^{.94})$ requests over all layers. In the second attempt use ordinary direct rounding on each as in the bank lemma.

In the first attempt use a fresh [scalar list](../physical/scalar.md) on **all of $G_1$** across the fractional boundary requests. Start with one positive reader and statistic $1/2$. Test a requested split at ordinary error $e_o=k^{-2C_1}$ in the original normalized $G_1$ units. Require listed rows to error $e_f/4$, $e_f=e_o/(1000k^3)$, using private blocks on the boundary cell. Normalizing on that cell only strengthens this particular requirement. Skip rows null there. If every listed row is null there, give the cell provisionally to one arm of positive rate and apply the same tests. Publish the split, test in whole-bank units and on failure apply the [online update](../compiler/rounding.md#online-separation-proof) to the bounded split error function, extended by zero. Retry only the failed split. An accepted request costs at most $2e_o$ in any buyer's physical comparison, regardless of the cell's mass. Thus in the first attempt replace the physical rounding term in the scalar transfer estimate by $2L_0 e_o$ in bank units. This keeps the bound $2\epsilon$ for large $k$. It would be incorrect to require that a failure normalized only on an arbitrarily small cell produce a useful signal on the bank.

At list length $B$ stop before any further choice, restore $U$ and retain the newly measured statistic on $G_1$. Its listed means have separation at least $e_o/(20k^2)$ by the same online insertion estimate. Splitting a central gap by any other readers gives a gap at least $e_o/[20k^2(k+1)]\ge k^{-C_2/10}$ with $\lfloor B/2\rfloor$ readers on each side. Use this signal in the second attempt. The $G_2$ spending grids were built at the higher precision expressly for this event. The second attempt needs no further list.

The offer cost is $O(k^2 R)$ for $O(kR)$ moments and $O(R)$ rows per color. In the first attempt each boundary trial costs $O(kB)$ since $B2^{\lfloor\log_2(k)/100\rfloor}=O(k)$. There are at most $O_{C_1}(k^{.94}+B)$ trials including all failures. The total $O(k^{2.90})$ fits at $b_0$. In the second attempt all direct boundaries cost $O(k^{2.94}\log k)$ and are paid by the **new** minority $\Omega(B)$. Nothing was spent on the original compiler list above $b_0$. All assignments, labels and trials of an aborted attempt are provisional.

## 3. If a spread was found early

Use $C_*, D,N,L$ of [suffix.md](suffix.md) for the chosen $C$. Here $N$ is a precision exponent. Extend the measured sequence on that bank as in [suffix.md](suffix.md). It supplies grants $X_j$ and a near set at each column $j$. The supported signs are now the two sides of a threshold in $r_i^\ell$, with at least $\lfloor b/2\rfloor$ buyers of each sign. In this section use **bank units**, normalizing the spending bank to one in every positive row. Our small scales are
$$
 d_1=k^{-7N},\qquad \alpha_1=k^{-10N},\qquad
 w=k^{-30N},\qquad \epsilon=k^{-40N}.
$$

### Recovering the signal from unspent cells

Make a signal stock $S$ from the [unpaid whole cells](bank.md#the-utility-measurements-survive-in-the-unused-cells) at levels $\ell,\ell+1$. These are disjoint from all grants, including the future grants of the chain. They carry $2p$ functions with values in $[0,1]$ whose two families of maximal integrals are $(a/2)u_i^\ell$ and $(a/2)u_i^{\ell+1}$. Each is at least $k^{-2N}$, since $\ell\le D$. In particular $v_i(S)\ge k^{-2N}$.

Normalizing on $S$ preserves the ratio $r_i^\ell$. For two readers of opposite sign the ratio difference is at least $2\zeta/(100k)$. If all coordinates differ by at most $v$, the two maxima differ by at most $v$ each, so the ratios differ by at most $(1+2k/a)k^{2N} v$. As $\zeta\ge k^{-C_*}$, each cross pair differs by at least $k^{-3N}$ on some coordinate for large $k$. Apply the [finite scalar projection](banksignal.md#a-finite-scalar-projection) for all these pairs. The resulting recorded scalar $Q'$ has means differing by at least $k^{-4N}$ across every opposite pair. Their order need not follow the signs.

### All the choices are prepared at once

Split $S$ into a local allocation stock $M$ of rate $d_1$, option stock $T'$ of rate $\alpha_1$, tail $W$ of rate $w$ and the rest for the main allocation. Use direct moment rounding to error $\epsilon$ for each mass and the $Q'$ moment of $T'$ in normalized $S$ units. In bank units,
$$
 v_i(M)\ge k^{-9N}/2,\qquad
 k^{-12N}/2\le v_i(T')\le2 k^{-10N},\qquad
 k^{-32N}/2\le v_i(W)\le 2k^{-30N}.
$$
The normalized means on $T'$ change by at most $2\epsilon/(\alpha_1-\epsilon)$, so the absolute separation of every opposite pair there is at least $k^{-4N}/2$.

At a column with near readers of both signs, sort just these near readers by their means on $T'$. Merge consecutive entries separated by less than $\omega=k^{-4N}/(4k)$ into blocks, using the transitive closure. Each block is monochrome because its width is at most $k\omega$. Recursively bisect the **list of blocks by count**, down to single blocks. This tree is computed before cutting. At every internal node the two child lists have a gap of at least $\omega$. Make one pair of choices to be placed at this column with midpoint $c$ of this node's gap. If $m$ is the total number of internal nodes over the columns, give these two colors on $T'$ rates
$$
      (1\pm(Q'-c)/2)/(2m).
$$
The rates over all nodes sum to one. If $m=0$ send the entire stock to the main allocation. Otherwise use a single direct rounding to accuracy $\epsilon$ in normalized stock units. For a node constrain both masses just in its descendant readers. Each of them prefers its side by at least $v_i(T')(\omega/(4m)-2\epsilon)>k^{-18N}$ in bank units since $m\le k^2$. Every pair of opposite near readers at this column disagrees at the node where their two blocks first separate.

A reader occurs at most $\lceil\log_2 k\rceil$ times per column in this construction. By the [near-incidence bound](suffix.md) there are $O(k^{1.88}\log k)$ moments. Direct rounding therefore takes $O(k^{2.88}\log^2 k)$ individual queries including public endpoints. No binary decision in this tree depends on any allocation outcome.

### Resolve the actual ownership

On the $p$ bonus columns with entries $v_i(X_j)$ post the sum of the pairwise maxima of the options there, evaluated in every positive row. Apply the ordinary approximate allocator to $M$ on the complete positive graph with these numerical entries to accuracy at most $\epsilon$ in bank units. The supplied matching's shortfall increases by at most $v_i(T')$, and
$$
 k^{-45N}+2k^{-10N}\le 3(1000k)^{-8}v_i(M).
$$
Every actual winner was near her column. Otherwise her deficit of more than $k^{-5N}$ against a previous best would exceed the total available gains from $M$ and $T'$ plus the allowed error. For the same reason a non-near rival stays behind by at least $k^{-5N}/2$ after the actual choices.

Each winner takes her favorite arm of every pair at her column, attaining her post. Every rival sees at most its post. An opposite near observer loses at least $k^{-18N}$ on the pair where its path separates from the winner's. Thus against all positive rivals the shortfall is at most $\epsilon$, and against the opposite sign the advantage is greater than $k^{-18N}/2$. This includes the case of no pairs. Attach the awards by the winners, carrying their signs. All unchosen arms will go to the main allocation. No further trial at these bonus columns is made.

The first market paid at least $1/(2k)$ in bank units into some persistent column for each buyer. Complete comparisons imply that each buyer's final bonus award is worth at least $1/(2k)-\epsilon$ to her, even after the new matching and choices. This is at least $1/(9k)$ in $U$ units.

## 4. Combine with the original graph

Everything outside the actual bonus awards and $W$ now forms the main stock $F$. In section 3 it includes the other bank in full. In section 2 the offer bank contributes all but the stock and tail, hence at least $(1-\alpha-w-2\epsilon)/3$. Thus $v_i(F)\ge 1/4$ in every positive row in $U$ units. Allocate $F$ **once** by the [ordinary approximate allocator](../../manuscript/sections/app5.tex#L368-L379), keeping the original fixed holdings and the original open graph restricted to positive buyers and their original matched labels. The restored matching supplies the entrance since $(1000k)^{-10}\le 3(1000k)^{-8}v_i(F)$. Require relative precision at most the respective $\epsilon$ of the branch. The positive buyer can still compare with the original matched positive label. Her main value therefore reaches its old value less at most $\epsilon$, since all additions to that label are nonnegative. Her bonus in either branch is worth at least $1/(9k)$ in $U$ units. This covers the original deficit $(1000k)^{-10}$ and twice the value of $W$ against any frozen label, with room for the main error. Frozen buyers keep favorites. This proof uses only the shortfall guarantee of the fixed-label allocator. It keeps the gain obligation from the physical compiler and avoids its separate top-stack survival proof.

Attach the bonus awards by **buyer** to the labels finally won on $F$. A positive buyer's comparison with another positive holder is the sum of the open main comparison and the complete bonus comparison. In $U$ units, before allocating $W$ the combined internal shortfall is at most $3\epsilon$. The advantage on every open comparison across signs exceeds $2v_i(W)$, using the section 2 bounds or converting the section 3 bounds by a bank mass between $1/3$ and $2/3$. Earlier certified losses remain protected since all new material lies in the original $U$.

Divide $W$ into two at equal rates to accuracy $1/8$ in each positive row in $W$ units. The child containing the buyer gets at least $3v_i(W)/8$. In section 2 this is at least $3 k^{-C/2}/40$ and in section 3 at least $k^{-32N}/32$ in $U$ units. Both exceed $3\epsilon/\tau$. The two positive children meet the ordinary entrance and all open opposite comparisons are protected against the entire tail. Frozen pairs may form a separate group with empty residue. The usual witness argument on later reassignment applies. There is no requirement that the last owner of a label agree with its first owner.

All cuts are on ordered recorded pieces. The supporting lemmas include public readings of new endpoints and allow every legal mark on a plateau. Taking unions, fixing a coarser recorded good despite later readings, and evaluating recorded sums introduce no new queries. Pieces null for particular readers require no mark in those rows. Pieces null to every active reader may be given to a positive label. Readers frozen on $U$ see all new awards as zero.

## 5. Why the bills fit even after failed attempts

The projections, assignment, price calculations and selection of scales use recorded data. The grids use $O(k^{2.90}\log k)$ in total before commitments. In section 3 the grids and payments cost $O(k^2 b)$, and the choice stage costs $O(k^{2.88}\log^2 k)$ plus the local approximate allocation. The actual minority is at least $\lfloor b/2\rfloor$ with $b\ge b_0$. Section 2 costs $O(k^2 R)$ with minority $\Omega(R)$, including an aborted first attempt if any. The allocator calls cost $O(k^{2.76}\log k)$ each under fixed exponents. The large precision constants and number of levels only affect multiplicative constants and the bounded-size cutoff.

The [compiler peak argument](../compiler/common.md#cost-and-termination) is unchanged with the lower threshold. On **every** earlier residue, both ordinary and offer attempts stop for this construction at $b_0$. Across overrun restarts the trigger sizes grow geometrically. A completed offer at snapshot size $t$ leads to a new ordinary budget above $4t$. A cut is charged by its current list even if the budget exceeds it. Hence all earlier peaks on a run reaching this construction sum to $O(b_0)$ including the last crossing. Allowing the first list to reach $B$ on one residue and then accepting a split of size $b_0$ on a later residue would leave a gap in that argument. This is why the only larger private list here is local to a terminal attempt.

The entire division charge is consequently $O(k^2 a_{\rm actual})$, where $a_{\rm actual}$ counts agents outside the largest actual child. There is also a uniform $O(k^{2.95})$ bound on the **new high-stop subroutine**. No open-edge removal has been billed to that subroutine. The surrounding search protocol still charges its own actual deletions. These statements assume the parent's ordinary attempt, entrance, market and global accounting lemmas.

### Limits

The old method also uses a bounded number of calls per ballot round. The bound here covers the entire exit. A bounded number of measured grids can still be enormously expensive. The new list, market analysis, jump estimates, tree and posted choices all carry proof responsibilities. In particular this proof does not earn a positive simplicity score for removing the iterative high-rank schedule.
