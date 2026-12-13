# Settling buyer-specific prices on a separate piece

At a [high-rank stop](../compiler/rounding.md#two-consumers-of-the-statistic) there is a direct route to [the directed completion lemma](../physical/directed.md) if some recorded piece of appreciable size has sufficiently low valuation rank. The regular version uses at most **one** fixed-label approximation call, before making any offer assignments. A second version uses no market calls when an initial allocation passes an explicit price test. There is also a reduction for unrestricted rank to an approximate division problem with **prescribed buyers and identical numerical credits in every row**. The unrestricted credit problem remains open at this cost.

The last section gives a full-rank example with the triangular witnesses of the high-rank stop where all core market utilities agree in every balanced stock. It rules out a particular strategy of seeking a gap from two equilibrium utility vectors. The direct allocation with no market calls works on the same family.

## Hypotheses

Use [physical settlement](../physical/refunds.md), so there are no outstanding real promises on $U$. Let $k$ be the population, $N=1000k$, $p$ the number of positive readers and $B=\lceil k^{19/20}\rceil$. Normalize positive rows on $U$ to mass one. Null holders have actual favorites and stay frozen. The old matching has shortfall at most $N^{-10}$ in every positive row on the open graph. This is the [restoration condition](../compiler/entrances.md#the-invariant). Keep all earlier closure guarantees. Let $\tau\in(0,1]$ be a common lower bound on child relative tolerances.

We need a list of $B$ positive readers and a recorded $Q\in[0,1]$ with a central gap $\Gamma>0$ among their means. At least $\lfloor B/2\rfloor$ listed readers lie on each side, at distance at least $\Gamma/2$ from the midpoint $z$. No other reader must be separated in advance. All active rows have readings on the common recorded partition, including the seams of a proposed patch $C$. Require $\min_i v_i(C)\ge c>0$ over positive rows. The positive lower bounds $c,\Gamma,\tau$ are fixed inverse powers or larger.

For the low-rank result assume the restrictions to $C$ span a space of dimension at most $B$. The same argument works with any fixed constant times $B$. This is a sufficient condition for finishing the query bound. Nothing in the algorithm has to identify a basis of that space.

## Reserve three kinds of pieces and a small gift

Use
$$
 \alpha=c/(10^5k),\quad g=\alpha\Gamma/(100p),\quad
 w=\min\{N^{-10},cg/(1000(k+1))\},\quad
 e=w\tau^2/(10^6 k).
$$
Use [direct moment rounding](../../manuscript/sections/app5.tex#L231-L250) on $U$ with the following rates, asking for every mass to error $e$ and also the $Q$-moment of $T$ in every positive row.

| Piece | Rate | Role |
|---|---:|---|
| $T$ | $\alpha$ | All offers |
| $W$ | $w$ | Future tail |
| $C_0$ | $\mathbf1_C/4$ | Price settlement |
| $Y$ | $N^{-8}$ | Gain against frozen labels |
| $F$ | Remainder | Main holdings |

The support restriction ensures $C_0\subseteq C$. Put $c_i=v_i(C_0)\ge c/8$. Every positive row sees $v_i(F)\ge1/2$, $w/2\le v_i(W)\le2w$ and $\alpha/2\le v_i(T)\le2\alpha$. The normalized $Q$-mean on $T$ changes by at most $2e/(\alpha-e)<\Gamma/6$ from its original value.

Give $Y$ proportionally to all positive buyers at their originally matched labels by the usual earliest marks. Each positive buyer gains at least $(N^{-8}-e)/p$ at her original label. This operation is unnecessary with no frozen labels, where $Y$ may instead join $F$. Apply the [ordinary approximate solver](../../manuscript/sections/app5.tex#L368-L377) on $F$ to the positive buyers and their positive labels with the old fixed entries and gifts. The shortfall bound at entry is
$$
 N^{-10}+N^{-8}+e\le 3N^{-8}v_i(F).
$$
Request relative error at most $e$. Keep the resulting matching. Its shortfall in original units against any open positive label is at most $e$. In particular the originally matched label remains a comparison. Against a frozen label the lead is at least
$$
 (N^{-8}-e)/p-N^{-10}-e>2w.
$$
This suffices without invoking the fixed-label solver's separate floor promise.

## Two whole offers per buyer

Use $v_i/c_i$ units during the assignments below. On $T$ make $p$ disjoint offers of each rate
$$
 f^\pm=\frac{1\pm (Q-z)/2}{2p}.
$$
These $2p$ colors cover $T$. Round by [private blocks](../../manuscript/sections/app5.tex#L315-L333) to mass error $\Gamma/(1000p)$ in normalized $T$ units **only in the $B$ listed rows**. Publish the resulting boundaries. All actual offers in any one row have values in $[0,L]$ in settlement units, where $L=16\alpha/c$. This upper bound uses only their inclusion in $T$.

Run a complete maximum assignment in each family, with subtractive support prices normalized to have minimum zero. Each row's best net value is between its cheapest-priced offer's raw value and its highest raw value. In a listed row the planned difference in $T$ units has the intended sign and magnitude at least $\Gamma/(6p)$. The actual difference of the two best net values therefore has that sign and magnitude at least
$$
 \left(\frac{\Gamma}{6p}-\frac{2\Gamma}{1000p}\right)\frac{v_i(T)}{c_i}>g.
$$
Shift all plus prices by the midpoint of a widest subinterval of $[-g,g]$ avoiding all $p$ net differences in its interior. Each buyer takes her assigned offer of the preferred sign. The resulting buyers of either sign number at least $\lfloor B/2\rfloor$. The selected net lead over each selected offer of the other sign is at least $g/(p+1)$. This uses only the $B$ priority rows during rounding and the actual observed values of every row in the assignments.

Give the remaining $p$ offers to all buyers by one more complete optimum with subtractive prices. Every buyer now has two whole offers. Let $h_i$ be the sum of the two resulting prices paid by buyer $i$. In each complete assignment the price spread is at most $L$, by the comparison to a zero-price offer. The first selection uses two such normalized price vectors and a shift of absolute size at most $g$. Thus
$$
 \operatorname{osc}(h)\le 2L+g\le3L<1/(1000k).
$$
This is where using an appreciable settlement piece matters. Even a reader concentrating all of $T$ on one offer causes no problem. There is no need to clip the signal as in the [small common-reserve construction](../physical/whole.md).

If $O_j$ denotes the two offers assigned to buyer $j$, the true net comparison for buyer $i$ is
$$
 \frac{v_i(O_i)-v_i(O_j)}{c_i}-(h_i-h_j)
 \ \ge\ \frac{g}{p+1}\mathbf1_{\text{opposite signs}}.
$$

## A sufficient credit problem

On $C_0$ it suffices to find a partition indexed by the **buyers themselves** such that
$$
 \frac{v_i(Z_i)}{c_i}+h_i\ \ge\
 \frac{v_i(Z_j)}{c_i}+h_j-e\qquad (i,j\text{ positive}). \tag{1}
$$
Attach both $Z_i$ and $O_i$ to the main label already won by $i$. Adding the comparisons cancels the credit differences, leaving shortfall at most $2e$ on all positive open edges and a lead on opposite signs of at least
$$
 c_i g/(p+1)-2e>2w.
$$
The frozen lead only increases. Since $2e/(w/2)<\tau^2/(4096k)$, the [directed lemma](../physical/directed.md) applies with $W$ and either sign as the protected side. Put the frozen readers on the other side. Both sides meet the required minority bound. In fact both signs already protect their cross comparisons. One can split $W$ at half rates to accuracy $1/8$ in every positive row and give one reserve to each side. Then the shortfall is at most $2e/(3w/16)<\tau$ in the new units. Null rows stay at favorites in both versions.

This also gives an **unrestricted reduction**. Take $C=U,c=1$ and assume an $O(k^2B)$ solver for (1) on an arbitrary piece with prescribed buyers, complete comparison graph, no prior holdings, small common credits and no rematching of the credits. A solver may choose its own units $u_i\in[1/\operatorname{poly}(k),1]$ in original raw units if they are available **before** the offer assignments and the uniform lower bound is fixed before the initial cuts. In that case divide the offer values and the values in (1) by $u_i$, and reduce $\alpha$ in advance using the lower bound on $u_i$ in place of $c/8$. The same cancellation works. The current [ordinary solver](../../manuscript/sections/app5.tex#L368-L377) can permute labels bearing credits. Its output contract alone does not give (1).

**Low-rank solution.** Write $a_i=\max h-h_i$. Use the $p$ constant rates
$$
 a_i+(1-\sum_j a_j)/p.
$$
These are nonnegative and sum to one. The [low-rank theorem](../compiler/rounding.md#a-sharp-bound-for-rounding-at-low-linear-rank) on $C_0$ gives all these masses in all rows to accuracy $e/2$ in $C_0$ units. Restriction and subsequent row scaling cannot increase the dimension. The resulting pieces satisfy (1). When $C_0$ has rank one, cutting the constant fractions in any positive reader realizes them exactly.

**Costs.** The $2pB$ menu moments each involve one listed row and every color has at most $B$ such rows. With $\lfloor\log_2 k/100\rfloor$ private levels per block, $B2^\ell=O(k)$ and a constant number of blocks suffices. Charge $O(k^2 B)$ for the menu, including publication. The initial and final constant-color splits cost $O(k^2\log k)$ for these fixed exponents. Proportional marking and reading selected ends cost $O(k^2)$. The one main approximation costs $O(k^{2.76}\log k)$ and the low-rank credit settlement $O(k^2 B)$. Exact arithmetic and support assignments are free. All new runs have published endpoints. Recorded seams, not fresh choices at old plateaus, are used throughout.

If the dimension is unknown, cap the settlement list at a sufficiently large fixed constant times $B$ from the determinant bound. At overrun undo the trial and restore the old high-rank entrance. This keeps the cost including the failure, but still requires the existing ballot fallback on unrestricted inputs. Thus the low-rank result alone earns no unconditional retirements.

## A version without the main approximation

Allow any disjoint partition of $U$ into $T,W,C_0,F$ meeting the same $T,W$ and $Q$ bounds and $C_0\subseteq C$, $c_i\ge c/8$. There is no $Y$ or lower bound on the size of $F$. Assign $F$ to positive labels by any proposed rule. Compute or check a matching and additive supporting prices $q_j\ge0$ on the resulting positive table in $c_i$ units. Require $\sum_j q_j\le1/4$. Match frozen readers as before, and require each positive buyer to trail any open frozen rival by at most $1/(4k)$ **after adding the support to her own label** in these units.

Run the same whole-offer construction. Instead of the earlier settlement rates take
$$
 a_i=q_{M(i)}+\max h-h_i,\qquad
 f_i=a_i+(1-\sum_j a_j)/p .
$$
The common term is at least $1/(2k)$. Use low-rank rounding on $C_0$ at error $e/2$. Against a positive rival the three summands in the corrected comparison are the exact supported advantage of the old table, the supported net offer advantage and the settlement error. Against a frozen rival the common term more than covers $1/(4k)$ and leaves at least $c_i(1/(4k)-e/2)>2w$. The rest of the argument is unchanged. This verification condition can succeed on full-rank inputs even when the remaining $F$ is very valuable to one buyer.

## Full rank hidden in one specialist's goods

Here is a test of a different approach. One could try to create the cut by giving a spending bonus to buyers above a threshold in the ratio of their utilities in two differently biased equal-budget markets. The basic algebra is sound. For ratios $r_i=u_i/u_i^*$, a grant expenditure jump $J$ at all $r_i>\theta$, combined with column correction $-J\theta$ in new units there, improves the usual lower bound on each crossing edge by $J|r_i-\theta|$. A gap is needed. The following family can have all the high-rank witnesses while these ratios coincide on $k-1$ buyers.

Take disjoint intervals $C,D$ with their respective uniform probabilities $\mu_C,\mu_D$, and let $m=k-1$, $\lambda=1/(64k)$. Partition $D$ into $2m$ equal bands $X_i,Y_i$. Put $\theta_i=i/(4m)$. Use the following strictly positive normalized measures.
$$
 v_*=\lambda\mu_C+(1-\lambda)\mu_D,\qquad
 v_i=(1-\lambda)\mu_C+\lambda
   \big(1+\theta_i(\mathbf1_{X_i}-\mathbf1_{Y_i})\big)\mu_D
 \quad(1\le i\le m).
$$
Call $*$ the specialist. All other readers form the core. The graph may be complete with zero earlier holdings.

**Triangular witnesses.** Take $E_i$ to consist of half of $C$, half of each band outside $X_i,Y_i$, all of $X_i$ and none of $Y_i$. The test $F_i=\mathbf1_{E_i}-1/2$ has mean $\lambda\theta_i/(2m)$ in core row $i$ and zero in every other row, including the specialist. These tests plus the constant prove full rank. The positive means and their successive differences are at least $1/(512km^2)$, well above the [ordinary test tolerance](../compiler/rounding.md#state-on-one-physical-piece). Seed the list with the specialist and present tests $1,\ldots,B-1$ in that order. The first valid update multiplier in the [online rule](../compiler/rounding.md#online-separation-proof) is $1/(4k^2)$ every time. Each unlisted reader's mean is initially unchanged, the zero update coincides with the specialist, and the first positive update clears every earlier mean. This gives a central inverse-polynomial gap for the resulting $Q$. These data satisfy the numerical list promises. No claim is made that one fixed implementation of the private rounding algorithm necessarily generates these tests.

**Identical core utility ratios.** Consider any stock $S$ worth between $r/2$ and $2r$ in every row for some $r>0$. Put $c'=\mu_C(S)$ and $d'=\mu_D(S)$. The core and specialist lower-density coefficients on their own regions imply $c',d'\le 2r/(1-\lambda)\le3r$. Subtracting the other region's contribution from the row lower bounds then gives $c',d'\ge r/3$. In an equal-budget market on any recorded cells separating the two regions, prices for a cell $P$ are
$$
 \frac{m\mu_C(P)}{c'}\quad(P\subseteq C),\qquad
 \frac{\mu_D(P)}{d'}\quad(P\subseteq D).
$$
Each core buyer spends one on $C$ and has utility $(1-\lambda)c'/m$. The specialist spends one on $D$ with utility $(1-\lambda)d'$. The wrong region gives a strictly lower value per dollar to every buyer, by $c'/d',d'/c'\le9$ and $5\lambda/4$ as the core density bound on $D$. This certifies the equilibrium. Strict concavity in utilities fixes them at every optimum. Thus all core ratios are identical for **any two** such stocks. This includes adaptive choices of balanced stocks, even after measuring the triangular statistics. The obstruction does not cover a market where each good combines material from both regions.

**Necessary dispersion.** Suppose a proposed partial allocation from empty holdings has a positive future tail $W$ and $D$ reaches at most $\ell$ labels. At least $k-\ell-1$ labels receive only material from $C$ and have core holders. Core values coincide on this material, and core tail values differ by at most a factor $5/3$. If the matching has row shortfalls at most $s\,v_i(W)$ against all labels, the difference between any two of these label values is at most $s\max_{\rm core}v_i(W)$. For $s=\tau^2/(4096k)$, every such comparison remains vulnerable, even in both directions. The conclusion also holds if a prior closure has to keep a lead at least $(1-s)v_i(W)$ against the current matched value, as such a closure among these labels is impossible. These labels therefore form a single strongly connected set. No directed cut with minority $b>\ell+1$ can result. In particular a sequence of $o(b)$ grant passes each sending the specialist's stack to just one label, with no other way of dispersing $D$, cannot suffice. This is a restriction on such a construction, not a general query lower bound.

**Direct solution on the same family.** Take the common interval $C$ as patch and $c=\lambda$. Leave $T,W$ at the same rates on all of $U$. Send the remaining part of $C$ to $C_0$ and all the remaining part of $D$ to $F$ by support-restricted direct rounding. Require the previous mass and moment accuracies also on $C_0,F$. Here $v_i(C_0)>1/2$ for the core and $v_*(C_0)>\lambda/2$. Place $F$ on the specialist's originally matched label. In $C_0$ units its value in any core row is below $2\lambda$. In specialist units it exceeds one. When all earlier holdings vanish, give every core column support $3\lambda$ and the specialist's column zero. The direct price test passes with room to spare.

The same conclusion holds for arbitrary earlier holdings with shortfall $N^{-10}$. Rematch just the core on its original labels in $C_0$ units. The [price bound](../../manuscript/sections/app5.tex#L49-L52) gives each supporting price at most $2kN^{-10}$ and the new own value at least the old one minus $2kN^{-10}$. Add $3\lambda$ to all these core prices. The specialist's column still has price zero. The core gain covers the additional $2\lambda$ and the old error. The specialist's gain covers the core prices and her earlier normalized deficit of at most $2N^{-10}/\lambda$. The price sum is below $1/4$. There are no frozen readers. The settlement patch has rank one, so this gives the desired high-rank split with no approximate market or ballot rounds. The proof uses the supplied common segment. Unrestricted instances need not have one.

[Arithmetic checks](check_assignment.mjs) cover the suppressed witnesses, utility and dispersion bounds, support totals, both signs and the whole-offer price cancellation. They do not prove reachability of a particular attempted list or implement an RW oracle.
