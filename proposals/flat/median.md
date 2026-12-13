# A quadratic step by median cuts

**Claim.** At a positive entrance with all comparisons open, including arbitrary inherited holdings satisfying the entrance bound, one can get the [three-way progress guarantee](README.md#a-sufficient-lemma) in $O(k^2)$ individual Robertson–Webb queries. One can finish, hand off a division, or close at least $\lceil k/3\rceil$ edges with guards. The statement holds for all legal cut replies and makes no assumption about the number of different measures.

This proves a **local** statement. The next graph may have missing edges. The proof extends to the graphs specified below. It does not establish that later calls always have these properties.

## Why a median helps

A single cutter can disagree with everyone else by a tiny amount on one grant. Supporting prices can then erase the entire disagreement except on that cutter's one edge. Instead ask many people where each boundary should go. Pick a median separately at each boundary. A price shift that nearly explains the resulting table on a majority of complete rows must itself be nearly constant. This remains true after normalizing different rows by **different** reserve values.

There are two further difficulties. A discrepancy might be arbitrarily small and trimming can destroy the matching. Use the size of the $m$th deficit to choose a reserve, and repair two labels when the trims disagree. The repair needs room to rematch the other labels.

## Graph hypotheses and units

Let $k\ge2$. Call a row or label full if all its comparisons are open. The following suffice for an integer $m\ge1$.

- There are at least $3m-2$ full rows and at least $\max(2,2m-1)$ full labels.
- After forbidding any fewer than $m$ open edges there is a perfect matching. Even after prescribing any two disjoint **originally open** edges, the other rows and labels can be matched avoiding the forbidden edges.

For example, minimum degree on both sides at least $k/2+m$ suffices for the second condition. After forbidding, then removing the two prescribed pairs, minimum degree is at least $(k-2)/2$ on both sides. This implies Hall by considering sets of size at most half and larger sets separately. The complete graph qualifies with $m=\lceil k/3\rceil$. Small populations satisfying the hypotheses use the same rules.

Normalize each row on the starting residue. Keep the open graph fixed until a successful payment. Use the [entrance and return contract](../../protocol/README.md#state-and-contract) with $t=(1000k)^{-T}$, fixed $T\ge40$. Put
$$
 \eta=t^{70},\qquad \rho=t^{60},\qquad \mu=t^4,\qquad \lambda=t^8.
$$
All prefixes refer to the physical order of the recorded residue or the indicated grant. Take zero at the start and the whole piece for its total when positive. Reuse equal requests. Keep actual endpoints, including on plateaus. Use fixed tie orders and finite numerical optimization.

Throughout, **pay** means apply the [physical payment lemma](../../manuscript/sections/app5.tex#L168-L184) at supported slack $\eta$ to the complement of the edges with slack $<\eta$. If the tested payment fails it supplies a measured input on the preceding unspent state. If it succeeds it gives a tail with shortfall at most $t$ and a lead over each deleted rival exceeding twice the tail. A graph lacking connected matching coverage triggers division. All the tests use fixed inverse powers, including on arbitrarily small physical accounts. With $O(k)$ new runs the payment tail in reference units can be $\eta/40$.

## 1. Cut a provisional partition

Find an optimal open matching and [minimal nonnegative additive supporting prices](../../manuscript/sections/prelim.tex#L67-L106) $p^0$ on the old table $A$. Their sum is at most $k^2t$. Denote the slacks by $s^0_{ij}$. If at least $m$ edges have slack at least $\eta$, pay immediately on the entrance. Otherwise let
$$
 a_j=p^0_j+(1-\sum_\ell p^0_\ell)/k .
$$
A full row with every slack below $\eta$ votes for grant sizes
$$
 a_{ij}=a_j+s^0_{ij}-\frac1k\sum_\ell s^0_{i\ell}.
$$
They sum to one, are positive, and equalize $A_{ij}+a_{ij}$ across labels. Use **only** these voters. Fewer than $m$ full rows are excluded, leaving at least $2m-1$ voters.

For each interior boundary $b$ ask each voter for the mark at the sum of its first $b$ sizes. Use the lower median position. These positions are ordered since every voter's requests strictly increase. The resulting provisional grants $P_j$ exhaust the residue. Read all of them, costing $O(k^2)$ including the marks.

If any grant deviates from $a_j$ by more than $4k\eta$ somewhere, one of its boundary prefixes deviates from the nominal prefix by more than $2k\eta$ in that row. Some voter is on the opposite weak side of its own request at the selected mark and that request is within $k\eta$ of nominal. Return this prefix as a measured division on the untouched residue. Otherwise $P_j$ is worth at least $1/(2k)$ everywhere.

Set
$$
 B_{ij}=A_{ij}+v_i(P_j),\qquad d_{ij}=\max_{\ell:i\ell\in G}B_{i\ell}-B_{ij}.
$$
Finish if the zero deficits contain a perfect matching. Otherwise at least $m$ deficits are positive by the matching hypothesis. Also $d_{ij}\le s^0_{ij}+8k\eta$. Thus fewer than $m$ exceed $\rho/(2k)$.

## 2. Find a reserve scale or repair two grants

For each full label $b$ consider using a prefix $R^b$ of $P_b$ as a ruler. For every **open edge** $ij$ the target for reader $i$ on that grant is $d_{ij}/\rho$. Treat an infeasible request as later than all real marks. Take the $m$th latest endpoint. It is real since fewer than $m$ requests can be infeasible. Write $r^b_i=v_i(R^b)$. Then
$$
 \#\{ij:d_{ij}>\rho r^b_i\}<m,\qquad
 \#\{ij:d_{ij}>0,\ d_{ij}\ge\rho r^b_i\}\ge m. \tag{2}
$$
These follow by monotonicity, counting tied marks with multiplicity. The selected mark has a positive attainer. **Cost.** Sort the known deficits in each row in decreasing order. Ask only for the first mark per row and expose its successor when that row wins the latest remaining mark. This merges $k$ ordered lists in $k+m-1$ or fewer requests per host. Read each winning prefix in every row. Total cost is quadratic.

Seek a full label $b$ with $d_{ib}\le2\rho r_i^b$ for all $i$. If none exists choose a violating reader $i_b$ at each full label. For each $c$ fewer than $m$ labels $b$ have $d_{i_b b}>\rho r^{c}_{i_b}$ by (2), including $c$ itself. Thus there is a distinct pair $b,c$ with neither cross violation. Indeed on $l\ge2m-1$ labels at most $l(m-2)$ unordered pairs can have a cross violation, less than $\binom l2$. For $m=1$ failure was impossible.

Use [two-grant repair](repair.md) on $X=R^b,Y=R^c$. At $i_b$, $X_{i_b}<Y_{i_b}/2$ and $d_{i_b b}\le\rho Y_{i_b}$, so its cost fraction is at most $1/3+\rho$. The other label has the symmetric bound at $i_c$. The sum clears (1) of the repair lemma. All but fewer than $m$ edges have deficit at most $\rho v_i(X\sqcup Y)$ by (2), giving the required extension. This ends the step.

Otherwise fix the selected $R=R^b$, $r_i=v_i(R)$. Call an open edge cheap if $d_{ij}\le\rho r_i$. Fewer than $m$ edges are expensive. The label $b$ itself satisfies the weaker bound $2\rho r_i$ everywhere. Choose a **different** full label $c$ cheap everywhere. There are at least $m$ everywhere-cheap full labels. For $m=1$ every edge is cheap and we assumed two full labels.

## 3. Take small trims, with a second reference for the first grant

We will take a prefix $T_j$ in each grant worth about $\lambda r_i$ to row $i$. To repair a failed test the removal being tested and the reference must be disjoint. First make a spare reference in grant $c$.

Choose a row $h$ positive on $R$. Mark $Y$ in $P_c$ at $\mu r_h$ for that row. If any row $f$ sees
$$
 |Y_f-\mu r_f|>t^3\mu r_f ,
$$
apply the two-grant repair to $R,Y$ as justified below. Otherwise keep $Y$ as a spare reference $R'$ only. None of these tentative marks commits any cake.

**Choice of the final marks.**

- If all $r_i>0$, choose a single full row $h$ cheap on every label. Such a row exists by (2). In every $P_j$ take $T_j$ at $\lambda r_h$ by this reader.
- If some $r_i=0$, use the latest mark in each $P_j$ for $(\lambda r_i-d_{ij})_+$ over its open rows. All zero requests give an empty trim. A positive mark has a positive attainer $h$ with $v_h(T_j)+d_{hj}=\lambda r_h$.

All requests fit since $r_i\le1$ and every grant is worth at least $1/(2k)$. Evaluate each trim in all rows. With $Y=T_j$, check
$$
 Y_i\le (1+t^2)\lambda r_i\quad\text{for all rows},\qquad
 Y_i+d_{ij}\ge(1-t^2)\lambda r_i\quad\text{on open edges}. \tag{3}
$$
The latest-mark version automatically passes the second test. On any failure use $X=R$ unless $j=b$, when $X=R'$ instead. Restore all grants except the two being repaired.

### Why every failed test pays for repair

Write $x$ for the label supplying $X$ and $j$ for the label supplying $Y$. Use the following scales.

| Test | $X$ | $s$ | $l$ | $e$ |
|---|---|---:|---:|---:|
| Spare reference | $R$ | $1$ | $\mu$ | $t^3$ |
| Ordinary trim | $R$ | $1$ | $\lambda$ | $t^2$ |
| Trim of grant $b$ | $R'$ | $\mu$ | $\lambda$ | $t^2$ |

Put $q=l/s$. We have $t^8\le q\le t^4$, $q\le e/100$, $X_i\in(1\pm e/100)s r_i$ (inclusive), and $d_{ix}\le2\rho r_i$. In particular $D_i=X_i+Y_i\ge t^5 r_i$, so all cheap edges have deficit at most $t^{55}D_i$. They give the matching extension required by [repair](repair.md).

**Too much at $f$.** Here $Y_f>(1+e)l r_f$. Use $f$ for $X$ and the mark's reader $h$ for $Y$. The share $Y_f/D_f$ is at least $(1+e)q/(1+e/100+(1+e)q)\ge(1+e/2)q$, also when $r_f=0$. But
$$
 (Y_h+d_{hj})/D_h\le(l+\rho)/[(1-e/100)s]\le(1+e/8)q .
$$
This includes a positive latest mark. Subtract the first share from one and add the second cost and $d_{fx}/D_f\le 2t^{55}$. The sum is below $1-t^{12}$.

**Too little at $f$.** The marking reader $h$ has $Y_h=l r_h$ in this case. Use $h$ for $X$ and $f$ for $Y$. For the ordinary tests $(Y_f+d_{fj})/D_f\le(1-e)q/(1-e/100)$. For the spare test add at most $t^{55}$ to this bound since $c$ is cheap. But $Y_h/D_h\ge q/(1+e/100+q)$. The difference covers $d_{hx}/D_h$ and leaves more than $t^{12}$. Thus again the two prescribed rows have the required cost sum. The labels are distinct and the relevant edges are open.

## 4. Use a passed account

Keep all $T_j$ unallocated and set $U=\bigsqcup_j T_j$. Fix a perfect matching of cheap edges. The loss from the original row maximum at a matched label is at most $[(1+t^2)\lambda+\rho]r_i$. Every rival loses at least $(1-t^2)\lambda r_i$ by (3). Also
$$
 ((1-t^2)\lambda-\rho)r_i\le U_i\le k(1+t^2)\lambda r_i .
$$
The lower bound uses just the matched trim. Thus shortfall is at most $4t^2 U_i\le tU_i$. The zeros coincide with the rows null on $R$, so the second marking rule always ends at a mixed-null division if it gets here.

For positive rows check the normalized share of each trim. A range at least $\eta$ gives a measured division on this valid state. Otherwise $w_{ij}=v_i(T_j)/U_i$ differs from $1/k$ by at most $\eta$ since the single marking reader has equal trims.

**Median argument.** Compute support on the trimmed physical table in $U$ units, with prices $p_j$ and slacks $s_{ij}$. Suppose fewer than $m$ slacks reach $\eta$. A full voter with all these slacks below $\eta$ satisfies
$$
 B_{ij}=C_i+U_i(w_{ij}-p_j-s_{ij})
$$
for a row constant $C_i$. On any such row, $d_{ij}\le (\max p-\min p+3\eta)U_i$. Every voter used the equalizing targets in step 1. Subtract its row average and sum through boundary $b$. Since $A_{ij}+a_{ij}$ is constant,
$$
 \frac{\sum_{j\le b}(v_i(P_j)-a_{ij})}{U_i}
 =-\sum_{j\le b}(p_j-\bar p)+E_{ib},\qquad |E_{ib}|\le 3k\eta .
$$
At the median mark at least half the voters have each weak sign of the left side. Fewer than $m$ voters have a final slack at least $\eta$, so at least one good voter has each sign. Thus every centered price prefix has magnitude at most $3k\eta$. Consecutive differences give $\max p-\min p\le12k\eta$. Then every edge of slack below $\eta$ satisfies $d_{ij}\le(12k+3)\eta U_i<\rho r_i$, contradicting the second half of (2).

Thus at least $m$ slacks reach $\eta$. The price sum is at most $k^2t<1/4$. Pay on $U$. The saved matching for a failed reading is the cheap matching, with the trims still unspent. This proves the local claim.

## Costs and limits

Both matching optimizations and sorting the deficit lists require no valuation queries. Each grant or reserve pass uses $O(k^2)$ queries including all chosen endpoints. Only one repair can run, as it returns a division. Its private bisections and two-row rounding fit the same bound. All gaps sent to division are inverse polynomial in current units, even for unboundedly small $D_i$ or $U_i$. For example the measured gap on payment failure can be $t\eta/400$.

The proof imports direct moment rounding, ordinary support and the physical payment lemma. It uses no modeled recursion. The graph hypotheses are real limitations. Even a dense graph missing a perfect matching of edges has no full voters or full hosts. The proof gives no reason successive payments cannot produce such graphs.

## Checks

Run `python3 proposals/flat/check_median.py` from the repository root. The [fixtures](check_median.py) compare median marks with optimal assignments on 168 small tables, test the ordered-list merge against all marks on 2,625 hosts, exercise the crossed-host case, and check 308 pairs of payments with synthetic moment outputs. They include tied marks, zero readings, winners outside the two designated readers and arbitrary positive row rescalings. The bounds for excessive and insufficient removals are also tested with the displayed powers. These are local checks. They do not constitute a proof or an end-to-end implementation.
