# Completing a split with weak cross-group leads

This note gives two sufficient tests on a **physical** partial allocation. Both allow deficits across a split. The first is a linear feasibility test on recorded cells. The second isolates a small reserve by halving, and works even for a singleton minority under an additional first-spend guarantee. Neither constructs arbitrary high-rank entrances from scratch. No part of the existing compiler can yet be retired on these results.

## Setup

There are $k\ge2$ matched agent-label pairs, split into nonempty groups $A,B$ of sizes $a,c$ and minority $b=\min(a,c)$. The ordered unallocated piece $W$ has public seams and cell values. There are no outstanding promised rates. Earlier closures have their usual physical witnesses. The matching uses open edges. A null reader on $W$ already holds a favorite. For each positive reader $i$, divide everything in this note by $v_i(W)$, writing $\mu_i$ for the resulting unit measure. Let

- $d_i$ be the nonnegative part of the largest shortfall of the current held label against any open label in the same group,
- $u_i$ be the minimum signed lead of the held label against any open label of the other group, with no constraint when there is no such label,
- $n_i$ be the size of the reader's group.

A positive $u_i$ is good. A negative $u_i$ is a debt. Let $\tau_G\le1$ be group $G$'s ordinary entrance tolerance and $0<\tau\le\min(\tau_A,\tau_B)$. All lower bounds on positive scales used in query estimates are inverse polynomial in $k$. All costs count individual Robertson–Webb queries. Public seams allow a prefix on a union of cells to be located using at most one new cut per marking reader, with known endpoints used at exact seams.

Use the following two facts throughout.

1. A proportional gift from an ordered pool to $p$ positive recipients costs $O(kp)$ including recording the winning endpoints in all $k$ rows. At each step each remaining participant marks $1/p$ of their **original** pool value. Award the earliest prefix to its marking reader and remove both. Each other participant loses at most one share, so all later marks exist. Give the last participant the remainder. Ties and flat intervals preserve the weak inequalities. With no recipients give the pool to any label in the group. Gifts attach to the recipients' current labels.
2. An eventual gain over an original held label is enough. An internal exact envy-free completion on the restricted open graph makes the reader weakly prefer the final assignment to that original label with its additions. If the edge later closes, use the corresponding witness chain. Prior closures outside the two groups are still protected. No comparison of other agents' gains to the recipient's own numerical scale is needed.

## A linear feasibility test

Fix a floor $m>0$. For each recorded cell $C$ choose $0\le x_C\le1$, the fraction destined for $B$. For $i\in B$ write $w_i=\sum_C x_C\mu_i(C)$, and for $i\in A$ write $w_i=1-\sum_C x_C\mu_i(C)$. Require, in every positive row,

$$
 w_i\ge m,\qquad d_i\le \tau w_i/4,\qquad
 u_i+\frac{\tau w_i}{20 n_i}\ge 1-w_i.                 \tag{1}
$$

The last constraint is omitted for an empty outside comparison set. For fixed groups and matching this is an LP. Enumeration of matchings and splits costs no queries if all entries used are already recorded.

**Construction.** For each group $G$ assign a fraction $\tau/8$ of its rate to an immediate gift pool $Y_G$ and the rest to a recursive reserve $W_G$. Use [direct moment rounding](../../manuscript/sections/app5.tex#L231-L250) for all four masses, with error $\epsilon=\tau m/(1000k)$ in each positive row. In its own group each such row has

$$
 \tau w_i/10\le\mu_i(Y_G)\le\tau w_i/6,\qquad
 \mu_i(W_G)\ge w_i/2.
$$

The entire opposite allocation, including its gifts, has value at most $1-w_i+2\epsilon$. Distribute both gift pools proportionally. The current label gains at least $\tau w_i/(10 n_i)$. Half this lower bound covers $2\epsilon$, and (1) covers the rest of the opposing allocation. The internal shortfall after gifts is at most
$d_i+\tau w_i/6\le5\tau w_i/12<\tau_G\mu_i(W_G)$.
Null readers see no changes. Hence the two ordinary recursive calls have valid entrances and the final allocation is exactly envy-free.

There are at most $4k$ moments. The total additional cost is $O(k^2\log(k/(\tau m)))$, within $O(k^2 b)$ for $b\ge\log k$ and the prescribed polynomial precisions. This includes the envisaged $k^{19/20}$ minority. The logarithm matters at smaller minorities.

**Relation to the [one-direction test](../physical/directed.md).** Take $x_C=m=\tau/(1024k)$ on every cell. Leads $u_i\ge1$ on $B$ and all shortfalls at most $s=\tau^2/(4096k)$ imply (1). In $A$ this uses $s+m\le\tau(1-m)/(20a)$, and in $B$ it uses $s=\tau m/4$. The LP can also work with no initial advantage either way. With a tied old table and two cells, suppose each positive reader values its own group's cell at least $1-\tau/(100k)$. Use the integral split by cells and $m=1/2$.

### Exact limit of this test

For positive rows put
$$
 q_i=\max\left\{m,\frac{4d_i}{\tau},
       \frac{1-u_i}{1+\tau/(20n_i)}\right\},
$$
again omitting the cross term when appropriate. For fixed groups and matching the LP is feasible if and only if every nonnegative vector $\lambda$ on positive rows satisfies

$$
 \sum_C \min\left\{\sum_{i\in A}\lambda_i\mu_i(C),
                         \sum_{i\in B}\lambda_i\mu_i(C)\right\}
 \le \sum_i\lambda_i(1-q_i).                           \tag{2}
$$

Indeed (1) asks for $1-w_i\le1-q_i$. The vector of wrong-side masses runs over an affine image of a compact box. Add the nonnegative orthant to this image. The result is closed and convex. If the target upper bound lies outside, strict separation gives a minimizing functional with nonnegative coefficients because the set is upward closed. Minimizing that functional chooses the cheaper side independently in each cell, giving exactly (2).

This identifies a concrete obstruction. Let all labels be tied and all edges open. On two cells take positive rows with first-cell values evenly spaced over $[7/16,9/16]$, and constant within-cell densities. The measured means of the first-cell indicator have gaps $1/(8(k-1))$. Yet on any split an opposite pair with weights one and all other weights zero has overlap at least $7/8$, while the right side is at most $\tau/10$. No refinement of cells helps with these densities. Measured separation alone cannot supply (1). This counterexample concerns the test only.

## A small reserve at any minority size

For $0<h\le1/4$ isolate a piece $W_B$ satisfying

$$
 \mu_j(W_B)\ge h\quad(j\in B\text{ positive}),\qquad
 \mu_i(W_B)\le 2ach\quad(i\in A\text{ positive}).        \tag{3}
$$

For each positive $j\in B$, start with the whole ordered $W$. Bisect the current interval in $j$'s measure. Keep the half of smaller total mass in the **sum of the normalized positive $A$ measures**. Repeat $L=\lfloor\log_2(1/h)\rfloor$ times. Ties are arbitrary. The retained interval has $j$-mass $2^{-L}\in[h,2h)$ and aggregate $A$-mass at most $a2^{-L}$. Use the union of the retained intervals over $j$, the empty union when appropriate. Overlaps only help the upper bound. This proves (3). Put $W_A=W\setminus W_B$.

Only the $A$ rows and the current $j$ need the intermediate bisections. Publish the at most $2c$ surviving endpoints to everyone. At cost
$O(ac\log(1/h)+kc)=O(k^2b)$
this gives two recorded pieces, even for $b=1$. The last bound uses $ac\le kb$, $c\le k$ and fixed polynomial precision.

In both applications below require in positive $B$ rows

$$
 d_i\le h\tau_B,\qquad u_i\ge1-h.                      \tag{4}
$$

That is enough for the $B$ child. Every addition to a rival $A$ label comes from $W_A$ and has value at most $1-h$. There is no need to promise $B$ any further gain over its old assignment. Nullity on $W$ needs no estimate.

### Direct application when $A$ is small or the minority pays for direct rounding

Take $h=\tau/(256a^2c)$. In positive $A$ rows assume

$$
 d_i\le\tau/4,\qquad u_i\ge-\tau/(40a).                 \tag{5}
$$

By (3) the entire $B$ allocation costs at most $\tau/(128a)$ in each such row. From $W_A$ round a gift pool of rate $\tau/8$ to error $\tau/100$ in each positive $A$ row in $W_A$ units. Publish its endpoints and distribute it proportionally inside $A$. In original $W$ units this pool is between $\tau/10$ and $\tau/6$, leaving at least $1/2$ for the recursive reserve. Thus (5) plus the gifts covers the entire $B$ allocation and leaves internal shortfall below the $A$ tolerance. With no positive $A$ row, give all $W_A$ to any of its labels.

Direct rounding on at most $a$ moments creates $O(a\log k)$ endpoints. Including publication and proportional gifts this adds $O(ka\log k)$, within $O(k^2b)$ whenever $a\le c$ or $b\ge\log k$. At other sizes this direct variant alone does not establish the bound. The $B$ deficit hypothesis depends on $h$ and can be stricter than the original one-direction hypothesis.

### Conditional application for every minority, including $c=1$

Write $N=1000k$, $\tau_G=(1000|G|)^{-T}$ with $T\ge40$. Take $h=N^{-16}$ in (3) and require (4). In positive $A$ rows assume only

$$
 d_i\le\tau_A/4,\qquad u_i\ge -N^{-15}.                 \tag{6}
$$

These bounds include the old one-direction assumptions at $\tau=N^{-T}$. In particular $s\le h\tau_B$. Under (3), $\mu_i(W_B)\le 2acN^{-16}\le N^{-14}$ in $A$. Its ordinary child starts within tolerance since $\mu_i(W_A)\ge0.99$. If the $A$ child guarantees a gain of $N^{-12}$ in original $W$ units over each positive reader's **original held label**, (6) suffices for the opposite comparisons, since $N^{-12}-N^{-15}>N^{-14}$. This is a lower bound on each recipient's own value, with no bound on what anyone else receives internally.

The following implements that extra guarantee conditionally on the current [entrances](../compiler/entrances.md), [physical compiler](../compiler/common.md), ordinary recursive solves, and a stated high-rank contract. The extra call is strictly inside $A$ and can be scheduled before $B$. No same-size call is used as a black box.

1. With no positive reader in $A$ assign $W_A$ arbitrarily inside $A$. A singleton takes everything. Otherwise normalize positives on $W_A$. A positive reference cuts $a$ grants of value $1/(2a)$ each, with a tail of value $1/2$. Measure all grants and the tail in each positive row. This costs $O(ka)$ including endpoint publication. If every mass is within $\tau_A/100$ of its target, attach one grant to each original label. Each positive holder gains at least $1/(3a)$. Internal shortfall is at most $\tau_A/(4\cdot0.99)+2\tau_A/100$, below $\tau_A$ times the remaining mass of at least $0.49$. Proceed with the ordinary solve in $A$ on the tail, using the same matching.
2. On failure discard all these provisional grants. The indicator of a failed piece is a recorded statistic with range above $\tau_A/100$ against the reference. On intact $W_A$ with no refunds use the $A$ compiler's mixed-null entrance if needed, otherwise its measured entrance. This exceeds the [required range](../compiler/entrances.md#obtaining-the-invariant-at-a-genuine-entrance) $\sigma^{325}$ with $\sigma=(1000a)^{-B_0}$ and $B_0>T+40$. The internal shortfall at this entrance is at most $\tau_A/(4\cdot0.99)$. The compiler supplies the first-spend bound proved below.

**First physical spend.** Put $n=1000a$. All estimates in this paragraph use $W_A$ units. Before any accepted spend, provisional failures have left this piece intact. The genuine refunds are zero. With the current compiler the first accepted ordinary or offer attempt gives every label a base of rate

$$
 z_j+\frac{1-\sum_\ell z_\ell-x}{a},
 \qquad \sum_\ell z_\ell\le n^{-10},\qquad x\le1/4.
$$

Here $x$ is the total reserve and offer rate. Both $q\gamma$ for $q\le a$ groups and $\gamma+2p\Lambda$ for $p\le a$ positives are at most $3a\Lambda\le3/20$ under the compiler scales. Returned offers contribute a nonnegative extra term. The ordinary rounding error $\eta<1/(8a)$ therefore leaves at least $1/(2a)$ on **every** label in each positive row. In particular this holds on the original label, irrespective of any rematch. The final envy-free assignment within $A$ is at least as valuable as that label with its base. This covers either first ordinary success or first successful offer renewal, even if a high-rank stop occurs later.

**High rank before any accepted spend.** Here use the following specific contract. At zero refunds the solver accepts an open matching within $n^{-8}$ of all open rivals, true favorites in null rows, a recorded physical statistic $Q\in[0,1]$ with inverse polynomial gap, and the same required counts on each side as the high-rank stop. It respects prior closures and outputs the ordinary witness guarantees. The [ballot method](../compiler/ballots.md#inputs-and-units) has this entrance. A future solver requiring an already tiny $\tau_A^2$-scale shortfall at input would require a separate argument.

After dropping the unspent virtual corrections, the prepared matching $M$ has actual shortfall at most $n^{-10}$. In particular it loses at most this much against the original held label, which was open. If the measured gap is $\Gamma$, split a gift pool $Y$ of rate $n^{-9}$ and a tail from the intact $W_A$. Direct-round the gift mass and gift $Q$ moment in each positive row to error
$\epsilon'=\min(n^{-9}/10,\Gamma/100)$.
The normalized mean of $Q$ in the tail changes by at most $2\epsilon'/(1-n^{-9}-\epsilon')<\Gamma/4$ by subtracting the gift numerator and denominator. Thus the same two sets retain gap at least $\Gamma/2$.

Distribute $Y$ proportionally to the positive readers on their current $M$ labels. Each positive row gains at least $n^{-9}/(2a)=500n^{-10}$ on its new label, hence at least $499n^{-10}$ over the original label. In tail units the matching shortfall is at most

$$
 \frac{n^{-10}+2n^{-9}}{1-2n^{-9}}\le n^{-8}.
$$

Null favorites are unchanged. Run the high-rank solver on the tail. The gift is incurred only on a high-rank stop and uses $O(a^2\log a)$ individual queries inside $A$, absorbed by its guaranteed $\Omega(a^{19/20})$ minority budget. Its endpoints are internal to the recorded $A$ piece. The other side never needs those new readings. The other steps require no additional logarithmic pass on a large majority. Each of the gains just proved exceeds $N^{-12}$ after multiplying by $0.99$.

**Accounting and witnesses.** The proof permits postponing the $A$-to-$B$ certificate until the guaranteed gain is realized. Equivalently, solve the two restricted problems with the stated extra guarantee on $A$, then combine by comparing each original holder to its own finished assignment. No pending cross edge is billed as a paid deletion. The cost outside the two smaller solves is $O(k^2b)$, including the reference test. A failed test uses the compiler in place of the ordinary first step of the $A$ solve. Any later high-rank gift is charged inside that solver on its own actual high-rank division. The successful test incurs a single ordinary continuation on the smaller population $a<k$. The conditional version relies on the stated compiler contracts and on accounting by the actual restricted populations. It does not show that the high-rank solver itself can be dropped.

## Checks and scope

[check_weak.mjs](check_weak.mjs) tests the constants and small exact instances with integer arithmetic. These checks cover arithmetic and the finite-cell support function, with a separate dyadic test of (3). They do not prove a global query recurrence or implement the compiler. The remaining construction problem is to reach one of these physical interfaces at the required cost and with the required minority from every entrance.
