# One market loop with sorted stacks

**Result.** The approximate allocator used in [physical division](../../protocol/division.md#ballot-exit) can achieve relative shortfall $k^{-b}$ with
$$
 O\big((1+b)k^{8/3}\log^2(2k)\big)
$$
individual Robertson–Webb queries. There is one sequence of markets. Each round sorts the cells of each stack once. There is no search for rotations and no second recursive allocation inside the loop. The proof uses the original market, stack and rounding lemmas. It allows expensive finite computation.

The main observation is that **only the final error has to be small for every buyer**. It suffices to halve a weighted sum of the remaining values each round. A particular buyer may assign almost all of her current bank value to the withheld suffixes. The initial sum is at most $k$, so a logarithmic number of halvings covers the extra factor. This permits a constant reserve fraction and a simple deterministic choice of suffixes.

Use the delayed remainder from [Appendix B.2 of the cubic manuscript in `20261213.zip`](../../rubric/20261213.md#3-delaying-a-remainder-in-the-cubic-market-routine) and the [joint grant test](../credits/market.md) from this repository. The aggregate sorting rule, potential and parameters below are the changes. The two **outer** ballot calls remain. See [the score and integration](accounting.md) before substituting this routine.

## Contract

Start with a recorded bank $V$ and a fixed table of values at open labels. There are $p\le k$ positive buyers, the same number of labels and a supplied open perfect matching. Its shortfall in row $i$ is at most $3(1000k)^{-8}v_i(V)$. Shortfall means the gap from the largest open value. The table may include numerical posts. Allocate all of $V$ to these labels and give an open matching of shortfall at most $k^{-b}v_i(V)$ in each row, for $b>0$.

Keep $k$ fixed. We work above a sufficiently large absolute population cutoff, as in the [original lemma](../../manuscript/sections/app5.tex#L367-L379). Bounded populations use the existing direct division before the ballot exit. When $p=0$ the caller handles the null case. A sole positive buyer can take all the cake. Only positive buyers enter the loop. Previously fixed material stays at its labels and each successive grant is permanent.

## The loop

For a piece $X\subseteq V$ write
$$
 W(X)=\sum_{i=1}^p v_i(X)/v_i(V).
$$
These denominators stay fixed, including when the bank changes. Let
$$
 a=1/1024,\quad H=\lceil k^{1/3}\rceil,\quad
 P=1/(10^{12}H^2),\quad S=\lceil 2k/(aH)\rceil,\quad
 \gamma=a/(10^6 k^{10}).
$$
At the start of a round, the unallocated cake is a bank $B$ and a disjoint pending piece $L$. Initially $B=V$ and $L$ is empty.

Use the [grid and stack lemmas](../../manuscript/sections/app5.tex#L385-L423) on $B$ with price cap $P$. In the first round construct the grid. Subsequently use the grid already built in the preceding round. With utilities $u_i$ in original value units, label $M(i)$ maximizes $A_{ij}/u_i+q_j$ among open labels $j$. Here $A$ includes the fixed values and all grants to date, and $0\le q_j\le a/20$. Initially optimize and support the assignment in these units. Since $u_i\ge v_i(V)/k$ at entry, the sum of shortfalls of the supplied matching is at most $3k^2(1000k)^{-8}<a/20$. The [small-price lemma](../../manuscript/sections/app5.tex#L45-L53) gives the required range.

1. Form whole stacks in the current market. Give zero-price cells to an active label immediately. In each stack sort positive-price cells $C$ by **decreasing** $W(C)/p_C$, where $p_C$ is the current price. Break ties in a fixed order.
2. In every stack reserve the shortest whole-cell suffix of price at least $a$. Let $R$ be their union. Build the next grid now on $B'=R\sqcup L$, with the same cap, separating consecutive reserved stacks by recorded seams and appending $L$ as one ordered piece. Denote its utilities by $u_i'$.
3. Choose a prefix for label $M(i)$ in each stack by the [test below](#the-grant-test). It must avoid $R$ and leave ungranted only cells or parts of cells touching the last $6a$ in price. Use at most $S$ fractional boundaries in total. Round those fractions physically, add the grants to $A$ and obtain the next support using $u_i'$.
4. Let $L'$ be **all** of $B$ outside the grants and $R$. Continue with $(B',L')$. The old $L$ has entered the new bank. The new $L'$ will enter one round later.

After $T=(\lceil b\rceil+1)\lceil\log_2(2k)\rceil+2$ rounds keep the last supported matching and give both remaining pieces to any one active label. All operations on disconnected pieces use the [recorded ordering convention](../../manuscript/sections/app5.tex#L8-L20). In particular the actual outputs of boundary rounding, including any zero-value intervals, determine the new pieces. No proposed fraction is used as physical cake.

## Why sorting suffices

A stack has price $g_i\in[1-P,1+P]$. Let $D_i$ consist of all cells meeting the interior of the last $6a$ in price. They have price at most $6a+P$. Their weighted mean of $W(C)/p_C$, using prices as weights, is at most the whole stack's mean. Thus
$$
 W(R)+W(L')\le\sum_i W(D_i)
 \le \frac{6a+P}{1-P}W(B)\le7aW(B).
$$
This holds even when the physical boundary rounding is uneven, since the entire boundary cell is covered. For $\Psi(B,L)=W(B)+2W(L)$,
$$
 \Psi(B',L')=W(R)+W(L)+2W(L')
 \le14aW(B)+W(L)\le\tfrac12\Psi(B,L).
$$
At termination $u_i\le v_i(B)$, so dropping the prices and assigning both remaining pieces increases shortfall from zero in the supported table to at most $(1+a/20)v_i(B)+v_i(L)$. In units of $v_i(V)$ this is at most $2\Psi(B,L)\le 2p\,2^{-T}\le k^{-b}$. The pending cake must be counted here, even though it did not enter the last grid.

## The grant test

A whole cell of price $x$ in stack $i$ is worth $xu_i$ to $i$ and at most $xu_h$ to any observer $h$. For nominal fractions use linear interpolation. Each reserved suffix is worth at least $a u_i$ to its old owner. The suffixes are disjoint unions of next-grid cells, so $u_i'>0$ and
$$
 r_i=u_i/u_i',\qquad a\sum_i r_i\le p\le k. \tag{1}
$$
Indeed the next price of the suffix is at least $a r_i$, and total spending is $p$. This remains true with the old pending piece in the next grid.

For nominal grants let $\widehat A$ be the resulting table. Enumerate the allowed prefixes, selecting a boundary cell for each permitted fractional cut. Try patterns with fewer such cuts first. Ask for fractions, credits $0\le z_j\le a/100$ and errors $e_i\ge0$ satisfying
$$
 \widehat A_{iM(i)}/u_i'+z_{M(i)}+e_i
 \ge \widehat A_{ij}/u_i'+z_j
 \quad\text{on all open entries},\qquad \sum_i e_i\le a/1000. \tag{2}
$$
Use a fixed first feasible pattern and a deterministic vertex of its bounded linear system. This single test does not dispatch on utility ratios.

Realize each fractional boundary on its cell by [two-color rounding](../../manuscript/sections/app5.tex#L231-L251) to error $\gamma$ relative to each positive cell reading. A null observer on that cell sees zero. A label's error in row $i$ is at most $\gamma P u_i$. By (1) the actual summed shortfall in the credited table is at most $a/1000+2\gamma P k/a<a/500$. Rematch optimally and add the resulting small nonnegative supporting prices **to** $z$. Translating their sum to minimum zero gives support of the new actual table with range at most $a/100+a/500<a/20$. The new matching may differ from the old one.

### A witness for the test

This specializes the [reciprocal penalty argument](../credits/market.md#existence-proof-for-2). Write $h=\sqrt H$, $s=a/(1000h)$. For $s/h\le y_i\le 2s$ propose a prefix of price $1-4a+q_{M(i)}-y_i$ and credits $z_{M(i)}=a/100-F(y_i)$, with $F(y)=y+s^2/y$. These credits lie in the permitted range since $F(y_i)\le2s+sh$. The price left in each stack is between $a+P$ and $6a$, so the reserved suffix fits and all ungranted material lies in $D_i$.

For the comparison to $M(j)$, the old supporting prices cancel from the grant difference. The new credited advantage is at least
$$
 r_i(y_j-y_i)+F(y_j)-F(y_i)=f_i(y_j)-f_i(y_i),
 \qquad f_i(y)=(1+r_i)y+s^2/y.
$$
Its unconstrained minimum occurs at $t_i=s/\sqrt{1+r_i}$, and
$$
 f_i(y)-f_i(t_i)=(1+r_i)(y-t_i)^2/y .
$$

* If $1+r_i>H$, use the constrained minimum $s/h$ exactly. It costs at most one fractional boundary. By (1) there are at most $k/[a(H-1)]\le S$ such rows.
* Otherwise round the prefix at $t_i$ down to the preceding whole boundary. This increases $y_i$ by at most $P\le s$, leaving it in the permitted interval. The row deficit is at most $(1+r_i)^{3/2}P^2/s$.

Summing the latter bounds and using (1) gives
$$
 \sum_i e_i\le\frac{hP^2}{s}(k+k/a)
 \le \frac{2000kHP^2}{a^2}
 \le \frac{2000}{10^{24}a^2}<a/1000 .
$$
Here $H^3\ge k$. This proves feasibility. Square roots and the case split are needed only in this existence proof.

## Cost

Each round builds one new grid, with $O(k)$ additional forced seams, and rounds at most $S$ cells. Appending a disconnected pending piece uses its recorded component values. Queries for a cut across those components are charged only where a new endpoint is needed. A legal plateau reply is kept at its actual position. The first grid is built once more at initialization. The cost per grid and set of boundary cuts is
$$
 O(k^2\log(2k)/P + k^2 S \log(2k/\gamma))
 =O(k^{8/3}\log(2k)).
$$
Multiplying by $T+1$ gives the stated bound for all $b>0$. No hidden exponential dependence on $b$ comes from branching into two markets. The grant search can still be exponential in the number of buyers. The large constants in the price cap make this a theoretical bound.

[Exact checks](check.py) cover the sorted suffix, the pending mass, the ratio and price inequalities, and grant witnesses on small tables. They do not replace the cited market and physical rounding proofs.
