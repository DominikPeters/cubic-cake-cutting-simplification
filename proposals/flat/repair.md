# Repairing two grants without moving their hosts

This lemma is for a provisional allocation of the entire residue to labels with inherited bundles. It uses two different readers' views of a pool. Both trimmed grants stay at their original labels. Their **holders** can change.

## Hypotheses

Write $B_{ij}$ for reader $i$'s value of label $j$ after the provisional allocation, in units of the original residue. Only open entries exist. Put $b_i=\max_j B_{ij}$ and $d_{ij}=b_i-B_{ij}$. Let $0<t=(1000k)^{-T}$, $T\ge40$, and $g=t^{12}$. Take recorded disjoint removals $X,Y$ from the new grants at distinct labels $x,y$. Write $D=X\sqcup Y$ and subscript sets by readers for their values.

Suppose two rows $f,h$ positive on $D$ compare $x,y$ respectively and
$$
 u=\frac{X_f+d_{fx}}{D_f},\qquad v=\frac{Y_h+d_{hy}}{D_h},\qquad u+v\le1-g. \tag{1}
$$
The rows must differ since $X_i+Y_i=D_i$. Suppose also that **after prescribing any two disjoint open edges at these two labels**, the rest has a matching with deficits at most $t^{50}D_i$ in each row. It is enough to require this for the actual two winners below.

**Conclusion.** In $O(k^2)$ individual queries one can return a physical input to [division](../../protocol/division.md) with no new closures. It is either mixed-null or has a recorded indicator with normalized range at least $g^2/32$. The shortfall is at most $t$ in every remaining positive row and zero in null rows.

## Keep a small piece for everyone

Inside $D$ find a set $S$ with
$$
 S_i\ge t^{32}D_i\quad\text{for every }i,\qquad
 S_i\le kt^{15}D_i\quad\text{for }i=f,h. \tag{2}
$$
For each row positive on $D$, start again with $D$. Bisect in $f$'s measure and retain the half preferred by that row. Repeat $\ell=\lceil\log_2(t^{-15})\rceil$ times. Do the same on what remains for $\ell$ bisections in $h$'s measure. A null bisecting reader permits keeping the whole current piece. The row retains at least $2^{-2\ell}D_i\ge t^{32}D_i$. Each of the two designated measures retains at most a $2^{-\ell}$ fraction of its initial mass. Take the union over rows. Overlap only helps the upper bounds.

Each search stays on one interval of the ordered $D$. Only the searching row and the two designated readers need the intermediate boundaries. Publish the two final extremes per row. The total is $O(k\log k+k^2)$ queries, including evaluation in all rows. This distinction matters for the cubic bound.

## Make two actual payments

By [direct moment rounding](../../manuscript/sections/app5.tex#L231-L250) in just $f,h$, partition $D$ into colors for $x,y$, a sample $H$ and unused cake, at constant rates
$$
 u+g/8,\qquad v+g/8,\qquad g/4,\qquad 1-u-v-g/2 .
$$
In $D$ units require the four masses and the mass of $H\cap X$ in both rows to error $g^2/1000$. There are only ten moments. This costs $O(k\log k)$ queries. Subtract $S$ from the two payment colors. The first pool still covers $X_f+d_{fx}$ in row $f$, the second covers $Y_h+d_{hy}$ in row $h$, by (2).

In the first pool every reader positive on $D$ who compares $x$ and can afford the target marks the amount $X_i+d_{ix}$. Take the earliest prefix, remembering its attainer. Pay this prefix at $x$ after removing $X$. Repeat independently for $y$. Zero uses the start. An infeasible target bounds the entire pool. No open entry now exceeds $b_i$, since each payout is worth at most its target in every incident row. Its attainer reaches $b_i$ exactly.

**The winners are distinct.** One positive reader winning both would receive at least $X_i+Y_i=D_i$ from disjoint pools missing $S$, impossible by (2). Extend these two edges to a matching as assumed. Each remaining row loses at most $t^{50}D_i$ against its original maximum. The unspent cake $U$ contains $S$ and $H$ and is contained in $D$. Thus the relative shortfall is at most $t^{18}$, and a row null on $U$ was null on $D$ and holds an exact favorite. At least $f,h$ stay positive.

## The disagreement is still visible

If some row is null, use the mixed-null exit. Otherwise (1) implies $X_h/D_h-X_f/D_f\ge g$. In either designated row the share of $X$ inside $H$ differs from its share inside $D$ by at most
$$
 \frac{2g^2/1000}{g/4-g^2/1000}<g/50.
$$
So the two shares in $H$ differ by more than $g/2$. In both rows $H_i/U_i\ge g/5$. If the two $H$ shares in $U$ differ by at least $g^2/32$, use $H$. Otherwise the $H\cap X$ shares in $U$ differ by at least $(g/5)(g/2)-g^2/32>g^2/32$. All selected ends are public. No equality of measures on a plateau was assumed.

This uses the sampling idea of [physical repayment](../physical/refunds.md). The extra deficit in each mark buys freedom to match on the provisional table. The union in (2) is what rules out a repeated winner.
