# Fixed trials, delayed placement and a common reserve

**Recommendation.** Develop the fixed-trial protocol with the original market subroutine first. The [alternative market](division.md) simplifies the shape of the recursion, but its additional proof costs outweigh the local saving under [R1](../../rubric/README.md). Both versions use the uniform batch rule for divisions.

**Status.** This is a proposal against the frozen [experimental manuscript](../../manuscript/main.tex). The notes give local replacement arguments and a common order of operations. They assume the cited unchanged lemmas. A combined proof of complete, exact envy-freeness in worst-case $O(n^3)$ individual Robertson–Webb queries is still outstanding. All scores are conditional. The claim concerns queries, with very large constants and potentially exponential numerical searches.

## What changes at a glance

| Operation | Experimental manuscript | Proposed procedure |
|---|---|---|
| Run a dense trial | Accumulate weights to a quota, possibly stop after an early test | Run one child and, in one case, exactly one more. Try both layouts from the same entrance. |
| Accept a continuing trial | Cap, record and replay batches | Keep the whole graph difference with one matching, or replace the entire proposal at the entrance. |
| Protect an earlier deletion | Track several kinds of guards and allowances | Use one inequality for every entrance comparison, including both children's deletions. |
| Place a neutral pair | Use provisional prices and release fees on some exits | Fix the threshold bits before selecting front labels. Apply the price adjustment only at the final calibrated payment. |
| Select a signed exchange | Separate graph choices with a median and intersection paths | Fix one pivot. With $b$ eligible labels evaluate $2b-1$ tables, including the base, and pay only the winner. |
| Handle a movable piece | Cut an extra prefix to make calibration safe | Count its observed discrepancy in the ordinary reserve. The protected-edge argument is still needed. |
| Handle a failed test | Several changes of density and interval records | Look for a separating indicator on the account actually kept. Use one preassigned probe for both angle diagnostics. |

The two layouts, the protected movable case, exact physical payments, representative pooling, and failed-payment restoration all survive. Savings from the signed selector concern search and proof structure. The number of hypothetical tables is not a query count.

## How the pieces fit

Retain the manuscript's initialization, true population divisions, null and component rules, and matching and price conventions. Fix a deterministic order for every tie. Keep the sizes and depths distinct. $K$ is the initial phase size, $k$ the live population, $j$ the graph scale. The accuracy index $h$ counts enclosing speculative calls. A genuine launch may start at a late scale $j$ and **always resets** $h$ to zero.

1. **Freeze the entrance.** Keep its open graph, physical holdings, residue and supplied matching. Check any prescribed division first. Use the same [terminal routine](leaves.md) at every bounded positive size. For a large phase use the [fixed geometric scales](schedule.md). Shift the entrance credits. For each incoming class [fit private deficits once](prices.md), allowing fewer than $k$ exceptions. If the residual bound is too large, pay immediately on the untouched entrance. A failed test restores the supplied matching.
2. **Prepare the two layouts.** Use [the stock and placement rules](placement.md#2-precision-nonneutral-cases-and-stock). At an enclosed entrance choose the first label private at the parent after its substitution. Its [audience bound](audience.md#why-the-destination-is-affordable) uses one incoming valuation and pooling before an older audit. At a genuine entrance keep the original reference rule. Set aside one intact probe host. Fit the same private prices on each slot using circular intervals. For neutral pairs post the maximum at the front and minimum at the back, with no fees.
3. **Run each layout from the frozen state.** At a dense level run a child. If it continues after fewer than $K$ deletions, run one second child on its successor at the same child scale and accuracy. Otherwise stop this layout. At the last level finish the modeled problem with one representative. Keep the genuine setup exits. Never send a quota or a weight up the recursion.
4. **Test the actual allocation.** Pool private grants, realize the returned front choices and audit every entrance comparison. Use both layouts in the discrepancy maximum. Include the private fitting error, the fixed-probe diagnostics and, when present, the [movable head discrepancy](movable.md). Withdraw one reserve by [sliding consecutive boundaries](audience.md#withdrawal-by-sliding-boundaries). Retain the original tests of funding and compensation subject to the [new screens](settlement.md#reserve-and-observable-shares).
5. **Settle or replace.** A significant held piece permits a single equal grant pass on the calibration cake. A successful lift keeps the whole proposed graph change and its matching, or preserves a measured division. For a small held piece, use [the funded or calibrated exit](settlement.md#small-held-piece). A funded price error pays directly. For signed or movable alternatives prefer a split and otherwise maximize the same [local progress score](schedule.md#counting-retained-payments). A calibrated neutral placement saves the actual allocation on $C$, computes a new optimum using the previously fixed thresholds, orients to its holders, then uses actual physical values for payment. On failure undo the changes, including the orientation, before using the failed reading. No failed numerical candidate retires an edge.
6. **Compile genuine divisions.** Keep effective-to-physical rate conversion, restarts and minority charging. Use [uniform batches](division.md#audit-of-common-rounding), passing all future targets through one continuation color. Keep a final two-color reserve. The optional change to the internal allocation market can be assessed separately.

### Why two children can suffice

The crucial requirement is to keep **all** of one continuing layout or make fresh progress on the saved entrance. Earlier siblings at a live launch have deleted fewer than $K$ edges each. With $H=\lceil\log_2\lceil\log_2(2K)\rceil\rceil$ the stale incidence count is bounded by $HK$. Charging both layouts and both children gives at most four descendants per node against a scale ratio of 1024. Even discarded work then costs $O(K^2 w_j)$ per genuine launch with $w_j=2^{1-j}$, under the local reading bounds.

For the accepted work expand a full binary tree **in the proof only**. Stop at a fresh payment or a large first continuation. The sum of leaf weights is exactly the root weight since $2w_{j+1}=w_j$. Public edge losses, heavy rank drops, certificate counts and graph sizes bound the sum of those weights by $O(K)$ per phase. This is the [schedule argument](schedule.md), including the separate charges for terminal and division cases. It requires no guess about the number of rejected trials. The [phase and compiler sum](../../manuscript/sections/app4.tex#L229-L248) then gives the intended cubic bound, conditional on the local hypotheses.

### Why one comparison inequality can suffice

On an entrance edge $i\ell$, let $b_{i\ell}$ indicate an installed deletion, $s_i$ the value still available after refunds, and $V$ the holdings including those refunds. With $t_h=8^{-h}\tau_0$, require

$$
 V_{iM(i)}-V_{i\ell}\ge(2b_{i\ell}-t_h)s_i.
$$

For a first-child deletion let $T$ be the value remaining just after that child and $s$ the final value. The rival can receive at most $T-s$. The second matching can trail the old witness by at most $ts$, where $t=t_{h+1}$. Its lead is at least

$$
 (2-t)T-(T-s)-ts=(1-t)(T+s)\ge (2-2t)s.
$$

This leaves room for transfer and settlement errors. For a completion $s_i=0$ forces exact preferences on the entrance graph. The [full contract](settlement.md#the-contract) specifies which returns restore all entrance comparisons. Protection outside that graph still depends on the inherited witness argument.

### The failure case that matters

[Delayed placement](placement.md#1-neutral-pairs-with-no-fees) allows an individual front value to change by an arbitrarily large amount in calibration units. The affordable support bound controls the **new optimum** by summing over rows. It gives no bound on the old matching after its arms have been rearranged. There is a [three-row example](placement.md#at-the-calibrated-exit-only) and a finite check below. Saving only the matching would be unsound.

### Precision order for the combined version

Use the [settlement inequalities](settlement.md#sufficient-precision-and-costs) with the [placement refinements](placement.md#2-precision-nonneutral-cases-and-stock). Fix the entrance allowance and its smallest nested value, the working error, density floor and list bound. Set the common significance parameters before the stock threshold $q$. Fix the back tolerance next. Then choose the [movable multiplier and trigger](movable.md#precision-and-charges) **before** the inner angle tolerance. Choose the angle parameters, near-stock tolerance, raw tests and conversion errors last. Set the private error cap below every permitted entrance error. Increase the absolute cutoff after fixing the exponents. The graph and accuracy indices must stay distinct even on a genuine sparse restart.

## What changed in the count

The reference is [R1](../../rubric/INDEX.md), which counts distinct rules, branches, recursive contracts, handoffs and proof arguments. The [ledger](change.json) compares directly with the experimental manuscript. It does not add gains to the historical estimate.

| Candidate | Retired | Added | Remaining | Saved | Saved with five extra charges | Saved with ten extra charges |
|---|---:|---:|---:|---:|---:|---:|
| [Earlier proposal, reviewed](../pass30/README.md) | 52 | 18 | 194 | 34 | 29 | — |
| **Fixed trials and original market** | **57** | **20** | **191** | **37** | **32** | **27** |
| Plus one-reserve market | 58 | 23 | 193 | 35 | 30 | 25 |

The core reduction is **16.2%** of 228. The earlier review held back one proposed retirement because the transfer representative had a second use. The [destination proof](audience.md) now addresses both uses. Relative to that review the new ledger has 50 common retirements, seven further retirements and two restored duties. It has 14 common additions, six new additions and four superseded additions. Thus the change is $7-2-6+4=3$ points. The restored duties are terminal public accounting and the exceptional-rate dimension and failure estimate.

| Part of the core proposal | Removed | Added | Net saved |
|---|---:|---:|---:|
| [Schedule and graph handoff](schedule.md) | 16 | 6 | 10 |
| [Destination and transfer](audience.md) | 1 | 0 | 1 |
| [Private prices](prices.md) | 7 | 4 | 3 |
| [Settlement and fixed probe](settlement.md) | 14 | 4 | 10 |
| [Placement and selection](placement.md) | 13 | 5 | 8 |
| [Movable reserve](movable.md) | 1 | 0 | 1 |
| [Rounding batches](division.md#audit-of-common-rounding) | 2 | 1 | 1 |
| [Bounded populations](leaves.md) | 3 | 0 | 3 |
| **Total** | **57** | **20** | **37** |

[Five supplementary charges](strict.json) use the same identifiers as the earlier sensitivity analysis. They separate path setup, price decoding, mark counting, the rounding buffer and the common witness promise. [Five more](stress.json) separate combining score terms, coupling the majorities, reposting a numerical table, ruling out an unfunded head and checking endpoint sizes. These are alternative judgments about independence. The 30-point target is met under the first two readings. It is sensitive to the extra five charges. There is no certified minimum saving.

## Routes that changed the recommendation

- **A single market chain is possible under the stated local assumptions.** The [market note](division.md) replaces two recursive allocations inside the approximation routine by one growing reserve per round. For shortfall $k^{-b}$ it gives a proposed $O((1+b)k^{2.76}\log(2k))$ bound. The [unused options](../../manuscript/sections/app5.tex#L568-L581) still require independent allocation followed by attachment to the actual winners. This keeps `R.left`, `A.merge` and `P.merge`. The [market change](market.json) removes the binary recurrence and adds a release rule, a stability proof and a chain estimate. All five recursive roles remain. The same note explains why pooling the options or returning complements locally can destroy the required gaps.
- **Simply widening a class does not eliminate the movable case.** The [counterfamily](global.md) permits angle cycles after substitution but admits a signed signal with too few deletions, unchanged heavy rank and too many surviving certificates. This defeats that local progress proof. Whether the entire history is reachable is open.
- **The large private error cannot be silently capped in this fit.** The [eight-by-eight example](prices.md#large-errors-need-an-explicit-exit) requires a positive error after seven exceptions. The early payment branch is charged. The old digit correction used a different representation.

## Reproduce and audit

From the repository root, with Python 3.10 or later and assertions enabled, run

```sh
python3 -m unittest discover -s tests -v
python3 rubric/score.py proposals/two-child/change.json --require-coverage
python3 proposals/two-child/compare.py
for check in proposals/two-child/check_*.py; do python3 "$check" || exit 1; done
python3 checks/check_simplifications.py
```

[The comparison](compare.py) composes the optional market changes before counting. It reinstates each of the 89 removed uses of fully retired items individually, or 90 for the market variant, and checks that each costs a whole point. It checks the declared accounting only.

| Finite check | What it exercises |
|---|---|
| [Interaction checks](check_combined.py) | Binary weights, boundary transfers and movable funding |
| [Price checks](check_prices.py) | Fitting, exceptional incidences and circular realizations |
| [Settlement checks](check_settlement.py) | Row inequalities, grant and refund estimates |
| [Handoff checks](check_handoff.py) | Two-child restoration, inherited indicator means, nulls and plateau replies |
| [Placement checks](check_placement.py) | Four-by-four graphs, insertion, signs and changes of assignment |
| [Market checks](check_market.py) | Stack releases and monotone market updates |
| [Connector checks](check_connectors.py) | The graph counterfamily and path replacements |

## What remains before adopting this version

The [six review questions](../../rubric/README.md#before-accepting-a-new-baseline) remain open for the combined protocol. The [two-child audit](handoff.md) follows a measured second return through pooling, a failed withdrawal and the final grant test. Its calculations depend on the local physical lemmas. The next step is to integrate every change into a separate copy of the source and check all return paths, including a measured first child, an actual null division and the case in which the chosen source is a completion. Also check the global choice of exponents, every branch of the compiler, and the total worst-case charge. The finite checks and the local proofs do not supply that review.
