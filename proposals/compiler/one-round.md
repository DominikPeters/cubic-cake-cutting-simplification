# Why a single offer round still needs a new idea

The [common reserve](common.md) makes the prices of selected offers meaningful by keeping a small, uniformly measured piece on which to pay their differences. A tempting high-rank shortcut is to constrain the two offer families only on the large list of witnesses. It costs $O(k^2B)$ for $B=\lceil k^{19/20}\rceil$ listed rows by private blocks. Two problems then remain. The prices of other readers can be as large as the stock. Even if those prices vanish, a final approximate market can erase the intended strict comparisons.

The following examples concern deductions from the indicated contracts. They are not lower bounds on all protocols or claims that a specified deterministic rule in the manuscript always chooses these outputs.

## An independent market cannot simply ignore the offer prices

Use $p$ positive readers, exactly two of them unlisted for this example. In small common units take a stock of value $16p$ in every row. Each family has $p$ disjoint offers. Every listed high row values each plus at 9 and each minus at 7. Reverse these values for every listed low row. The table shows the two unlisted readers’ identical values.

| Family | First copy | Each other copy |
|---|---:|---:|
| Plus | $p+9$ | $9$ |
| Minus | $6$ | $6$ |

The plus sum is $10p$ and the row total is $16p$. The two unlisted readers both strictly prefer every plus to every minus. In any maximum matching in the plus family, one of the two gets the first copy. Any supporting prices charge it at least $p$ more than the other unlisted reader's copy, by that reader's comparison. Price $p$ on the first plus and zero elsewhere supports the assignment. Both unlisted readers' net preferences favor plus by 3. Each listed reader has a zero-price copy and the intended net lead of 2. Any central shift of magnitude below 1 leaves these choices unchanged.

If the rest of the cake is allocated independently, its awards may be tied in these two rows. The unlisted holder without the exceptional copy then envies the other by $p$. Reassignment cannot repair the problem given one selected exceptional copy and tied remaining awards, since these two identical readers require the same unique favorite. Scaling the entire stock by any common positive factor preserves the obstruction. A price spread this large also violates the small correction hypothesis on the much smaller common reserve used at low rank.

The table is realizable with disjoint subintervals and positive piecewise constant densities. For example, use a binary statistic with high and low listed means $3/4$ and $1/4$ and midpoint $1/2$. The rates $(1\pm(Q-1/2)/2)/(2p)$ yield exactly the listed values on a stock of mass $16p$. Split both statistic cells in those proportions. Unlisted readers can place the stated mass on every copy, assigning any fixed positive fraction of each such mass to each statistic cell. For arbitrarily many distinct listed means, choose symmetric, distinct values within $1/32$ of $3/4$ and $1/4$, and use the exact corresponding family rates instead of the symmetric entries. The smallest listed lead remains at least $7/4$. In the unlisted rows the individual copies have no fine tests. Additional unlisted readers, if needed to make the listed count $B$, may copy a listed row.

## Letting a final market see the offers can cancel the separation

Even with **zero prices**, assign each agent an offer of her favored sign in the symmetric 9 and 7 example. Use both signs and any $p$ positive readers. The open graph is complete and the previous fixed holdings are tied. Let $A_{ij}$ be reader $i$'s value of selected offer $j$, in $\{7u,9u\}$ for a small $u>0$. Place these offers at the corresponding labels as fixed entries of a last market on a large residue $Y$.

A valid output under the usual approximation guarantee has values

$$
 C_i=\frac{v_i(Y)+\sum_j A_{ij}}{p},
 \qquad v_i(Y_j)=C_i-A_{ij}.
$$

These entries are positive and sum to $v_i(Y)$ when the stock is small. They can be realized by constant densities on the disjoint $Y_j$. If the unused offers also belong to $Y$, first give equal fractions of each unused copy to every label, then realize the positive remaining amounts on the fresh part of $Y$. Any prescribed interior binary-statistic mean on the fresh part can be maintained by splitting each of its cells into the two statistic values in that ratio.

Every final entry equals $C_i$. This is exact envy-freeness, satisfies the gain bound for $v_i(Y)\ge 4pu$, and meets the numerical market entrance by taking $u$ sufficiently small. All matching choices tie and every strict cross-family lead has disappeared. The same formula works for the small perturbations to distinct listed means above if $v_i(Y)$ is sufficiently large. The construction is a problem when there is still a positive child reserve to protect. It does not object to exact envy-freeness at a terminal allocation. The [ballot procedure](ballots.md) avoids cancellation because the market sees a maximum post and only the chosen arm is realized afterwards.

## A counting barrier for a fixed collection of binary options

Consider a more generous single-round scheme on a complete graph with $k$ positive readers, half per side, whose required output is this prescribed bipartition. Fix a label and precompute many binary pairs there. A pair certifies that $a$ readers on one side and $b$ on the other have opposite strict bits. Apart from the resulting wrong-bit losses it gives no guarantee. Each pair controls at most $s$ readers, so $a+b\le s$.

If a high and a low reader have no certified opposition at this label, then they can agree on a maximizing bit at every pair under these partial records. With either one as holder the records alone cannot require the other to lose. To force all cross comparisons by these certificates for **any** potential holder, the pairs at a label must therefore cover all $k^2/4$ opposing pairs. A single test covers at most $ab\le s(a+b)/4$. Summing gives at least $k^2/s$ row participations per label, hence $k^3/s$ over all labels.

For $s=O(k^{19/20})$ this already exceeds $O(k^2)$ participations. Budgeting the standard public-endpoint allowance of order $k$ per participation would exceed the $O(k^3)$ bill even with dense deletions. This is a limitation of the proposed certificate count and its existing cost proof. It gives no query lower bound for shared measurements, arbitrary moment algorithms, a different partition, or a market whose matching is itself controlled. The adaptive rounds need to charge actual losing sets only. The one-round construction would need information beyond such pairwise losses or a different charging argument.
