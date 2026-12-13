# Two copies per buyer for making a split

**Verdict.** There is a shorter route from the unrestricted high-rank entrance to two real groups. It bypasses both the [older copy construction](../copies/README.md) and repeated [mixed-label ballots](../compiler/ballots.md). It preserves the conditional cubic query bound. Under the conservative comparison below the resulting protocol saves **51** of 228 obligations. Keep [53](../direct-support/README.md) as the best scored candidate.

## Why it works

Put both possible offers on each temporary label. Make two copies of each buyer. Each copy inspects **all** temporary labels, one with the plus offers and one with the minus offers. The approximate allocator finds nearly best labels for both simultaneously. Now give the buyer just the preferred one of the two awards.

Suppose Alice prefers plus to minus at each label. Her plus copy could have taken the label won by her minus copy. This proves that the plus score wins even when the grants assigned to the two labels differ enormously. And if Bob takes minus, Alice can compare his bundle with the award of her own minus copy, even when she takes plus herself. This second comparison works for everybody, including buyers who change their opinion of the signs from label to label.

Two complications remain. Some buyers may be indifferent. And the real labels already contain different holdings. The [full proof](split.md) handles the first with a small common adjustment made out of whole awards. It handles the second with a fresh allocation of the remaining cake on the original graph. No group is forced upon this second matching. The award follows the person to the label they actually win.

| Question | Result |
|---|---|
| Can the approximate allocator create a physical split? | Yes under the inherited entrance and allocation lemmas. One call prepares both choices and all small awards. A second settles the real labels. |
| Can ordinary overruns use the same comparison? | [Yes](ordinary.md). A supported assignment and a price credit replace physical grants and small awards there. The reserve must still be renewed. |
| Could the older copy construction avoid its retry? | [Yes](whole.md). Include every large-residual reader in offer rounding. Constant scores within each sign force zero prices in those rows, so all payments can be whole. The direct construction skips even that calculation. |
| Can we just resolve ties by convention or one predetermined stack of small awards? | [No under these output guarantees](limit.md). Different readers can block all the counts simultaneously. |
| Has the high-rank fallback itself gone away? | No. The same list cutoff still changes the solver. The ordinary attempt, high-rank entrance and both recursive uses of the market survive. |

## What changed in the general protocol

At the physical high stop use the [central gap of the listed readers](../compiler/rounding.md#two-consumers-of-the-statistic) directly. No need to avoid the means of other readers. Do not require the final sign of an unlisted buyer to match their position relative to this gap. All earlier rules of the [53 proposal](../direct-support/README.md) are unchanged, except for the optional [ordinary menu substitution](ordinary.md) included in this comparison. Use the same bounded-size cutoff convention with a larger absolute constant if necessary.

* The 53 proposal could require two top-level approximate allocations in each of up to $1+\lfloor k/B\rfloor$ high-rank rounds. The new proposal needs two in total. Its first call is larger. It has $(3+20\lceil k^{1/16}\rceil)p$ rows for $p$ positive buyers. Counting every simulated query separately gives a market term $O(k^{2.9325}\log(2k))$. The precision exponents and constants are large.
* The new high-rank cost is $O(k^2 B)$, including the previous attempts, for $B=\lceil k^{19/20}\rceil$. Two groups have at least $\lfloor B/2\rfloor$ members each. The number of people leaving a largest child pays for the whole division. No bill for newly closed comparisons is needed here. The existing global phase sum still counts other closures. This is a local substitution for exact, complete envy-free division in worst-case $O(n^3)$ individual Robertson–Webb queries, with unrestricted finite nonnegative nonatomic valuations and legal plateau replies.
* There is no nested sequence of copy pools, concentration or adjacent-ratio estimate, integer alternative, payment recursion, exceptional list, or retry from the earlier copies proposal. That proposal was never included in 53. Deleting those steps earns **zero** points against 53.
* The two top-level calls count different tasks. The first constructs physical awards independently of the original matching. The second must consume their entire complement and settle the original holdings. Neither the [one-reserve variant](../two-child/division.md) nor the new argument removes the last independent use of an allocation by winner in this composition.

An equivalent way to see the high-rank calculation uses a separate allocation on $G$ with only the $2p$ sign copies, then one independent call for the $pD$ copies on each small piece. In that version, summing the sign copy's comparisons gives $A_i^\sigma\ge v_i(G)/(2p)-\epsilon$ directly, so omit the auxiliary base award. Every other bound is as in the proof or stronger. This variant uses more top-level calls and avoids simulating restricted measures. No score is claimed for exchanging one implementation for the other.

## Audit against R1

[The change generator](compare.py) starts from the original [53 change file](../direct-support/change.json) and edits its uses. It checks that the only new complete R1 retirement is P.options, the argument that a conflicting choice protects a removed edge and preserves the next round. The additional P.ballot charge for full and final batches also disappears. It was never an original R1 item.

| Obligation | Treatment |
|---|---|
| A.options | Keep the construction of paired physical arms. Serving every listed reader at every temporary label still needs it. |
| A.menu, P.menu, A.cleanup, A.prescribe, I.prescribed, B.menu, B.high | Keep the ordinary support, unused arms, correction, renewal and the dispatches. Sharing a comparison leaves these duties in use. |
| A.merge, P.merge, R.left, R.reserve, P.binary, I.floor | Keep the independent awards, transfer by winner, reserve recursion and the positive gain against frozen labels. Summing comparisons before restriction suffices to keep P.floor retired. |
| A.twins, P.envelope | Charge the virtual buyers and their comparison argument. The proof must work against the sign each rival actually takes, including after restriction of the awards. |
| A.counts, P.counts | Charge the physical adjustment and its separation proof. The earlier online statistic also uses a pigeonhole argument, but it does not supply disjoint small awards or bound the effects of different counts. |

| R1 dimension | Original | Retired | Added | Now | Saved | Change in savings from 53 |
|---|---:|---:|---:|---:|---:|---:|
| Rules | 71 | 25 | 6 | 52 | 19 | −2 |
| Branches | 42 | 17 | 2 | 27 | 15 | 0 |
| Recursive roles | 5 | 1 | 0 | 4 | 1 | 0 |
| Handoffs | 29 | 7 | 2 | 24 | 5 | 0 |
| Proofs | 81 | 24 | 13 | 70 | 11 | 0 |
| **Total** | **228** | **74** | **23** | **177** | **51** | **−2** |

Keeping the earlier six review charges gives 45 versus 47. Charging the restricted-measure simulation as another operation would reduce 51 to 50. Even treating both the twin construction and its proof as part of the old ordinary menu gives just 53. The new proof is promising as a simpler explanation of a single high-rank exit. It has not demonstrated a reduction in total protocol complexity.

## What to try next

The most useful target is a common method to **settle** the two choices. The ordinary procedure can get a gap by adding a numerical credit to one sign, since its remaining reserve is passed on with supported corrections. The high-rank exit has to pay that credit in actual cake, with a gap large enough to cover all remaining cake of the rival group. The [fixed-credit example](limit.md) isolates the difference even in a complete graph with no old holdings. A candidate should explain how it produces the gap on that family, how it avoids a new high-rank dispatch, and how it pays for a small ordinary overrun where $O(k^{2.76})$ is too expensive. Otherwise the likely gain is bounded by the small number of duties specific to ballots.

## Reproduction

From the repository root, with Python 3.10 or later and assertions enabled, run

```sh
python3 -B proposals/unify/check.py
python3 -B proposals/unify/compare.py
python3 -B proposals/unify/compare.py --json > /tmp/two-copy-change.json
python3 rubric/score.py /tmp/two-copy-change.json --require-coverage
```

The [finite checks](check.py) inspect 45,192 eligible one-observer cases out of all binary value tables for four labels with errors zero and one. They also check 300 exact supported assignments, 11,200 synthetic observer comparisons with distinct assigned labels, 65 simultaneous vetoes across ten examples, and 3,200 whole payments in the alternative route. The constructed cases test local inequalities and physical bookkeeping. They do not run the recursive RW allocator or establish reachability from every parent path. The full modified proof and any promotion of a new baseline remain open.
