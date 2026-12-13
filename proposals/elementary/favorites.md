# Two rounds for two different readers

**Theorem.** Among $m\ge3$ people, suppose $m-2$ agree on one measure $\mu$. Alice and Ben can have any two measures. In at most two rounds and one cut and choose, we can divide the entire cake without envy, using $O(m)$ individual Robertson–Webb queries. All three measures can have zero regions and any of them can be identically zero. Each person keeps their assigned label. Even when everyone compares against everyone else, there is no need to test how close their measures are.

The trick is to keep track of **who gets a smaller piece**. If Alice gets a trimmed piece, a person holding a whole piece by the cutter's measure can afford to give Alice all the trimmings. Two rounds will give each of Alice and Ben this privilege once. To make that happen, we may change a choice in the round where it matters less.

## One round

1. Cut the available cake into $m$ pieces equal by $\mu$. Let Alice and Ben choose distinct favorites if possible. The others receive the remaining pieces. This finishes the round with no cake left.
2. Otherwise Alice and Ben have the same **unique** favorite. On it, each marks a prefix worth as much to them as their favorite among the other $m-1$ pieces. Keep the **longer** prefix $T$. Set aside the remaining suffix $R$.
3. The reader who marked the end of $T$ can take a favorite whole alternative. Give $T$ to the other reader. All $m-2$ copies of the cutter receive whole pieces.

Both readers weakly prefer $T$ to every whole alternative by monotonicity. The reader whose mark was selected is indifferent between $T$ and a best whole alternative. Thus everyone receives a favorite among the assigned pieces. Moreover,
$$
  \mu(T)+\mu(R)=\mu(\text{one whole piece}).
$$

## The second round and the switch

Run a second round on $R$ if any cake is left. If either round exhausted its cake, everyone's combined allocation is already envy-free. Otherwise denote the two trimmed awards by $T_1,T_2$ and the remaining suffixes by $R_1,R_2$. We have $R_2\subseteq R_1$.

If different readers got the two trimmed awards, keep the choices. Otherwise say Alice got both and Ben took a whole alternative each time. Write $a$ for Alice's measure and put
$$
 d_j=a(T_j)-\max_{W\text{ a whole alternative in round }j}a(W)\ge0.
$$
In the round with **smaller** $d_j$, give Ben the trimmed award and let Alice take **her own** favorite whole alternative. Redistribute the other whole pieces among the copies of the cutter. Alice need not take Ben's former piece.

* Ben still gets a favorite in each round.
* Alice still weakly prefers her own award to every cutter's award in each round. In the switched round she trails Ben by the smaller $d_j$. In the other round she leads Ben by at least the larger $d_j$. Adding gives no envy.
* Each cutter still gets a whole piece in each round.

Now each special reader received one trimmed award. In the cutter's measure their deficit relative to any cutter is the value of the suffix of that round, hence at least $\mu(R_2)$. **Alice cuts $R_2$ into two equal parts in her measure and Ben chooses.** Neither envies the other on this addition. No cutter envies either reader even if they receive the entire remainder. All cake is assigned.

## A four-person example

Read the following table as consecutive intervals with constant density within each row of the table. The first whole piece consists of $T_1$ and the five lines immediately below it. The five lines make up $R_1$. Its first two lines form the first whole piece of round two.

| Piece in cake order | Cutter $\mu$ | Alice | Ben |
|---|---:|---:|---:|
| $T_1$ | 8 | 6 | 6 |
| $T_2$ | 1 | 4 | 1 |
| $R_2$ | 1 | 2 | 2 |
| $B_2$ | 2 | 1 | 1 |
| $C_2$ | 2 | 3 | 0 |
| $D_2$ | 2 | 0 | 0 |
| $B_1$ | 16 | 4 | 6 |
| $C_1$ | 16 | 2 | 1 |
| $D_1$ | 16 | 0 | 0 |

The cutter's whole pieces are worth 16 in round one and 2 in round two. Ben's marks win both times, so initially Alice gets both trimmed awards. Alice's gaps are $6-4=2$ and $4-3=1$. Switch round two. Alice gets $T_1+C_2$ and Ben gets $B_1+T_2$. Alice values these bundles at 9 and 8, respectively. Ben values them at 6 and 7. Each cutter gets a bundle worth 18 by $\mu$. In that measure Alice has 10, Ben has 17 and the last residue is worth 1. The final cut and choose is safe.

**Why give Alice her own choice?** If we simply exchanged Alice's and Ben's second awards, Alice would get $T_1+B_2$ worth $6+1=7$ to her. She would see Ben's bundle as $4+4=8$. Her share of the final cake cannot undo this envy here, since she splits it equally. Choosing $C_2$ instead of $B_2$ makes the switch work.

## Queries, ties and placement

The three measures are finite, nonnegative and nonatomic. Resolve all choices by a fixed label and reader order. When there is a tie for favorite, first look for two distinct favorites. If this fails, each reader's set of favorites is the same singleton. Prefix marks use the actual oracle replies, including on plateaus. A zero target may use the empty prefix. An equal pair of marks is settled by the fixed order. No argument needs a unique inverse.

If $\mu$ vanishes on an entire round's available cake, simply cut and choose that cake between Alice and Ben. The cutters are indifferent to its allocation. This is safe even if a previous round left that residue, since there was no envy on the previous assignment. A reader who values the whole final residue at zero can use any equal division in their measure, including the empty piece and the whole cake. Never discard a nonempty piece because only one measure is zero.

Each round uses at most $m-1$ equalizing cuts, $2m$ readings by Alice and Ben, two prefix cuts and a constant number of extra readings. A final cut and choose has constant cost. With a recorded ordered input, [use the known seams](../compiler/queries.md#ordered-intervals-probes-and-plateaus) and record actual replies. Each new mark needs only its interval containing the target. Each round leaves at most one new suffix. The bound counts individual queries after the relevant readers' existing seam readings are available.

For a prescribed exterior order, begin each pass with the pieces in the usual label order. Put Alice's and Ben's selected pieces at their labels by at most two transpositions for the pass. There are only constantly many displaced sites and trim ends to publish outside ordinary blocks. Assign the remaining whole pieces in the unchanged order up to these transpositions. This gives two ordinary passes with a constant number of additional public ends. The final cut and choose has the same property.

## How to add these pieces to existing holdings

Suppose each person already weakly prefers their own label to every relevant rival before the pass. Give the new awards to those same labels. The comparisons add, even if the old holdings have different values in each row. This includes any common fixed offset for all labels in a row, and tied rival offsets below the value at the person's own label. If the person's own label starts below a rival, the theorem gives no guarantee of paying the deficit. For example, initial disadvantage exceeding the entire available cake cannot be recovered.

Among the $m-2$ copies of the cutter, the **entire new bundles** may be permuted freely. This includes swapping a cheapest bundle into the label $L_X$ in [the earlier redistribution](../single-trial/surplus.md#several-exterior-measures). For any extra nonnegative measure $\lambda$, this bundle has value at most $\lambda(\text{available cake})/(m-2)$. To protect two outside readers minimize the sum of their values. Each reader then sees at most the sum of the two totals divided by $m-2$. Computing it takes $O(m)$ readings for any constant number of observers. One more transposition in each pass suffices.

In that application let $m=k-a$ be the number of exterior recipients. Alice and Ben can be any two exceptional exterior readers who neither see the original $B_X$ grants nor own $L_X$. They can compare with each other and every other exterior label. Keep the connecting reader $r$ on $\mu$ and retain the original exterior matching. Alice and Ben receive favorite increments. The $m-2$ other readers see equal increments at least as large as either exceptional increment. In particular $r$ remains protected against the $B_X$ grants. With $q=m-2$ the [cheap-share bounds](../single-trial/surplus.md#several-exterior-measures) still apply when $q\ge6$ for the common pair, $q\ge16$ for the unrelated pair with $k\ge18$, or $q\ge9a$ for the larger common group under that note's assumptions. If the new awards are only a candidate, verify actual comparisons on the original audiences.

The theorem concerns a class of increments. It leaves the general mixed-measure case open. The [exact tests](check_favorites.py) check the switch, the four-person allocation, ties, plateau choices, null rows and cheap-label placement.
