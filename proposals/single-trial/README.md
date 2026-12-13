# How much of the second trial can we avoid?

**The global score stays at 53 saved out of 228.** The most useful result is an [exact linear-query repair](surplus.md) on a family where leaving the other grants fixed has unbounded precision cost at fixed population. This is a research branch of the [current candidate](../direct-support/README.md). We can dispense with the second recursive solve in some cases. We do not have a general one-trial protocol for arbitrary nonnegative nonatomic measures with worst-case $O(n^3)$ individual Robertson–Webb queries.

It helps to distinguish between **solving** a second recursive problem and **using** another physical piece. A disjoint spare gives room to move grants. It need not carry the same values for the people who care about them.

## Results

| Problem | Result in this pass | Limit |
|---|---|---|
| [Failed withdrawal](withdrawal.md) | Prepare payment grants with local replacements. A failed shift releases the entire piece containing the failed suffix. This handles every failed withdrawal under the parent hypotheses. | Two stock sizes, promotions and exceptional grants are real extra work. |
| [One modeled measure](exchange.md#a-common-modeled-measure) | One optimum and one vector of quotas suffice. Applies to terminal trials and dense trials that merge everyone under the stock reader. | Two physical realizations remain available. The dense case still needs dense progress. |
| [Mixed classes with fixed quotas](exchange.md#why-a-common-reference-copy-fails-across-classes) | A local instance defeats even disconnected redistribution and rematching with bounded changes in the labels' reference values. Its initial base has zero deletions. | This only rules out a specified physical replacement. It makes no reachability claim. |
| [Changing prices](repricing.md) | Reclaim the entire working piece, including the child's held cake. A fresh ordinary pass on a spare can be tested directly. It solves the fixed-quota example. | No finite menu fixed before the conflicting readers' internal readings works throughout the family. |
| [Adaptive repair](adaptive.md) | Two outside readers with unrelated measures can take distinct favorites after at most one transfer. This covers the entire menu obstruction. A group of arbitrary size using one common measure also works. | The rest of the graph must accommodate either completion of the matching. |
| [One added incidence](visibility.md) | When the connecting reader sees both grants, a repair with the same fixed exterior can require and achieve $\Theta(1+\log(b/\rho))$ queries, even allowing arbitrary disconnected splits of the supplied pool. | The lower bound fixes the surrounding grants and allows the light grant only to shrink. It does not apply to all one-trial protocols. |
| [Redistributing the remaining pool](surplus.md) | On that same family, allow all other labels to receive an extra grant. Exact shortfall zero takes $O(k)$ queries, even with both grants visible. | A common grant pass or [ordered choices](surplus.md#several-exterior-measures) must protect the exterior, and the light alternative must stay affordable. |

## The central example

A pair of outside readers has three options. One has a prior advantage. The other two have equal offsets and just one is compared by the connecting core reader. If distinct favorites are available, assign them. If both outside readers insist on the same option, move a prefix out of it until the first becomes indifferent. Both still weakly prefer the original option, so a matching exists immediately. The grant compared by the core can be chosen **after** this operation. That last freedom pays for the transfer.

Adding one edge removes this freedom. For the [fixed exterior](visibility.md#freeze-the-same-exterior), both grants must now fit the same cap in the core measure and tie to within the allowed shortfall in the outside measure. Approximate bisection of the same pool in two measures has an unavoidable precision cost. Because the account can be arbitrarily small compared with a grant even at fixed population, that cost cannot be folded into the target query bound.

The escape is to **leave part of the pool for everyone else**. When the two outsiders agree on the pool, divide it into thirds by their measure. Give them the two smallest thirds by the core measure. Divide the last third equally by the core measure over every other label, putting the cheapest share where the two outsiders could envy it. This keeps the core comparisons intact and leaves both outsiders at favorites. The [same idea with two unrelated outsiders](surplus.md#two-unrelated-outside-measures) uses a single cut and choice on a contested half.

These are proofs of local implications. They do not show that the original cake protocol must encounter the obstruction. In particular they do not establish that the fallback is necessary.

## How the local substitutions fit together

1. The independent withdrawal rule can supply the failed-payment host for either one-solve construction. The release on failure preserves the old matching and guards. Its four carriers and spare for exceptional payment grants are separate from the working pieces in the other notes.
2. On a common modeled measure use [the quota copy](exchange.md) with all discrepancy tests included **before** taking the reserve. There is no need for the changing-price shortcut there.
3. On mixed measures, [the repricing test](repricing.md#one-ordinary-pass) can use the first stopped trial alone. After a successful withdrawal and a passed share screen, failure of the ordinary reuse test leaves $B=C\sqcup R$ worth more than a third of $U=E\sqcup C\sqcup R$ in every row. This permits returning all of $E$ to the working piece. Only accept a new allocation on the spare after checking the actual shortfall on $B$. A successful signed payment uses its own actual base. A failed reading returns the correctly normalized account. The adaptive lemma gives another way of supplying such a base on the stated structure.
4. If implementing a shortcut on top of the parent, keep compatible stock and the first trial records. When the shortcut cannot certify a result, run the other trial and recompute the joint reserve and all dependent tests. Keeping the original withdrawal stocks and going to the paired procedure on a failed shift is the simplest version of this optional shortcut. The first recursive subtree is never restarted.

These choices preserve the parent's attempted-work allowance. They can add decisions and proofs. No such optional shortcut is included free of charge in the 53-point candidate.

## Accounting and direction

The parent stays at **175 duties**, with 50 rules, 27 branches, 4 recursive roles, 24 handoffs and 70 proof arguments. The stricter reading still saves 47. Keep the layout rule, the paired use of the two-child schedule, the transfer failure branch, the signed and host duties, and every high-rank division duty. Neither a shorter execution on some inputs nor an obstruction earns a retirement.

The strongest next direction is to make the **extra grants to the exterior** work with several measures. Start with a cycle of two exceptional exterior readers who each compare against the other’s label. A single such reader or an acyclic set can already choose first. Giving every exterior label the same numerical increment in both measures risks a new precision barrier. The task is weaker. Find physical increments and a matching preserving the needed inequalities, or use a failed comparison to get progress on an account where that comparison has substantial relative size. The price example explains why the failure alone is insufficient.

## Checks

Run from the repository root with Python 3.10 or later and assertions enabled.

~~~sh
for check in proposals/single-trial/check_*.py; do python3 "$check" || exit 1; done
python3 rubric/score.py proposals/direct-support/change.json --require-coverage
python3 rubric/score.py proposals/direct-support/change.json --overlay proposals/direct-support/strict.json
~~~

The [withdrawal checks](check_withdrawal.py) cover 40,299 carrier configurations and 12,304 local audience tests. The [exchange checks](check_exchange.py) include 213,444 fractional arrays at each of three tolerances. The [price checks](check_repricing.py) include 12 mixed instances, 3,495 share pairs and 430 partitions. The [adaptive tests](check_adaptive.py) check the actual allocations in 1,716 local instances and a separate infeasible-mark example. The [visibility tests](check_visibility.py) exercise the two-coordinate adversary, 12,288 signed cell choices, unrecorded boundaries and 72 bisections. The [redistribution checks](check_surplus.py) cover 640 physical allocations including 94 using cut and choose, plus 560 tests of ordered exterior choices. These are finite checks of the new lemmas. No end-to-end simulation, formal proof or independent audit of the combined proposal is claimed.
