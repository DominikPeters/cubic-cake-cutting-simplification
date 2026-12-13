# A quadratic test for a dense provisional allocation

Here is the physical part of the [dense step](dense.md). The input is an arbitrary provisional partition with large grants and few large deficits. Unless it already gives progress, almost every reader must see essentially **the same table after normalizing each row by its range**. That conclusion can be tested before making any withdrawals. It lets us choose between many proposed allocations of the same cake.

## The test

Use the genuine positive [entrance](../../protocol/README.md#state-and-contract) with $k\ge128$ and at most $q\le k/128$ missing comparisons at each reader and label. Normalize on the entrance residue. Put
$$
 a=\lceil k/128\rceil,\quad m=\lceil k/32\rceil,\quad
 t=(1000k)^{-T},\quad T\ge40,\qquad
 \eta=t^{200},\quad \rho=t^{140},\quad L=t^4,\quad e=t^2.
$$
The provisional grants $P_j$ exhaust the residue, with $v_i(P_j)\ge1/(2k)$ everywhere. On the open edges write
$$
 B_{ij}=A_{ij}+v_i(P_j),\qquad d_{ij}=\max_{l:il\in G}B_{il}-B_{ij}.
$$
Assume fewer than $m$ open deficits exceed $\rho/(2k)$.

For a row of positive open range $D_i$, let $N_{ij}=(B_{ij}-\min_{l:il\in G} B_{il})/D_i$. Say the table **aligns** if there is a set of at least $k-2q-(a-1)$ positive-range rows with

- two common open labels $x,y$ satisfying $N_{ix}\ge1-t$ and $N_{iy}\le t$ throughout the set,
- $|N_{ij}-N_{hj}|\le t$ for any two rows in the set and any label both see.

**Claim.** If the table does not align, we can finish, supply a division input or close at least $a$ open edges with guards in $O(k^2)$ individual queries. All operations testing alignment are finite arithmetic on recorded scores.

Finish if a perfect matching of favorites exists. Otherwise at least $m$ deficits are positive. Indeed deleting fewer than $m$ edges leaves minimum degree above $k/2$ on both sides and hence a perfect matching.

## 1. Establish a scale in each row

In every $P_b$ take the $m$th latest prefix request for $d_{ij}/\rho$ over open edges $ij$ **whose reader sees $b$**. Call this prefix $R^b$. Infeasible requests rank beyond all physical ones. There are fewer than $m$ of them. Use the start for zero, a recorded end for the total, and reuse equal targets in the same row. If fewer than $m$ requests are positive take the empty prefix. There are fewer than $m$ eligible edges with $d_{ij}>\rho R^b_i$. If the selected request is positive, at least $m$ eligible edges have $d_{ij}>0$ and $d_{ij}\ge\rho R^b_i$. Both statements follow by monotonicity, with ties counted. Subscripts on pieces denote their actual values.

Take $r_i$ to be the $\lceil k/4\rceil$th smallest of the $k$ readings $R^b_i$, including those at missing labels. Call $ij$ cheap when $d_{ij}\le\rho r_i$. By [the counting argument](cover.md#data-for-the-repair), fewer than $k/6$ open edges are noncheap. They cannot block a perfect matching. In particular at least one $r_i$ is positive, since otherwise all cheap edges would be favorites.

## 2. Compare several small prefixes

Use the set $C$ of labels $c$ cheap at every incident edge and seen by at least one row with $r_i>0$. There are more than $4k/5$ of them, by excluding the noncheap labels and those missed by one fixed positive row. In each take $Y^c$ at the latest mark for $Lr_i$ over the incident rows. Thus
$$
 Y^c_i\ge Lr_i\quad (ic\in G),\qquad Y^c_{h_c}=Lr_{h_c}>0
$$
for an attaining reader $h_c$. Put $z_i=\max_{c\in C}Y^c_i$, including missing entries. All small marks fit by the size hypothesis.

Every failed comparison below uses the [extended repair](cover.md). For clarity, if two prefixes $X,Y$ at different labels $x,y$ have witnesses $f,h$ seeing $x,y$ respectively, the required cost sum is
$$
 \frac{X_f+d_{fx}}{X_f+Y_f}+\frac{Y_h+d_{hy}}{X_h+Y_h}\le 1-t^{12}.
$$
All denominators used below are positive. The prefixes always include some $Y^c$, so the repair's coverage condition holds. All other tentative changes are discarded.

**Most readings approach the maximum.** For distinct $c,b\in C$ and $f,h_c$ both seeing $b$, test
$$
 Y^c_f\le (1+e)Y^b_f.
$$
On failure take $X=Y^b,Y=Y^c$ with witnesses $f,h_c$. The first cost is at most $1/(2+e)+\rho/L$, the second at most $1/2+\rho/L$. Their sum is below $1-t^{12}$. For a zero $r_f$ the deficit term is zero. If all comparisons pass, take a maximizing $c$ for each $f$. All but at most $2q$ labels $b\in C$ are seen by $f$ and satisfy $Y^b_f\ge z_f/(1+e)$, since it suffices that both $f$ and $h_c$ see $b$. This includes $b=c$ when visible.

**Some original requests remain large.** Choose a label $b$ cheap everywhere on its open edges, seen by a fixed row of positive $r_i$, and with at least $|C|/2$ indices $c\in C$ satisfying
$$
 c\ne b,\qquad R^b_{h_c}\ge r_{h_c}.
$$
For each $c$ fewer than $k/4$ indices $b$ fail the inequality. Excluding also $c$, fewer than $k/6$ noncheap labels and at most $q$ missed labels leaves more than $k/2$ choices. Average over $c$.

For each $f$ seeing $b$, choose such a $c$ also seen by $f$ with $Y^c_f\ge z_f/(1+e)$. Test $Y^c_f\le 2L R^b_f$. On failure take $X=R^b,Y=Y^c$ with witnesses $f,h_c$. Since $Y^c_f\ge Lr_f$, the costs are at most $1/(1+2L)+\rho/L$ and $L+\rho$. Their sum again permits repair. Consequently on a pass
$$
 z_f\le 3L R^b_f\qquad(fb\in G).
$$
The selected $R^b$ is positive in the fixed row, since that row sees some $c\in C$. Hence at least $m$ positive deficits satisfy $d_{ij}\ge\rho R^b_i$ with $i$ seeing $b$.

## 3. Take actual trims

In each $P_j$ take $T_j$ at the latest mark for $(Lz_i-d_{ij})_+$ over the incident rows. All zero requests give an empty trim. Test
$$
 T_{j,f}\le(1+4e)Lz_f \quad\text{for every row }f,
$$
where $T_{j,f}=v_f(T_j)$. On failure let $h$ attain the positive mark. Choose $c\in C$ different from $j$, seen by $f$, with $Y^c_h\ge z_h/(1+e)$ and $Y^c_f\ge z_f/(1+e)$. At most $4q+1$ exclusions suffice. Use $X=Y^c,Y=T_j$ and witnesses $f,h$. Since $Y^c_f\le z_f$ and $T_{j,h}+d_{hj}=Lz_h$, the costs are at most $1/(1+(1+4e)L)+\rho/L$ and $(1+e)L$. Their sum is below $1-t^{12}$.

Otherwise withhold $U=\bigsqcup_j T_j$ and take a perfect matching of cheap edges. Every row sees at least one member of $C$, so $z_i\ge Lr_i$. The loss from the provisional maximum at a matched label is at most $[(1+4e)L+\rho/L]z_i$. Each open rival loses at least $Lz_i$ by the latest-mark rule. The matched trim alone gives the lower bound in
$$
 (L-\rho/L)z_i\le U_i\le k(1+4e)Lz_i .
$$
The shortfall is at most $tU_i$. At least one row stays positive. Take a mixed-null division if needed. On positive rows, a normalized share range at least $\eta$ for any $T_j$ gives a measured division on $U$.

## 4. Price the trimmed table

Compute minimal nonnegative [supporting prices](../../manuscript/sections/prelim.tex#L67-L106) $p_j$ and slacks $s_{ij}$ on the actual trimmed table in $U$ units. Their price sum is at most $k^2t$. If at least $a$ slacks reach $\eta$, [pay](../../manuscript/sections/app5.tex#L168-L184) to close them. On failed payment keep the cheap matching on the unspent trims for measured division. On success test the actual successor for graph division.

Suppose fewer than $a$ reach $\eta$. Let $w_j$ be the trim shares in any one reference row. For row constants $F_i$ and $Q_j=w_j-p_j$ we have
$$
 B_{ij}=F_i+U_i(Q_j-s_{ij}+\epsilon_{ij}),\qquad |\epsilon_{ij}|\le\eta.
$$
There is no need for the shares $w_j$ to equal $1/k$. Among the $m$ large deficits from step 2 one has $s_{ij}<\eta$. On this edge $U_i\le 4kL^2 R^b_i$ by the two upper bounds. Thus
$$
 \operatorname{osc} Q+3\eta\ \ge\ d_{ij}/U_i\ \ge\ \rho/(4kL^2).
$$
In particular $W=\operatorname{osc} Q> 100\eta/t$. Choose labels maximizing and minimizing $Q$. Remove the at most $2q$ rows missing either and all rows with any slack reaching $\eta$. In each remaining row the full range in $U_i$ units lies in $[W-3\eta,W+3\eta]$. At each visible label the range-normalized entry differs from $(Q_j-\min Q)/W$ by at most $6\eta/(W-3\eta)<t/8$. This is exactly the alignment excluded in the claim.

## Cost

For step 1 sort each row's deficits once. At each host merge the decreasing request lists of the eligible readers, querying only the head from each list and the next mark from a list when its head is removed. At most $k+m-1$ requests and $k$ readings of the selected prefix are needed per host. The other two prefix passes have at most $k$ requests and $k$ final readings per label each. All comparisons between already read prefixes are arithmetic. At most one repair or payment runs. It costs $O(k^2)$ queries, including the private reserve searches. All marks use recorded endpoints, including on plateaus. With $O(k)$ new runs, the payment can use tail fraction $\eta/40$, so even its failed-reading gap $t\eta/400$ exceeds the [division threshold](../../protocol/README.md#state-and-contract).
