# When the next graph has no complete rows

The [median step](median.md) can remove every diagonal edge at once. Even a graph missing just this matching has no full row and no full label. Here is a way to use the step again, followed by a family showing why the extra choice of matching matters.

## A way to attach the new grants

**Result.** Suppose the old physical holdings tie on all open edges of each row, and the graph has minimum degree at least $3k/4$ on both sides. A finish, division or guarded loss of at least $\lceil k/3\rceil/3$ comparisons takes $O(k^2)$ individual queries. No row or label needs to be full.

Run the complete-graph median step on the residue **alone**, with temporary empty labels, all comparisons open, and shortfall target $t_* = t$ for exact ties, or $t_* = t^2$ to leave room for old errors. At a successful payment take its physical output **before** doing anything with its graph. In particular, even if its graph now needs division, retain its winning matching and list of guarded losses.

Name the new grants by their winning readers. Let $U$ be the cake left over and $u_i$ its value in the original units. Call $(i,h)$ a loss when reader $i$ has a guard against the new grant won by reader $h$. The following argument also gives a check when old holdings have errors. Let
$$
 H=\{ij\in G:\max_{l:il\in G} A_{il}-A_{ij}\le(t-t_*)u_i\}.
$$
Choose a perfect matching $M$ of $H$ maximizing
$$
 \#\{(i,h)\text{ a loss}: iM(h)\in G\}.
$$
This is an ordinary weighted assignment with weight at $hj$ equal to the number of losses against $h$ from readers of $j$. Attach each reader's grant to $M(h)$ for that reader $h$.

For every open comparison, the matched lead is the sum of the two leads. The old one is at least $-(t-t_*)u_i$ and the new one is at least $-t_*u_i$, or $(2-t_*)u_i$ for a loss. Consequently all counted losses can be closed with the full guard. Distinct counted losses close distinct edges. The matching stays open.

- An exact finish has $u_i=0$ everywhere and requires an exact old matching of favorites.
- A measured or null return keeps $U$ and its indicator if any, with the **old** graph. No price or temporary partition is inherited.
- A payment success installs just the counted losses. Use the component test on the actual successor. The temporary graph can be discarded.

All old witnesses survive. This argument needs only the realized inequalities. If $H$ lacks a matching or too few losses are counted, abandon this attempt, including every temporary change. There is no general bound on retries. Arithmetic uses the old table, and reading the new physical grants and residue costs at most another quadratic pass using the recorded endpoints.

### How many losses are visible?

If the minimum degree of $H$ on both sides is at least $\delta k$, $1/2<\delta\le1$, at least a fraction
$$
 \frac{(2\delta-1)^2}{\delta}
$$
of any list of losses is visible in the best matching. In the tied case $H=G$ for every output, giving the stated unconditional result at $\delta=3/4$.

To prove the bound put $c=(2\delta-1)/\delta$ and give each edge of $H$ mass $c/k$. Complete to a doubly stochastic matrix on $H$. Indeed the remaining row and column demands lie in $[1-c,1-c\delta]$ with equal totals. A set of at most $k/2$ rows needs at most $(1-c\delta)k/2=(1-c)\delta k$ and its neighborhood supplies at least that much if nonempty. A larger set sees all columns. The transportation feasibility criterion gives the completion. In its decomposition into perfect matchings, reader $h$ gets a label seen by $i$ with probability at least $c(2\delta-1)$ since they share at least $(2\delta-1)k$ labels in $H$. Sum over losses. The algorithm deterministically maximizes the sum.

This proof also works if $H$ is sparse but one can exhibit a fractional matching placing enough total mass on the rewarded edges. A single successful call can always be checked by the maximum-weight assignment.

## A reachable test for the second call

Take $k\ge4$ and the empty complete entrance. Number labels and rows from 1. Put $h=\lfloor k/2\rfloor+1$, $\Delta=t^{80}$. Divide the interval geometrically into $k$ equal cells. Give row $i$ the values
$$
 v_i(P_j)=1/k+\Delta\big(\mathbf1_{j=h}-\mathbf1_{j=i}\big).
$$
At the start of each cell give everyone density one for length $3\Delta/\rho$, $\rho=t^{60}$. On its complement use a constant positive density to attain the total.

**First partition.** Before boundary $b<h$ exactly $b$ rows have cumulative value below $b/k$ and the rest are tied. At $b\ge h$ exactly $k-b$ are above and the rest tied. Thus the lower median **position** is the geometric boundary, including for even $k$. Every reader except $h$ wants $h$ uniquely.

The grants pass the initial deviation test. The $k-1$ largest deficits are $2\Delta$, at the noncentral diagonal entries. All rulers have common value $r=2\Delta/\rho$ and all small trims are uniform of size $\lambda r$. In units of the trims together, $u=k\lambda r$, the supporting prices are zero at $h$ and $\Delta/u$ elsewhere. The only positive slacks are $\Delta/u>\eta$ on **all** diagonal entries, including $hh$. The off-diagonal graph is connected and matching-covered. Every off-diagonal edge belongs to a tight matching, hence every optimum support has these same differences. The prices with minimum zero are the minimal ones.

The payment passes exactly. The open holdings are now tied within every row. The new graph is precisely the complete graph minus a perfect matching.

**Put the example inside itself.** Use label order and a final tail of relative size $\eta/40$ in the concatenated trims. It lies within the last trim. The previous cuts have no endpoint strictly inside this tail. In detail, a cumulative mark at a geometric boundary can differ in value by at most $\Delta$. The density is at least $1/2$, so its position is within $2\Delta$ of the boundary. The tail is near distance $\lambda r\gg2\Delta$ from the start of the last grant. All positive deficit marks are at least $r/2$ into their grants and the spare mark is at $\mu r$. Payment boundaries lie before or at the tail. Thus we can give the tail the same normalized profile, keeping its total in each row. This gives fixed positive nonatomic densities and preserves all first-call readings.

**The tempting shortcut fails.** Suppose on this next graph we allow everyone to vote for equal pieces, filling missing entries with an indifferent score. Then test the resulting grants only on the actual open graph. Again the median partition has the displayed values. No matching of favorites exists since all readers except $h$ prefer $h$. But on open entries the row-specific term $-\Delta\mathbf1_{j=i}$ has disappeared. A common column price again cancels the hot premium, this time with **zero slack on every open edge**. Uniform small trims preserve this obstruction. For example the $m$th positive open deficit for $m=\lceil k/3\rceil$ is $\Delta$, giving a ruler of length $\Delta/\rho$ and equal trims inside the uniform prefixes. There is no separation or payment progress in that test.

**Attachment fixes it.** Run on temporary labels and keep the diagonal losses. In any winning temporary matching, the holder $a(i)$ of temporary label $i$ differs from $i$. Place that holder at an old label different from both $i$ and $a(i)$. More precisely choose a permutation avoiding both forbidden positions for every $i$. The allowed graph has minimum degree $k-2\ge k/2$, so Hall gives one. This attaches every new grant to an old open label and makes **all $k$ losses** new. The same calculation works for the tighter target $t_*$ whenever the same provisional partition and losses occur.

### All the way down to degree one

In fact iterate this finite nesting $k-1$ times. Index readers and labels cyclically, and number steps $s=0,\ldots,k-2$. Before step $s$ let all edges of offsets $0,\ldots,s-1$ be gone, where the offset of $ij$ is $j-i$ modulo $k$. Choose the optimal temporary matching assigning temporary label $i$ to reader $i-1$. The temporary loss at $i$ belongs to reader $i$. Attach that grant to actual label $i+s$. The loss has offset $s$ and the holder has offset $s+1$, both open. This realizes every possible counted loss so is a permissible maximizing choice. Take these tie orders for this example. All still-open holdings tie after payment because both layers tied on those edges.

The successor is a union of the remaining disjoint cyclic matchings. Until only one remains it is connected since two consecutive shifts give a spanning cycle. At degree one it requires a component division. Thus $k-1$ quadratic passes suffice to reach division, even past the minimum-degree hypothesis of the general visibility bound. This calculation applies to this family and these choices.

Run `python3 proposals/flat/check_attach.py` for [exact checks](check_attach.py) of the mark positions, paid values, free tail interior and cyclic losses for $4\le k\le26$, and exhaustive optimization over matchings of 200 small generated tables. The profiles use shorter test exponents. The nesting follows by preserving the tail total in each measure.

## What remains

A genuine price pass guarantees small error on the next tail. It can leave strict differences on open holdings. The next residue can be arbitrarily small relative to that error. Minimum degree of $G$ alone does not imply minimum degree of $H$. The [two-call example](skew.md) shows that this can happen even when all old supporting slacks are zero.

[Using the old prices](prices.md) extends the guarantee to some of these entrances. It still needs enough freedom to permute grants. Even in the exact-tie regime losses can eventually make the graph too sparse for the stated constant.
