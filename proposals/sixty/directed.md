# A weaker target for replacing the high-rank division

The [ballot method](../compiler/ballots.md) keeps working until every open positive comparison lies within a proposed side. It uses two approximate allocations per round. Here is a sufficient condition with only **one direction of protection** and no requirement to use the proposed groups. It gives a concrete target for a different construction. We do not have a general method to produce its input at the desired cost.

## The completion lemma

Suppose the current physical state has $k$ matched pairs, earlier closed comparisons protected as usual, and a recorded unallocated piece $W$. Normalize each positive row by its own $v_i(W)$. Null rows must already hold favorites. Let $0<\tau\le1$ be a common lower bound on the relative shortfall tolerances the two children can accept. Assume that on open edges the current matching's shortfall is at most
$$
 s=\tau^2/(4096k)
$$
in each positive row. Divide the matched pairs into two nonempty sets $A,B$. Require only that each positive reader in $B$ already leads each open label of $A$ by at least one in this reader's units. The condition is automatic where no such edge exists. There is **no extra condition from $A$ to $B$**.

A physical division into those two groups costs $O(k^2\log(k/\tau))$ additional individual queries. Every cross comparison is safe for the rest of the protocol. This uses no prices, grants from another population, or recursively prescribed split.

**Construction.** Put $r=\tau/(1024k)$. By [direct moment rounding](../../manuscript/sections/app5.tex#L231-L250), split $W$ into a gift pool $Y$ of rate $\tau/8$, a reserve $W_B$ of rate $r$ and the rest $W_A$. Ask for the first two masses to error $r/4$ in all positive rows. The complementary mass is then determined. Every such reader has
$$
  \tau/10 \le v_i(Y) \le \tau/6,\qquad
  3r/4\le v_i(W_B)\le5r/4,\qquad v_i(W_A)>1/2
$$
in the chosen units. No fine table of $k$ label values is requested.

Allocate $Y$ proportionally among the positive readers of $A$ and attach each award to the reader's current matched label. If there are none, give all of $Y$ to any label of $A$. For $p>0$ participating readers use earliest marks for $1/p$ of each reader's original value of $Y$, removing the winner and her prefix. At every step a remaining reader has lost at most one such share per prior step. Give the final reader everything left. This proves existence and the bound even with tied marks and plateaus. Publicly read each selected end. No participant has zero value on $Y$.

**Comparisons.** For a positive member of $A$ the old holder now beats every open $B$ label by at least $\tau/(10k)-s>5r/4$. That covers *everything* ever granted from $W_B$. For a positive $B$ reader the assumed unit lead covers all of $W$ sent to $A$. Once these inequalities hold, an eventual winner within a group is at least as good as that reader's old label by the ordinary witness chain. There is no need to keep the same matching. A null reader sees nothing new.

The new internal shortfall in $A$ is at most $s+\tau/6<\tau v_i(W_A)$. In $B$ it is at most $s<\tau v_i(W_B)$. The child problems consequently have exactly the ordinary physical entrance. This includes a group entirely null on its reserve, which uses the all-null completion. The common rounding has $O(k)$ moments and fixed inverse-polynomial accuracy for our inputs. The proportional marks and publication add $O(k^2)$. This construction intentionally reuses proportional marks. Any integrated score would have to restore that obligation.

## A check using the comparison graph

Create a directed graph of matched pairs. Include the arc $i\to j$ when the comparison is open, $i$ is positive on $W$ and its lead over the label held by $j$ is **less** than the value of $W$ in that row. The graph does not record prices or hidden types. All the numbers used in the test are physical. An arc from $B$ to $A$ is forbidden. Arcs in the opposite direction are harmless.

For $1\le b\le k/3$, there is a cut with both sizes at least $b$ if every strongly connected component has at most $k-2b$ vertices. In a topological ordering of the components take a shortest prefix of size at least $b$ for $A$. Its size is at most $(b-1)+(k-2b)<k-b$. No arc goes back from $B$. Any acceptable cut can also be checked directly without this sufficient size test. All-null or mixed-null populations need no special graph edges here because null favorites are an explicit precondition.

For a high-rank stop take $b$ a sufficiently small constant times $k^{19/20}$, rounded down. The completion costs less than $O(k^2b)$. Thus an alternative high-rank procedure could seek a partial allocation with this true shortfall and **any** such directed cut, in $O(k^2b+ke)$ queries, with $e$ the number of genuine closures. It could ignore the original sign partition after using the witness information. Previously closed comparisons must already withstand all of $W$. Any new closures claimed for payment must be certified separately. Test readings and rejected attempts count. The two children are ordinary subgraphs, so existing certificate accounting by restriction still applies.

## What is left to find

The missing step is to produce the small internal shortfalls and break the large component at once. A useful search space is individual awards supported by the actual owner values, with arbitrary prices *during* construction. Certify the final test on physical entries only. The [common-cap obstruction](coarse.md) precludes getting a substantial allocation cheaply by insisting that every reader values every rival below the same $C/k$. The [simultaneous option obstruction](signs.md) concerns a predetermined sign comparison on a large audience. Neither requires a candidate here to keep a particular sign cut, supply a pair for every label, or bound the sizes of all awards in all measures.

This lemma alone does not displace the ballots or change the ledger. A graph with tiny shortfalls can still be a single strongly connected component. A graph with a good cut can have unaffordable internal shortfalls. In particular one cannot simply give it an arbitrary measured return or use it before the current approximation step. A small-minority call may also be unable to pay for the logarithm.
