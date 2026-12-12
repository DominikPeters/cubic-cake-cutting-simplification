# Four groups once three can choose in order

**Conditional result.** Suppose a safe partial allocation has four known groups of respective types $A,B,D,C$. Use the [same meaning of an arrow](groups.md#keeping-score). We need only
$$
 B\to A,\qquad D\to A,\qquad D\to B .
$$
The fourth group $C$ can be arbitrary. From this point complete exact division takes $O(k^2\log(2k))$ individual queries for $k$ people, using the [three-group theorem](groups.md). The complementary problem of getting such an order on a fresh cake with four unrestricted groups remains open here.

More generally, the proof gives a way to increase the number of types by one **when the order is supplied**. For any fixed number of types, let all but the cutter be ordered so each later group already dominates every earlier one. The argument below invokes fresh divisions with strictly fewer types. Its constants depend on the number of groups. It is not a uniform cubic bound as the number of types grows.

## Why an order helps

Cut $k$ pieces equal for $C$. Let $A,B,D$ choose in order, each taking its favorite remaining whole pieces, one per member, and trimming them to the group's lowest chosen value. The cutters get the remaining whole pieces. Keep the removed suffixes in three piles $U_A,U_B,U_D$ according to who holds the shortened pieces.

Every round stays safe. The cutters see whole pieces. Each other group sees its awards at least as good as any whole piece left for a later group or the cutters. Earlier groups can be ignored. In particular for any chooser group $j$ and any group $i$ still needing protection against $j$, the lead of each member of $i$ over a particular $j$ recipient increases by **at least** $i$'s value of the suffix removed from that recipient's award.

Make one extra requirement on the cutter's grid. Each whole piece should be worth at least $1/(2k)$ of the current cake to each type. Then every group retains at least that fraction in its own eyes each round, even after the trims. Here and below keep all endpoints recorded for the four representatives.

* If any type sees no remaining value, it can sit out. Divide the remainder among the other types by the three-group theorem. If all see zero, give everything to any person.
* Otherwise normalize on the current cake. Use the [small-piece ordering](preparation.md#one-ordered-list) with $N=32k$ and three discrepancy coordinates relative to the cutter. In the ordering proof replace the missing weight two by three, and the number of equations three by four. Start a set of size $m\ge3$ at total weight $m-3$, reduce to $m-4$ for a deletion, and use the direct bound for sizes below three. There are at most $4N+1$ pieces. Any segment in the resulting order has discrepancy at most $8/N$ including its two partial ends. Cut into $k$ consecutive equal pieces by $C$ in that order. Every other type sees at least $1/k-8/N>1/(2k)$. This costs $O(k)$ individual queries.

## Either an arrow or three piles with missing readers

Set $\delta_0=1/4$, $\delta_{s+1}=\delta_s/(1000k^2)$ and $\eta=\delta_{13}$. These are only thresholds for deciding which proof applies. No cut at this precision is required in the repeated rounds.

If everyone else already dominates one group, finish by dividing everything left equally in that group. Otherwise each chooser $j$ has at least one other group $i$ still needing protection against it. Let $R=U_A\sqcup U_B\sqcup U_D$ be the new remainder. Test for a pair of this kind with
$$
 v_i(U_j)\ \ge\ \eta v_i(R).
$$
Use the zero-value exit if necessary. If a pair passes, give the shortened piece whose removed suffix has the largest $i$-value in that pile to the next member of $j$ on a list for this pair. Permute only the current awards in $j$. Each member of $i$ has gained a lead over this person of at least $\eta v_i(R)/k$. Maintain a separate list for each ordered pair. Stop using a list as soon as its group has been covered. Further rounds need no more credits to this list.

After at most $k$ credits to the same pair, its smallest gap is at least $\eta/k$ times the remainder then, measured by $i$. After another $2k\lceil\log_2(k/\eta)\rceil$ rounds **of any kind**, the remainder fits in that gap, since $(1-1/(2k))^{2k}\le1/2$. Add the arrow and stop selecting that pair. The initial arrows ensure every comparison credited in this way stays safe in the meantime. One may certify additional arrows earlier by direct comparison. The count includes rounds spent waiting for a covered pair. With only a constant number of pairs, at most $O(k\log(2k))$ rounds can pass a test before a finishing condition holds. For example, assign each passing round to its selected pair. That pair can be assigned at most $k$ rounds to cover its list and the displayed additional number before it is retired.

If **no** test passes, every pile $j$ is worth less than $\eta$ of the remainder to at least one group. The next lemma completes the division on that remainder. It gives fresh envy-freeness even on comparisons already protected.

## The missing-reader lemma

Suppose a fresh cake is given in three piles, each worth less than $\eta$ of the total to at least one of four types. Each type is positive on the cake and normalized to one. Write $w_{ij}$ for type $i$'s value of pile $j$.

### Decide who takes part in each pile

There are twelve numbers $w_{ij}$ and thirteen disjoint intervals $[\delta_{s+1},\delta_s)$ for $0\le s\le12$. Choose an empty interval and put $\delta=\delta_s$. In each pile invite the types valuing it at least $\delta$. Each pile omits at least one type since $\eta\le\delta_{s+1}$. Each type is invited somewhere since its three readings sum to one. Write $S_i$ for the set of piles inviting $i$.

If a pile invites nobody, join it to any pile that has guests, keeping that pile's original guest list. Drop the empty guest lists from the indexing. The total value to $i$ of all piles where it is absent is at most
$$
 E=3\delta/(1000k^2).
$$
This remains true after the merge. Every pile where $i$ is invited is still worth at least $\delta$ to it.

### Two divisions per pile

In each pile put aside a small part worth between $t/2$ and $t$ of that pile to **every** type, where $t=\delta/(8k)$. The construction below needs only $O(\log(2k))$ queries. A zero reading places no restriction.

1. Divide the main part exactly among its invited people. There are at most three types.
2. On the small part, replace each invited person of type $i$ by $r_i=4-|S_i|$ identical copies. Divide exactly among these copies and combine each person's copies. There are at most $3k$ recipients, still of at most three types.

Use the three-group theorem in both steps. These calls are on fresh pieces and never involve prizes from earlier divisions. The extra copies help a person who has fewer opportunities to take part. Equal numbers of copies would not by themselves guarantee a strict advantage against someone who is invited to every one of that person's piles and more.

### Compare one person of type $i$ with one of type $h$

All readings in this comparison use $i$'s normalized measure. In every invited main part, the first person weakly prefers their own award, whether the second person was present or absent.

* **Same invitations.** If $S_i=S_h$, both get equally many copies whenever they participate. All copies of the first person value their own awards equally and at least as much as every other copy's. The comparisons add. Both get nothing elsewhere.
* **A pile of one's own.** If $S_i$ contains any pile outside $S_h$, its main part gives the first person a lead of at least $(1-t)\delta/k$ by proportionality. Even all the small parts together are worth at most $t$. Absences cost at most $E$. The net lead is positive since $(1-t)\delta/k>t+E$.
* **Strictly fewer invitations.** If $S_i$ is a proper subset of $S_h$, then $r_i\ge r_h+1$. On every shared small part the first person leads by at least the value of one of their copies. That is at least the value of the part divided by $3k$. All invited piles together are worth at least $1-E$, so this lead totals at least $t(1-E)/(6k)>E$. It covers every absence.

This exhausts the possibilities. The comparisons are exact. No approximation error is left as envy.

### Cutting the small part

For a single pile normalize all nonzero readings there. Give the entire pile the fractional coefficient $t$. Keep the four or fewer weighted masses fixed. By moving along a linear dependence among columns of masses, as in the [ordering argument](preparation.md#the-ordering-argument), reduce to at most four pieces with coefficients strictly between zero and one. No equation for the coefficient sum is needed here.

In one refinement, split each fractional piece at all positive readers' half-value marks on it. The joint refinement has at most five parts per piece. Each part is worth at most half the parent piece in **every** row. Give all parts their parent's coefficient and reduce again to at most four fractional pieces. After $h$ refinements their total value in any row is at most $4/2^h$. Take $h=\lceil\log_2(8/t)\rceil$. Retain the pieces at coefficient one and round the rest down to zero. The retained pile fraction is between $t/2$ and $t$ in each row. The main part gets everything else, including all null regions. This costs $O(\log(2k))$ individual queries because the exponent in $\delta$ is bounded independently of $k$.

## Cost and scope

The ordered rounds cost $O(k^2\log(2k))$ queries. The last lemma makes at most six three-group calls on at most $3k$ people each. All inherited seam readings needed for future work are recorded, and the calls are on disjoint pieces. The total query bound follows. [Finite checks](check_ordered.py) exercise the invitation inequalities, the simultaneous physical cuts and a family where each successive trim protects a different member of the first group.

For a fixed larger number $d$ the same argument uses $d-1$ piles, $d(d-1)+1$ intervals, initial threshold $1/d$, copies $d-|S_i|$, and a denominator $1000d^2k^2$ in the threshold recurrence. The ordering uses $d-1$ coordinates with $N=8dk$. The missing-reader lemma then calls an unrestricted fresh solver for at most $d-1$ types, on at most $(d-1)k$ people. This implication does not supply that solver beyond three types.

The open issue even for four groups is how to obtain the initial three arrows, or how to replace their role in the ordered round. Nothing here assumes that a true profile can be classified into groups by finitely many queries.
