# A single matching for the plan and for restoration

The separate unspent allocation in the [general compiler interface](../../manuscript/sections/app5.tex#L67-L80) can be eliminated for the actual entrances of the two-child protocol. It is enough to support one matching using very small nonnegative corrections. Removing the corrections immediately gives the entrance inequality for the [high-rank procedure](ballots.md). There is no second matching and no need to optimize again separately inside each proposed group.

This argument begins at a genuine return satisfying [the trial contract](../two-child/settlement.md#the-contract). It includes a genuine population already requiring a null or component division. It does not assume that a speculative child's partition becomes a real division. It also does not establish the trial contract by itself.

## The invariant

Write $k$ for the population, $N=1000k$, $\xi=N^{-10}$ and $m=\Lambda^{15}$. On the current physical piece $U$ let $g_j$ be the actual promises, with $w=1-\sum_jg_j\ge r_*>0$. The density floor $r_*$ is fixed throughout the invocation. Let $A$ be the old physical table and $V$ that table after promises, so $V_{ij}=A_{ij}+\int_U g_j\,dv_i$. Write $S_i=\int_U w\,dv_i$. These are raw row values. The input has $O(H+1)$ nonzero promised rates on publicly measured cells.

Keep one open matching $M$, its proper partition with the frozen nulls separate, and nonnegative corrections $z_j$ of span at most two on the recorded partition. Require

$$
 \sum_j z_j(x)\le\xi \quad\text{for every }x\in U.
$$

With entries $D_{ij}=V_{ij}+\int_U wz_j\,dv_i$, require $M$ to be exactly supported with no further prices. For each positive row the lead against every open outside label, including any frozen label, must be at least $4m v_i(U)$. Null rows hold actual favorites. No quantitative separation is required of null readers.

**Automatic restoration.** On every open edge of every positive row,

$$
 V_{ij}-V_{iM(i)}
 \le\int_U w(z_{M(i)}-z_j)\,dv_i
 \le \xi S_i \le N^{-8}S_i.
$$

Thus after any failed attempt on this piece one can drop the corrections alone. The same matching with just the real promises satisfies the high-rank hypothesis. A null reader sees no change. The real promises must be kept. Dropping them as well would lose the estimate.

**One base formula.** If the proposed extra colors have constant total rate $x\le r_*/2$, put

$$
 b_j=g_j+wz_j+\frac{w(1-\sum_l z_l)-x}{k}.
$$

The last summand is nonnegative and identical at all labels. The rates sum to $1-x$, and every comparison in $D$ is preserved. Their span is $O(H+1)$, since there are $O(H+1)$ named promises, at most two independent functions in the corrections before multiplication by $w$, and a single common function. The extra colors are the ordinary reserves or one reserve and two families of offers. This is all the [division loop](common.md) needs from the plan.

## Obtaining the invariant at a genuine entrance

The genuine entrance has a matching $M_0$ with shortfall at most $\tau_0 S_i$ against every open label, $\tau_0=N^{-T}$ with $T\ge40$. Each null row holds a favorite. At a graph return install only the verified deletions, keeping all other cross-component comparisons open. At a measured or null return use the restored graph. Use the physical holdings and promises of that return. [Equation (1)](../two-child/settlement.md#the-contract) gives the bound by dropping the nonnegative guard on the right side. A genuine population at ordinary entry already has this bound without refunds. An all-null account terminates, including a completion with no cake left.

For every other input, freeze the labels of the null readers in $M_0$. On the positive subgraph normalize $V$ row by row by $S_i$. Maximize the assignment and take [nonnegative additive supporting prices](../../manuscript/sections/app5.tex#L49-L52) $q_j$. The old positive matching is feasible. The sum of positive row shortfalls at the optimum is at most $k\tau_0$, so every price is at most $k\tau_0$ and the price sum is at most $k^2\tau_0$. The new holder in each positive row is within $k\tau_0$ of the old matched value. Freeze that optimum together with the null pairs as $M$. Set $q_j=0$ on the frozen labels.

Put $\zeta=\xi/(8k^2)$. Use $z_j=q_j+\zeta f_j$ with the following nonnegative functions.

| Input | Partition and $f_j$ |
|---|---|
| Both null and positive readers | One positive group and the frozen group. Set $f_j=1$ on positive labels and zero on frozen labels. |
| All positive, graph requiring division | Contract $M$ and use its strongly connected components. Set $f_j$ to the component rank, decreasing strictly along each intercomponent comparison arc. Use ranks from $0$ to $k-1$. |
| All positive, measured return | For the returned statistic $Q\in[0,1]$, choose a consecutive gap $\Delta$ in its $w\,dv_i/S_i$ means with midpoint $c$. Set $f_j=1+s_j(Q-c)$, where $s_j=+1$ for a high holder and $-1$ for a low holder. Use these two groups. |

Nullity has priority. If either remaining division is available, both are sound with their own hypotheses. A graph needing division has at least two components by the [matching criterion](../../manuscript/sections/app5.tex#L53-L62). For a measured return with recorded range at least $d_0$, a consecutive gap of size at least $d_0/(k-1)$ exists. A positive singleton cannot require one of these divisions.

The corrections span at most the constant function and $Q$, and their pointwise sum is at most $k^2\tau_0+\zeta\max(k^2,2k)\le\xi$. They preserve all within-group comparisons. In units of $S_i$ the extra leads are as follows.

- For mixed nullity the matched value against a frozen rival can be short by at most $(k+1)\tau_0$. Thus the new lead is at least $\zeta-(k+1)\tau_0\ge\zeta/2$. The price on the positive label helps.
- A comparison across components gains at least $\zeta$ since its rank decreases.
- A comparison across the measured gap gains $2\zeta|\int_U Qw\,dv_i/S_i-c|\ge\zeta\Delta$. Only the initial group signal uses effective means. The later test list always uses physical means.

Since $S_i\ge r_* v_i(U)$ it is sufficient to take

$$
 4m \le r_*\zeta \min\{1/2,d_0/(k-1)\}.
$$

The [precision estimates](precision.md#minimum-gap-and-compiler-interface) give $r_*=\sigma^6/4$ or larger and $d_0=\sigma^{325}$. With $\sigma=N^{-B}$ and $B\ge81$ the right side is at least $4\sigma^{333}$ for $k\ge2$. One may take $\Lambda^{15}\le\sigma^{333}$. All powers are fixed before the compiler starts. No new reading or new choice of accuracy follows from the measured gap.

## Reestablishing the same invariant after every overrun

On a [successful offer attempt](common.md#the-true-supported-target-on-the-common-reserve) the new piece is $W$. Reset all $g_j=0$, so $w=1$. Use the actual rematched holdings with the selected offers. The new matching is supported with the constant corrections $z_j=\pi_j/\gamma$ and has outside lead at least $4m$ in $W$ units. The sum of these corrections is at most $k(4k+6)\Lambda^{10}\le N^{-12}\le\xi$. Thus the identical one-matching invariant holds again. This is independent of how often the attempt succeeds.

Only the old holdings, their genuine promises, the current piece and the one matching are needed on restoration. Failed provisional assignments never change these data. The proof permits recomputing the same virtual corrections from saved numerical information. It does not permit rearranging older grants. On a real division the child receives the actual grants, its own reserve and the usual comparisons. No child receives the correction functions.

## What still has to be checked

The [return audit](precision.md#composition-with-the-return-contract) and [audience audit](queries.md) have to supply the claimed matching, effective range, refund count and readings on every physical path, including a discarded speculative layout. The result here proves the interface implication once those inputs hold. It replaces the preparatory rematch of a general approximate plan. It keeps the positive optimization at entry and the rematch of an actual rounded base. It also keeps the paid distinction between the original promises and the virtual corrections. No extra R1 point is claimed.
