# cubic-cake-cutting-

Research on simplifying deterministic, exact, complete envy-free cake cutting in **worst-case O(n³) individual Robertson–Webb queries**. Keep every finite nonnegative nonatomic valuation and every legal cut reply in scope, including ties and plateaus.

## Start here

- [Three-page protocol guide](manuscript/protocol-guide.pdf) and [experimental manuscript](manuscript/simpler-cubic.pdf)
- [Simplicity rubric](rubric/README.md) and [all 228 obligations with source links](rubric/INDEX.md)
- [Direct support and one physical account](proposals/direct-support/README.md) with the [combined return rule](proposals/direct-support/settlement.md), [ordinary support](proposals/direct-support/support.md) and [conservative stress count](proposals/direct-support/strict.json)
- [How to choose the payment](proposals/credits/README.md) includes [four choices of size](proposals/credits/sizes.md), [the precision trade-off](proposals/credits/limits.md) and [one feasibility test for market grants](proposals/credits/market.md).
- [Two copies per buyer](proposals/unify/README.md) gives a direct [two-call high-rank split](proposals/unify/split.md), a [matching construction at ordinary overruns](proposals/unify/ordinary.md) and a [limit on fixed tie-breaks](proposals/unify/limit.md).
- [High rank without repeated ballots](proposals/copies/README.md) uses the approximate allocator on copies of each buyer. The split applies to arbitrary valuation profiles at the physical high-rank entrance.
- [Can we avoid a second trial?](proposals/single-trial/README.md) with [adaptive transfers](proposals/single-trial/adaptive.md), [a precision barrier](proposals/single-trial/visibility.md) and [a linear-query way past it](proposals/single-trial/surplus.md)
- [Direct exact completion](proposals/finish/README.md) with [many groups](proposals/finish/groups.md), [a physical test before trimming](proposals/finish/certificate.md) and [a limit on fixed shares](proposals/finish/caps.md)
- [Parallel investigations](proposals/parallel/README.md) with the [single round of high-rank choices](proposals/parallel/split.md), [two-slot assignment](proposals/parallel/cycle.md) and [exact completion after failed rounding](proposals/parallel/failed.md)
- [Directed cuts and the cost of settling prices](proposals/directed/README.md) with [whole offers](proposals/directed/assignment.md), [trimming](proposals/directed/trim.md), [its sharp limitation](proposals/directed/dense.md) and [one final pool](proposals/directed/pool.md)
- [Research toward 60](proposals/physical/README.md) with [physical settlement](proposals/physical/refunds.md), [scalar splits](proposals/physical/scalar.md) and the [one-direction completion lemma](proposals/physical/directed.md)
- [Compiler parent](proposals/compiler/README.md) with the [common reserve](proposals/compiler/common.md), [rounding theorem](proposals/compiler/rounding.md) and [high-rank exit](proposals/compiler/ballots.md)
- [Two-child trial](proposals/two-child/README.md), [handoff audit](proposals/two-child/handoff.md) and [optional market chain](proposals/two-child/division.md)
- [Earlier proposal](proposals/pass30/report.md) and [review of that estimate](proposals/pass30/README.md)

## Current research state

The **experimental manuscript** remains the mathematical baseline. The 53-point candidate builds on [physical settlement](proposals/physical/README.md#what-changed-physically), inheriting the [two-child trial](proposals/two-child/schedule.md) and [common reserve](proposals/compiler/common.md). A failed withdrawal is repaid in actual pieces. No fractional liability returns to a caller. The division routine retains one matching and can use [ordinary scalar splits](proposals/physical/scalar.md) without a future-color basis.

The [R1 rubric](rubric/README.md) tracks 228 items and 366 uses. One remaining use keeps an item fully charged. The [recovered v1](archive/v1/README.md) reproduces the earlier historical estimate but has a different inventory.

| Version | Rules | Branches | Recursive roles | Handoffs | Proofs | Total | Saved |
|---|---:|---:|---:|---:|---:|---:|---:|
| Experimental manuscript | 71 | 42 | 5 | 29 | 81 | 228 | 0 |
| Earlier proposal after review | 57 | 33 | 5 | 27 | 72 | 194 | 34 |
| Two-child trial | 56 | 32 | 5 | 26 | 72 | 191 | 37 |
| Compiler | 54 | 32 | 4 | 26 | 72 | 188 | 40 |
| Physical settlement | 53 | 32 | 4 | 24 | 71 | 184 | **44** |
| Physical with optional search and review charges | 50 | 27 | 4 | 25 | 74 | 180 | **48** |
| [Direct support and one physical account](proposals/direct-support/README.md) | 50 | 27 | 4 | 24 | 70 | 175 | **53** |

**Current candidate.** Starting at 44, the [combined rule](proposals/direct-support/settlement.md) keeps compensation or physical repayments in place. After the share tests it either spends the complement of the held piece or compares all available alternatives on the same remaining cake. Ordinary supporting prices suffice because an uncovered survivor leads to an existing component division. The gain is three rules, five branches and one proof. [The count](proposals/direct-support/change.json) keeps every high-rank and recursive duty from the parent. Charging all six disputed items gives 47. Two possible retrospective branch credits are excluded from the gain.

The 60-point target remains open. The optional [placement search](proposals/physical/stock.md) removes several decisions at the cost of enormous numerical computation and three more proof arguments than the physical version. See the [accounting choices](proposals/physical/README.md#what-the-score-buys) for the 50-point reading and stricter alternatives. All scores are conditional. The complete modified protocol has yet to be integrated and reviewed.

**Latest payment investigation.** The [four-payment rule](proposals/credits/sizes.md) selects bonus sizes the same way at ordinary overruns and at high rank. Price credits and real awards still require different settlement. The [precision trade-off](proposals/credits/limits.md) and [numerical credit obstruction](proposals/credits/caps.md) explain the limits of two natural shortcuts. The combined experiment saves 50. The most promising standalone change is [one market feasibility test](proposals/credits/market.md). It lowers the fixed-precision query bound to $O(k^{2.69}\log(2k))$. Replacing the spending branch in the 53-point candidate gives [a conditional 54](proposals/credits/README.md#r1-comparisons), or 53 if the branch or an extra search charge is retained. No proof of the extreme-ratio case has been removed.

**Previous high-rank investigation.** The [two-copy proposal](proposals/unify/README.md) lets each of two copies inspect the same temporary labels with different offers. It gets a physical split for arbitrary valuation profiles in two top-level calls to the approximate allocator. It eliminates repeated ballots and bypasses the older integer alternative and retry. The tie adjustment and copy comparison cost new work. The [conditional ledger](proposals/unify/compare.py) gives 51 saved, or 45 with the parent's six extra charges. The remaining obstacle is to settle choices cheaply both at a small ordinary overrun and at the high-rank exit.

**Earlier high-rank candidate.** The [copy construction](proposals/copies/README.md) produces a physical split by asking whether two integer combinations of approximate awards separate enough people. Otherwise it pays offer prices with the same awards. It avoids repeated votes at mixed labels and preserves the proposed cubic query budget. It reintroduces the first-market floor proof, retains recursive approximation and allows an offer retry. No gain in the global simplicity score has been established.

**Scope of further research.** Prioritize improvements that apply to the unrestricted protocol. Use [restricted examples](proposals/elementary/README.md) to find transferable arguments or falsify proposed replacements. The copy construction uses the comparison of counts from those examples without assuming identical valuations between different people.

**Second trial.** The [one-trial investigation](proposals/single-trial/README.md) handles failed withdrawals and gives a single solved quota vector when all modeled readers agree. On a mixed family, a fixed exterior can force a near-bisection in two measures at unbounded cost as the account shrinks. [Giving some pool cake to every other label](proposals/single-trial/surplus.md) solves that same family exactly in $O(k)$ queries. The [contested-pool construction](proposals/elementary/pool.md) now handles two mutually comparing exterior readers with arbitrary disagreements on the pool, under its stated visibility and agreement conditions. Unrestricted exterior disagreements remain open. The paired trial stays fully charged and the score stays at 53.

**Directed cuts.** [The focused investigation](proposals/directed/README.md) gives a quadratic physical split on a class where simultaneous signs need cubic times logarithmic cost, and two conditional payment methods. With supplied menus and fixed reference owners, even [flexible trimming](proposals/directed/dense.md) can require $\Theta(k^3\log k)$ individual queries. [Small-side doubling](proposals/directed/projection.md) and [a single final pool](proposals/directed/pool.md) reduce repetition while retaining market duties. The next question is whether changing the reference allocation together with the payments can produce a real directed cut on unrestricted inputs. None of these lower bounds is a supercubic bound for general envy-free division.

**Parallel investigations.** The [new high-rank candidate](proposals/parallel/split.md) makes at most one round of separating choices and at most two top-level calls to the full approximate allocator. Its proposed local bound is $O(k^{2.95})$ without charging deleted comparisons. The argument covers both concentrated and dispersed changes in measured market utilities, at the cost of extensive new analysis. That pass contributed no additional R1 points to physical 44. [Other results](proposals/parallel/README.md) include a class where finishing exactly after real rounding failures costs $\Theta(k^2)$ while keeping any positive remainder in a directed split of the required size costs $\Theta(k^2 b)$.

**Direct completion.** [The group construction](proposals/finish/README.md) can exhaust the cake on instances with arbitrarily many well-separated groups of repeated directions. The procedure sorts cells within each group, trims only inside groups and gives the cutter's group the trimmings. An alternative [early test](proposals/finish/certificate.md) works on recorded pieces without assuming similar preferences inside the cells. Requiring a fixed cutter share for the isolated buyer can force unbounded cost even at fixed population. The new results still leave general inputs unresolved and earn no additional R1 credit.

## Reproduce the comparison

Use Python 3.10 or later with assertions enabled. No Python packages are required. The independent checks use Node.js 18 or later.

```sh
python3 rubric/score.py
python3 rubric/score.py proposals/pass30/change.json
python3 rubric/score.py proposals/pass30/change.json --overlay proposals/pass30/review.json
python3 proposals/two-child/compare.py
for check in proposals/two-child/check_*.py; do python3 "$check" || exit 1; done
python3 rubric/score.py proposals/compiler/change.json --require-coverage
node proposals/compiler/check_score.mjs
node proposals/compiler/check_compiler.mjs
node proposals/compiler/check_entrances.mjs
for check in proposals/compiler/check_*.py; do python3 "$check" || exit 1; done
python3 proposals/physical/ledger.py
python3 rubric/score.py proposals/physical/physical.json --require-coverage
python3 rubric/score.py proposals/physical/change.json --overlay proposals/physical/placement.json --require-coverage
for check in proposals/physical/check_*.py; do python3 "$check" || exit 1; done
for check in proposals/directed/check_*.mjs; do node "$check" || exit 1; done
for check in proposals/parallel/check_*.py; do python3 "$check" || exit 1; done
python3 rubric/score.py proposals/physical/physical.json --overlay proposals/parallel/change.json --require-coverage
for check in proposals/finish/check_*.py; do python3 "$check" || exit 1; done
python3 rubric/score.py proposals/physical/physical.json --overlay proposals/finish/change.json --require-coverage
python3 proposals/direct-support/ledger.py
python3 rubric/score.py proposals/direct-support/change.json --require-coverage
python3 rubric/score.py proposals/direct-support/change.json --overlay proposals/direct-support/strict.json
for check in proposals/direct-support/check_*.py; do python3 "$check" || exit 1; done
for check in proposals/single-trial/check_*.py; do python3 -B "$check" || exit 1; done
for check in proposals/elementary/check_*.py; do python3 -B "$check" || exit 1; done
node proposals/copies/check.mjs
python3 -B proposals/unify/check.py
python3 -B proposals/unify/compare.py
python3 -B proposals/credits/check.py
python3 -B proposals/credits/compare.py
python3 -m unittest discover -s tests -v
python3 checks/check_simplifications.py
```

See the [current test scope](proposals/direct-support/README.md#review-and-reproduction), [physical parent](proposals/physical/README.md#reproduction-and-outstanding-review) and [v1 comparison](proposals/compiler/rubrics.md) before interpreting the numbers. The final two commands cover the original experimental revision.

## Source and provenance

The [upstream paper and Lean projects](https://github.com/YQL-Skorpion/cubic-EF-cake-cutting-slop/tree/7e35f195a8dedc1ef86242293a5941fb7af4c7f9) are by the contributors credited in the manuscript. This research copy uses commit `7e35f195a8dedc1ef86242293a5941fb7af4c7f9`. The experimental upper bound is an independent revision. Upstream formalizations do not verify this revision.

- [Editable manuscript](manuscript/main.tex) with the bibliography and all sections. From `manuscript/`, run `pdflatex main.tex`, `bibtex main` and `pdflatex main.tex` twice more with a full TeX installation. Use a separate working copy for experiments to preserve the R1 references.
- [Original revision patch](archive/simpler-cubic.patch) applies to the upstream commit. It uses the upstream directory names `latex/` and `research/`, corresponding here to `manuscript/` and `checks/`. The source consistency test checks all 13 patch entries.
- [Guide source](manuscript/guide.tex) and [earlier cutoff exploration](archive/alternative.md) are retained for context.

## Continuing this work

Give each new proposal its own folder under `proposals/`. Record its exact claim, replacement arguments, unresolved cases and a change file against a named baseline. Save counterexamples and the programs that reproduce checks. Keep the proof, the working score and any alternate counting conventions distinguishable. Update this page when the state of the project changes so the next session can resume from Git alone.
