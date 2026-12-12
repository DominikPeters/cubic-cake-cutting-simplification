# Paying the offer prices by trimming awards

**Result.** With arbitrary valuation rank there is a two-call route to a split whenever a first approximately envy-free allocation from empty holdings has sufficiently few near ties at the awards carrying positive prices. The price list can itself be chosen after that allocation. There is no requirement that the old open graph be sparse. Both calls are to the ordinary approximation algorithm, just once each for the entire split. The first call can be replaced by any certified table with the same guarantees.

The key is to **remove** each price from its buyer's first award. The amount an observer loses on a rival's award may be much smaller than the buyer's payment. That causes no problem when the old rival was already cheap for the observer. The removed cake joins the main allocation before final ownership of labels is known. No prespecified winner in that allocation is needed.

This is conditional. At a dense table [even arbitrary trims](dense.md) can require $\Theta(k^3\log k)$ individual queries for supplied menus and fixed owners. No fallback is retired.

## Construction

Use the [physical entrance](assignment.md#hypotheses), with $B=\lceil k^{19/20}\rceil$, $p$ positive readers and no outstanding refunds. Normalize on the whole residue. Let $\tau\in(0,1]$ be the child tolerance and use a recorded $Q$ with a central gap $\Gamma\in(0,1]$ on the $B$ listed readers. Put
$$
 N=1000k,\quad \alpha=N^{-12},\quad g=\alpha\Gamma/(100p),\quad
 w=g/(1000k^2),\qquad \epsilon=w\tau^2/(10^6 k^2).
$$

1. By direct rounding make a reference piece $G$ at rate $1/3$, a stock $T$ at rate $\alpha$, a tail $W$ at rate $w$, and a main piece $F$ receiving the balance. Ask for mass errors at most $\epsilon$ and preserve the $Q$-moment of $T$ in every positive row to the same accuracy. Thus $v_i(G)\ge1/4$, $v_i(F)\ge1/2$, and the $Q$-means on $T$ change by less than $\Gamma/6$.
2. On $G$ use the [ordinary approximate solver](../../manuscript/sections/app5.tex#L368-L377) from empty holdings with complete comparisons and absolute error at most $\epsilon$. Denote the awards by $X_i$ and put $u_i=v_i(X_i)$. Summing the comparisons gives $1/(5k)\le u_i\le1$. All grants and their endpoints are public.
3. On $T$ use the [three assignments](assignment.md#two-whole-offers-per-buyer) with $u_i$ as the numerical unit in row $i$. Make $p$ copies of each sign at rates $(1\pm(Q-z)/2)/(2p)$ where $z$ is the listed midpoint on the original piece. Only the listed readers need accurate values, to error $\Gamma/(1000p)$ in stock units. Each listed reader's two best net values differ with the correct sign by more than $g$, since $v_i(T)\ge\alpha/2$ and $u_i\le1$. Shift one family at a widest gap of the observed net differences in $[-g,g]$, take the preferred family, then assign the remaining whole offers. This gives groups of size at least $\lfloor B/2\rfloor$ each, disjoint bundles $O_i$ covering $T$ and prices $h_i$ satisfying
$$
 \frac{v_i(O_i)-v_i(O_j)}{u_i}
 \ge h_i-h_j+\frac{g}{p+1}\mathbf1_{\text{opposite groups}} .
$$
Each offer is worth at most $10k\alpha$ in any of these units. Normalize $\min_i h_i=0$. The assignment price bounds give $0\le h_i\le20k\alpha+g<1/8$.

## The best price vector for this payment rule

Keep the winners, signs and required gap fixed. Minimize every nonnegative price at once. For edge $i\to j$ use weight
$$
 L_{ij}=\frac{v_i(O_j)-v_i(O_i)}{u_i}
              +\frac{g}{p+1}\mathbf1_{\text{opposite groups}} .
$$
The offer comparisons are $h_j\ge h_i+L_{ij}$. A feasible nonnegative vector already exists, so there is no positive directed cycle. Replace $h_j$ by the maximum weight of a path ending at $j$, including paths of length zero from any vertex. It suffices to enumerate simple paths. The result satisfies all inequalities by extension and cycle removal. Every feasible nonnegative vector dominates these path lengths, so no price cap increases. This operation is optional.

## Settle the prices

Before any trim calculate the actual spare margin of each offer comparison
$$
 E_{ij}=v_i(O_i)-v_i(O_j)-u_i\left(h_i-h_j+
             \frac{g}{p+1}\mathbf1_{\text{opposite groups}}\right)\ge0.
$$
For every $h_j>0$ define
$$
 D_j=\{i:v_i(X_j)>(1-h_j)u_i+E_{ij}\}.
$$
One may use any lower bound between zero and $E_{ij}$ here, including zero. With the full allowance the threshold simplifies to $u_i(1-h_i-L_{ij})$. In particular the **rival's own price cancels**. Decreasing the observer's price weakly raises the threshold. Thus the path vector simultaneously minimizes every required set by inclusion among feasible nonnegative prices for the same awards and target margin. A price becoming zero also removes the need to trim that whole award.

For every positive price this set includes $j$. For $h_j=0$ put $D_j=\varnothing$ and keep the award unchanged. For positive prices use a binary split on $X_j$ at constant retained rate $1-h_j$, accurate to $\epsilon$ **only in $D_j$**. Relative accuracy in $X_j$ units suffices. Put the retained portion $Z_j$ aside for buyer $j$ and add all trimmings to $F$.

For all $i,j$,
$$
 v_i(Z_i)\ge(1-h_i)u_i-\epsilon,\qquad
 v_i(Z_j)\le(1-h_j)u_i+E_{ij}+2\epsilon .
$$
For the second inequality an untested rival at positive price was already below the bound before any removal. A tested rival had $v_i(X_j)\le u_i+\epsilon$. Zero prices use this last bound directly. Adding the offer comparison cancels $E_{ij}$ and leaves error at most $3\epsilon$ and a gain $u_i g/(p+1)$ across signs before the errors.

Now apply the ordinary fixed-label solver just once on the enlarged $F$, with the **original** holdings and positive subgraph. The entrance shortfall $N^{-10}$ suffices since the available mass exceeds $1/2$. Ask for absolute error at most $\epsilon$. Attach $O_i,Z_i$ to the label won by $i$. They are indexed by buyer, so the positive comparison errors add even if the solver changes the matching. Cross-group leads are at least
$$
 \frac{g}{5k(p+1)}-4\epsilon>2v_i(W).
$$
A positive buyer could compare against the original matched label in the main allocation. Thus her new advantage over any frozen rival still open is at least $(7/8)/(5k)-N^{-10}-2\epsilon>2v_i(W)$. Null buyers keep their actual favorites. Inside a group the error is at most $4\epsilon$. Split $W$ at half rates to accuracy $1/8$ in every positive row in tail units. Each child has tolerance at most $4\epsilon/(3(w-\epsilon)/8)<\tau$ in its own units. All old witnesses persist. The split in fact protects both directions.

## Cost and scope

With at most $B$ readers per $D_j$ the private-block bound at $\ell=\max(1,\lfloor\log_2 k/100\rfloor)$ costs $O(k\sum_j|D_j|)=O(k^2B)$ including publication. More generally use that method on sets of size at most $k^{0.98}$ and ordinary direct rounding for larger ones. It suffices that
$$
 \sum_{j:|D_j|\le k^{0.98}}|D_j|
 +\log(2k)\sum_{j:|D_j|>k^{0.98}} |D_j|=O(kB).
$$
A direct split on $d$ tested rows costs $O(kd\log k)$ with public endpoints. The three assignments use $O(k^2 B)$ for the stock as in [the patch calculation](assignment.md). Both approximation calls together cost $O(k^{2.76}\log k)$ and the other splits $O(k^2\log k)$. All errors are fixed inverse powers. Reserve the right to decline the attempt before making the trims, with the original residue and graph restored. The trial costs already incurred fit a single high-stop allowance. Appending a fallback would add a branch.

One can also omit the first market if the recorded $X_i$ already pass the tests. For example take $G$ with a separate interval for each positive buyer on which only that buyer has mass, $v_i(X_i)=1/3$. All positive price sets have size one and the measures on $G$ have full rank. No low rank assumption elsewhere is needed. Small positive cross values on these intervals are also possible.

## A simpler test with one common price

Suppose a recorded substock $Y\subseteq T$ has a gap $\Delta$ between the $d$th and $(d+1)$st highest values of $v_i(Y)/(d u_i)$, with $\lfloor B/2\rfloor\le d\le p-\lfloor B/2\rfloor$. Give copies of $Y/d$ to the first $d$ buyers only, and charge just them the midpoint. The comparison above then holds with $\Delta/2$ in place of $g/(p+1)$ before rounding. Choose the precision and tail for a supplied inverse-polynomial lower bound on $\Delta$ in advance. For example $\Delta\ge g/(p+1)$ suffices with the same scales. Set the spare allowances to zero for this variant. Use direct rounding to accuracy $\epsilon$ for the copies and put $T\setminus Y$ into the main piece. The errors in two comparisons add at most $2\epsilon$ and both directions still clear the tail.

There is a log cost here. With full audiences, making the copies and the trims uses $O(k^2d\log k)$ individual queries. When $d$ is of order $B$ and only $O(kB)$ closures are guaranteed, this bound **does not fit**. Sufficient exceptions include rank $O(B)$ on $Y$ and the trim audience bound above. Another case is a rank $O(B)$ restriction to the union of charged awards as well as to $Y$. Use **one common list** across all these binary trims on disjoint pieces, testing the errors in original units. The [low-rank argument](../compiler/rounding.md#a-sharp-bound-for-rounding-at-low-linear-rank) bounds the total failures by $O(B)$ on that union, since every failure extended by zero is a bounded function there. Each successful or failed trial takes $O(k B)$ queries and there are $O(k+B)$ trials. These are assumptions on valuation rank, which need not be visible from a coarse measured partition.

## Why normalization can defeat the test

Take large even $k=p$, with $r=B-1<k/4$ specialists and ordinary remaining buyers. Every row gives $G$ mass $1/3$. On its $k$ whole awards the ordinary rows are uniform. Each specialist is uniform on the same first $k/2$ awards and sees the rest as zero. Place the specialists in the first $r$ positions. This is exactly envy-free, and the graph of exact ties is strongly connected. Every ordinary reader sees all awards and every specialist sees an ordinary one. All awards have at least $k-r$ tight readers. Yet the specialists have twice the own value of an ordinary buyer.

Make $T$ of common mass $\alpha$, with ordinary readers uniform there. Split it into $2r$ bands in pairs. Specialist $i$ has density relative to uniform equal to $1+\theta_i$ on her first band, $1-\theta_i$ on her second and one elsewhere, with $\theta_i=i/(4r)$. Every nonzero substock has **all** ordinary readers tied strictly above all specialists in the units $v_i(Y)/u_i$. This remains true for any nonnegative fractional substock. No signal produces a small top group of order $B$. For this particular example a large top group is possible, with dense audiences.

To supply genuine numerical rank witnesses, repeat the same conditional bands in every award and in the two other stock colors, leaving the coarse masses fixed. Use as test $j$ the indicator of its first band, half of each band outside that pair and none of its second band, minus $1/2$. Here the indicator is of a subset made from these portions, splitting all bands at their midpoints if needed. Its mean is $\theta_j/(2r)$ at specialist $j$ and zero elsewhere. Starting with an ordinary reader yields triangular failures with polynomial margins, even though division by the award utilities destroys the small upper tail. Any statistic made from the common band coordinates has the same normalized mean on $T$ as on the whole residue. This is an example at the numerical interface. A different first allocation can change every ratio.

The full-price argument above bypasses this ordering issue but keeps its own obstruction. Here any $\Theta(k)$ strictly positive prices would require $\Theta(k^2)$ listed near ties if only the guaranteed margin is used, setting the spare allowance to zero. This is an obstruction to the estimate, with no assertion that the three assignments always produce such prices or that alternative trimming methods are expensive.
