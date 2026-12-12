# Three groups of any sizes

**Theorem.** Suppose $k$ people have at most three different valuations up to positive rescaling, with the groups and one representative per group supplied. There is a deterministic protocol for a complete, exact, envy-free division in
$$
 O(k^2\log(2k))
$$
individual Robertson–Webb queries. It works for arbitrary group sizes and finite nonnegative nonatomic measures, including zero regions and all legal choices on plateaus. No separation or smoothness condition is needed. It starts with a fresh cake. As with the [two-round rule](favorites.md), the result can be added to already envy-free holdings at fixed labels.

The question behind the proof is simple. **Who can safely take all the scraps?** First let the largest group cut until it can safely ignore one other group. That single comparison is enough to fix the order in which the other groups choose for the rest of the protocol. Keep their two piles of scraps separate just long enough to check whether they already give a solution.

## Keeping score

Call an allocation of part of the cake *safe* if no one envies anyone else on the part already given out. For a safe allocation, draw an arrow $C\to A$ if each person in group $C$ values their own award at least as highly as **any** person in $A$ getting their award plus the **entire** remaining cake. We say $C$ dominates $A$. An arrow persists however the rest is shared. In particular we may ignore that comparison in all later rounds. Each comparison still required must hold on the new awards in that round. Adding those inequalities to the old ones preserves safety.

Within a group, all its members must get the same value by their own measure. Thus we can permute their **new awards** to decide whose running total gets smaller in another group's eyes. We never move awards made in previous rounds.

Two ways to finish are immediate.

* If two groups both dominate a third, divide all that remains equally within that third group by its own measure.
* If one group dominates the other two, use the two-group procedure below between those two. The group sitting out cannot envy them.

If the cake is physically exhausted, stop. A nonempty piece null to a particular reader still counts as cake. A group that sees zero on the remainder already dominates all others on a safe allocation.

## Warm-up with two groups

Let the larger group have measure $C$ and the smaller have measure $A$ and size $a$. The letters denote both the groups and their representative measures. Here $k$ counts the people in these two groups alone. Each round uses only the remaining cake.

1. Cut $k$ pieces equal by $C$. Group $A$ takes its favorite $a$ of them. Trim each of those down to the value in $A$ of the least of the $a$. Give the other pieces whole to $C$.
2. Keep the removed suffixes for the next round. Every person is at a favorite. Every member of $C$ leads an $A$ recipient, in $C$'s measure, by exactly the size of the suffix removed from that recipient's piece.
3. For the first $a$ rounds, give the piece that lost the most by $C$ to a different person in $A$ each time. Run another $\lceil\log_2 a\rceil$ rounds, then divide the remainder equally by $A$ among the $a$ people.

To verify the last step, write $R_t$ for the remainder after round $t$. The largest loss in round $t$ is at least $C(R_t)/a$. Also $C(R_t)\le (a/k)C(R_{t-1})\le C(R_{t-1})/2$. By round $a$ every person in $A$ has contributed a gap of at least $C(R_a)/a$ against every member of $C$. The extra rounds make the entire remainder fit inside each gap. Thus $C\to A$. This costs $O(k^2)$ queries. One group alone simply makes equal pieces.

## One arrow is enough to fix the order

Start with a largest group as cutter $C$, of size $m$. Let the other groups be $A$ of size $a$ and $B$ of size $b$, so $k=m+a+b$. Use the following [partial division](#a-round-with-two-groups-choosing). It cuts $k$ equal pieces by $C$, gives $m$ whole pieces to $C$ and gives one prefix of a distinct remaining piece to each other person. Everyone gets a favorite among the awarded pieces. Only the removed suffixes remain.

In each of the first $a+b-1$ rounds, find the largest removed suffix in $C$'s measure. Its prefix belongs to one of the two groups. Give that prefix to a member of its group who has not previously received such a prefix during this cutter's turn. Stop this count when one group has been covered. This must happen by round $a+b-1$. If $C$ sees no remaining cake, both arrows already hold.

Let $R_*$ be the remainder when one group is covered. Every person in it now trails each cutter by at least $C(R_*)/k$ in the cutter's eyes. Indeed, the selected suffix in any earlier round was at least that round's total remainder in $C$ divided by $a+b$, and all the other contributions to the lead are nonnegative.

Each further round leaves at most $(1-m/k)$ times the previous $C$-value. Because the cutter is a largest group, this factor is at most $2/3$. Thus $2\lceil\log_2 k\rceil$ further rounds suffice to get the arrow. The entire first stage takes $O(k)$ rounds.

We will reuse the counting argument once with a possibly smaller cutter. In that case any $k$ rounds cut its value at least in half, since $(1-1/k)^k\le1/2$. Allow $k\lceil\log_2 k\rceil$ further rounds. This argument needs only that the cutter gets whole pieces, the other groups get prefixes tied within each group in its own measure, and the allocation stays safe.

## After one arrow, let the groups choose in order

**Rename the groups once.** Call the group that just cut $B$, the group it dominates $A$, and the third group $C$. Write $m,a,b$ for the sizes of $C,A,B$ in this new naming. We know only $B\to A$. That is enough to let $A$ pick before $B$. The same order works for every remaining three-group round.

1. Cut $k$ pieces equal by $C$.
2. Give $A$ its top $a$ pieces, trimmed to the least of those $a$ in $A$'s measure. Call the removed cake $U$.
3. Give $B$ its top $b$ among the remaining whole pieces, trimmed to the least of those $b$ in $B$'s measure. Call the removed cake $W$. Give the other $m$ whole pieces to $C$.

These awards preserve safety. Group $C$ sees every award fit in a whole piece. Group $A$ likes each of its awards at least as much as any whole piece left for $B$ or $C$. Group $B$ prefers its awards to the remaining whole pieces given to $C$. It can ignore $A$ by the arrow.

### Try to finish on the two piles

The new remainder is $R=U\sqcup W$. Test
$$
 (m+b)C(U)\le C(W),\qquad a A(W)\le A(U). \tag{1}
$$
If both hold, divide $U$ equally within $A$ by its measure. Divide $W$ between $C$ and $B$ by the two-group rule.

* Each member of $C$ gets at least $C(W)/(m+b)$ by envy-freeness on all of $W$. Even the whole of $U$ fits under that amount.
* Each member of $A$ gets $A(U)/a$, at least the value to $A$ of the whole of $W$.
* Group $B$ already gets a favorite relative to $C$ on $W$ and could ignore $A$ from the outset.

This exhausts the cake. The two inequalities concern different measures and require no simultaneous cut.

### A failed test pays for an arrow

If the first inequality fails, mark this a $C$ round. Otherwise the second fails and we mark it an $A$ round. Keep the two piles together for the next round. Only the new awards within the selected recipient group need to be permuted.

| Round | Loss that creates a lead | Recipient of the corresponding prefix |
|---|---|---|
| $C$ | Largest $C$-value of a suffix in $U$ | Next member of $A$ |
| $A$ | Largest $A$-value of a suffix in $W$ | Next member of $B$ |

Use separate lists of recipients, covering each list once. After a list is covered, further rounds of that kind need no permutation. The initial arrow $B\to A$ persists until the count finishes.

On a $C$ round the selected lead of each member of $C$ over the recipient is at least
$$
 C(U)/a > C(R)/[a(m+b+1)]\ge C(R)/k^2 .
$$
Every round shrinks the remainder in $C$ by a factor at most $1-1/k$. After $a$ rounds marked $C$ and $2k\lceil\log_2 k\rceil$ further such rounds, we have $C\to A$.

On an $A$ round the selected lead of each member of $A$ over the recipient is at least
$$
 A(W)/b>A(R)/[b(a+1)]\ge A(R)/k^2 .
$$
Indeed, the whole piece before the trim was already no better to $A$ than its members' awards. For shrinkage let $\alpha$ be their common award value to $A$. Each of the $b$ pieces trimmed by $B$ was worth at most $\alpha$ to $A$. Thus on this round the total just awarded to members of $A$ satisfies
$$
 a\alpha\ \ge\ (a/b)A(W)\ >\ \frac{a}{b(a+1)}A(R)\ \ge\ \frac{A(R)}{2k}.
$$
The previous remainder was worth at least $(1+1/(2k))A(R)$ to $A$. Every $2k$ such rounds at least halve the remaining value by Bernoulli's inequality. Other rounds cannot increase it. After $b$ rounds marked $A$ and $4k\lceil\log_2 k\rceil$ further such rounds, we have $A\to B$.

In each count, compare the gaps at the time the corresponding list was covered to the remainder then. Every gap is at least that remainder divided by $k^2$ in the relevant measure. The extra rounds reduce the remainder by at least that factor. Within $O(k\log(2k))$ rounds one count must finish unless (1) succeeded earlier.
### Finish with just one group

* If $C\to A$, both other groups dominate $A$. Divide everything left equally within $A$.
* If $A\to B$, the groups $A$ and $B$ dominate each other. Continue the **same ordered rounds** without the two-pile test. Use the [largest-suffix count](#one-arrow-is-enough-to-fix-the-order) for cutter $C$ on all the suffixes together. Within $O(k\log(2k))$ rounds, $C$ dominates either $A$ or $B$. Whichever group it is, the other two now dominate it. Divide the remainder equally within it.

The last step needs no new kind of cut. We just change which loss we record.

## A round with two groups choosing

Here is the missing partial division when **no** arrows are assumed. It is the only part where the two groups can interfere with each other's choices. We need one distinct prefix per person, all $m$ cutters receiving whole pieces, with every person getting a favorite among the $k$ awards. Each prefix that needs trimming is taken from the same fixed end of its piece.

Sort the cutter's $k$ equal pieces $P_j$ by decreasing $A$-value $x_j=A(P_j)$. Use fixed orders for all ties. Try an integer $t$ between $a$ and $a+b$.

* On the first $t$ pieces let $A$ mark prefixes worth $x_t$. Keep the entire piece on equality. Leave the other pieces whole. These are tentative offers.
* Let $B$ select its top $b$ offers. Count how many of the first $t$ are left for $A$. Call this count $f(t)$.

If $f(t)=a$, give those $a$ offers to $A$. Trim $B$'s choices down to the least of its selected values in its own measure. The remaining $m$ offers are whole and go to $C$. Group $A$ sees nothing above $x_t$. Group $B$ took its favorites and equalized at the lowest of them. No cutter envies anyone.

We have $f(a)\le a$ and $f(a+b)\ge a$. Bisect the integer interval, keeping endpoints with opposite strict signs of $f(t)-a$ unless an equality finishes. This needs $O(\log(2k))$ trials. **No monotonicity is required.** We only need adjacent integers with opposite signs if there was no equality. Keep the actual marks made in each trial.

### When the count jumps

Suppose $f(t)<a<f(t+1)$. Write $S$ for the first $t$ pieces and $r=t-a$. We want $B$ to take $r$ from $S$ and $b-r$ from outside $S$. We have $0\le r<b$. Every piece outside $S$ is whole at both trials, including piece $t+1$.

Set $\beta$ equal to the $(b-r)$-th highest $B$-value outside $S$. Give the best $b-r$ outside pieces to $B$ trimmed to $\beta$. The other outside pieces go to $C$ whole. We must divide $S$.

* In the trial at $t$, group $B$ chose at least $r+1$ offers inside $S$. Thus at least $r+1$ of those **high** offers are worth at least $\beta$ to $B$. Otherwise $b-r$ outside pieces would outrank at least one of the chosen inside offers while at most $b-r-1$ outside pieces were chosen.
* At $t+1$, group $B$ chose at most $r$ offers inside $S$. At most $r$ of those **low** offers are worth strictly more than $\beta$ to $B$, since at least $b-r$ outside pieces were chosen.

For each $j\in S$ with high offer worth at least $\beta$ to $B$, mark a prefix $Q_j$ worth $\beta$ to $B$ **within the high offer**. If the low offer is worth exactly $\beta$, use that low offer. Record $y_j=A(Q_j)$. For an insufficient high offer put $y_j=+\infty$.

The $(r+1)$-st smallest $y_j$, say $x$, obeys
$$
 x_{t+1}\le x\le x_t.
$$
For the upper bound there are at least $r+1$ finite marks and they lie inside high offers. For the lower bound a mark with $y_j<x_{t+1}$ can occur only when its low offer was worth strictly more than $\beta$ to $B$. When $x_t=x_{t+1}$ reuse the same high and low marks at that value. When $x_t>x_{t+1}$ the low offer is contained in the high offer by monotonicity. These conventions justify the argument on plateaus.

Give $B$ the $r$ marked prefixes with the smallest $y_j$. On each other piece in $S$, give $A$ a prefix worth $x$ taken inside $Q_j$, or inside the high offer if $y_j=+\infty$. These $a$ cuts fit and their values to $B$ are at most $\beta$. Conversely each $B$ award inside $S$ is worth at most $x$ to $A$, and every outside piece is worth at most $x_{t+1}\le x$ to $A$. This proves all required comparisons. Only the suffixes outside the **final** prefixes remain.

### A six-person jump to try by hand

Take two members per group. Here are the values of six whole pieces worth one each to the cutter. Assume constant densities within a piece.

| Piece | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| $A$ | 10 | 8 | 2 | 1 | 1 | 0 |
| $B$ | 12 | 1 | 0 | 7 | 6 | 0 |

At $t=2$, cap the first two pieces at 8 in $A$. Group $B$ sees the first as 9.6 and takes pieces 1 and 4, leaving only one of the first two. At $t=3$, cap the first three at 2 in $A$. Group $B$ sees the first as 2.4 and takes 4 and 5, leaving all three. At $t=4$ the count is still above two.

How do we leave exactly two? Here $r=0$ and $\beta=6$. Ask $B$ to mark 6 on piece 1. Its value to $A$ is 5. Give $A$ prefixes of 1 and 2 worth 5 each to $A$. Give $B$ prefixes of 4 and 5 worth 6 each to $B$. The cutters take 3 and 6 whole. In particular $B$ sees the first prefix as exactly 6. The tie makes the missing count possible.

## Implementation and limits

Keep the entire piece on equality in the initial caps, reuse marks at equal cap levels, and cut within the specified container. For zero targets a genuinely empty prefix works whenever a particular tied endpoint is not required. If the low offer must be used at equality, keep that precise endpoint even for a zero target. In every case save the rest of the physical interval, including null stretches. The arguments use only weak inequalities and the specified exact equalities.

The groups need one representative each. Record every new endpoint in the three measures. On a disconnected remainder, concatenate the recorded intervals. A target at a seam uses a known endpoint. A strictly interior target needs a cut only in the component containing it. These [ordered-piece conventions](../compiler/queries.md) keep each logical mark at constant individual query cost, even though the number of components can grow.

Each initial partial division uses $O(k\log(2k))$ queries. The largest cutter needs $O(k)$ such rounds. The subsequent ordered rounds use $O(k)$ queries each for $O(k\log(2k))$ rounds. The final two-group rule costs $O(k^2)$. No recursive call to a three-group instance is needed. The total is $O(k^2\log(2k))$. For an especially elementary **cubic** version just try $t=a,a+1,\ldots,a+b$ in order instead of bisecting. Only the initial $O(k)$ rounds ever need this $O(k^2)$ scan. This is a standalone query bound. Repeating that entire cost inside a general recursive algorithm would need a separate budget.

The hypothesis is a promise on actual valuations or a property of a supplied model. Finite tests can verify proposed allocations on required comparisons but cannot infer agreement of arbitrary measures on all future pieces. The proof does not give a procedure for reducing arbitrary input to three groups. With four groups the first round may need **three** competing groups to choose. One arrow would also no longer suffice to order the other three groups after choosing a new cutter. These are two distinct obstacles to using this proof as the full protocol.

[Checks](check_groups.py) exercise the partial division, jumping counts, tied cuts, the continuation from one arrow and end-to-end allocations. They use rational examples, not a discretization assumption in the proof.
