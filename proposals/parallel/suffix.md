# Protecting a narrow set of mixed labels across many markets

This is the continuation proof for the [cash-market construction](bank.md). It is local to the approximately envy-free layer built from empty holdings. A final rematch is permitted. The [assembly](split.md) spends only a small further stock on labels where two signs still meet.

Let $k$ be the population, including frozen readers, and $p\ge\lceil k^{.94}\rceil$ positive. Use the grids, whole stacks, nested residues $V_t$, utilities $u_i^t$ and parameters $a,P,T$ from [bank.md](bank.md). Normalize each row on its initial bank $V_0$. The measured quantities
$$
 r_i^t=u_i^t/u_i^{t+1},\qquad
 g_i(v,w)=u_i^w/u_i^v
$$
refer to the same bank units throughout. We use
$$
 \sum_i r_i^t\le 2k/a,\qquad
 g_i(v,w)\le k\, k^{-.005(w-v)}\quad(w\ge v)
 \tag{1}
$$
for large $k$. Indeed $u_i^v\ge v_i(V_v)/k$, and the next piece has mass at most $\lambda\le k^{-.005}$ times the previous mass in every row. Utilities themselves need not decrease.

## Parameters and conclusion

Fix integer $C\ge100$ and put
$$
 L_0=400C,\quad C_*=C+\lceil.0001L_0\rceil+2,\quad
 D=10000(C_*+2),\quad N=D+C_*+50,\quad L=10000N .
$$
These deliberately loose constants are independent of population. Include markets $0,\ldots,L$ and transitions $0,\ldots,L-1$. The trigger here is that in **some** transition $t<L_0$ at least $\lceil k^{.94}\rceil$ absolute departures of $r_i^t$ from their median exceed $k^{-C}$.

With that trigger we obtain the following from the bank, leaving unspent cake aside.

* A size parameter $k^{.91}\le b\le\lceil k^{.94}\rceil$ and an index $\ell\le D$.
* Physical grants $X_j$ with a matching of shortfall at most $k^{-45N}$ against all positive columns in bank units. Each buyer values at least one of the grants at $1/(2k)$ or more.
* A sign for each reader from thresholding $r_i^\ell$, with at least $\lfloor b/2\rfloor$ of each sign and threshold distance at least $k^{-C_*}/(100k)$.
* Call a reader near a label if its value there is within $k^{-5N}$ of the reader's largest grant. Count **all** near incidences at the labels with near readers of both signs. Their number is $O(k^{1.88})$.
* In unused pieces of the two markets $\ell,\ell+1$, a recorded stock and step functions distinguishing opposite signs as in [the assembly](split.md).

The cost including the grids is $O(k^2 b)$. Complete comparison within this layer matters. The old graph and old holdings are handled separately. The result is asymptotic, with no assertion that these constants are practical.

## Pick one transition with room behind it

Let $x_j^t$ be the $j$th largest absolute departure from the median at transition $t$. Use the discounted values
$$
 y_j=\max_{0\le t<L} k^{-.0001t}x_j^t .
$$
Start at $b=\lceil k^{.94}\rceil$, let $J=\lceil\log_2(2k)\rceil$ and $m=\lfloor b/J^2\rfloor$. Replace $b$ by $m$ until $y_m\le k^{.01}y_b$. This terminates at $b\ge k^{.91}$ for large $k$. The trigger implies $y_b\ge k^{-C_*}$ at the start. The maximum is at most $2k/a$, so only a fixed number of improvements by $k^{.01}$ fit. Dividing by a squared logarithm a fixed number of times preserves the stated lower bound.

Take a maximizing $\ell$ for $y_b$ and put $\zeta=x_b^\ell$. Since the undiscounted deviations are at most $2k/a<k^2$, we have $\ell\le D$. Also
$$
 k^{-C_*}\le\zeta=O(k^{.10}),\qquad
 x_m^t\le k^{.01+.0001(t-\ell)}\zeta\quad(t\ge\ell).
 \tag{2}
$$
In all rounds $x_m^t=O(k^{.10}J^2)$ by (1) and the median bound. The weights leave a long sequence of smaller pieces after the chosen transition and bound the subsequent errors relative to the separation scale even if that scale is tiny.

## Allocate and keep the credit slack

Start at $V_0$ with zero holdings and credits. At all transitions $t<\ell$ use the [general transition](bank.md#general-transition-with-incoming-supports) with $c=0$, $A=k^{.11}$ and no jumps. At most $2k/(aA)=O(k^{.90})$ rows need fractional boundaries on each such transition. Always append to persistent columns and carry the actual supported matching and credits. Take the fractional accuracy at most $k^{-100N}$ throughout.

At transition $\ell$ use the center, width $A$, quadratic scale $s$ and clipped spends of the [quadratic construction](bank.md#spend-and-support) with $b,m,\zeta$ chosen here. Include the incoming credits in the spends and old grants in the objective as in the general transition, still without jumps. Its scale proof uses only $x_m^\ell\le k^{.01}\zeta$, the median and the mass bounds. Take the [flexible width](bank.md#flexible-width-and-a-measured-separating-vector)
$$
 H=s\zeta^2 k^{-.24}=\Omega(k^{-.37}\zeta).
$$
Fix the threshold and its frontier $F$ of $O(k^{.88})$ columns from that lemma. At any column outside $F$, all rows with supported slack at most $H$ just after this transition have the same sign. To check this with incoming grants, (5) of the bank lemma gives
$$
 |d_j-d^*(r_i^\ell)|\le\sqrt{2s(H+2E)}\le\sqrt{8sH}
$$
for every such row, since the old supported slack is nonnegative. Thus the same clipping argument and choice of threshold in the **ratios** work. There is no need to threshold the full supported value, which includes the earlier grants.

Whether $\ell=0$ or $\ell>0$, the very first spend gives the original owner of each column at least $u_i^0/2\ge1/(2k)$ in bank units. That piece remains in the column even if its holder changes many times. Each buyer can still compare with that column at the end. This is why we make payments even before the selected transition.

Continue with the general transition of [bank.md](bank.md), using the previous optimal matching and additive credits, appending to the **persistent columns**. A buyer's current stack funds her currently assigned column. Each transition $t>\ell$ uses median center $c_t$ and
$$
 A_t=\min(k^{.11},3k^{.01+.0001(t-\ell)}\zeta).
$$
By (2) and $x_m^t=O(k^{.10}J^2)$ fewer than $m$ rows exceed this cutoff in absolute departure. Use the dyadic jumps there on every transition $t>\ell$. The split accuracy on a fractional boundary may always be tightened to $k^{-100N}$. This changes only constants in the cost bound.

Let $L^t_{ij}$ be the nonnegative supported slack on physical grants before transition $t$, computed in units $u_i^t$. These slacks are zero on that stage's matching. For each *fixed* column $j$ the transition estimate gives
$$
 L^{t+1}_{ij}\ge r_i^t L^t_{ij}-2 E_t,\qquad
 E_t=O(k^{-.57}),\qquad
 E_t=O(k^{-.66+.0001(t-\ell)}\zeta)
 \tag{3}
$$
for $t>\ell$. Indeed $s_t=a/[10^4 A_t(1+c_t+A_t)]$, $c_t=O(k^{.10})$, and $E_t\le 6kP^2/s_t$. Also $L^{t+1}_{ij}$ includes any deficit of the grant to $j$ below its nominal price in row $i$, in those new units, up to the same error. More precisely if that grant is worth less than $u_i^t/2$, then
$$
 L^{t+1}_{ij}\ge r_i^t/4-2 E_t.                     \tag{4}
$$
To see this, the upper bound on that entry in the proof of the general transition uses nominal expenditure at least $1-5a$, plus the physical error. Its upper bound can be decreased by $1/4$ in old units. All the omitted old slack, quadratic loss and jump losses are nonnegative. No sign of the spending error on another label is assumed.

At termination discard the last credits. The supported matching is within $2u_i^L$ of every rival in row $i$, less than $k^{-45N}$ since $u_i^L\le k^{-50N}$. For a near pair $ij$ in the actual grants, $u_i^L L^L_{ij}\le 2 k^{-5N}$. Summing (3) in physical units gives at any $v\ge\ell+1$
$$
 L^v_{ij}\le 2 k^{-5N}/u_i^v+
             2\sum_{t=v}^{L-1} E_t\,g_i(v,t+1).
 \tag{5}
$$
The first term need not be small at late levels. We will use this estimate only where it is justified.

## Readers whose utility has increased sharply

Set $v_0=\ell+1$. Call a reader irregular if
$$
 g_i(w,v)>k^{.16}\qquad
 (v_0\le w<v\le v_0+100000)
$$
for at least one such pair. The other readers are regular. This terminology concerns this proof only. It does not require the algorithm to test regularity.

Each irregular reader is near at most $2k^{.84}$ columns. Given $w,v$ as above, let $h$ maximize $u_i^h$ over $w\le h\le L$. Then $h>w$, and $u_i^h\ge u_i^w\ge k^{-2(D+100001)-1}$ by the measured-market lower bound. Since $D$ exceeds a million, the terminal value $k^{-50N}$ is smaller than this lower bound, so $h<L$. A near column must give this reader at least $u_i^h/2$ at transition $h$. Otherwise (4), followed by (3) in physical units, gives
$$
 2 k^{-5N}\ge u_i^h/4-2\sum_{t=h}^{L-1}E_t u_i^{t+1}
             \ge u_i^h(1/4-O(L k^{-.57})),
$$
a contradiction. All these distinct grants lie in $V_w$ which has row value at most $k u_i^w$. The count follows since $u_i^h>k^{.16}u_i^w$. Consequently all labels with only irregular near readers together use at most $2k^{1.84}$ near incidences.

## A label with a regular near reader

Fix such a label $j$ and a regular near reader $i$. For $v_0\le v\le v_0+200$ all later utilities are at most $k^{.16}u_i^v$. Up to $v_0+100000$ this is the definition of regularity. Beyond that point (1) gives the stronger bound $g_i(v,w)\le k^{1-.005(100000-200)}$. Also $u_i^v\ge k^{-2(D+201)-1}$. Thus (3) and (5) imply $L^v_{ij}\le k^{-.24}$ at all those early indices.

Let $i'$ be **any** near reader of $j$, regular or otherwise. Take $h$ maximizing $u_{i'}^h$ over $v_0\le h\le L$. We have $h\le v_0+200$ by (1). We claim
$$
 g_{i'}(v_0,h)\le 8^{200} k^{.16}.                   \tag{6}
$$
Prove backwards for $t=h-1,\ldots,v_0$ that $r_{i'}^t$ is within a factor eight of $r_i^t$. The comparison is only needed through the peak. At step $t$ all later utilities of $i'$ relative to $u_{i'}^{t+1}$ are bounded by
$$
 g_{i'}(t+1,h)\le 8^{h-t-1}g_i(t+1,h)\le 8^{200}k^{.16}
$$
by induction. For the first step this ratio is one. Thus (5) with $v=t+1$ gives $L^{t+1}_{i'j}\le k^{-.24}$ as well. Since $r_i^t\ge k^{-.16}$, the [dyadic jump estimate](bank.md#optional-dyadic-jumps) gives the required comparison of the two ratios. Multiplication proves (6), including the empty product when $h=v_0$. This argument does not require the two readers to compete for the same grant in a fixed matching. It only uses their slacks at the same persistent column.

By (1) and (6) we have, for $n=t+1-v_0=t-\ell\ge1$,
$$
 k^{.0001n}g_{i'}(v_0,t+1)
 \le k^{.0001n}\min(8^{200}k^{.16},k^{1-.005 n})
 =O(k^{.18}).
$$
Use the first bound for $n\le200$ and the second thereafter. Substituting the relative error in (3) into (5) yields
$$
 L^{v_0}_{i'j}
   \le 2 k^{-5N}/u_{i'}^{v_0}+O(L k^{-.48}\zeta)
   < H.
$$
For the terminal term use $u_{i'}^{v_0}\ge k^{-2(D+1)-1}$ and $\zeta\ge k^{-C_*}$. Thus **every** near reader of this label already lay in its original width-$H$ set. If both signs occur, $j$ must be in $F$. There are at most $O(k^{1.88})$ such incidences, including any irregular readers there. Together with the all-irregular estimate this proves the conclusion.

## Query count

The grids cost $O_L(k^{2.90}\log k)$. Transitions before $\ell$ add $O_N(k^{2.90}\log k)$ in total. At each of the boundedly many transitions from $\ell$ onward at most $m$ exact-boundary requests cost $O_N(k^2m\log k)$. Since $m\le b/J^2$ and $b\ge k^{.91}$, the sum is $O(k^2 b)$. All other selections, including identification of near readers, use public values. Unpaid whole cells at levels $\ell$ and $\ell+1$ are disjoint from these grants and each other. They supply the [utility coordinates](bank.md#the-utility-measurements-survive-in-the-unused-cells) needed to separate the remaining mixed audiences.

The lower size cutoff in these estimates is very large. All exponents and iteration limits are fixed independently of $k$ for a fixed incoming precision exponent. The bounded-size convention is the parent's. The construction is for query complexity alone.
