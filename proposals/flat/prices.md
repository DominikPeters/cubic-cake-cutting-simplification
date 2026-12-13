# Attaching grants with different old prices

A fresh equal division can be useless even when every old supporting slack is zero. For example, many readers can be slightly ahead at the same label. The next tail might be too small to absorb even that slight lead. We can instead tell the [median algorithm](median.md) the old prices **before** making its cuts.

## A sufficient condition on the entrance

Normalize on the current residue. Write the old open table using its minimal supporting prices and slacks as
$$
 A_{il}=C_i-p_l-s_{il},\qquad s_{il}\ge0.
$$
Call an open edge tight when $s_{il}=0$. Let $q$ be the maximum, over **either** side, of the number of missing or nontight edges at a vertex. Partition labels into classes by exact equality of $p_l$.

**Claim.** If each class has at least $4q$ members, a finish, division or guarded loss of at least $\lceil k/3\rceil/3$ edges takes $O(k^2)$ queries. In particular, if the tight graph lacks just a matching, classes of size four suffice. The old holdings need not be tied. This is a sufficient condition for this call only.

**Temporary problem.** Run the complete median step with numerical old scores $-p_j$ in every row, including the missing entries. Take the raw matching, fresh bundles, residue and any losses as in [attachment](attach.md). Let $h(j)$ be the winner of temporary label $j$.

There is a small issue at entrance. These artificial scores can have range greater than $t$, even though the true matching has shortfall at most $t$. The [price bound](../../manuscript/sections/prelim.tex#L91-L106) gives $\sum p_j\le k^2t$. The artificial table has the very same minimal prices, all slacks zero, and **never pays early**. All voters request the same sizes $p_j+(1-\sum p_l)/k$. The only use of an incoming matching is for a measured exit on the untouched cake. Use the *real* entrance matching there. From the provisional partition onward the proof constructs each matching and proves its shortfall afresh. The artificial scores enter only through comparisons, so no physical cake has to represent them.

**Assignment.** Permute temporary labels onto real labels by $\pi$ within price classes. Require $h(j)\pi(j)$ tight. Maximize the number of temporary losses $ij$ for which $i\pi(j)$ is open. This is a separate weighted assignment in each class. Add the new cake of $j$ to the old holding at $\pi(j)$ and match it to $h(j)$.

In row $i$, compared with the temporary table, a matched value increases by $C_i$. Each open rival increases by $C_i-s_{i,\pi(j)}\le C_i$. Hence no required lead decreases. The actual matching, shortfall, guards and any indicator are valid. Retain just the counted closures and test the resulting real graph for division. In particular a measured or null exit needs no closures.

In a class of size $a$, the allowed bipartite graph from temporary labels to actual labels has minimum degree at least $a-q$ on both sides, because the winners are distinct. Each observing row sees at least $a-q$ actual labels in this class as well. By the [fractional matching argument](attach.md#how-many-losses-are-visible) at $\delta=3/4$, every allowed edge can simultaneously carry mass at least $2/(3a)$. For each loss at least $a-2q\ge a/2$ choices are both allowed and visible to the observer. Thus the maximum counts at least a third of the losses in this class. Sum over classes. There are no new cut queries.

## A check beyond the sufficient condition

Small classes can work too. For example, if a price occurs only once, its winner must see that label tightly. No other reader needs to see it unless we want to count a loss there. One may check the assignment directly.

For a more permissive check run the temporary step at $t_*=t^2$ and let $u_i$ be the value of the returned residue in entrance units. Choose row constants $z_i$, for example $(t-t_*)u_i/2$. Permit $j\mapsto l$ if $h=h(j)$ sees $l$ and
$$
 \begin{aligned}
 p_j-p_l-s_{il}&\le z_i &&\text{for all }i\text{ seeing }l,\\
 p_j-p_l-s_{hl}&\ge z_h-(t-t_*)u_h .
 \end{aligned}
$$
These are independent tests for each possible assignment edge. They even allow moves across prices. Again maximize the visible losses. For any open rival, the new matched lead drops by at most $(t-t_*)u_i$, exactly the spare tolerance, including when $u_i=0$. The argument for the artificial entrance is unchanged since the nominal sizes are still positive and all artificial slacks vanish. The smallest measured gap $t_*^{71}/400$ still exceeds the [required threshold](../../protocol/README.md#state-and-contract). A failed check has no progress guarantee.

The [two-call example](skew.md) has one singleton class. It shows a reachable obstruction to ignoring old prices and how to choose the matching in this case. A [second family](transfer.md) permits at most four losses with **any** permutation of whole paid grants. Keeping a piece of each grant at its original label gives all $k$ losses there. No bound on retries is known.
