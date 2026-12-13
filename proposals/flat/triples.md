# Finding a good permutation in polynomial time

The [dense step](dense.md) makes fixed pieces with open scores $F_{ij}$ and movable pieces with values $V_{ij}$. For any permutation $\pi$ the resulting scores are $B_{ij}=F_{ij}+V_{i,\pi(j)}$. We need a layout which **fails** the [alignment test](reserves.md#the-test). Write $d=2q+\lceil k/128\rceil-1<3k/128$. An aligned layout has at least $k-d$ good readers. They have positive open range, share near-extreme labels and agree to $t$ at every common label after range normalization.

**Result.** A deterministic polynomial number of arithmetic operations suffices to choose a layout. No further queries are used. At least a fraction $1/24$ of all layouts fail alignment.

We find disjoint pairs of readers, each with a triple of movable pieces. For each pair at least one of the six orders on **any three common labels** prevents the two readers from both being good. We can count how many pairs would fail before committing to an order. The reader pairs are disjoint. Their triples may overlap arbitrarily.

## 1. Pair readers with incompatible values

Write $\operatorname{osc}$ for maximum minus minimum. Put
$$
 S_i=\operatorname{osc}_{j:ij\in G}F_{ij}+\operatorname{osc}_j V_{ij}.
$$
For $S_i>0$ divide both parts by $S_i$, writing $f_i=F_i/S_i$, $v_i=V_i/S_i$ as numerical rows. A row with $S_i=0$ can never be good. Call $h$ a reference candidate if $S_h>0$ and $\operatorname{osc} v_h\ge1/20$. For each such $h$ fix maximizing and minimizing movable indices $u,v$. Write $\delta_i=v_i(u)-v_i(v)$ for this comparison, so $\delta_h\ge1/20$.

Call $i$ compatible with $h$ if $S_i>0$, $\delta_i\ge1/1000$, and at every index $w$,
$$
 \left|\frac{v_i(w)-v_i(v)}{\delta_i}
       -\frac{v_h(w)-v_h(v)}{\delta_h}\right|\le 10^8t . \tag{1}
$$
Greedily pair a remaining candidate $h$ with a remaining incompatible reader $i$, removing both, until we have $\lceil k/5\rceil$ pairs or there is no such pair.

**If we stop short, every layout fails alignment.** More than $3k/5$ readers remain.

- Suppose a candidate $h$ remains. Every remaining reader is compatible with $h$. In (1) subtract each displayed row's mean over all indices. The two centered rows now differ by at most $2\cdot 10^8t$ per entry. All divisors are positive. Since more than half the readers remain, each movable boundary has a remaining voter of each weak sign by the [movable median](dense.md#construction). Every centered prefix in the reference row therefore has magnitude at most $2\cdot10^8kt$. Consecutive differences bound the range of its entries by $8\cdot10^8kt<1$. Yet that range is one.
- Otherwise suppose some layout aligns. Among the remaining readers, take the good rows seeing the fixed anchor and eligible for the fixed votes. Their number exceeds $3k/5-d-q-(\lceil k/128\rceil-1)>k/2$. They all satisfy $\operatorname{osc}v_i<1/20$, so their open range after adding the movable pieces is at least $9S_i/10$. In one such row at least one common extreme label differs from the anchor by at least $(1-2t)/2$ after range normalization. Every such row sees this same difference with the same sign and magnitude at least $1/2-3t$. Removing the movable pieces changes the unnormalized difference by less than $S_i/20$. Thus a strict majority of all readers voted on the same strict side of the [fixed-piece median](dense.md#construction) for that label, impossible.

In this case use the identity layout. Otherwise keep exactly $\lceil k/5\rceil$ pairs.

## 2. Two numerical tests on three labels

For a selected pair $(h,i)$ with $S_i=0$, count a failure in every permutation. Otherwise use $u,v$ from $h$ and take $w$ distinct from them maximizing the absolute residual
$$
 |v_i(w)-v_i(v)-c(v_h(w)-v_h(v))|,\qquad c=\delta_i/\delta_h.
$$
This fixes the triple before assigning positions.

When the triple occupies three labels visible to both readers, restrict $f_i,f_h$ to those positions. Write $W_i=f_i+P v_i$ and $W_h=f_h+P v_h$ on these positions, where $P$ places the three movable entries in their selected order. The full open range of the scaled row $W_i$ lies between $\ell_i=\max(0,1-2\operatorname{osc}v_i)$ and 1, independent of where the other pieces go.

For three coordinates use the signed area
$$
 [r,s]=(r_1-r_3)(s_2-s_3)-(r_2-r_3)(s_1-s_3).
$$
Count a failure if either of these tests fails.

1. $|[W_i,W_h]|\le4t$.
2. For any two of the positions $x,y$ with $A=W_h(x)-W_h(y)>2t$, require
   $W_i(x)-W_i(y)\ge\ell_i(A-2t)$.

Both are necessary for two good rows. In range-normalized units their two contrasts from position 3 agree to $2t$ and have magnitude at most one, giving the area bound. Multiplying back by the two ranges can only decrease it. In the second test the contrast in the normalized row of $h$ is at least $A$, so the corresponding contrast in the normalized row of $i$ is at least $A-2t$.

### Why at least one order fails

Suppose all six orders pass. Average $[W_i,W_h]$ multiplied by the sign of the permutation over the six orders. The fixed term cancels. Terms linear in a single permuted row cancel because each entry occurs in each position once with either sign. The signed area of two permuted rows changes by the permutation sign itself. Hence
$$
 |[v_i,v_h]|\le4t
$$
on the movable triple. In the order $u,w,v$ the absolute area is $\delta_h$ times the chosen absolute residual. Thus the maximum residual over **all** indices is at most $80t$. If $\delta_i\ge1/1000$, this already implies (1), a contradiction. So $c<1/50$, possibly negative.

We also need the orientation of the two rows. Put $G=f_i-cf_h$ on the three labels and $E=v_i-cv_h$ on the movable indices. Then $\operatorname{osc}E\le160t$. For every order,
$$
 W_i=cW_h+G+PE,\qquad
 |[G,W_h]|\le4t+2(160t)=324t .
$$
Compare two orders interchanging $u,v$ while leaving the third position fixed. The two $W_h$ rows differ by $\delta_h(1,-1,0)$ up to position order. Consequently $|2G_3-G_1-G_2|\le648t/\delta_h$ and the same holds for each choice of the third position. Subtract two such expressions to find $\operatorname{osc}G\le8640t$. Thus in every order
$$
 \operatorname{osc}(W_i-cW_h)\le 9000t .
$$

One of the two orders exchanging the extremes has a contrast $A\ge\delta_h\ge1/20$ between those positions, oriented from higher to lower. The corresponding contrast in $W_i$ is at most $cA+9000t$. If $c\le-1/50$ this is negative, failing test 2. If $|c|<1/50$, then $\operatorname{osc}v_i\le |c|+160t<1/20$ and $\ell_i\ge9/10$. Now $cA+9000t<(9/10)(A-2t)$, again failing test 2. This proves the assertion for arbitrary common positions.

## 3. Choose positions by conditional expectation

In a uniform permutation each triple lies on three common labels with probability at least $1-6q/k$. Conditional on these positions the six orders are equiprobable. Count zero for a hidden triple, except for the unconditional zero-range failures. The expected number of failing pairs is at least
$$
 \lceil k/5\rceil(1-6q/k)/6 > d.
$$
The failures can be dependent. Since each costs at least one distinct good-set exclusion, more than $d$ rule out alignment. Even bounding the count by $d$ on aligned layouts and by $\lceil k/5\rceil$ otherwise, the fraction failing alignment is at least
$$
 (1-6q/k)/6-d/\lceil k/5\rceil \ \ge\ 1/24 .
$$

Assign the movable pieces in fixed order. For each free destination, compute the conditional mean after assigning the next piece there. Sum the per-pair probabilities by enumerating all injections of the still unplaced members of that pair's triple into the remaining labels. Choose a destination of maximum mean, resolving ties in fixed order. This never decreases the mean. At the end more than $d$ pairs fail. Even a direct implementation uses only $O(k^6)$ elementary arithmetic operations and comparisons for this search, all on already known values.

## Checks

Run `python3 proposals/flat/check_triples.py`. The [exact tests](check_triples.py) compare the six orders on 4,000 triples of positions, including reversed scores which the area test alone cannot reject. They also check the inequalities on aligned rows, the counting margins through 1,024 readers and two larger sizes, and conditional expectations for overlapping triples on small assignments.
