# A quadratic step on graphs with few missing comparisons

**Claim.** At a genuine positive [entrance](../../protocol/README.md#state-and-contract), suppose at most $k/128$ comparisons are missing at each reader and each label. In $O(k^2)$ individual Robertson–Webb queries we can finish, supply a valid division input, or close at least $\lceil k/128\rceil$ comparisons with guards. The old holdings may be arbitrary subject to the entrance bound. In particular there is **no condition on price multiplicities** or on the accuracy of a physical price transfer.

This is a local result toward [replacing the trial](README.md#a-sufficient-lemma). It covers the graph missing a perfect matching for $k\ge128$, including [the family where whole grants stop working](transfer.md). The graph after the step may be outside the hypothesis. For $k<128$ the hypothesis requires the complete graph, so use the [original median step](median.md), or give the whole residue to a singleton.

## Idea

Make two sets of pieces. The first stays at the old labels. A median vote for each piece balances the corresponding label against one fixed anchor. The second set exhausts the remainder. Median votes for its successive boundaries balance the cumulative values. **Choose the permutation of the second set after everyone has read both sets.** This takes no further queries.

A [physical test](reserves.md) turns one partition into progress unless its table nearly agrees across most rows after rescaling. A [three-piece argument](triples.md) finds pairs of readers for whom one of six orders must break that agreement. The median votes force enough such pairs, or already rule out agreement in every order. We can exploit many pairs simultaneously even when they use the same pieces.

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

Use the [deterministic selection rule](triples.md) to find a permutation whose table fails [alignment](reserves.md#the-test). At least one in 24 permutations works. The search takes polynomial arithmetic and no queries. Apply the [dense grant test](reserves.md) **once**, to that layout. The comparison of withdrawals may require [repair with extra reserves](cover.md). This gives the claimed result.

## Where the argument stops

This is a way to handle inaccurate transfers by choosing what stays fixed and what can move **before** the final provisional allocation. There is no attempt to reproduce an old price within a tolerance set by a future tail. The accuracy tests for the fixed pieces are on the large entrance residue. Later tests use the actual cake left available.

The proof needs many common comparisons. Both the number of disjoint pairs and the supply of reserve holders depend on the degree bounds. The estimate does not cover even one reader or label with many holes, regardless of average degree. A [three-reader obstruction](corner.md) shows why that distinction matters, and how a different recut can finish that example.

## Local checks

Run `python3 proposals/flat/check_triples.py` for the [six-order and selection checks](triples.md#checks) and `python3 proposals/flat/check_dense.py` for the [withdrawal and payment checks](check_dense.py). The latter uses 128, 129, 256 and 257 readers. Each reader misses one or two comparisons. In half the layouts the fixed pieces also have errors larger than the final tail. The tests follow a specified permutation through the reserve scales, payment prices and guards. Two further profiles change prefix readings while preserving the provisional scores. In both a reader null on the two repair pieces needs a separate reserve.

These checks use rational examples and synthetic payment pools. They test individual arguments and do not implement the whole protocol.
