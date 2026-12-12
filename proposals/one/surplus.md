# Changing the exterior removes the precision cost

On the [two-visible-grant family](visibility.md), the repair with a fixed exterior takes $\Theta(1+\log(b/\rho))$ queries as the allowed shortfall $\rho$ shrinks. Here is an **exact $O(k)$ repair of that same family** once we can redistribute some pool cake to the other labels. It also handles two unrelated outside measures at sufficiently large $k$. All grants are physical. The construction uses no second recursive solve.

## One common outside measure

Start at precisely the supplied pool in [the lower bound](visibility.md#freeze-the-same-exterior). Its values are $\mu(P)=\nu(P)=2b$. The core reader $r$ sees both ordinary labels of $X$. The initial light grant $L$ has $\nu(L)=0$. We assume $k\ge 8$, as in the mixed graph. The exterior allocation keeps its original grants but can receive additional pieces.

1. Divide $P$ into three equal pieces in $\nu$. **Give the two smallest in $\mu$ to $X$**, one at each ordinary label. At most one piece can exceed $b$ in $\mu$.
2. Divide the remaining piece into $k-2$ equal shares in $\mu$. Add one to every other label. At $L_X$ put a share of minimum $\nu$-value. If the remainder is $\mu$-null, use any partition including empty shares and one whole remainder.
3. Give $L_X$ to $i$, $B_Y^1$ to $r$, and $L_Y,B_Y^2$ to the $Y$ readers. Match the remaining core readers to the heavy labels.

Every core and $Y$ comparison between exterior labels is unchanged because every such label receives the same $\mu$ increment. The only core reader comparing the two new outside grants, $r$, receives at least $b$ at $B_Y^1$ and sees each outside grant worth at most $b$. The two $X$ readers receive $2b/3$ each. Their only other option has total value at most
$$
 \varepsilon_0+\frac{2b}{3(k-2)}
 < \frac b2+\frac{2b}{3(k-2)} <\frac{2b}{3}
$$
since $b=h+\varepsilon_0$ and $h>\varepsilon_0$. Thus everyone receives a favorite. No equality between the two $\mu$-values was needed. The argument works for arbitrary $\nu$ on $P$, including all inputs in the lower bound.

The same proof allows a nonzero $\nu(L)$ whenever adding it to the left side preserves the weak inequality. It suffices to check the actual value of the chosen share.

## Two unrelated outside measures

Let $k\ge 18$. Keep the supplied pool and exterior with $\nu_1(P)=\nu_2(P)=2b$, $\nu_1(L)=\nu_2(L)=0$. The two outside readers may evaluate every subpiece differently.

* Divide $P$ into two equal halves in $\mu$. If the two readers can take distinct favorite halves, give them those halves. Each receives at least $b$ in its own units and the exterior stays fixed.
* Otherwise they strictly prefer the same half. On that half have the first cut in two equal parts in its own measure and the second choose. Both receive more than $b/2$ in their own measures and neither envies the other. Each grant is contained in a half of $\mu$-value $b$.

In the latter case divide the rejected half equally in $\mu$ among all $k-2$ exterior labels as above. Select the share for $L_X$ to minimize the **sum** of its values to the two outsiders. Each values the entire rejected half at less than $b$, so each values the selected share at most $2b/(k-2)$. For $a=2$, $F>2k\varepsilon_0$ gives $b>(3-4/k)\varepsilon_0$. Thus
$$
 \frac{\varepsilon_0}{b}+\frac{2}{k-2}
 < \frac{1}{3-4/k}+\frac{2}{k-2}<\frac12 .
$$
This proves both light-label comparisons. The exterior matching and all its inequalities are exactly as before. This proof uses the actual two outside rows only, including all ties and plateaus. It does not require a common outside valuation or a density bound.

## Many identical outsiders with every ordinary grant visible

Use the [larger graph](adaptive.md#scope) with $a$ members of $X$. Give $r$ visibility of **all** their ordinary labels. Suppose $\mu(P)=\nu(P)=ab$, $\nu(L)=0$ and $k\ge 10a$. Split $P$ into $2a-1$ equal pieces by $\nu$. At most $a-1$ exceed $b$ in $\mu$. Give the $a$ smallest to the $a$ ordinary labels. Their common outside value is $z=ab/(2a-1)>b/2$. Divide the leftover in $\mu$ equally among the $k-a$ other labels and choose the cheapest share in $\nu$ for $L_X$. The total there is at most
$$
 \varepsilon_0+\frac{(a-1)z}{k-a}<z .
$$
Indeed $b>(3-(a+2)/k)\varepsilon_0\ge 2.8\varepsilon_0$ and $(a-1)/(k-a)<1/9$. The same assignment with $r$ at $B_Y^1$ works. This is a larger local family than the two-reader lower bound.

## Several exterior measures

Some exterior readers can have **arbitrary** values on the pool as well. Keep $r$ on the reference measure. Keep the exterior matching and all values outside $P$ in the preceding proof. Choose $s$ other matched exterior readers satisfying the following conditions.

* None sees a $B_X$ label or owns $L_X$ in the given matching.
* Order them so each sees none of the labels owned by earlier chosen readers. Equivalently the directed graph on those readers, with an arc to the owner of each other visible label in that set, is acyclic.
* Write $q=k-a-s$ for the remaining exterior positions. Require $q\ge6$ for the common pair, $q\ge16$ for the unrelated pair or $q\ge9a$ for the larger common group.

Only the allocation of the extra shares changes. Make all $k-a$ shares equal in $\mu$ as before. In order, let each chosen reader pick a favorite remaining share for its matched label. Then choose the cheapest remaining share for $L_X$ as before and assign the rest arbitrarily. Each chosen exterior reader was already at a favorite on the fixed exterior. Every rival it sees gets a share it could have taken. Thus it is still at a favorite, even for an unrelated measure on $P$. The remaining exterior readers still use $\mu$. The only change in the light-label calculation is replacing the denominator $k-a$ by $q$. The three strict bounds above survive since $1/2+2/(3\cdot6)<2/3$, $1/(3-4/18)+2/16<1/2$, and $2/2.8+1/9<1$.

This handles in particular a second exterior measure used by any one such reader, even at an otherwise fully tied entrance. Checking and allocating the increments for these readers costs $O(k(s+1))$ evaluations. Use $s=O(m_j)$ at the given depth to stay within the parent's budget. An arbitrary allocation of the unselected shares is unnecessary. Start with the usual block order, exchange a chosen favorite with the share currently at that reader's label, and likewise for the cheap share. This changes at most $2s+2$ sites, so its extra publications cost $O(k(s+1))$ also. No additional whole layout is solved.

## Why this is compatible with the signed move

These are alternative physical divisions of **the spare $V$**. They leave both signed hosts free and the account $B=C\sqcup R$ intact. In all three cases the new matching is exact before making any signed move. Use [the actual base and both orders](repricing.md#signed-progress-on-the-new-base) with that matching. None of the old grants or the new increments is a promise against the small reserve.

Before the optional extension the new work is one division into $O(a)$ pieces, an ordered pass on the remainder, and $O(k)$ evaluations by at most two outside readers and a reference. To keep the order and select the cheapest share, exchange the initial $L_X$ share with the cheapest one. This creates only a constant number of extra public ends. In the many-reader version the first cuts have $O(a)$ ends and the leftover may have $O(a)$ seams. Those can be published within the ordinary dense budget since $a<d_j$. Read and verify any proposed matching on all required actual incidences, charging the ordinary $O(k+\sum_\ell a_\ell)$ local work and the existing block publications. Equal increments on the exterior are a sufficient condition, not a test of equality of entire measures.

## Boundary of the result

The lower bound holds when none of the pool can flow to the other labels. This proof spends that freedom and keeps every old exterior grant. It needs exterior readers whose comparisons survive one common grant pass and enough room at the contested light label. General mixed instances can have cycles of mutually comparing exterior readers with incompatible favorite shares, or no slack at the light label. Even when the exterior is common, a reader valuing the initial light grant very highly may need to **take** it. The [one-visible-label proof](adaptive.md) can sometimes make that switch. The construction here does not establish a universal switch.

[Checks](check_surplus.py) compare the old paired caps with the new assignments and exercise both common and unrelated outside measures.
