# Two cash prices suffice for approximate cancellation

**Result.** On arbitrary *fractionally divisible* measured cash, a balanced whole-offer assignment and a cash market can be coupled to inverse-polynomial precision without a fixed point. Compute cash utility units at equal budgets, use those units to assign and price the offers, then recompute the cash market once at the adjusted budgets. The remaining comparison error is quadratic in the size of the budget change. An exact fixed point can fail even on positive data.

This gives a physical substitute for the high-rank exit **conditional on a verifiable sparsity test** at the cash markets. It dispenses with the recursive approximation solver on this class. It handles arbitrary old open holdings by applying the same quadratic estimate a bounded number of times before installing the offers. In general the physical cost need not pass the test. A separate [utility-ratio approach](bank.md) allows transferring credits between measured markets.

## One calculation

Use positive buyers with a fixed open graph, an old table $A$ and measured cash goods on which each buyer has positive total value. Let $u_i$ denote utility per dollar in an equal-budget, unit-income Fisher market on these goods, using [the usual divisible linear market](../../manuscript/sections/app5.tex#L385-L421). Let $M$ be any supported optimal matching for the old table in these units, with additive prices $q_j$ on labels. Also suppose there are whole awards $O_i$ indexed by buyer with subtractive prices $h_i$ in these units. Write $m_{ij}\ge0$ for a guaranteed offer margin. Thus for every open comparison to $M(j)$,
$$
 \frac{A_{iM(i)}-A_{iM(j)}}{u_i}\ge q_{M(j)}-q_{M(i)},\qquad
 \frac{v_i(O_i)-v_i(O_j)}{u_i}\ge h_i-h_j+m_{ij}.
$$
An empty menu with zero prices and margins is allowed.

Spend $b_i=1+q_{M(i)}-h_i$ on the same cash goods. Suppose $|b_i-1|\le D\le1/2$. Write $t_i$ for the new utility **per dollar**, so buyer $i$ receives cash worth $t_i b_i$. The Fisher inequalities bound her value of buyer $j$'s allocation by $t_i b_j$.

The ratio satisfies
$$
 (1+D)^{-1}\le t_i/u_i\le (1-D)^{-1}.
$$
Indeed take the buyers maximizing $t_i/u_i$, at value $R$. Any good they consume in the second market can be bought in the first only by buyers also attaining $R$. To see this, at such a good the new price multiplied by $R$ is attained as an old bid, and is an upper bound for every old bid. Equality forces the old buyer's ratio to be $R$. Thus if the maximizing set has size $m$, the old cost of its new consumption is $R$ times the spending there, at most $m$. This gives $R\le1/(1-D)$. Reversing the roles gives the other bound. Zero-price goods are irrelevant. Both markets can be calculated by finite support enumeration, replacing the agent count by total budget in each connected support component.

Attach both buyer awards to $M(i)$. The actual advantage against $M(j)$ is at least
$$
 u_i m_{ij}+(t_i-u_i)(b_i-b_j)\ \ge\ u_i(m_{ij}-4D^2).
$$
If a physical implementation loses at most $e$ in each cash own lower bound and rival upper bound, subtract another $2e$ in raw units. This estimate uses two price vectors computed in sequence and the whole offers never have to be reallocated.

## Applying the calculation at an actual high-rank entrance

Take the [physical entrance](../directed/assignment.md#hypotheses), without real refunds. Use population $k$, $p$ positive buyers, $N=1000k$, list size $B=\lceil k^{19/20}\rceil$ and normalize positives on the residue. The entrance matching's largest open deficit is at most $N^{-10}$. Keep null favorites and earlier closure witnesses. Take $0<\tau,\Gamma\le1$ the child tolerance and a recorded central gap on the list. Fix $c\ge0$ with $\tau,\Gamma\ge k^{-c}$ at large sizes. Use
$$
 L=\lceil 3c+25\rceil,\qquad
 \alpha=\Gamma\tau^2 N^{-30},\qquad
 g=\alpha\Gamma/(100p),\qquad
 w=g/N^4,\qquad e=w\tau^2/N^4 .
$$

Reserve a stock of rate $\alpha$ for the offers, a final tail of rate $w$, and $L+1$ cash pieces at equal rates $(1-\alpha-w)/(L+1)$. Use [direct rounding](../../manuscript/sections/app5.tex#L231-L250) to error $e$ in each mass and preserve the stock moment of the recorded statistic to that accuracy. The normalized mean in the stock changes by at most $2e/(\alpha-e)<\Gamma/6$. Every cash piece has value at least $1/(2(L+1))$ for large $k$. In each of its equal-budget markets $N^{-2}\le u_i\le1$, since summing the unit budget comparisons gives $u_i$ at least a $1/p$ fraction of this value.

### Reduce old deficits

On positive buyers and positive labels use the first $L$ cash pieces in turn. Apply the two-market calculation with empty offers, asking for physical error $e$ on each step. Reoptimize the evolving actual old table at that step's first prices. Grant the second market cash by the matching computed at this step. Leave the open graph unchanged.

If the previous maximum shortfall on the positive graph was $d$, the [support lemma](../../manuscript/sections/app5.tex#L49-L52) gives additive prices in $[0,kN^2d]\subseteq[0,N^3d]$. Whenever $N^3 d\le1/2$ the new shortfall is at most $4N^6d^2+2e$. Inductively after $\ell$ steps it is at most
$$
 N^{-10-\ell}+4e.
$$
Indeed $8N^{-14-2\ell}\le N^{-11-\ell}$ and $128N^6e^2\le e$. This also verifies the budget bound for every step. After $L$ steps the shortfall is at most $\alpha$ by the precision choices.

### Install the offers

Compute the first prices on the last cash piece. Form $p$ offers of each sign by the [two families and three assignments](../directed/assignment.md#two-whole-offers-per-buyer), replacing the units $c_i$ there by $u_i$. Only the $B$ listed readers need their offer masses accurate, to $\Gamma/(1000p)$ in stock units. At these prices each listed buyer still has the required sign and a net advantage exceeding $g$ before the common shift, by $u_i\le1$ and stock mass at least $\alpha/2$. Thus the selected signs give two groups each of size at least $\lfloor B/2\rfloor$, with $m_{ij}=g/(p+1)$ on opposite signs and $m_{ij}=0$ elsewhere. Each individual offer is worth at most $2N^2\alpha$ in every buyer's market units. The price ranges of the three assignments and the common shift give $0\le h_i\le 5 N^2\alpha$ after normalization.

Use the last physical cash market at $D\le 2N^3\alpha$, again with error $e$. Since $16N^6\alpha^2< e$, the total open shortfall is at most $3e$. An opposite-sign comparison has actual lead at least
$$
 g/[N^2(p+1)]-3e>2(w+e).
$$
The original matched positive label remains available in each comparison. Already in the first cash step the own grant is at least $N^{-2}/3-e$, by the utility and budget bounds. A buyer in that step could compare to her original label in the old supported table at a loss of at most $N^3 N^{-10}$. Thus the new matching beats every open frozen rival by at least $N^{-2}/3-e-N^{-7}-N^{-10}$. Afterwards the label received in this first step remains an available comparison and only gains. The final shortfall bound therefore still protects every frozen rival against the entire tail. Null rows see no new value. This also explains why no separate initial gift is necessary here.

Separate by actual sign with the frozen group as in [the physical ballots](../compiler/ballots.md). A two-color partition of the tail at half rates accurate to $1/8$ in tail units gives each child a reserve of at least $3(w-e)/8$ in every positive row. Thus $3e$ lies within its relative tolerance. The inherited witness proof handles earlier closed edges and each exact child receives its ordinary entrance.

## The physical test

On each cash piece build the first market [grid](../../manuscript/sections/app5.tex#L385-L421) of price cap $P=k^{-.90}$. Reuse this grid for the second market, whose prices are at most $2P$ by the ratio comparison. Choose a vertex of the second expenditure flow on its maximizing edges. Let $x_{jg}$ be buyer $j$'s fraction of good $g$, ignoring goods null for everyone. For the time being count only open comparisons, with each buyer's own label included.

For each buyer $j$ retain as an audience the buyer herself and all observers $i$ of her label for which
$$
 \sum_{g:x_{jg}>0} v_i(g)> b_j t_i.
$$
Round these fractions on the cash grid as color rates, preserving the mass for every selected buyer-observer pair to error $e$. Enforce the original positive support in each good. Then every nontested comparison is safe even if the observer values the entire support on the physical parts given to $j$. This test uses only recorded data.

Either of the following suffices to pay for a cash step in $O(k^2B)$ individual queries.

1. Each audience has at most $O(B)$ rows. Apply [private blocks](../../manuscript/sections/app5.tex#L315-L333) with depth $\lfloor\log_2 k/100\rfloor$ and the usual minimum one. The term $B2^\ell=O(k)$ and a constant number of blocks suffices.
2. The sum of audience sizes is $O(kB/\log(2k))$. Use ordinary direct rounding on all those moments.

One more interpretable sufficient test for the second bound is at most $O(k^{1.94})$ open comparisons whose *fractional cash slack* in dollars satisfies
$$
 b_j-\frac{\sum_g v_i(g)x_{jg}}{t_i}\le 2k^{-.80}.
$$
Indeed a vertex flow has no positive cycle in its bipartite support, since alternating expenditure around a cycle would disprove extremality. Thus there are at most $2p$ incidences at shared goods. If $j$ touches $d_j$ shared goods, the whole-support upper test exceeds its fractional cash value by at most $2P d_j$ in dollars. At most $2k^{.90}$ awards have $d_j>k^{.10}$ and their entire audiences together cost at most $2k^{1.90}$ moments. All others require only the indicated near comparisons and own readings.

The initial and final constant-color splits take $O(k^2\log k)$ queries, the offer stock $O(k^2 B)$ and each first grid $O(k^{2.90}\log k)$. These bounds include publication. They use the ordinary recorded-seam rules with arbitrary cuts at ties and flat portions. Since the number of stages depends only on $c$, the whole conditional method fits $O(k^2B)$. The grids can have full rank and the old graph can be complete. For instance private goods with one high owner and very small positive cross values have no close fractional rivals at any of these budgets if they are recorded separately and the cash pieces respect the goods. This is a condition on the produced measured cash tables. No claim is made that arbitrary inputs can produce such tables within budget.

One can test the audience counts before rounding at each stage, then restore everything on the first failure. Already incurred costs up to that failure respect the high-rank allowance. Adding such a test would keep the general fallback and add a branch. No unconditional simplification credit follows.

## Why exact simultaneous price consistency can fail

The quadratic discrepancy in the offer support can be real. Consider $p$ buyers, one cash good each and no old holdings. In convenient common units each buyer values her own good at one and all others at $1/(10p)$. Use cash budgets $b_i=1-h_i$ with $|h_i|\le1/2$. In every such market the owner buys her entire good, with price $b_i$ and utility per dollar $t_i=1/b_i$. Indeed this bundle and price system clears with strict optimality and the strictly concave log objective fixes the utilities. Every buyer's cash total is the same, and all measured values are positive.

Let $B=o(p)$ readers be listed. Of $2p$ offers take $\lfloor p/4\rfloor$ heavy and the rest light. Every unlisted reader gives all light offers a common value, and all heavy offers that value plus $\beta>0$. Give the listed readers the two exact sign families with the required gap. This can be done with the same total stock value in each row by taking a small $\beta$ and reducing the unlisted light value accordingly. One can choose all heavy offers in one sign. On a binary statistic split the listed mass on its two levels as prescribed by the listed means and divide each level according to the two rates. Split unlisted masses equally on the levels. This realizes the supplied numerical menu with nonatomic, positive subcell densities, keeping the cash pieces separate.

Assign any two whole offers to each buyer, with no repetitions. There must be an unlisted buyer $i$ with $r\in\{1,2\}$ heavy offers and an unlisted buyer $j$ with none. Otherwise the $B$ listed buyers could absorb all the heavy offers, or the heavy offers would suffice for every unlisted buyer. Exact subtractive support in the **second** market units would require
$$
 r\beta b_j\le h_i-h_j\le r\beta b_i .
$$
The first inequality forces $h_i>h_j$, hence $b_i<b_j$, contradicting the second. Even if each support inequality can lose $\xi$, writing $d=h_i-h_j$ gives $d\ge r\beta/2-\xi$ and $2\xi\ge r\beta d$. For $0<\beta\le1$ this implies $\xi\ge \beta^2/6$. This concerns exact separate support at endogenous prices. The actual cash awards can have plenty of slack. The two-pass calculation exploits the freedom to make the offer scale small enough for its second-order error.

[Finite arithmetic checks](check_joint.py) cover market sensitivity, repeated correction, clipping of the audiences and the inconsistent price inequalities. They are separate from the asymptotic cost proof.
