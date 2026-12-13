# A dense core with small groups

The [direct trial](direct-first.md) can fail its score test even with the [extra partition term](bypass.md). Here is a nonsparse entrance where the base and **every** ordered pair of signed positions leave a connected matching-covered graph, but the decrease in the proposed potential is $o(1)$. Even the [exceptional-label term](exceptional.md) is unchanged. The proposed continuation bound would need a constant.

This is a test of the local signed argument, as in the [load examples](../loads/limits.md). We prescribe the graph, the base table and the signal. We have no claim that a cake forces this signal or that an actual trial has no better option.

**Update.** The [reach test](../jumps/reach.md#examples-and-remaining-obstruction) now pays for a direct trial on every entrance in this family. A signed move can cut a label off from the entire dense core, even if it removes only one core incidence. The example below still applies to the earlier potentials.

With a different family of moves the same table admits a split. See the [sorting argument](packets.md#one-split-on-the-repeated-scan-example) for what the additional pieces would need to do.

## Graph and signal

Take $k=K$ a sufficiently large power of two. Use $L=\lceil\log_2(2K)\rceil$ and
$$
 s=8\lfloor L^{1/3}\rfloor,\qquad t=s/4,\qquad
 a=\lfloor(K/2-s)/t\rfloor,\qquad c=K-s-at.
$$
Make a complete core of size $c$ on each side, one complete block of size $s$ and $a$ complete blocks of size $t$. Designate core reader $u$, core label $y$, and one reader $v_B$ in each block $B$. Add just these links.

- Reader $u$ sees every label in every block.
- Each $v_B$ sees $y$.

The only way to match across a block boundary is to use both directions, one edge each. There are
$$
 e=c^2+s^2+s+1+a(t^2+t+1)\sim K^2/4
$$
edges. The entrance level is $j=2$, so $b=1024$ is constant. Even the last heavy threshold $d_{H+1}$ exceeds $s+1$ for large $K$. Only core labels are heavy. The small blocks alone contain more than $q=\lceil K/L\rceil$ light labels.

In the size-$s$ block give $s/2$ readers other than its exit reader $v$ score $g>s_*$. Give everyone else score zero, including the maximum-degree reference $u$. Take the base table constant and installation error zero. For an ordered pair of distinct labels add the holder's score at the first and subtract it at the second. This allows even more choices than the rule with one fixed pivot.

## The actual successor at every order

Only labels of the size-$s$ block respond. At a plus position keep the high readers. At a minus position keep the low readers, including $u$. Leave all other incidences intact. The same description with no restrictions applies to the base.

Every retained edge extends to a matching using only retained edges. If the prescribed edge is internal, match within the squares. If it crosses, prescribe a compatible return across the same boundary, using an unrestricted entry label if needed. In either case at most one row and one column have been taken from each affected square. At least three internal readers of each color remain in the large block. Fill any outstanding restricted positions and then match the complete remainders. The graph stays connected through the unrestricted labels and $u$.

These matchings attain all column maxima $M_j$ simultaneously. The additive prices $\max_\ell M_\ell-M_j$ exhibit a support. Every retained edge is tight in every support because it lies in an optimal matching. Connectivity fixes the price differences. Hence each rejected edge has slack exactly $g$, giving precisely the claimed [raw-support successor](../direct-support/support.md). At most $s+1$ edges disappear.

## What happens to the accounts?

**Partition.** Every nontrivial cut has size at least $t$, even after the exchange. Splitting a complete rectangle costs at least its smaller side. Use the core, each small square and the rectangle of $s$ readers against at least $s-2$ unrestricted labels. Separating an intact rectangle from the core crosses at least $t$ edges at $u$. Each remaining restricted label has at least $s/2$ internal readers.

A partition into $p>1$ parts therefore has at least $pt/2$ crossing edges by summing its cuts. For every $b'<t/2$ the unique minimizing partition has one part, before and after. In particular the graph test uses **only** the heavy edges, missing all nonexit readers of the blocks. For $b'\ge t/2$ the cost can drop by at most $s+1$, since every fixed partition loses at most this much. Even summing over all scales in $\Psi_K$, the drop is at most
$$
 (s+1)\sum_{j:\ 32\sqrt{z_j}\ge t/2}1/z_j=O(s/t^2)=o(1).
$$

**Degrees, rank and load.** In the original score $p/d_2=O(s/K)$ since only $O(s)$ edges disappear and $d_2=\Theta(K)$. The $q$ smallest label degrees are all $t+1$ and stay so since $s/2>t+1$. No heavy edge changes at any level. The absolute loss term is $O(s/K)$ and the [load loss](../loads/limits.md#what-one-edge-can-cost) is $O(sK^{-1/10})$.

**Certificates.** We show that at least $3^{-(s^2+s+1)}$ of the old certificates survive. It suffices to map each old certificate to one in the new graph, changing only the size-$s$ block and its links.

Orient the marked matching from labels to readers and all other edges from readers to labels. A connected matching-covered graph with its marked matching is strongly connected in this orientation. Indeed, every nonmatching edge belongs to an alternating cycle, so its endpoints are mutually reachable, and so are the endpoints of each matching edge in a nonsingleton component. The converse follows from the same alternating cycles.

Remove all edges inside this block and its links. Each of its $s$ labels required degree at least two in the certificate. The exit $vy$ was indispensable since connectivity required a link and matching coverage required a return. Thus at least $2s+1$ edges were removed. Insert a single alternating path of $2s+1$ edges from $u$ through all $s$ labels and all $s$ readers of the block to $y$, ending with $vy$. Start with an unrestricted label. Place a plus label, if present, between two high readers and a minus label between two low readers other than $v$. These pairs can be disjoint. Fill all remaining places in fixed order, reserving $v$ for last.

Leave the marked matching intact outside the removed edges. There are two cases.

- If the matching did not cross here, mark the even edges of the path, numbered from one. The orientation runs from $u$ to $y$.
- If the matching crossed here, mark the odd edges including both links. The orientation runs from $y$ to $u$.

In both cases the marked edges again form a perfect matching. In the old orientation any traversal through this block between **distinct** outside vertices had to run in the indicated direction, since the unique exit edge fixes the direction at $y$. Excursions back to the same vertex can be omitted. The inserted path thus preserves mutual reachability outside and includes every new interior vertex. This proves matching coverage and preserves the certificate size bound.

The image determines all old edges and marks outside the changed region. Inside there were at most three states per possible edge, absent, unmarked or marked. This gives the claimed preimage bound. Consequently the normalized logarithmic loss is $O(s^2/L)=o(1)$, completing the example.

The [finite checks](check_satellite.py) force every surviving edge and check both path orientations for small blocks. The asymptotic inequalities above use growing block sizes.
