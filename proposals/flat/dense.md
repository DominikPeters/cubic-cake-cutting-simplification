# A quadratic step on graphs with few missing comparisons

**Claim.** At a genuine positive [entrance](../../protocol/README.md#state-and-contract), suppose at most $k/128$ comparisons are missing at each reader and each label. In $O(k^2)$ individual Robertson–Webb queries we can finish, supply a valid division input, or close at least $\lceil k/128\rceil$ comparisons with guards. The old holdings may be arbitrary subject to the entrance bound. In particular there is **no condition on price multiplicities** or on the accuracy of a physical price transfer.

This is a local result toward [replacing the trial](README.md#a-sufficient-lemma). It covers the graph missing a perfect matching for $k\ge128$, including [the family where whole grants stop working](transfer.md). The graph after the step may be outside the hypothesis. For $k<128$ the hypothesis requires the complete graph, so use the [original median step](median.md), or give the whole residue to a singleton.

## Idea

Make two sets of pieces. The first stays at the old labels. A median vote for each piece balances the corresponding label against one fixed anchor. The second set exhausts the remainder. Median votes for its successive boundaries balance the cumulative values. **Try every permutation of this second set numerically.** This takes no further queries once everyone has read both sets.

A [physical test](reserves.md) turns one partition into progress unless its table nearly agrees across most rows after rescaling. If every permutation exhibited this agreement, a swap of two movable pieces would isolate their value difference from the old holdings. Three pieces give enough swaps to compare readers' scales. That would force agreement on the entire movable set, contradicting the median votes.

## Construction

Let $k\ge128$ and let $q\le k/128$ bound the number of holes at any vertex. Normalize on the entrance residue and put
$$
 a=\lceil k/128\rceil,\quad t=(1000k)^{-T},\quad T\ge40,\qquad
 \eta=t^{200}.
$$
Use minimal nonnegative [supporting prices](../../manuscript/sections/prelim.tex#L67-L106) on the old open table, writing $A_{ij}=C_i-p_j-s_{ij}$. Then $\sum p_j\le k^2t$. If at least $a$ slacks reach $\eta$, [pay immediately](../../manuscript/sections/app5.tex#L168-L184), using the entrance matching if a reading fails. Otherwise fewer than $a$ rows have any such slack. Exclude those rows from the first votes only.

**Fixed pieces.** Choose any anchor label $b$. Let $f_j=1/(2k)+p_j$. Cut $K_b$ of reference value $f_b$ by any reader. If any other reading differs by more than $\eta$, take a measured division on the untouched entrance. For each $j\ne b$ in fixed order, use all nonexcluded readers seeing both $b,j$ to mark a prefix of the remaining cake of value
$$
 v_i(K_b)+A_{ib}-A_{ij}.
$$
Choose the lower median position as the end of $K_j$. Read the piece in every row. Requests are within $2\eta$ of $f_j$. If a reading differs from $f_j$ by more than $3\eta$, a voter on the opposite weak side gives a measured gap greater than $\eta$ on this piece, again on the untouched entrance. All requests fit by the bounds on preceding pieces and the price sum.

Write $F_{ij}=A_{ij}+v_i(K_j)$ on open edges. Among the voters for $j$, at least half have each weak sign of $F_{ij}-F_{ib}$.

**Movable pieces.** Call the remaining cake $V$. For each $1\le l<k$, every reader marks a prefix of $V$ of value $(l/k)v_i(V)$. Use the lower median of each boundary separately. The marks are ordered since every reader's targets increase strictly. Denote the resulting consecutive pieces by $P_1,\ldots,P_k$ and their values by $V_{ij}$. At least half of all readers have each weak sign of
$$
 \sum_{j\le l}(V_{ij}-\bar V_i),\qquad \bar V_i=v_i(V)/k.
$$
Check these prefix sums. If one has magnitude above $10k\eta$, use the same prefix on the untouched entrance. The opposite sign is available and $v_i(V)$ varies by at most $6k\eta$ across rows. Otherwise $|V_{ij}-\bar V_i|\le20k\eta$.

These sign assertions use only the order of actual marks. They allow arbitrary ties, plateaus and legal cut replies. The two sets of marks and the readings of all selected pieces cost $O(k^2)$.

**Choose a layout.** A permutation $\pi$ puts $K_j\sqcup P_{\pi(j)}$ at label $j$. Its provisional open table is
$$
 B^\pi_{ij}=F_{ij}+V_{i,\pi(j)}.
$$
Each new grant has value at least $1/(2k)$ in every row, since $v_i(V)\ge1/2-k^2t-3k\eta$. Also $F_{ij}=C_i+1/(2k)-s_{ij}\pm3\eta$, so every deficit is at most $s_{ij}+(6+40k)\eta$. Fewer than $a$ exceed $t^{140}/(2k)$.

Find a permutation whose table fails [alignment](reserves.md#the-test), using only these numbers. Apply the [dense grant test](reserves.md) **once**, to that layout. The next argument proves that **more than one permutation in 64** fails alignment. A fixed enumeration suffices, with potentially factorial running time. The quadratic bound is for queries only.

One can even screen a given permutation in polynomial time. For each column take the median of the normalized readings on its positive-range open rows. Discard any row of zero range or with a visible entry farther than $t/2$ from the corresponding median. Check whether some common high and low labels work on the requisite number of survivors. A pass implies alignment by the triangle inequality. A failure suffices for the physical test. Indeed [the final estimate](reserves.md#4-price-the-trimmed-table) in the only possible stall has error below $t/8$ per entry relative to a single normalized vector. Its witnessing rows are a strict majority in every column, so each is within $t/4$ of the medians. A column with no eligible reading fails the screen.

## Why some layout fails alignment

Suppose at most a fraction $1/64$ fail alignment. Choose one witnessing row set and two labels for each aligned layout, resolving all choices in fixed order. Use the empty set on every other layout. Call the selected rows good for that permutation. They have positive open range, share a near-maximum and a near-minimum, and their entries normalized to range $[0,1]$ differ by at most $t$ at any common label.

Use the uniform distribution on permutations **only for counting**. Call a row frequent if it is good with probability at least $9/10$. The mean number of rows left out is at most $2q+(a-1)+k/64<5k/128$. Thus fewer than $50k/128$ rows are not frequent. Write
$$
 S_i=\operatorname{osc}_{j:ij\in G} F_{ij}+\operatorname{osc}_j V_{ij},
 \qquad D_i^\pi=\operatorname{osc}_{j:ij\in G} B^\pi_{ij}.
$$
Here $\operatorname{osc}$ denotes maximum minus minimum. Every frequent row has $S_i>0$ and $D_i^\pi\le S_i$.

### Some frequent reader sees a substantial difference in the movable pieces

Suppose $\operatorname{osc} V_i<S_i/20$ for all frequent rows. Then $D_i^\pi\ge S_i-2\operatorname{osc} V_i>9S_i/10$ in every layout. Fix one aligned layout. Among the frequent good rows seeing the anchor and eligible for the first votes, choose any one. At least one of the two common extreme labels differs from the anchor by at least $(1-2t)/2$ in this row's normalized table. Call it $j$. On **every** such row this difference has the same sign and magnitude at least $1/2-3t$, by agreement at both labels.

Removing the movable pieces changes the difference by less than $S_i/20$, so $F_{ij}-F_{ib}$ has that same strict sign. There are more than $k/2$ of these voters, since fewer than $(50+3+1+1)k/128$ were lost to infrequency, the layout, anchor visibility and first-vote exclusion. This contradicts the fixed-piece median. Fix henceforth a frequent $h$ with $\operatorname{osc} V_h\ge S_h/20$, and choose indices $u,v$ maximizing and minimizing $V_h$.

### A random layout seldom cancels a row

For any $S_i>0$,
$$
 \Pr[D_i^\pi<S_i/16]\le(q+2)/k.
$$
If $\operatorname{osc} V_i<S_i/3$ the range is always at least $S_i/3$. Otherwise choose an extreme movable index $w$ with at least $k/2$ partners $z$ whose values differ from its value by at least $S_i/6$. Such an extreme exists by splitting at the midpoint of the range.

For a fixed starting layout, separately swap $w$ with each such $z$. Among partners whose starting labels are visible to $i$, at most one swapped table can have range below $S_i/16$. Indeed for two different partners, at the starting label of the first partner the swapped tables differ by at least $S_i/6$. At a visible label outside the three positions they agree. Their ranges would have to sum to at least $S_i/6$. Now choose the starting layout uniformly. Each swapped layout is uniform and each partner's starting label is hidden with probability at most $q/k$. Averaging gives the bound.

### Three swaps recover a common scale

Fix any frequent reader $i$ and any third index $w$ distinct from $u,v$. Choose a starting layout with all the following properties.

1. Both rows $i,h$ are good in the starting layout and in each of the three separate transpositions of $u,v,w$.
2. Both rows see all three positions.
3. The starting ranges satisfy $D_i\ge S_i/16$ and $D_h\ge S_h/16$.

The union bound on failure is at most $8/10+6q/k+2(q+2)/k<1$. This choice may depend on $i,w$. Write $N_i,N_h$ for the starting normalized rows and use primes for a single swap. The starting common high and low labels are $x,y$.

Consider a transposition at positions $b_1,b_2$. Let $P$ average the two coordinates at those positions and leave all others unchanged. It acts on the common visible labels. Then $P B_i=P B'_i$ exactly, and likewise for $h$. Unless the pair is precisely $\{x,y\}$, the contrast
$$
 A_i=(P N_i)_x-(P N_i)_y
$$
is at least $1/2-2t$, as is $A_h$. Define $A'_i,A'_h$ by the same formula on the swapped rows, **using the original $x,y$**. The agreement conditions give $|A_i-A_h|,|A'_i-A'_h|\le2t$. With $r_i=D'_i/D_i\le16$ and likewise for $h$, preservation under averaging gives $A_i=r_i A'_i$ and $A_h=r_h A'_h$. Thus $A'_h\ge1/48$ and
$$
 |r_i-r_h|\le48(2t+16\cdot2t)<1700t .
$$

Let $j,l$ be the two exchanged indices in starting order. Subtracting the swapped contrast from the original one at these positions gives
$$
 \frac{V_{ij}-V_{il}}{D_i}
 =\frac{N_i(b_1)-N_i(b_2)-r_i(N'_i(b_1)-N'_i(b_2))}{2}.
$$
Its difference from the expression for $h$ is at most $1000t$. At most one of the three swaps was excluded. The other two connect all three indices, so the normalized movable differences for **every** pair in this triple agree to $2000t$.

### The movable medians give the contradiction

Put $\Delta_i=V_{iu}-V_{iv}$. Since $\Delta_h/D_h\ge1/20$, the last estimate gives $\Delta_i/D_i\ge1/21$. In particular $\Delta_i>0$. Dividing the differences from $v$ by those from $v$ to $u$ gives
$$
 \left|\frac{V_{iw}-V_{iv}}{\Delta_i}-
         \frac{V_{hw}-V_{hv}}{\Delta_h}\right|\le 10^5t.
$$
Indeed the ratio for $h$ lies in $[0,1]$ and the numerator and denominator each change by at most $2000t$ before division. This statement no longer depends on the chosen layout. It holds for every index, trivially including $u,v$.

Center each of these rows by its own mean. Each centered prefix for $i$ in $\Delta_i$ units differs from the corresponding one for $h$ in $\Delta_h$ units by at most $2\cdot10^5kt$. More than half the readers are frequent. Therefore every boundary has a frequent voter of each weak sign. Each centered prefix in row $h$ has magnitude at most $2\cdot10^5kt$. Consecutive differences then bound the range of its centered entries by $8\cdot10^5kt<1$. But that range is exactly one by the choice of $u,v$. This contradiction proves the claim.
