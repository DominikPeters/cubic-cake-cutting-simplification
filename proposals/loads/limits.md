# Can the load also pay for rank or certificates?

The [new proof](README.md) uses three graph terms. Two examples separate their roles. Each tests **the local exchange guarantee**, with an arbitrary permitted base table and signal. Neither example asserts that a full cake-cutting execution reaches that input or rules out a different construction.

## What one edge can cost

For $k>K/2$ and a graph with a perfect matching, deleting one edge lowers $F_K$ by at most $O(K^{-1/10})$. Start with a maximizing assignment on the larger graph.

- Removing an edge owned by a vertex loses at most the first increment $K^{-1/10}$.
- If the edge belongs to the pool and some vertex owns an edge, move one such edge to the pool. The pool size is unchanged and the same bound applies.
- If all $e$ edges belong to the pool, the loss is at most $K^{4/5}(e-1)^{-9/10}/10$ by concavity. This is $O(K^{-1/10})$ since $e\ge k>K/2$ for large $K$.

The smaller graph can only improve on the assignment just exhibited. The estimate adds over successive deletions if a matching survives.

## Rank can be the only large term

Use the [shortcut family](../direct-support/potential.md#a-barrier-to-simply-dropping-the-rank-charge) with $K$ a large power of two, $r=\lfloor K/5\rfloor$ and $k=5r$. Then $K$ is the computed band and the edge density tends to $1/25$, so genuine entry is still at level two. The base and every eligible signed order leave just one negative entry, the shortcut. All other edges belong to zero-loss perfect matchings, hence have zero supporting slack. The shortcut loses at least $g$, hence has slack at least $g$ by the matching through it. Take $g>s_*$.

The resulting deletion costs $O(K^{-1/10})$ in load. The [certificate rerouting](../direct-support/potential.md#a-barrier-to-simply-dropping-the-rank-charge) leaves at least a third, so the certificate term drops at most $(\log_2 3)/L$. Both vanish whereas $w_2=1/2$. The isolated reader loses its only heavy edge. The rank term pays.

## Certificates can be the only large term

Take $k=K$ a large power of two, and $q$ the largest multiple of eight at most $K/D^{H/2}$. Make a complete core of $q$ readers and $q$ labels. Designate eight readers and eight labels of the core as ports. Divide the remaining matched pairs into blocks of eight. Use these edges for each block.

- Connect the eight readers to all eight labels.
- Connect the eight core port readers to all eight labels of the block.
- Connect four of the block's readers to all eight core port labels.

There are $e=q^2+20(K-q)$ edges. Thus $e\sim K^2/D^H$, giving a genuine terminal entry with target weight $\sqrt e/K\sim D^{-H/2}=\Theta(L^{-5})$. All block labels have degree 16, below even $d_{H+1}$ for sufficiently large $K$.

In **one** block give the four readers with no external edges score $g>s_*$. Give all other readers score zero. A maximum-degree stock reference belongs to the core and has score zero. Take the base matching table constant and the installation error zero. An ordered exchange adds the score at one label and subtracts it at another.

Only the eight labels of the chosen block can respond. A plus there wants a high reader and a minus there wants a zero reader. At any other label all eligible scores are zero. Retain exactly the favored incidences at the affected labels.

**Every retained edge extends to a perfect matching of this graph.** For an internal edge, fix it. For a cross edge, fix it and one allowed edge in the reverse direction between the same block and the core. There is always a reverse choice, using an unrestricted label if the reverse edge enters the block. The remaining local squares are balanced. At most one row and one column per square have been taken. In the chosen block at least three readers of each kind remain, enough for the at most two outstanding column requirements. Fill these and then match the complete remainder. Connectivity also persists since six unrestricted labels in that block still connect every local reader and the core. This includes the unrestricted base graph.

Consequently the retained graph is exactly the raw-support successor. Write $M_j$ for the maximum entry in column $j$. The matchings just constructed attain every column maximum simultaneously. Hence every retained edge is tight in every support. The additive prices $p_j=\max_\ell M_\ell-M_j$ give one such support. Tightness along a connected spanning graph fixes all price differences, so the actual support gives the same slacks. Each rejected edge has slack $g$.

At most twelve edges disappear at a plus and four at a minus. The load drop is $O(K^{-1/10})=o(L^{-5})$. No heavy rank changes, even at other levels. Thus no signed order or base can pay the required weight by load and rank alone. The two signs at one affected label against an outside label have disjoint surviving matchings, so at least one destroys half the certificates. For a pivot in the block use an outside partner, and for an outside pivot use a partner in the block. The certificate term pays.

The [finite check](check_exchange.py) covers all ordered positions on a core with two blocks. It checks each surviving incidence by forcing it in a matching. The depth and asymptotic bounds concern large populations.
