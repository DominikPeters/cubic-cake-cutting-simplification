# A sharp obstruction to repeated scans of the genuine graph

A flat alternative to the [modeled trials](../../manuscript/sections/app1.tex) would run the ordinary single-pair step in the genuine measures at every density. A funded pair lets the protocol choose a mixed label and the side of a score gap to keep. A natural accounting question is whether choosing the label and side carefully bounds the **sum of the current numbers of incidences** by a cubic. We answer this question negatively, including when a second label can also be restricted, the base is perfectly tied and the additional changes are paid in large batches.

This is a theorem about the local progress guarantees. It gives **no lower bound above cubic on Robertson–Webb protocols**. The construction supplies valid individual payments on one physical profile for any selected history. It does not force the manuscript's stock preparation, audit or measurement order to generate this history.

The [permutation construction](../flat/packets.md#one-split-on-the-repeated-scan-example) allows many positions to change simultaneously. It forces a split on the constant-density hosts supplied below and lies outside this game.

## The accounting game

There are $K$ rows and $K$ persistent labels. Every graph below is connected and matching-covered. In a restriction round the adversary supplies a nonconstant bit on the rows. The controller chooses one or two mixed labels and keeps just one bit at each, with full freedom to choose either bit independently. Prune any edges that no longer occur in perfect matchings. A split would permit the controller to leave this game. Giving the controller a free second restriction is at least as strong here as using both positions of one signed exchange.

Between such rounds there may be other successful payments deleting between $K/2$ and $K$ edges each. These are charged separately, including their scans. This models a proof which controls bulk payments by the number of distinct comparisons removed and uses only monotonicity of the graph between restriction rounds. The cost under study is one scan of every current open incidence per round or payment.

**Theorem.** From a complete graph there are adaptive histories with $O(K)$ bulk payments in which every controller incurs $\Omega(K^3\log K)$ total scan cost before any split, on an infinite sequence of population sizes. Every mixed label has equally many readers of the two bits. The result holds also for a stopping rule that only asks to isolate one fixed reference row. At the level of this game the logarithm is sharp. Always keeping the smaller side at one mixed label gives at most $K\lfloor\log_2 K\rfloor$ restriction rounds along any such unsplit history, by counting degree halvings separately for each label. Distinct deletions pay for at most $2K$ bulk payments.

There is a smaller-budget version from an already dense graph. Let $h=2^m$ be sufficiently large, $b\ge1$ and $K=2bh$. Only $O(h)$ other payments removing $O(Kh)$ edges in total are needed to force $\Omega(K^3\log h)$ scan cost. Taking $b=h$ gives the full extra logarithm with only $O(K^{3/2})$ intervening deletions. The large lower bound concerns the restriction rounds alone.

## Maintaining a connected graph

Divide the rows into a core of size $bh$ and $b$ blocks of $h$ rows. Initially put a link from the core to each block. A link between two blocks $D,E$ uses two distinct marked rows in each block, an arrival and a departure. Use separate rows for every link at a block. The two link labels have reader sets

$$
\{\text{arrival in }D,\text{departure in }E\},
\qquad
\{\text{arrival in }E,\text{departure in }D\}.
$$

A block of $s$ rows incident to $d$ links has $s-d$ further labels each read by its **whole** block and nobody else. Call these labels free. The core is treated as one block and stays intact. In particular its free labels alone carry $(bh-b)bh=\Omega(K^2)$ incidences. The total label count is $K$ since each link replaces two free labels. All vertices have persistent names. The specification of which labels take which role may be chosen adaptively among identical free labels.

**Support.** Match each arrival to its link label, and all remaining rows of each block bijectively to the free labels there. Contract this matching and orient each incidence from its reader to the matched row of its label. Inside each block every row can reach every nonarrival, including every departure. Each departure can reach the opposite arrival. The links connect the blocks in both directions. Every arrival is reachable through its own link, so the digraph is strongly connected. Every arc on a directed cycle extends to a matching by flipping that cycle. The same remains true after adding arbitrary edges to this graph, using the same matching and the original paths. This last observation verifies **all intermediate graphs** below, even if the order of individual deletions inside a payment is fixed.

## Forcing the rounds

Process all noncore blocks of one size $s$ before going to size $s/2$. Start at $s=h$ and process a level whenever $s\ge 16(m+1)$. Every current noncore block has $d\le m+1$ links, since a split adds at most one incident link to either child. There are $m-O(\log m)$ levels.

Take one block $F$ at this level. Divide its rows into halves $A,B$, putting **every old marked row** of $F$ in $A$. There is room since $2d\le s/8$. Give bit one to $B$ and bit zero everywhere else. Only the still free, unrestricted labels of $F$ mix. Each has $s/2$ readers of each bit. Repeat this bit vector for $s/8$ rounds. The controller may choose any one or two of these labels at each round and retain whichever half it wants. At most $s/4$ labels have been restricted. No chosen label mixes a second time in this block at this level.

To verify legality, complete the pattern after any prefix of those rounds as follows.

1. Replace $F$ by $A,B$, move all its old links to $A$ and add one new link between $A,B$. Use two new marked rows in each half.
2. Give $A$ exactly $s/2-d-1$ free labels and $B$ exactly $s/2-1$. Include all previously restricted labels on their respective sides. Even if all restrictions chose the same side, both capacities are at least $s/4$.
3. Use two untouched labels for the new link and the other untouched labels to fill the two free-label counts. This needs exactly $s-d$ old labels. Every new reader set is a subset of its old one.

By the support argument this completed graph is a connected matching-covered spanning subgraph of the current graph. Hence no pruning or component exit occurs. The next choice remains available after every permitted prefix. Existing links were never mixed. Blocks can be processed one at a time with all other rows at bit zero. Links between two blocks at the same level stay monochromatic because every existing endpoint is in the zero half each time. Finalize all these pending replacements together at the end of the level.

**Paying the replacements.** In each block at least $s-d-s/4\ge 11s/16$ labels are still untouched. Each loses at least $s/2$ incidences in the replacement, and the total loss is at most $s^2$. Across the $bh/s$ blocks this gives between $11K s/64$ and $K s/2$ deletions. Partition these prescribed deletions into batches between $K/2$ and $K$ each. For example, take $\lceil D/K\rceil$ as the number of batches for total $D\ge K$ and balance the sizes. Any intermediate graph contains the final connected matching-covered spanning graph. Summing over the geometrically decreasing $s$ gives $O(Kh)$ deleted edges and $O(h)$ batches. One may start at the complete graph by similarly deleting everything outside the initial graph in $O(K)$ more batches. The initial loss is at least $K$ for these sizes because the two halves have only $2b$ crossing incidences.

**Count.** Each level forces $(bh/s)(s/8)=K/16$ restriction rounds. Every round still has $\Omega(K^2)$ core incidences. This proves both bounds. Choosing the opposite side from a reference row, choosing the side with fewer previously possible holders, and optimizing over the entire future game are all covered. Taking $b=1$ gives the stated complete-graph lower bound.

More generally one can let the controller restrict up to $r$ different mixed labels in a round. Taking $\lfloor s/(4r)\rfloor$ rounds at each level with $s\ge\max(8r,16(m+1))$ gives at least $K/(16r)$ rounds per such level. This extension concerns the game alone.

## Exact assignment losses

At a restriction round start with a table constant across each row on the open graph. Let $z_i=g\mathbf 1_{i\in B}$ for $g>0$. Pick distinct positive and negative positions, adding $z_i$ and $-z_i$ respectively to their entries. The choices may include a monochromatic label. Subtract the maximum increment at each column. The resulting increment is zero except on the disfavored bit of each mixed position, where it is $-g$. Changing a whole column by a constant leaves matching losses unchanged. The graph of zero increments has precisely the form proved connected and matching-covered above. Hence each of its edges has assignment loss zero. Every removed edge has assignment loss at least $g$. The [assignment-loss test](../compiler/progress.md) at any positive threshold at most $g$ therefore deletes **exactly** the contested incidences. A neutral mate from the core permits either side at a single mixed label. Arbitrarily chosen placements affecting no mixed position accomplish no progress.

For a prescribed intervening batch, take increment $-g$ on that batch and zero elsewhere. The identical argument gives exactly its intended loss graph. In particular the example needs neither unverified pruning nor an approximate match with outstanding comparison errors.

## A physical realization of any selected single-exchange history

The following makes the boundary of the example more precise. It realizes the local [holding, witness and payment conditions](../../manuscript/sections/app5.tex) and the alternative signed tables. It treats the fresh pieces and their readings as supplied. The controller chooses two positions and one orientation of a single signed exchange. The more generous game with two independent sign choices was only used to prove the count.

Use one cake with strictly positive piecewise constant densities. Initially all holdings are empty. At each step assume all open holdings tie within each row and the remaining interval has a common total $T$ in every row. Reserve its latter part $U$ of common mass $u=T/2$ for payment and use the former part of mass $u$ to realize a table. Set $g=u K^{-20}$ or any smaller positive inverse-polynomial multiple of $u$ required by a tolerance.

* For a signed round make $K$ host intervals of common value $u/K$. In one host the first half has value $u/(2K)+z_i$ in row $i$ and the second half $u/(2K)-z_i$. In all other hosts each half has value $u/(2K)$. The intact hosts give the constant base table. Exchange the first half of the special host with that of a neutral host and put the resulting hosts at the two requested positions. All other hosts have their full common values. The exchanged arms have equal value in any core row.
* For a bulk payment with deletion set $D$, give label $j$ a fresh interval worth
  $u/K + g\,|D_i|/K-g\mathbf 1_{ij\in D}$
  in row $i$, where $D_i$ is the set of labels removed in that row. These amounts are positive and sum to $u$ in every row.

Write the new open entries as a row constant plus increments $x_{ij}$, equal to the signed increments or to $-g\mathbf 1_{ij\in D}$. Put $m_j=\max_{i:ij\text{ open}} x_{ij}$ and $p_j=\max_\ell m_\ell-m_j$. Then $0\le p_j\le 2g$ and $\sum p_j<u/4$. Every matching of the zero-loss graph is supported by these prices. Its designated removals have slack $g$. For a signed round the original intact layout remains available as the unspent fallback. For the batch the new allocation itself has a favorite matching.

Leave a common tail $T'=g/40$ and cut one payment grant for each label of common value

$$
  \frac{u-T'-\sum_\ell p_\ell}{K}+p_j.
$$

All are positive. These are exactly the support-price grants with an equal remainder in the single-run successful payment. Every row agrees with every reference reading of these grants and the tail. After the grants all survivors again tie within their row. All newly closed edges trail by $g=40T'$, more than the entire guard required. Old guards remain valid because every new piece comes from the old residue. Continue on the tail. A final equal common division of the last tail gives a complete exactly envy-free allocation along the selected path.

To realize one finite selected history simultaneously, put the host parts, grants and successively nested tails in that order. Use a positive length for each final elementary interval, and in each row take its constant density to be its prescribed positive mass divided by that length. Every replaced tail has exactly its stipulated total. All endpoints and recorded readings are consistent even at the earliest steps. Strict positivity makes each requested cumulative cut unique. This construction verifies a possible sequence of successful **local payments**, including all intended witnesses and exact reserve totals. It does not assert a common transcript for counterfactual future choices.

## Deferring the checks until the end

There is also a conditional **individual query** lower bound for these particular layouts, even without the scan rule. Suppose a deterministic protocol correct on all valuations outputs the physical holdings of such a selected history intact, permuted arbitrarily among the recipients, with any further division of the **last tail only**. It gets no promise about grant readings. We may disclose the host readings, grant coordinates, and total for each payment interval. Individual interior readings on the payment intervals still count. On that history the protocol needs $\Omega(K^3\log h)$ individual queries. This applies from the complete graph with $b=1$ and allows the protocol to skip intermediate audits. It assumes the actual granted intervals persist to the output.

Fix a core row $i$. All $c=bh-b$ free core labels stay open. Immediately before the last tail is spent, their values in row $i$ are equal and at least as large as every label's value in this row, by the ties and guards. Thus the final value of the label assigned to $i$ exceeds any free core label by **at most** the last tail value.

In each restriction payment, order the $K$ consecutive interval grants on its single run. Consider every free core label $j$ other than the eventual label of $i$, omitting also the last grant if necessary. Pair its grant with the immediately following grant. At least $(c-2)/2$ of the pairs can be chosen disjointly, by taking alternate eligible start positions in order. Both grants have mass at least $u/(2K)$ in row $i$ by the grant formula. Distinct payments use disjoint intervals.

Suppose a chosen pair has no argument or reply endpoint of row $i$ in the interior of its combined interval, including the common boundary. Move $u/(8K)$ mass of row $i$ from its second grant to its first, scaling the two densities separately. All densities stay positive. The pair's total is unchanged, so every queried cumulative value in that row stays fixed. This preserves cuts, evaluations, all other rows, supplied host values and payment interval totals, including all surrounding reserves. The protocol must produce the same output. Yet $j$ gained more than the last tail can be worth, since that tail has value at most $g/40$ for this payment. The assigned label did not gain. The new profile violates envy-freeness.

Consequently every pair needs an interior endpoint in that particular row. A standard individual interval query contributes at most two. Counting over $bh$ core rows and $\Omega(K\log h)$ restriction payments proves the bound. It still holds if one entire reference row is supplied for free, by omitting that row. In this argument the perturbed profile need not validate an untested intermediate promise. This is why the protocol must be correct on arbitrary inputs and cannot take successful grant tests for free. A method that pools or recuts the provisional core grants before committing them is outside the argument.

## What a simplification would need

A proof based only on these progress and scan rules cannot remove the dense trials. One would need a further restriction on the changes produced by the actual algorithm, extra progress from a different physical operation, or a way to avoid paying for the unchanged core at every call. In particular the theorem leaves open the pure game with no other payments interleaved. It yields zero R1 retirements.

The [checker](check_global.py) exercises 25 histories under five policies, including choosing the same side twice and opposing signs. It checks 3,800 restriction rounds and the size limits for 20,149 bulk batches. On the smaller examples it continues to size 16 while the marked rows fit, materializes each batch and checks exact integral payment arithmetic for 742 steps with 5,724,106 open comparisons. It also checks 90,964 disjoint grant pairs for the endpoint argument, using the index order and one hypothetical assignment per tested row. The payment tests concern individual normalized steps. The nesting argument is mathematical. The 806 connectivity checks include every completed graph and each small-instance batch. These finite tests do not run the manuscript protocol.
