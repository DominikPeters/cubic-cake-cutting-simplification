# A small obstruction to using average degree

The [dense step](dense.md) bounds the number of missing comparisons **at every vertex**. Here is a test for weakening that hypothesis. Only $3k-7$ comparisons are missing. With the indicated anchor, the two median passes give no perfect matching of favorites, every permutation has the same effect, and even the best supporting prices have just **one** positive slack. Closing it leaves a connected matching-covered graph.

This is a local example for the proposed step. We do not assert that its entrance is reached from the empty allocation or that a different choice of partition cannot finish.

The [direct trial](direct-first.md#when-is-the-fallback-impossible) covers this graph before and after losing the anchor edge. Its amortized bound allows individual steps to close very few comparisons. The question of a linear number of closures per call remains.

## A sparse part of an otherwise complete graph

Take $k\ge4$. Use readers $u,v,w$ and $k-3$ others. There are labels $x,y$ and $k-2$ ordinary labels, one of which is the anchor $b$. The following are the open edges and the provisional scores, after dropping row constants.

| Reader | $x$ | $y$ | $b$ | Other ordinary labels |
|---|---:|---:|---:|---:|
| $u$ | 0 | 0 | 0 | closed |
| $v$ | $-\Delta$ | closed | 0 | 0 |
| $w$ | closed | $-\Delta$ | 0 | 0 |
| Each other reader | closed | closed | 0 | 0 |

Even **without** $ub$ this graph is connected and every edge extends to a perfect matching. Choose either $ux,wy$ or $uy,vx$. This leaves an ordinary complete graph on the remaining readers and labels. Either $v$ or $w$ can be left for it. Edge $ub$ itself extends using $vx,wy$.

## Producing the scores

Take old holdings tied on every open row. If physical witnesses are desired, give each label its own old interval. In units of the residue let each reader value each such interval at 3 on an open edge and 0 on a closed edge. This protects the missing comparisons. Normalize the residue to the unit interval and put $\Delta=t^{220}$.

Use $k$ consecutive fixed pieces of length $1/(2k)$ starting with $b$, then a movable half. All readers are uniform except that $v$ loses mass $\Delta$ from the interior of the fixed piece at $x$ and $w$ loses the same amount at $y$. Each recovers that mass uniformly over the movable half. These are positive nonatomic profiles.

At $x$ the two voters are $u,v$. Reader $u$ marks the geometric endpoint, $v$ marks later, so the lower median gives the geometric endpoint. The same holds at $y$ with $u,w$. The ordinary pieces have unanimous votes. All deviations pass the initial tests. Each reader values every movable piece equally. Thus the displayed scores result for **every** permutation.

## What fails

Only $u$ can take either $x$ or $y$ as an open favorite. Equal trims within each row preserve this obstruction. Prices $\Delta$ at $x,y$ and zero elsewhere make every open edge tight except $ub$, whose slack is $\Delta$. Every tight edge occurs in a tight perfect matching by the argument above. Hence every supporting solution is tight on all those edges, and connectivity fixes every price difference. No other positive slack can be exposed on this table.

The example also explains why the matching extension in [repair](repair.md) needs attention. Prescribing $v,w$ at two different ordinary labels leaves only $u$ for $x,y$. Even the number of incident edges at the **two prescribed labels** would give no warning.

## Recutting finishes this profile

There is a cheap way out here. Keep the fixed pieces and ask $v$ to repartition the entire movable half. Put
$$
 z=(v_v(V)-2\Delta)/k
$$
where $V$ is that half. Give every ordinary label a piece worth $z$ to $v$, and give $x,y$ pieces worth $z+\Delta$ each. Read the new pieces and check the matching.

On this profile $v,w$ have identical valuations on $V$, so each recovers exactly the deficit at its exceptional label. The other ordinary readers see equal pieces on all ordinary labels. Reader $u$ prefers either exceptional label to $b$. Hence either $ux,wy$ or $uy,vx$ extends to a matching of favorites, in $O(k^2)$ queries including verification. A failed check on a different profile would still need an argument.

A [rational check](check_dense.py) enumerates the perfect matchings before and after pricing and verifies the recut for $4\le k\le8$.

A useful next experiment is to preserve both competing choices $ux,wy$ and $uy,vx$ while the ordinary readers divide. Restricting the new procedure to one choice in advance would need a proof that none of the three readers can later gain by using the other choice. The existing one-edge loss by itself is too small to fund a quadratic pass repeatedly.
