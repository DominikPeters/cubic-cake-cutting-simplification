# Finishing two buyers while a cluster agrees on a second grid

**Result.** On one family with two nearly coincident buyers and a cluster of identical readers, complete exact envy-free division takes $O(k^2)$ queries. Requiring the isolated buyer's final award to have at most one share in the original cutter's measure has **unbounded worst-case cost even for fixed population**. This holds with a strictly positive margin available for that buyer, a fully measured initial grid, two distinct and well-separated active directions on that grid and densities in $[1/2,3/2]$.

The positive construction uses two buyers with awards of **more than** one cutter share each. They choose cells that the remaining readers value less. The surplus pays for all comparisons with the remaining awards. A second cutter changes which equalities can be achieved with whole cells. Neither tiny discrepancies nor similarities among the two finished buyers require fine cuts in this construction.

## A general, verifiable test

Normalize each reader on the cake to one and start with empty holdings. Set aside disjoint recorded awards $A,B$ for two readers with measures $v,w$. Call the remainder $R$ and let $m=k-2\ge2$. Require $v(A)\ge v(B)$ and $w(B)\ge w(A)$. Each remaining reader $i$ must satisfy
$$
 v_i(A),v_i(B)\le v_i(R)/m .
$$

Have one remaining reader cut $R$ into $mQ$ equal cells in her measure. Use recorded ordered-piece cuts, including the original seams. Test the following on the actual replies.

* All remaining readers give each cell exactly $1/(mQ)$ of their own value of $R$.
* The largest cell values $D_v,D_w$ to the two finished buyers satisfy
$$
 v(R)/m+D_v\le v(A),\qquad w(R)/m+D_w\le w(B).
$$

**Allocation.** Sort all cells by decreasing $v$ and break them into successive batches of $m$. Give one cell from each batch to each remaining reader. In each batch use decreasing $w$ on the cells and increasing current total $w$ on the recipients, with fixed ties.

Any two totals in $v$ differ by at most the sum of the ranges of the batches. These disjoint ranges telescope to at most $D_v$. For $w$, if two previous totals differ by $d\ge0$, the new signed difference is $d-h$ with $0\le h\le D_w$. The absolute spread therefore stays at most $D_w$ by induction. In either measure the largest award is at most its mean plus the spread. The tests give exact envy-freeness on the whole cake. The cost after setting aside $A,B$ is $O(k^2Q)$ individual Robertson–Webb queries, including publication. Arbitrary legal plateau replies are allowed. The protocol can simply check final preferences instead of requiring the sufficient tests.

For the first test it even suffices that each remaining reader values all cells **within each batch** equally. She may distinguish different batches, since she gets one cell from each. This is the same freedom used in [one unit from each list](cost.md). There is no promise about finer subsets in this test. Without a bound on how the remaining readers value the cells, assigning one per batch might still leave internal envy. Checking this and paying for failure remain necessary on general inputs.

## A family with one repeated direction and one isolated direction

Take $k\ge6$ and $q$ any fixed positive multiple of eight. Set $N=kq$. The cutter's measure $\mu$ is uniform on $[0,1]$. Give the grid of $N$ equal intervals $C_t$ and all its readings for free. Write $H$ for the first half, $L$ for the second. The isolated reader has density $1+\epsilon$ on $H$ and $1-\epsilon$ on $L$ in a measure $\nu$, with $0\le\epsilon\le1/(8k)$. Both $\mu$ and $\nu$ may be disclosed completely. The $m=k-2$ remaining readers all have the same measure $\lambda$, with unknown density between $1/2$ and $3/2$. Their public readings are
$$
 \lambda(C_t)=\frac{1+s_t/4}{N}+d_t-d_{t-1},\qquad
 s_t=\begin{cases}-1 & C_t\subset H,\\1 & C_t\subset L,\end{cases}
 \quad d_0=d_N=0,\qquad d_t=\frac{8^{-t}}{4N}\quad(0<t<N).
$$
These are valid masses. The average density in each cell differs from $1+s_t/4$ by at most $1/32$. For any $\epsilon>0$, the [normalized directions](../parallel/exact.md#exact-allocation-from-separated-directions-on-a-measured-grid) of $\lambda$ and $\nu$ have negative correlation and individual entries bounded by $9/7$. The repeated readers agree exactly, and the isolated reader's deviation magnitude may be arbitrarily small.

### A quadratic solution

Use any $9q/8$ cells of $H$ for the cutter and a disjoint $9q/8$ cells of $H$ for the isolated buyer. This fits since $k\ge6$. They tie between the two awards. Each award has $\lambda$-value at most $(25/32)(9/8)/k<1/k$, so the remaining readers' average on $R$ exceeds $1/k$. In each finished buyer's measure the remaining average is less than $1/k$, leaving slack at least $1/(8k)$. Apply the test with $Q=64$. Every cell has $\lambda$-mass at most $1/(64m)$ and hence $\mu$-mass at most $2/(64m)$ and $\nu$-mass at most $2(1+\epsilon)/(64m)$. These suffice for the two caps. The algorithm uses $O(k^2)$ queries, including the first grid if $q$ is fixed. The proof of correctness can rely entirely on current measured data.

### If the isolated buyer takes only one share

Suppose the isolated buyer gets any set $B$ with
$$
 \mu(B)\le(1+\eta)/k,\qquad 0\le\eta\le 1/(8k).
$$
The restriction permits arbitrary subdivisions, arbitrary other assignments and a choice made after all queries. In particular $\eta=0$ covers prescribing $q$ original whole cells for the isolated buyer. Write
$$
 b=\frac{(1+\eta)(1+\epsilon)}{1-\epsilon}-1,\qquad h_0=\frac{8^{-(N-1)}}{4N}.
$$
On this family any deterministic algorithm satisfying the restriction on every input needs at least
$$
 \frac{1}{2}\log_{64}\left(\frac{h_0}{b}\right)
$$
additional individual queries in the worst case if $b>0$. If $b=0$ there is no finite uniform bound. Thus arbitrarily small positive $\epsilon$ by itself gives no population-only bound at $\eta=0$.

Indeed, by absence of envy in $\nu$, every award has $\mu$-mass at most $(1+b)/k$. Since the masses sum to one, each has at least $(1-(k-1)b)/k>1/(2k)$ and their pairwise differences are at most $b$. Two repeated readers must obtain awards $P,Q$ with exactly equal $\lambda$-value. We prove that the answers can keep these two requirements incompatible.

## An adaptive lower bound with two physical measures

The only unknown row is $\lambda$. On a recorded endpoint use $x$ for its position, $y=\lambda([0,x])$ for its cumulative reading and $D=y-x$ for its offset. Maintain a piecewise linear interpolation of $y$, which can change between queries. A new endpoint can be inserted with $x$ prescribed or with $y$ prescribed. A query on an interval inserts at most two endpoints. For a cut, first insert its left argument if necessary, then fix the cumulative target for the reply. If the target is already known no insertion is needed. Positive densities make the replies unique.

At insertion $r$ use the unit $h_r=h_{r-1}/64$. The endpoint offsets are multiples of the current unit. Between consecutive endpoints with different offsets maintain
$$
 \Delta x\ge 2|\Delta D| +16 h_r.                         \tag{1}
$$
The public endpoints satisfy this at $r=0$. Call a segment flat if its two offsets coincide. Initially none is flat. We maintain two further rules.

1. Each new offset, unless copied from a neighbor, is an **odd** multiple of $h_r$. All endpoints having a given offset form one contiguous run, apart from the two original boundary offsets zero at the two ends of the cake.
2. The total length of flat segments introduced at insertion $r$ is at most $32h_r$, with no increase if a previous flat segment is split.

### Realizing an insertion

On a flat segment preserve the same offset. Otherwise let $u,v$ be the two distances to the neighbors in the prescribed coordinate, either $x$ or $y$. If $\min(u,v)\le32h_r$, copy the nearer neighbor's offset. The new flat segment has that length in both coordinates. The old segment had slack at least $16h_{r-1}$ in (1), so the other new segment has enough slack.

If both distances exceed $32h_r$, impose (1) on both new segments. In the prescribed coordinate the required increments have the form $f(\Delta D)+16h_r$ with $f(z)=2|z|$ for $x$ and $f(z)=2|z|+z$ for $y$. Write $f(z)=a z_+ + c(-z)_+$, so $1\le a,c\le3$. For old offsets $D_l,D_r'$ the two allowable intervals for the inserted offset are
$$
 [D_l-(u-16h_r)/c,\ D_l+(u-16h_r)/a],\qquad
 [D_r'-(v-16h_r)/a,\ D_r'+(v-16h_r)/c].
$$
Both widths exceed $32h_r/3$. The right endpoint of either interval exceeds the left endpoint of the other by at least $(16h_{r-1}-32h_r)/3$ by the old slack. Thus their intersection contains an odd multiple of $h_r$. All old offsets are multiples of $64h_r$, so this creates a fresh level. This proves the rules and keeps the interpolated densities strictly between $1/2$ and $3/2$.

### Why equal values cost precision

After $R$ insertions, take the signed indicator $f=\mathbf1_P-\mathbf1_Q$ of the alleged output. On each open interval between recorded endpoints it must be constant up to null sets. Otherwise perturb the interpolated $\lambda$ by a sufficiently small zero-integral multiple of $f$ minus its mean there. This preserves all answers and changes $\lambda(P)-\lambda(Q)$, contradicting universal correctness. This argument allows final boundaries computed freely.

If $b<h_R$, then
$$
 \left|\int f\,d(\lambda-\mu)\right|=|\mu(P)-\mu(Q)|\le b<h_R.
$$
The integral is a multiple of $h_R$, so it vanishes. Summing by parts, it is a combination of endpoint offsets. On each constant-offset run the coefficient telescopes to the difference of the adjacent signs of $f$ on the two nonflat segments, an integer of magnitude at most two. Boundary offsets contribute zero.

No interior coefficient can be nonzero. First consider the most recently created nonpublic offset with nonzero coefficient. At its creation it was odd in the new unit and all older offsets were multiples of 64. Reduction modulo 64 rules out a nonzero coefficient of magnitude at most two. For the public offsets, the offset at seam $t$ is an integer multiple of $1/(4N)$ plus $8^{-t}/(4N)$. For the largest interior $t$ with nonzero coefficient, multiply by $4N8^t$ and reduce modulo eight to get the same contradiction.

Consequently $f$ has the same sign value on **every nonflat segment**. At least one of $P,Q$ is confined up to null sets to flat segments. Their total length is at most $32\sum_{r\ge1}h_r=32h_0/63<1/(2k)$, impossible. Thus $h_R\le b$. Since each individual query creates at most two new endpoints, the bound follows.

## Matching precision dependence for the one-share constraint

Fix $\eta=0$ and $\epsilon>0$. Under the stated family promise, give the isolated buyer $q$ whole cells of $H$. Give the cutter $3q/4$ other cells of $H$, $q/4$ cells of $L$ and an extra length $\epsilon/(4k)$ in unused $L$. Both awards have $\lambda$-mass less than $1/k$, using the initial bounds on cell averages and the density bound for the extra length. The cutter strictly prefers her award. The isolated buyer strictly prefers hers because
$$
 1+\epsilon>1+\epsilon/2+(1-\epsilon)\epsilon/4 .
$$
The remaining cake has mean $\mu$-mass per remaining reader $1/k-\epsilon/(4km)$. Divide it into $m$ equal $\lambda$-awards with each $\mu$-mass strictly below $1/k$. This leaves a strict margin for the isolated reader too.

For completeness, with $j\ge2$ awards remaining, order the current remainder by its recorded intervals. Make $j$ consecutive equal $\lambda$-pieces and measure their lengths. If none has length within $\delta=\epsilon/(8km^2)$ of the current mean, adjacent pieces bracket that mean. Slide a window of one piece's $\lambda$-mass between their two starting points using cumulative $\lambda$ coordinates. Its length is continuous and $4$-Lipschitz in those coordinates because $\lambda$ has density at least $1/2$. Bisection finds a length within $\delta$ of the mean in $O(\log(1/\delta))$ queries. Take that award and repeat on the remainder. The change of the mean after one award is at most $\delta/(j-1)$. Each final length differs from the original mean by at most $m\delta$, as required. Each new cumulative point costs a constant number of queries using the known seams. The total is $O(k^2+k\log(k/\epsilon))$, matching the lower dependence on $\epsilon$ for fixed $k,q$.

The upper estimate here uses the family promise. The two-buyer test is independently checkable by public readings on arbitrary inputs. The lower bound applies only when the isolated buyer's uniform share is capped. It gives no obstruction to cubic exact allocation without that cap.

[Finite checks](check_caps.py) exercise the two-observer balancing rule, the initial masses, strict comparisons, both kinds of adaptive insertion and the modular argument.
