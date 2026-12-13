# Can expanding a representative class remove the movable piece?

**The proposed shortcut fails under the current local guarantees.** At a direct dense entrance one might handle every nonneutral pair by a cycle through the stock reference. Expand the reference class to include any extra rows needed by those cycles. This would dispense with the [separate movable placement](../../manuscript/sections/app2.tex#L108-L260). It changes who can supply a discrepancy in the [stopped-trial audit](../../manuscript/sections/app6.tex#L635-L701). In the family below, every such expansion admits a signed discrepancy for which **all** exchanges miss the dense progress bound. The obstruction persists even if every label is available to the exchange.

This tests two local lemmas in combination. It rules out changing the classes while keeping their present discrepancy and progress contracts. It leaves open which tables and signals can occur together in a full execution from empty holdings.

## Graph and fine comparisons

Take integers $t\ge4$, $r=t\,2^{t^3}$ and $k=K=6r$. Use $r$ core rows and $r$ core labels with all $r^2$ edges. Select a core row $u$. Partition the core labels into groups of $t$. To each group attach the following vertices.

| New vertices per group | Incidences |
|---|---|
| One row $p_j$ for each core label $j$ in the group | Its own $j$ and four light labels $B_{j,1},\ldots,B_{j,4}$. |
| $4t$ rows called connectors | Every one of the $4t$ labels $B$ of this group and its $t$ further light labels $C_1,\ldots,C_t$. |
| $t$ labels $C$ | Their connector rows and the core row $u$. |

There are no other edges. Letters $B,C$ in this graph denote vertices only. The graph is connected and matching-covered as verified below. Its edge count is $r^2+O(rt)$. Under the [fixed schedule](schedule.md), a genuine launch enters level two for sufficiently large $t$, since the density tends to $1/36$ between $500/1024^2$ and $500/1024$. Thus $d=\lfloor K/1024^2\rfloor$, $4t+1<d$, and $r>100d$. The example works with any such fixed dense cutoff. The heavy component consists of the core and the $p_j$. Each $p_j$ has just one heavy incidence. Only a core row can be selected as the [stock reference](../../manuscript/sections/app2.tex#L30-L42).

Give each comparison pair score zero at the core, positive at each $p_j$, positive at half of each group's connectors and zero at the others. The positive score is above the required nonneutral threshold. Every label has both scores among its readers, so even allowing an arbitrary common shift at each proposed mate does not give approximate neutrality at the required scale. Every angle at a head distinguishing the reference must use $p_j$. Every cycle through that angle needs a connector because the only other labels seen by $p_j$ are its four $B$ labels, and their only other readers are connectors. This argument allows the cycle to use any light label, including a public one with only two readers in the proposed class. If the reference is $u$ and one also permits an angle directly at a light $C$ column, its second reader is already a connector.

These pair scores are compatible with [stock selection](../../manuscript/sections/app5.tex#L856-L912) itself. In the original public panel give the positive rows a surplus over $F$ on $20m+1$ pieces, with distinct positive surpluses $q c L^s$ for $0\le s\le20m$, $L>1$. Give all other stock pieces their reference values, including the local backups. Let the calibration host have reference density for every row. With $c>0$ small enough, the largest deviation is below the raw bound, all marks fit and the total surplus can be balanced outside the panel. Piecewise constant densities suffice. The cutoff is then $c$, as exactly $20m$ marks are later. The matching of separated pieces has size at most $20m+1<40m$ because each such pair uses at least one of the surplus pieces. The eligible mates are ordinary pieces. The ratio $L$ can be arbitrarily large.

## An admissible signal with no dense event

Consider a reference class expanded by any of the connectors above. In a group with an added connector, mark $2t$ connectors high, including one added connector. Take the base assignment table identically zero. Give high rows signed score $g>0$ and all other rows score zero. The reference has score zero. Use zero installation error and any assignment-loss threshold strictly between zero and $g$.

If only part of the group's connectors join the class, no $B$ or $C$ label of that group is private to the expanded class. In that case the added connector affects no private exchange at all. If all join, use the scores above. Even granting access to the indicated scores **outside** the class and allowing exchanges on all labels cannot repair the estimate.

Only columns $B,C$ of this one group can be affected. A positive position there favors a high connector. A negative position there favors a low reader. Each or both positions may be absent. Keep only high readers at the positive position and only low readers at the negative position. All other columns stay unchanged.

**Claim.** This is exactly the graph surviving the [assignment-loss test](../../manuscript/sections/app6.tex#L35-L56). It remains connected and matching-covered.

First consider matchings using no edge between a group and the core. Give each $p_j$ one of its own four $B$ columns avoiding the positive position. If any one allowed internal edge is prescribed, honor it first and avoid its column in the other choices. This still leaves choices at every $p_j$. Fill the remaining columns with the complete set of connectors, honoring any sign requirements first. There are $2t$ connectors of each type, so one prescribed edge and the two restrictions cannot exhaust either type. This covers every retained internal edge and leaves the core free to use every core edge.

For a crossing choose a $p_j$ for label $j$, give $u$ a $C$ column of that group other than the positive column, and match the remaining core freely. The internal construction works as before with one fewer row and column. This covers all retained crossing edges. The unrestricted $B$ and $C$ columns keep the graph connected. Every matching built this way attains the best sign at both positions, so the retained edges have zero loss. A violation costs at least $g$. This also verifies the claim for the original graph by taking both positions absent.

The base deletes nothing. Any exchange deletes at most $2(4t+1)$ edges, none at a heavy label. The heavy rank stays fixed. The choice of $t$ makes these light degrees unbounded.

## Why a polynomial certificate decrease is also impossible

A [certificate](../../manuscript/sections/app5.tex#L185-L201) is a sparse spanning connected matching-covered subgraph with a marked perfect matching. Orient its matched edges from label to row and the others from row to label. This digraph is strongly connected. Indeed, every edge lies on an alternating cycle by matching coverage and connectedness, and the converse follows by flipping directed cycles.

Take any input certificate. Change only the affected group, counting its edges to the core as part of the group. Write $J$ for the labels $j$ whose edges $(p_j,j)$ occur in this certificate. This set is nonempty because the group needs at least one exit to the core, and if a matching uses an incoming edge from $u$ it must also use an exit. The matching uses either no crossing or exactly one in each direction. Call the matching active when a crossing is matched. In that case choose its exit $j_*$. Otherwise choose any $j_*\in J$.

Except in the multiple-exit active case below, replace the group by a path starting at $u$, visiting each of its $5t$ labels and $5t$ rows exactly once, ending through $p_{j_*}$ at $j_*$. Add back every edge $(p_j,j)$ for $j\in J\setminus\{j_*\}$. Use the alternating matching on the path with the same crossing status as before. All extra exits are unmatched.

Here is a path satisfying either or both sign restrictions.

1. Reserve two unrestricted $B$ columns per $p_j$ other than $p_{j_*}$ and one for $p_{j_*}$. Four choices per row suffice even if both restrictions fall together.
2. Start at $u$ with an unrestricted $C$ column, a high connector, the positive column, a second high connector, an unrestricted unreserved column, a low connector, the negative column and a second low connector. Substitute distinct free columns for absent signs. There are $5t-(2t-1)=3t+1$ unreserved columns.
3. For each remaining internal $p_j$ append its two reserved columns with $p_j$ between them and then an unused connector. Finish the unused connectors with one free column each, then the last reserved column, $p_{j_*}$ and $j_*$. There are $4t-4\ge t-1$ connectors after step 2.

For an inactive matching the oriented path runs from $u$ to $j_*$. It preserves every possible passage through the old group since those could only go from $u$ to the exits in $J$. With an active matching and just one exit, the path runs from $j_*$ to $u$. The only other possible passage was a loop at $u$, which can be omitted.

**Active matching with multiple exits.** Split the construction into two paths in this case. For the first, take the sequence $u,C_a,x,B_{j_*,b},p_{j_*},j_*$ with unrestricted columns and any one connector $x$. Use the active matching, giving the direction from $j_*$ to $u$. Choose $j'\in J\setminus\{j_*\}$. Apply steps 1–3 to all remaining vertices with endpoint $j'$ and the inactive matching. There is still another unrestricted initial $C$ since $t\ge4$. There are $4t-1$ remaining connectors, at least two of each type, and step 3 needs only $t-2$ internal pendant rows. Add the $|J|-2$ other exit edges, all unmatched. The second path runs from $u$ to $j'$ and can reach every extra exit. Thus either original entrance, $j_*$ or $u$, can reach every required departure, $u$ or one of $J\setminus\{j_*\}$. This covers a passage entering at $u$ by an unmatched edge even when the matching uses a different edge at $u$.

In all cases the outside matching is unchanged. The new oriented paths preserve reachability between outside vertices and every new internal vertex lies on such a path. The replacement is a connected matching-covered certificate in the survivor. The original group contained at least $10t+|J|$ edges since all $5t$ internal labels have degree at least two and the exits are additional. Each construction uses exactly that many, so the sparse size bound is preserved.

An output certificate determines every outside edge and its matching status. A group including crossings has $20t^2+6t$ possible edges. Even two bits per edge bound the number of preimages by $4^{20t^2+6t}$. Writing $\mathcal C$ for the certificate count,

$$
\frac{\mathcal C(G')}{\mathcal C(G)}
\ \ge\ 4^{-20t^2-6t}
\ =\ K^{-o(1)}.
$$

This exceeds every fixed negative power of $K$ eventually. The [local selector](schedule.md) gets $O(t/d)$ from deletions and $O(t^2/\log K)$ from certificates, with no rank change. Even the additional edge-count charges are $o(1)$ at this density. The required weight at depth two is $1/2$.

## What survives

The graph does permit the desired angle cycles **after** substitution. For example, with reference $u$ and one common class, connect each $p_j$ back to $u$ through its own $B$ column, a distinct connector and a distinct $C$ within its group. These cycles are edge-disjoint. The obstruction comes from the added agents' ability to supply the next signed signal. Requiring the old private targets or reading all additional labels both fail the same local test. A different proof could exploit reachability constraints or charge many light-column restrictions together. These examples do not establish a supercubic lower bound for a modified protocol.

A small positive change to the [existing choice](../../manuscript/sections/app2.tex#L94-L115) is to take any **maximal** matching of pairs to nonpendant heads greedily. If it reaches $\lceil d/8\rceil$ use the angles. Otherwise no unchosen pair has an eligible incidence at an unchosen head, which is exactly the needed uniform smallness. This costs no additional queries. Both cases and their mathematical duties survive, so the change earns zero R1 points.

Keep `A.classes`, `A.heads`, `B.heads`, `A.topup`, `A.move`, `P.head` and the rank and certificate arguments under this route. The [independent reserve modification](movable.md) keeps the movable case and separately eliminates the extra prefix. The [stock construction](../../manuscript/sections/app5.tex#L846-L912) and the zero-table signed test concern distinct inputs to the local proofs. No simultaneous realization of the audit history is asserted.

## Reproducible finite check

With a single group attached to a complete core of the same size, [the finite check](check_connectors.py) tests every ordered choice of the two restricted columns, including absent signs, for $t=4,5,6,8$. It checks strong connectivity after contracting a perfect matching for **3,644 survivors** and the incidence and vertex lists of **161,551 path constructions**, including both choices of crossing status via the same undirected path and all ordered pairs of distinct exit labels for the split construction. It tests the local graph construction only.
