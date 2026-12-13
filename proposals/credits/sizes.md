# Four choices of size

This is a common payment **decision** for the [ordinary overrun](../unify/ordinary.md) and the [high-rank split](../unify/split.md). Ordinary payments adjust the prices carried on a common reserve. At high rank the allocator gives out physical pieces with a specified bound on envy. The rule works for either source and does not need to know future awards. The rule leaves open how to make those two sources of payment identical.

## The elementary argument

Suppose $p$ people have differences $d_i$ equal to their minus score minus their plus score. We can make a payment of requested size $x$ to the plus option. The resulting increase $s_i$ in buyer $i$'s score is allowed to be **anything** in $[\lambda x,x]$, with known $0<\lambda\le1$. We learn the increases after choosing the size. The same payment must also bound each rival's award in the corresponding observer's row. We check this separately below.

Fix $m$ rounds and $D=\lceil(p+1)^{1/m}\rceil$. Use $m=4$ for the main result. Suppose both witness lists have strict initial leads of at least $g/2$. Begin with $a_1=g/100$. At round $j$, set
$$
 \theta=\frac1{8D},\qquad r=\lambda(1-4\theta),\qquad
 x_h=a_j r^h\quad(0\le h<D).
$$
For each size count how many current $d_i$ lie in
$$
 I_h=[(1-\theta)\lambda x_h,(1+\theta)x_h].
$$
Choose a least populated interval, breaking ties by smallest index. **Make just one payment**, of size $x$ for that interval. Subtract the observed $s_i$ from every $d_i$ and set
$$
 a_{j+1}=\theta\lambda x/8.
$$
After $m$ steps each buyer takes the sign with the higher score. No payment is rescinded to try a different size.

The intervals are disjoint because $(1+\theta)(1-4\theta)<1-\theta$. A buyer outside the chosen interval has $|d_i-s_i|>\theta\lambda x=8a_{j+1}$ for every legal response. At the next stage every interval lies below $2a_{j+1}$. All subsequent payments together are at most $2a_{j+1}$. That buyer cannot reenter any later interval. Thus at most a fraction $1/D$ of the still unresolved buyers can remain unresolved in each step. Since $D^m>p$, everyone ends with a gap greater than $8a_{m+1}$ (for a buyer resolved earlier, the next scales fall by at least a factor 64). The total payment is at most $2a_1$, preserving both lists. No generic position assumption is made.

There is a deterministic lower bound on the last scale even before the first call. Bernoulli's inequality gives $(1-1/(2D))^{D-1}\ge1/2$, so
$$
 a_{m+1}\ge w_0:=\frac g{100}
     \left(\frac{\lambda^D}{128D}\right)^m. \tag{1}
$$
With exact numeric credits this costs only a polynomial factor in the gap. With $\lambda=1/(8k)$, the exponent of the reciprocal gap increases by $O_m(D)$. This is why treating precision as free would give the wrong query estimate.

## Common menu

Start with the physical compiler of the [53-point candidate](../direct-support/README.md). Keep its list growth, priority of the high stop $B=\lceil k^{19/20}\rceil$, and restoration with all real refunds paid. Let $k$ be the population, $p$ the number of positive rows and $N=1000k$. At both entrances all choices, including those in supporting assignments, use fixed deterministic tie orders. Retain the [ordinary parameters](../compiler/common.md#precision-and-control), taking the fixed $D_0$ in $\Lambda=P_0^{-D_0}$ at least 40 and large enough for all earlier inequalities. Take the midpoint $c$ of the central gap between listed means of $Q$ on the current piece $U$ in unit-total positive rows. Write $d=\eta/P_0^9$ for the guaranteed gap and $g=\Lambda^3\eta$. At either overrun use $2p$ temporary labels with two arms each, at rates on $U$
$$
 \frac{\Lambda}{2}(1\pm(Q-c)/4).
$$
Their total rate is $\alpha=2p\Lambda$. Each of the two copies sees all labels, with just the arm of its sign. The sign scores $A_i^+, A_i^-$ are the net values at the two assigned labels. Put $d_i=A_i^--A_i^+$. As in the [comparison argument](../unify/split.md#the-main-observation), a pointwise lead on all labels passes to the scores, with at most one near-favorite error. Every realized rival of a given sign is bounded by the observer's own score of that sign, again up to one error. The comparison **uses the same extra grant or the same label price under both signs**.

### Ordinary overrun

Keep the [ordinary assignment and scalar extractions](../unify/ordinary.md) including the common reserve $W$, snapshot accuracy, tests, overrun controls and old base rematch. The two scores include the subtractive price of the assigned label. The ordinary proof gives both lists initial leads greater than $g$. In the units in which $W$ is worth $\gamma$, use $\lambda=1$. For each selected size $x$ credit exactly $x$ to the plus sign. This is arithmetic, without any new cut. Subtract their sum from the price of each winning plus arm, exactly as for the single shift. Its magnitude is at most $2a_1<g/2$.

The winning arm prices have range at most $4\eta+g/2$. After splicing the unused offers into the ordinary base pass, actual rematching and translating the resulting corrections, their total rate is at most $k(4k+6)\eta/\gamma\le N^{-12}$. The lead over an opposite sign in $W$ units is at least
$$
 8 w_0/\gamma =\frac{8\Lambda^{13}}{100(128D)^m}>4\Lambda^{15}.
$$
Here $m$ is fixed and $D^m\le 2^m(p+1)$. The original argument for frozen rivals and failed late tests is unchanged. Renew on $W$ with the same population. The cost to this point is $O(k^2R)$ for peak list size $R$, including abandoned scalar attempts under the usual geometric accounting. In particular no general approximate market call is made at a small overrun.

A separate simplification of how to distribute unused arms is [available](caps.md#one-change-to-the-ordinary-statistic). The main comparison keeps the splice.

### High rank

Use $\lambda=1/(8k)$ and (1). Let $0<\tau\le1$ be the inherited inverse-polynomial lower bound for child tolerances. Put
$$
 \epsilon=\frac{\tau w_0}{10^4 k(m+4)}.
$$
All numerical choices precede their uses. The large population convention absorbs the fixed constants. Every piece below is positive in every active row. Null holders remain at their actual favorites.

1. Use [direct rounding](../../manuscript/sections/app5.tex#L231-L251) to set aside $T,G,W$ at rates $\alpha,1/4,w_0$ on $U$ with mass errors at most $\epsilon$, also preserving the $Q$ moment on $T$. The remainder has value at least $2/3$ in each positive row. On $T$ extract the paired arms with the rates above divided by $\alpha$. Require error $d/(1000p)$ in normalized $T$ units on just the two witness lists. The [scalar calculation](../unify/split.md#one-pair-per-temporary-label) gives a lead of at least $\alpha d/(100p)>g$ at every label in each designated row. Indeed the restriction moves means by at most $2\epsilon/(\alpha-\epsilon)<d/4$.
2. Allocate $G$ among $2p$ sign copies by the variable-precision allocator, with fixed values given by the arm of that sign at each label. Each copy reads the same physical measure as its original buyer on $G$. There are **no auxiliary rows**. Use absolute error at most $\epsilon$. The initial shortfall at arbitrary matching is at most $2\alpha$, small enough for the [precision procedure](#precision-with-a-fixed-allocator) at parameter $2k$. Both lists still have initial leads greater than $g/2$. Summing a copy's comparisons with all labels gives $A_i^\sigma\ge v_i(G)/(2p)-\epsilon>1/(12k)$ for either sign. This covers the frozen comparisons later without any separate top-round survival estimate.
3. At each of the $m$ stages choose the size by the common rule. From the still untouched remainder take rate $x/2$ by two-color direct rounding to absolute error at most $\epsilon$ in all positive rows (relative error $\epsilon$ on the remainder suffices). The remainder stays above $1/2$ since the sum of all chosen sizes is below $g/50$. Thus the stock has value between $x/4-\epsilon$ and $x/2+\epsilon$ in every row. Allocate that stock to the $p$ buyers from empty holdings with complete comparisons and absolute error at most $\epsilon$. For the actual own award $s_i$, summing all comparisons gives
   $$
   x\ge s_i\ge(x/4-\epsilon)/p-\epsilon\ge x/(8k).
   $$
   This uses $x\ge w_0$ and the slack in $\epsilon$. Each other award is worth at most $s_i+\epsilon$ to observer $i$. We have precisely the payment interval used in the proof. The stock for a later call can depend on the previous observed scores.
4. Give each buyer the grant and arm of its winning copy. Only plus winners also get their own awards from the $m$ bonus calls. For buyer $i$ write $S_i^\pm$ for the final scores and $Z_i$ for the bundle. Then $v_i(Z_i)=S_i^{\sigma_i}$, while $v_i(Z_h)\le S_i^{\sigma_h}+(m+1)\epsilon$ for every rival $h$. All redeemed objects are disjoint.
5. Allocate the **entire complement** of $W$ and the $Z_i$ on the real positive labels with the original open graph, old holdings and the inherited matching. This includes all discarded arms, unchosen grants and unused bonus awards. Its value is at least $1/2$, so the original absolute shortfall $N^{-10}$ has strict entrance slack. Require absolute error at most $\epsilon$ and give each buyer's bonus to the label actually won in this call.

The combined error is at most $E=(m+2)\epsilon$. Every open opposite-sign rival trails by more than $8w_0-E$. Against open frozen labels use the comparison with the originally matched positive label and the sign award floor. The lead is at least $1/(12k)-N^{-10}-\epsilon$. Both bounds exceed $2w_0\ge v_i(W)$. Null holders see no change. Close the crossing edges using each actual final label, following the [old witnesses](../../manuscript/sections/app5.tex#L22-L40) whenever an earlier witness is itself closed.

Divide $W$ by direct half rates to error $1/8$ in $W$ units. Each side gets at least $3w_0/16$ in every member's row, with $kE<\tau w_0/100$. All requested child tolerances, including a summed one, follow. The frozen group is finished. The two signs contain at least $\lfloor B/2\rfloor$ people each. No absolute scale is inherited by a child, which normalizes on its own remaining cake. This last fact permits the very small $W$.

## Precision with a fixed allocator

The size rule uses an accuracy exponent $O_m(D)$ at high rank. Substituting that exponent in an exponential dependence on precision would invalidate the cost claim. Instead we use a simple composition that needs only the fixed-exponent result. This also works with the [original allocator](../../manuscript/sections/app5.tex#L368-L377).

Let $K$ be the size parameter of the call, either $k$ or $2k$. At the applications above the initial shortfall is at most $(1000K)^{-10}$ times the current mass in every positive row for large enough $k$, or at most twice that amount in the real call. Throughout, leave old holdings at their labels and use the same graph. To obtain relative error at most $K^{-b}$ for $b\ge1$, repeat the following $\lceil b\rceil$ times.

* Take a reserve of relative rate $K^{-2}$ with error at most $K^{-4}$ in every positive row by direct rounding. The rest has value at least half the old mass.
* Use the [fixed allocator](market.md) at exponent 20 on this rest with the actual holdings. Keep its physical allocations and its matching. Continue with the reserve.

The first entrance has slack. The latest shortfall is at most $K^{-20}$ times the preceding mass, hence at most $2K^{-18}$ in the new reserve's units. This suffices even after removing the next reserve, since $2K^{-18}\le 3(1000K)^{-8}/2$ for large $K$. Positivity is preserved throughout. After the repetitions the final reserve is worth at most $(2/K^2)^{\lceil b\rceil}\le K^{-b}$ in the original row units. Use a final complete call at exponent 20 on it. Thus the total cost is
$$
 O((1+b)K^{2.69}\log(2K)).
$$
No recursion is unrolled to a growing exponential depth. The fixed call's internal recursion and the independent remainder are counted on each repetition. Calls from empty holdings and on sign copies are legitimate instances. All current pieces have original row mass at most one, so choosing $K^{-b}\le\epsilon$ in each call suffices. By (1) we can use $b=O_m(1+D)$, including the fixed inverse powers for $g$ and $\tau$. This proof requires actual shortfall slack. We do not apply it directly at an entrance specified solely by external support prices.

## Cost over the exact protocol

With the original $B=\lceil k^{19/20}\rceil$ and $m=4$, the sign, bonus and real allocations together cost
$$
 O_m\big(k^{2.69+1/m}\log(2k)\big)=O(k^{2.94}\log(2k))=O(k^2B).
$$
Taking the constant number of credit stocks, the initial stocks and the tail uses $O_m(k^2(1+D)\log(2k))$ direct-rounding queries. The $O(k)$ arm splits use only the original polynomial accuracy on the $B$ designated readers. The [private-block estimate](../physical/scalar.md#cost-and-scope) therefore remains $O(k^2B)$. No fine bonus accuracy is imposed on these cuts. The arm values are measured as they are, and the later markets compare those actual values.

The [sum of peaks](../compiler/common.md#cost-and-termination) still pays $O(k^2 B)$ for earlier attempts at the high stop or $O(k^2 s)$ at ordinary success, where $s$ is the population outside the largest actual child. On a high exit both lists retain their signs so $s=\Omega(B)$, including with frozen buyers. All work therefore fits the [original phase sum](../../manuscript/sections/app4.tex#L229-L248) for worst-case $O(n^3)$ individual queries. Error terms at the split are solely for entrance to the exact children. No approximate answer is returned as a final allocation.

| Choice | Per-call fixed-precision exponent of query cost | High stop exponent | Market work excluding the logarithm |
|---|---:|---:|---:|
| Four payments with [the feasibility solver](market.md) | 2.69 | .95 | 2.94 |
| Six payments with the inherited solver | 2.76 | .95 | $2.76+1/6$ |
| Five payments with the inherited solver | 2.76 | .97 | 2.96 |

The final row uses the physical scalar implementation with $B=\lceil k^{.97}\rceil$. Since $B k^{.01}=O(k)$, its ordinary private-block bound stays valid. None of these alternatives asserts that four is a minimum for all approaches. On the [whole-award interface](limits.md) a fixed $m$ requires reciprocal guard exponent $\Omega_m(p^{1/m})$ in base $p$ at fixed inverse-polynomial witness scales. The construction achieves $O_m(p^{1/m})$ there, since $p\ge B$ at high rank. A faster precision routine could change the affordable number of payments.

The four choices are bonus decisions only. There is also one initial sign allocation and one final real allocation. Each of these six operations can use many fixed-precision calls. Counting them as six ordinary queries, or as six fixed-precision tasks, would understate the work.

## A binary version

For the simplest decision at each step take $m=\lceil\log_2(p+1)\rceil$ and $D=2$ directly. Use the same intervals and choose the size that puts fewer people at risk. The count of unresolved buyers halves. On the ordinary path, $w_0/\gamma=\Lambda^{13}/(100\cdot256^m)$ still suffices since $256^m=O((p+1)^8)$. On the physical path, (1) and the prescribed $\epsilon$ give $b=O(\log k)$. The $O(\log k)$ allocations can therefore run even on the original allocator with $O(k^{2.76}\log^3(2k))$ queries by the fixed-exponent composition. The extra direct splits take $O(k^2\log^3(2k))$. The high-arm bill and phase charge are unchanged. This version trades more payment rounds for less extreme absolute precision.
