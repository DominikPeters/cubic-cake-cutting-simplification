# Can we make a directed cut without the full high-rank procedure?

**Decision.** Keep [physical settlement](../physical/README.md) at **44 saved out of 228**. The desired general substitution remains open. There is a genuine difference between a directed split and forcing a prescribed menu of signs. On one class of strictly positive densities their worst-case individual query costs are respectively $\Theta(k^2)$ and $\Theta(k^3\log k)$. A way to exploit the difference on arbitrary cake is still missing.

Here $k$ counts the current population, $b$ is a lower bound on both sides of a proposed division and $e$ counts new permanent closures. The target cost is $O(k^2 b+ke)$ including work that gets discarded. The global requirement is deterministic, complete and exactly envy-free in worst-case $O(n^3)$ individual Robertson–Webb queries for arbitrary finite nonnegative nonatomic measures. The proofs below are local statements using the linked parent lemmas. Every near-envy estimate used for a physical division has to leave a real reserve and actual entrance for the exact children. The fractional result alone cannot do this.

## The question in physical terms

Each reader has a currently held label. Some other labels can still be compared with it, while earlier losses have permanent witnesses. Let $W$ be the remaining cake. Draw an arc from a positive reader to another holder if the label is still open and the lead is less than the reader's value of $W$. If a large enough set of pairs receives no arcs from the other side and internal shortfalls are sufficiently small, [one direction of protection suffices](../physical/directed.md). A small immediate gift and an asymmetric reserve finish the split. No signs have to be announced in advance.

The existing full ballots already imply this interface. The open problem is to reach it **without inheriting their machinery**. We examined three places to do that.

## 1. Work with actual awards and buy a gap

The best lead for a replacement is [whole-offer assignment](assignment.md). Make just two families of measured offers. Only the listed readers need accurate cuts. Sell the offers by three finite assignments with prices. A buyer's choice of family defines the side. The assignments guarantee a real gap after prices even for unlisted readers. They also dispose of every offer. What remains is to turn the prices into actual differences of award values.

| Sufficient condition | Physical result | What can go wrong |
|---|---|---|
| A common region and bounded lot prices on the [two-half class](limits.md) | $O(k^2)$, no approximate allocator. Both sides are protected. | The uniform payment region is special. |
| A positive payment region of [rank $O(k^{19/20})$](assignment.md) | One main allocator, none if a supplied allocation passes a price test | Large global rank allows small local rank, but does not force it. |
| Few near ties on positively priced [reference awards](trim.md) | Two calls total, no repeated votes. Rank may be full everywhere. | Even a strongly connected tie graph can have too many near ties and badly distorted utility ratios. |
| Only a [weak lead test](weak.md) on the current remainder | A four-color split and proportional gifts suffice whenever the stated LP passes. Its dual measures overlap of groups. | Almost identical positive measures can fail the test for every split even with separated means. |

A useful way to pose the remaining mathematical problem is to find physical awards $Z_i$ in known positive units $u_i$ satisfying
$$
 v_i(Z_i)/u_i+h_i\ge v_i(Z_j)/u_i+h_j-\epsilon .
$$
Here $h$ is the offer price list. The same buyer who paid the price must receive the corresponding credit. On a low-rank piece one can give larger shares to lower-price buyers. With an already envy-free reference division one can instead remove a fraction $h_j$ of each high-price buyer's award. A rival far below its observer's target requires no control. The returned pieces go into the main allocation before final ownership is known.

**A sharp obstruction.** Even incorporating all measured offer surplus and choosing prices optimally does not work in general. With fixed reference owners, even *arbitrary* trimming until actual combined awards are approximately envy-free may require [$\Theta(k^3\log k)$ individual queries](dense.md). The result permits every award to shrink, and it allows any supported assignment of the supplied whole offers. There is also a version allowing free relabeling if one award stays intact. The proof forces many tiny transfers between nearly indifferent buyers, each of which can hide linear rank inside a single award.

## 2. Change how the comparisons are separated

Three general results keep the original market guarantees.

- [Extract a small side](projection.md) from the full list of failed measurements. Large clusters of tied readers can be suppressed by projection. A determinant bound prevents most newly listed readers from disappearing with them. No extra query is needed.
- [Double the number of majority readers](minority.md) tested against that small side at every mixed label. The same counter works for every label. This gives $O(1+\log(k/b))$ rounds, sharp in the stated partial-record game even for an endogenously chosen directed cut. The game assumes adversarial rematching and limits total certified reader appearances. It is not a query lower bound for all physical methods. An [alternative for arbitrary gaps](schedule.md) takes $O(\log k)$ rounds using a counter per label. Both replace the physical proposal's $O(1+k/b)$ round estimate. The original manuscript already achieved logarithmic rounds with its partner rule.
- [Allocate unused arms just once](pool.md) after the last choice. With the one-reserve chain, $t$ rounds need $t+1$ top-level approximate calls in place of $2t$. This works even for the simple fixed batch. The last call needs a precision exponent of order at most $t+1$, so no corresponding improvement in the worst-case query order is claimed.

The logarithmic schedules support the local list threshold $\lceil k^{0.76}\rceil\lceil\log_2(2k)\rceil^2$ for large $k$ under the inherited allocator bound. The threshold change is optional. None of these results removes the last use of an approximate allocator, options or independent award attachment.

## 3. Solve the divisible problem first

A [regularized divisible market](approx.md) from empty holdings has a fractional solution with at most $5p$ positive entries for $p$ positive readers. Its margin on a comparison controls the squared distance between the two buyers' holdings of the two offer families. A giant strongly connected component would have to consume too little of an entire family, which is impossible. A simple rational search suffices for approximate numerical targets. However, capping all physical rivals at the fractional own utilities plus a small error can still require $\Omega(p^3\log p)$ queries. The sparse fractional support alone cannot justify the rounding cost.

A [converse](limits.md#a-converse-for-a-stand-alone-solver) explains the reach of an unrestricted solver on supplied summaries. Artificial intervals carrying negligible total value can certify the rank numerically. A solver at every polynomial precision accepting those summaries and arbitrary open graphs would yield general cubic fixed-label approximation. This reduction does not prove a lower bound or that the compiler itself creates those histories.

## Next experiment and score

The most promising remaining freedom is to **change the reference awards while learning how to pay for the offers**. In the dense lower bound any supported assignment forces the valuable offers into the same group of buyers, even if they are assigned after the queries. Holding these bundles and reducing other pieces independently can force tiny precise cuts even though both the underlying award allocation and a fractional optimum look simple. A better approach might allow exchanging pieces across reference awards, or pricing against a main allocation whose own surplus is allowed to change. The precise target is a real directed cut with small true shortfalls after this combined allocation. The uniform-payment example shows that this distinction can matter.

Keep the [physical ledger](../physical/physical.json) unchanged. The accompanying empty [overlay](change.json) records the decision to adopt none of the alternatives as a new baseline. A conditional shortcut adds a test while its fallback retains every duty. The common-pile proof still needs the independent allocation, attachment, comparison and precision arguments. A one-way exit using proportional gifts would restore at least that rule. A per-label counter needs a rule of its own, and the projection method has its own new proof. Faster repetition and a lower trigger earn no points. No claim is made that layering all these experiments onto the protocol would leave its complexity unchanged.

## Reproduction

From the repository root, run the following with Node.js 18 or later and Python 3.10 or later.

```sh
for check in proposals/directed/check_*.mjs; do node "$check" || exit 1; done
python3 rubric/score.py proposals/physical/physical.json --overlay proposals/directed/change.json --require-coverage
```

The six JavaScript checks cover graph and volume estimates, price supports, actual margins, assignment permutations, interval and dual arithmetic, the divisible identity and the final hidden-band perturbation. See [check_directed.mjs](check_directed.mjs) for the variable schedule, clustered examples, delayed pile, trim and density constants. These are finite checks of local arguments. They do not execute an end-to-end cake protocol or verify the asymptotic proofs formally.
