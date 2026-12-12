# One direction of protection suffices

The [ballot method](../compiler/ballots.md) works until no open positive comparison crosses the proposed groups. This note gives a weaker sufficient interface. A general solver for the input to this lemma is still missing.

Take $k$ matched pairs, a publicly recorded unallocated piece $W$ and protected earlier closures. Let $0<\tau\le1$ be a common lower bound on the two children's accepted relative shortfalls. Normalize positive rows to unit value on $W$. Assume that null rows have actual favorites and all matching shortfalls on open edges are at most $s=\tau^2/(4096k)$ in the chosen units.

Let $A,B$ be nonempty groups of pairs. Require that every positive row of $B$ leads every open label of $A$ by at least one. No extra condition in the reverse direction is needed.

Put $r=\tau/(1024k)$. Use [direct moment rounding](../../manuscript/sections/app5.tex#L231-L250) to divide $W$ into $Y,W_B,W_A$ of rates $\tau/8,r,1-\tau/8-r$. Require the first two masses to accuracy $r/4$ in every positive row. Thus
$$
 \tau/10\le v_i(Y)\le\tau/6,\quad
 3r/4\le v_i(W_B)\le5r/4,\quad v_i(W_A)>1/2.
$$

Distribute $Y$ proportionally among the positive members of $A$, attaching each award to its recipient's currently matched label. If there are none assign it to any label in $A$. Otherwise use earliest marks for $1/p$ of each participant's original value of $Y$ with $p$ the number participating. Remove the attaining reader and prefix, giving the last reader what remains. Each remaining reader loses at most one share per step, so the marks fit, including on ties and plateaus.

Every positive member of $A$ now leads every open $B$ label by at least $\tau/(10k)-s>5r/4$. This covers all later grants from $W_B$. The other direction was already secure against all of $W$. The old labels supply the witnesses even if the children change matching. A null reader sees zero gain everywhere. Internal shortfalls are at most $s+\tau/6<\tau v_i(W_A)$ in $A$ and $s<\tau v_i(W_B)$ in $B$. Each child therefore has its ordinary entrance. The construction needs $O(k^2\log(k/\tau))$ queries, including $O(k^2)$ proportional cuts and readings, and no full table of uniform awards.

Create an arc from $i$ to $j$ when $i$ is positive and the open comparison against the label held by $j$ has lead less than the value of $W$. For $1\le b\le k/3$ the cut exists with both sides at least $b$ if every strongly connected component has size at most $k-2b$. In a topological order take the shortest prefix with at least $b$ vertices as $A$. It has at most $b-1+k-2b<k-b$ vertices. No arc goes from $B$ to $A$.

At a high-rank stop one may take $b$ of order $k^{19/20}$. The missing result is to produce a partial allocation with this small true shortfall and any such cut in $O(k^2b+ke)$ queries with $e$ genuine closures. The completion fits that budget at the prescribed precision. No predetermined sign cut is required and no constant upper cap applies to the earned awards. The [coarse cap](coarse.md) and [simultaneous ballot](signs.md) lower bounds do not address this problem. No current retirement is claimed. An integration would charge proportional marks again.
