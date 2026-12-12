# A certificate for finishing an entire division with arbitrary groups

This version tests the actual cake **before** running any costly group allocations. It has no hypothesis on how a reader values the interior of a cell. There is no angular condition, no minimum separation scale, and no need to know which readers are alike. The test can fail.

It uses a published result as a black box. [Haris Aziz, *A Deterministic Polynomial-Query Protocol for Envy-Free Cake Cutting*, Lemma 7 and the preceding paragraph](https://cgi.cse.unsw.edu.au/~haziz/EFcake.pdf#page=13) ([arXiv 2611.30002](https://arxiv.org/abs/2611.30002)) gives certified trimming for $s$ readers on $s$ disjoint ordered pieces with measured components, using $O(s^5\log(2s))$ individual queries. Buyers obtain suffixes of different pieces, without envy. Certification implies that at least one of the pieces remains whole. The lemma includes zero values and its Appendix B handles arbitrary legal cuts. Here we need only the suffix allocation and this one whole piece. The price of the published subroutine is charged in full.

## The test

Start with $k$ recorded provisional awards $P_j$ partitioning the cake, with empty or tied initial holdings. Assign one award $X$ to a reader $o$ who weakly prefers it to every provisional award. This is automatic if the cutter keeps one of her own equal-value awards. Partition the other readers and remaining labels into groups with as many labels as readers in each. The grouping and provisional awards may be selected by a numerical search on recorded data. Work with one proposed physical trial.

For each $i$ in a group $G$ let
$$
 M_i=\min_{j\in G}v_i(P_j).
$$
Require $M_i\ge v_i(P_h)$ for every label outside $G$, including $X$. For size-one groups no cuts are needed. [Three buyers](triples.md) need at most eight marks without the published routine. Groups already having a perfect matching of favorites on their own uncut labels also need no cuts. For every remaining group do the following.

1. For each $j\in G$ and each local reader $i$, mark a prefix of $P_j$ of value **strictly greater** than $v_i(P_j)-M_i$ in that row. For instance add $\min(M_i/2,\delta_i)$ with any chosen $\delta_i>0$ in the row's units. If $M_i=0$, use the full piece as a bound. Take the latest of these marks in the common order on $P_j$ and let $E_j$ be the prefix through it. Use $E_j=\varnothing$ at labels of groups requiring no cuts.
2. Let $E=\bigcup_j E_j$. Read the endpoints of the winning prefixes publicly. Test
$$
                 v_i(X)+v_i(E)\le M_i\quad(i\ne o).
 \tag{1}
$$

The total number of probes including publication is $O(\sum_G |G|^2+k^2)=O(k^2)$. Interior trials need be read only in the marking row. The order on each piece and the component readings let the protocol request each mark in a single component. Read the latest endpoint in all rows once. This works even if an earlier grid had many components. Choosing a smaller positive excess in step 1 does not increase the number of cuts. Strict excess prevents a mark on an initial part of a plateau from underestimating possible later trimmings.

## What a pass guarantees

Within each unresolved group apply the cited trimming lemma. For groups of two one can instead trim at most one prefix and let the second buyer choose. For three use the [two rounds of marks](triples.md). At least one original group award remains intact. Each reader weakly prefers her assigned suffix to that intact award, hence receives value at least $M_i$. If $i$ receives the suffix of $P_j$, its discarded prefix has value at most $v_i(P_j)-M_i$. By the strict mark for this particular row, the entire discarded prefix is contained in $E_j$. A zero lower bound was already handled by taking all of $P_j$. Point endpoints do not affect the comparisons.

Give every discarded part to $o$. This exhausts the cake. No buyer envies within her own group by construction. Every other group's awards only shrank. The reader $o$ kept an initial favorite and only gained. By (1) the enlarged award is still below every other buyer's attained minimum in that buyer's measure. Thus the allocation is exactly envy-free. No rebalancing after the last cut is required.

When assigning prefixes rather than suffixes in a special subroutine, reverse the order for that group in the test. In particular the [ordered trim lemma](ray.md) can use this test whenever its ordered-allocation hypothesis is available. Without a promise of alignment use certified trimming on a qualifying group.

### Why the strict mark matters

Take an award of unit value to reader $i$ with mass $1/2$ on each end and zero through a long middle interval. A cut at $1/2$ may stop before that interval while a later valid trim may remove all of it. Another reader may put most of her value there. A strict excess or the full-piece convention is essential for the claimed containment. There is no strictness requirement on the final envy inequalities.

## Query accounting

Private calls inside a group use only its own readers, taking the component readings as input. Each surviving award needs at most one new endpoint to be read by everyone else. There is no factor $k$ on the internal cost of the published procedure. With an initial grid of $kq$ cells the complete cost is
$$
       O\left(k^2q+k^2+\sum_{G\text{ unresolved}}s_G^5\log(2s_G)\right),
       \qquad s_G=|G|.
$$
Test that this sum fits before invoking the subroutine. In particular it fits the cubic budget for $q=O(k)$ and
$$
 \max_G s_G=O\left(\frac{\sqrt k}{\log^{1/4}(2k)}\right)
$$
since the sum is at most $k\,(\max s_G)^4\log(2k)$. One difficult group alone can have size $O((k^3/\log(2k))^{1/5})$. Larger groups with exact ties or an applicable elementary procedure need only their actual costs. For a failed test the additional charge beyond the provisional awards is quadratic. One such trial with $q=O(k)$ at the root fits even if the parent later runs in full. Paying for repeated failed high-resolution grids needs a separate argument.

### Consequence for almost coincident directions

Apply [the grouping theorem](groups.md) with $m=1$. For every active group the internal step can use certified trimming within this budget even when deviations coincide **only on the measured grid**. If condition (1) of that note holds on all subpieces, its proof by actual losses applies as written. Alternatively a sufficient version using only the early test here follows from an explicit bound.

Suppose each active $i$ has $K^{-1}\mu\le v_i\le K\mu$ on subpieces. Use $\delta_i>0$ in step 1. When the last mark for $j$ came from reader $i$,
$$
 \mu(E_j)\le K (D_i+\delta_i),
 \qquad D_i=\max_{l\in G}v_i(P_l)-M_i.
$$
For $M_i=0$ the same bound holds with no excess. Therefore every observer values $E$ at most
$$
 K^2\sum_{G\text{ unresolved}}s_G\max_{i\in G}(D_i+\delta_i).
$$
There is no multiplication by the number of local readers beyond the number of pieces. A strict surplus over this bound makes the pretest succeed. For example if $b=\min_{i\ne o}(M_i-v_i(X))>0$ in normalized units, take all $\delta_i=b/(4kK^2)$. If $K^2\sum_G s_G\max_{i\in G}D_i\le b/2$, the test succeeds. For comparable strengths and the other bounded parameters in the grouping proof, a sufficiently large $q=O(k)$ works for within-group directional errors of order at most a sufficiently small constant divided by $q$.

The promise on densities is sufficient only for this last estimate. One can run the physical test directly with any positive excesses and verify (1) without assuming any bound inside an unmeasured interval.

## Limit

The certificate can fail even at tiny absolute discrepancies. A zero margin to $X$ leaves no allowance for positive trimmings in that reader. A dense cluster can also violate the query allowance. The result replaces the entire subsequent protocol only on instances that pass. It does not remove any general fallback. [Checks](check_certificate.py) exercise the containment, the cost bound and 100 complete divisions with two groups of three, independently of the external trimming theorem.
