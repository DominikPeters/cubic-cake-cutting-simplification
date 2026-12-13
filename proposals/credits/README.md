# Can both exits pay in the same way?

**They can make the same choice of payment size. They still need different ways to deliver the payment.** The general high-rank fallback remains. There is a separate candidate for improving the [53-point protocol](../direct-support/README.md) by one execution branch, without adopting the whole payment experiment.

## What worked

[Four choices of size](sizes.md) suffice for unrestricted valuations. Think of a bonus credited to the plus option. Each buyer has a different amount at which they would switch signs. A requested bonus $x$ might increase their score by anything between $x/(8k)$ and $x$. Set out several possible sizes whose ranges, with a little extra space, do not overlap. Each buyer can be at risk of a tie for only one size. Choose the size with the fewest such buyers, then cut **only that size**. The next step operates on a scale too small to undo any earlier decision.

With $p$ buyers, take $D=\lceil(p+1)^{1/4}\rceil$ possible sizes per step. The possible tie count falls by a factor $D$ each time, whatever the buyers' actual values turn out to be. Four steps leave nobody undecided. The procedure can also use [two sizes per step](sizes.md#a-binary-version) and logarithmically many steps.

* At an ordinary overrun a bonus is deducted from a supporting price. Its size is known exactly. No extra physical market is needed.
* At high rank a bonus consists of actual awards from a new stock. A buyer values their own award at least as much as any rival's, up to the specified tolerance. Its value can differ greatly across buyers. This is precisely the uncertainty the rule allows.
* The high-rank construction has one initial allocation on two sign copies per buyer, four bonus allocations on the original people, and one allocation on the genuine labels. Each of these can require many fixed-precision solver calls. Four counts **payment decisions**, not market invocations or queries. No growing group of copies is required.

The precision cost matters. The four-step construction can require a reserve as small as $k^{-O(k^{1/4})}$. Composing complete allocations with a small preselected reserve buys precision linearly in the exponent. The [new market rule](market.md) lowers the fixed-precision query bound from $O(k^{2.76}\log(2k))$ to $O(k^{2.69}\log(2k))$. Hence all market work here fits $O(k^{2.94}\log(2k))$. The earlier attempts and the paired offers still cost up to $O(k^{2.95})$. Both witness lists retain their signs. The number of agents outside the largest actual child pays for that work, preserving the proposed worst-case $O(n^3)$ bound for exact, complete envy-free division in individual Robertson–Webb queries. Six choices also work with the original allocator at the original list threshold.

## What fails, and why

| Attempt | Scope of the obstruction |
|---|---|
| Give every winner a physical credit satisfying the same numerical value in all comparisons | Even choosing the beneficiaries and amounts adaptively and requiring just a holder lower bound and rival upper bounds can cost [$\Omega(k^3\log k)$ queries](caps.md#adaptive-numerical-credits-have-a-cost) for linearly many beneficiaries at the stated inverse-power accuracy. |
| Let each buyer value the credit differently, but keep a fixed number of whole bonuses and inverse-polynomial precision | [Impossible from the near-favorite guarantee alone](limits.md), even with adaptive stock sizes and exact envy-free awards. With $m$ fixed, the necessary order of the reciprocal guard exponent is $p^{1/m}$, matching the size rule at this interface. |
| Use the high-rank solver at every small ordinary overrun | Its query estimate does not fit $O(k^2s)$ for small minority $s$. The ordinary case still needs a cheap way to obtain its balance. No general lower bound on cheaper solvers follows. |

In the second obstruction the valuation profile is fixed. Only the choice among legal allocator outputs is adversarial. The first obstruction is a genuine query lower bound for the indicated payment requirements. Neither is a lower bound on general envy-free cake cutting. A stronger joint allocator or a one-direction division can fall outside both statements.

A separate [ordinary improvement](caps.md#one-change-to-the-ordinary-statistic) normalizes each failed test by its largest observed discrepancy. All readers then value the two offer families within a small common range. This makes redistribution of whole offers easier without removing the last use of assignment or cleanup.

## Which part to carry forward

The [standalone market change](market.md) asks a direct question. Can we give each agent a prefix of their stack so that the remaining problem is already nearly supported at small prices? Search over boundary positions, solving linear inequalities for fractions and prices. The same test applies to every buyer. A reciprocal penalty proves a solution exists with few fractional cuts. By bounding the **sum** of deficits in reserve units, the proof can spend less on the price grid. The optimization can be expensive in arithmetic.

The 53-point candidate can use this solver while retaining its original sparse ballots. It still solves independent leftovers and corrected reserves. A similar branch saving had been [proposed before](../physical/market.md) and was excluded from 53. We count this at most once. Here the numerical procedure uses no test of the utility ratio and no formula for capped grants. Even [an extreme ratio](market.md#does-an-extreme-ratio-still-force-the-old-action) can admit an all-whole solution. **The proof still has to handle extreme ratios.** It receives no retirement.

### R1 comparisons

The [generator](compare.py) starts each experiment from its actual parent, using the pinned [R1 rules](../../rubric/README.md). The standalone experiment starts at 53. The common payment experiments start at [51](../unify/README.md#audit-against-r1). Their figures are alternatives.

| Version | Rules | Branches | Recursive roles | Handoffs | Proofs | Remaining | Saved |
|---|---:|---:|---:|---:|---:|---:|---:|
| Experimental manuscript | 71 | 42 | 5 | 29 | 81 | 228 | 0 |
| Physical parent | 50 | 27 | 4 | 24 | 70 | 175 | 53 |
| Parent plus market test | 50 | 26 | 4 | 24 | 70 | 174 | **54** |
| Preceding two-copy route | 52 | 27 | 4 | 24 | 70 | 177 | 51 |
| Common choice, four payments | 53 | 26 | 4 | 24 | 71 | 178 | **50** |
| Common choice, six payments with original solver | 53 | 27 | 4 | 24 | 71 | 179 | 49 |

| R1 dimension | Original | Market retired | Market added | Market saved | Four retired | Four added | Four saved |
|---|---:|---:|---:|---:|---:|---:|---:|
| Rules | 71 | 25 | 4 | 21 | 25 | 7 | 18 |
| Branches | 42 | 18 | 2 | 16 | 18 | 2 | 16 |
| Recursive roles | 5 | 1 | 0 | 1 | 1 | 0 | 1 |
| Handoffs | 29 | 7 | 2 | 5 | 7 | 2 | 5 |
| Proofs | 81 | 23 | 12 | 11 | 24 | 14 | 10 |
| **Total** | **228** | **74** | **20** | **54** | **75** | **25** | **50** |

* The only new original retirement over 53 in the standalone version is B.spend. The feasibility test replaces the implementation of A.spend and A.correct. The reciprocal calculation replaces P.correct. The reserve bound, moment cuts and both recursive roles survive. If the test is a new method in addition to those charges, or the fraction choice is itself the old branch, the score is **53**. The six parent review charges give 48, or 47 with that disputed point withdrawn.
* In the four-payment version, keep A.options, B.high, A.menu, P.menu, A.cleanup, I.floor and all the recursive obligations from 51. The size rule and its proof replace A.counts and P.counts one for one. Precision repetition introduces A.repeat and P.repeat. It consumes the same fixed-label solver contract. Charging it a separate handoff or role would lower the score again. The six parent review charges give 44.
* The faster exponent, shorter proof, fewer virtual participants and the optional ordinary improvement earn no separate points. The complete modified protocol has not been integrated and independently verified.

## What to investigate next

One reason the market result helps is that it solves the **next support condition directly**. Try the same idea on the actual division. Let choices, label assignment, grants and a directed protected cut be variables of one feasibility test. Any successful construction must still bound the number of partially divided cells, provide an affordable primitive at small minorities, and permit a new partition. Merely charging an identical price to all observers runs into the first obstruction. A proof using only nearly favorite awards from separate stocks faces the second.

## Reproduction

From the repository root with Python 3.10 or later and assertions enabled, run

```sh
python3 -B proposals/credits/check.py
python3 -B proposals/credits/compare.py
python3 -B proposals/credits/compare.py --json market > /tmp/credit-market.json
python3 rubric/score.py /tmp/credit-market.json --require-coverage
python3 -B -m unittest discover -s tests
```

The [exact arithmetic tests](check.py) cover 7,860 buyers in constructed size choices, 16,000 bonus and sign outcomes in the guard argument, 12,321 pricing comparisons and 98 extreme-ratio examples. The lower-bound tests check the connectivity argument with the relevant buyer supplied. They do not replace the asymptotic counting or query adversary proofs. The scripts do not simulate the full recursive protocol. The generator also checks the effect of restoring disputed uses and can emit the other change files with the arguments `four` and `six`.
