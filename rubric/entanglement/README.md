# E1 · How much of the proof has to be used together?

**Experimental companion to [R1](../README.md).** R1 asks how many independent duties remain. E1 asks which decisions require information from a different attempt or population, and how many different arguments must pay for progress across the execution. Reducing those dependencies counts as a simplification even when exactly the same R1 obligations survive.

## First comparison

The three columns on the right are counts. Lower is preferable. Each links to a family of questions below. The protocol names link to the evidence for **every** answer.

| Protocol | Query bound | R1 | [Trial](#trial) | [Division](#division) | [Global accounts](#global-accounts) |
|---|---|---:|---:|---:|---:|
| [Original cubic](original.md) | $O(n^3)$ | 228 | 5 | 4 | 6 |
| [Working cubic](working.md) | $O(n^3)$ | 175 | 3 | 3 | 6 |
| [Local scales and graph loads](loads.md) | $O(n^3)$ | 175 | 3 | 2 | 4 |
| [Marked certificates](certificates.md) | $O(n^3)$ | 176 | 3 | 2 | 2 |
| [Extra-log manuscript](extra-log.md) | $O(n^3\log(2n))$ | unscored | 1 | 2 | 2 |

**Can the reader skip the internals of the trial when checking the total cost?** In the [working proof](../../protocol/README.md#why-the-composition-would-be-cubic) the reader has to expand each retained continuation, distinguish it from discarded work, and follow the intermediate graphs at the depths where particular losses are chargeable. The entrance graph, final graph and fact of continuation leave that history unspecified.

The [graph load proposal](../../proposals/loads/README.md) gives a cubic alternative. The cost of a whole continuing trial is bounded by a function of just its entrance and exit graphs at the current size. A reader checking the global sum can forget the speculative history. The [insertion argument](../../proposals/loads/README.md#one-account-for-all-deletions) is new local work. R1 charges it even though E1 improves.

In the extra-log proof, Proposition 9 promises that a quadratic stage which continues destroys at least a tenth of the certificates. Given that statement, the reader can check the entire stage count in Lemma 15 without opening the placement, calibration or payment proofs. The separate division bill uses a decrease in cubed population sizes. Those are its two accounts.

The [marked certificate proposal](../../proposals/certificates/README.md) also uses only two global accounts. One count now pays for every continuation and for closures during division. This is a trade-off. R1 gains one rule and one proof argument and loses one branch. [Alternative readings of G2 and G4](certificates.md) give up to four global accounts.

The cubic trials can nest to a depth that grows with population. The extra-log stage has no such recursion. Yet **all five** can diagnose a discrepancy on one alternative and exploit the other. Even the nonrecursive stage needs two live layouts.

One dependency goes the other way. The extra-log proof can prescribe a child's next division to pay for expensive rounding by the parent. The working cubic draft settles that cost without binding the child's next move.

The extra-log manuscript has no audited R1 inventory here. The informal estimate of 168 has no role in these judgments. The comparison concerns the proof as written, conditional on its arguments being correct.

## How to use the rubric

1. **Fix the guarantee first.** Record the input class, model, guarantee and worst-case bound. A slower protocol can inform the research even when ineligible to replace the cubic candidate. Keep the existing R1 ledger and chart on their original scale.
2. **Use semantic boundaries.** An attempt can be discarded. A physical division releases groups with protected cross comparisons, even if the code immediately subdivides one. The global proof sums costs over stages and populations. These boundaries stay fixed when a helper is renamed, inlined or hidden behind a theorem.
3. **Try to forget the information.** For each yes give a producer, the later decision or estimate that uses it, and a source. What would fail if two otherwise valid outputs were substituted? For each no explain why the closest apparent use is local or absent. Check the worst legal path, including retries and small cases. A single surviving case keeps a yes. Neither the number of calls nor the number of lemmas matters.
4. **Score each question once.** A yes costs one in that column. Record an unresolved call as `?` and report the range from counting it as zero or one. If a new mechanism escapes all the questions, describe it and suspend the comparison until the same additional test has been applied to both sides. No credit for an unexamined dependency.
5. **Compare explicitly.** At a fixed guarantee compare the five R1 counts and the three E1 columns. A decrease in at least one with none larger is progress. Report any newly introduced dependency even when its column shrinks. For uncertain counts compare the high end for the proposal against the low end for the reference. If the test fails, report a trade-off, a tie, a regression or an unresolved comparison as appropriate. There is no exchange rate between a dependency and a rule.

### What this rewards in the cubic search

Suppose a replacement for the trial only needs the entrance and exit graphs to justify its cost. Keep [physical division](../../protocol/division.md#cost) unchanged. It already spends individual closures (G4) and population decrease (G6).

- **Pay continuations from certificates alone.** This would leave **three** accounts (G3, G4, G6). A fixed fractional loss per quadratic stage gives only the extra-log bound by this argument. One sufficient target is a drop of order $\log k$ in the log certificate count per continuation. Within a phase $k>K/2$, so the $O(K\log K)$ stock would pay for $O(K)$ quadratic stages. The [shortcut example](../../proposals/direct-support/potential.md#a-barrier-to-simply-dropping-the-rank-charge) obstructs a direct substitution in the current local exchange proof.
- **Pay continuations from closures alone.** This would leave **two** accounts (G4, G6). The [flat proposal](../../proposals/flat/README.md#a-sufficient-lemma) aims for quadratic cost and at least $ck$ new closures. More generally, a continuation closing $d\ge1$ comparisons could spend up to $O(kd)$ queries, including failures. Each of at most $n^2$ pairs pays at most $O(n)$ once across trials and division together. Quadratic work for each of the $O(n)$ finishes and splits fits the same cubic bound.

The [marked certificate construction](../../proposals/certificates/README.md) takes the first route with a new family of certificates and additionally pays for closures at division. Its proof still relies on the local hypotheses of the working protocol. The second route remains open. Combining the original five progress terms into one expression leaves the global count unchanged.

## Trial

Look at a stage on one population up to the decision to finish, continue or divide. Ask which *other attempted executions* matter. Ordinary arithmetic with a price table, trying candidates independently and choosing a winner by score are free here.

| ID | Count one if the proof needs this dependency |
|---|---|
| T1 | A witness or resource from one provisional allocation must be used with a competing allocation of the same cake. |
| T2 | A call solves the stage again under substituted measures or scores for the same population. Its proposed outcome must be audited in the caller's valuations. Ordinary recursion on independent groups is excluded. |
| T3 | A provisional successor can spend the tail of a previous provisional successor before a common audit. Earlier tentative closures must survive the later changes of matching or holdings. The usual chain for already committed closures is excluded. |
| T4 | One local grant order or recut must respect partitions from multiple pending ancestors simultaneously. An immediate parent's partition alone does not qualify, even if higher ancestors eventually read endpoints. |
| T5 | A child's account of internal work or progress controls how much more speculative work the caller launches. The returned physical state and its graph change alone do not supply this account. |

Report the nesting rule alongside T2. One bounded use and a depth growing with population can have different reading costs even when both score one.

## Division

Start with a proposed physical split. Follow failed implementations, changes of bank and the first operation of a real daughter population. The usual state consisting of physical labels, residual cake, open comparisons, matching, valuations and their ordinary guarantees is free. R1 already counts the individual promises.

| ID | Count one if the proof needs this dependency |
|---|---|
| D1 | A discarded rounding attempt supplies distinctions between readers that constrain a later allocation. Caching answers solely to avoid repeated queries is excluded. |
| D2 | Before releasing groups, committed awards change the bank for **the same population** and another division round must recover or preserve separation in new units. A tentative second pass on a color in the original units is excluded. |
| D3 | A split constrains the next operation of a released child beyond the ordinary entrance conditions. Count a mandatory follow-on split and its associated payment of the parent's bill once together. |
| D4 | An inherited scale from an older real population changes ordinary execution in the child even when its current local problem is fixed. A size used only to upper-bound the analysis is excluded. |

## Global accounts

At the final summation write out which resources pay for the work. Each account needs a bound on total consumption along a path, phase or population tree. A local price bound, a doubling proof inside one invocation, or the final algebra adding already paid bills is free. If a single expression has terms that need different total bounds, expand it.

Count each resource below once. For instance, the working proof uses population sizes both to sum phase costs by halving and to telescope division costs by cubes. These share G6 because both can be checked from the same tree of population sizes. It also needs to know *which* comparisons became public, *how many* distinct ones disappeared and *what fraction* disappeared. G1, G4 and G5 distinguish those arguments. The [sensitivity check](#calibration-and-sensitivity) groups them together.

| ID | Count one for this global resource |
|---|---|
| G1 | Comparisons chargeable only on a restricted exposure history, requiring a separate bound on the union over time. |
| G2 | A declining rank or connectivity measure with its own telescoping bound. Merely testing whether to divide is excluded. |
| G3 | A logarithmic count of surviving combinatorial certificates, including its behavior at divisions. Count different rates of shrinkage once. |
| G4 | Individual deletions paid by uniqueness of reader–label pairs. Include division surcharges. Reuse across several bills counts once. |
| G5 | Multiplicative decay of the number of open comparisons, requiring a logarithmic sum in addition to any absolute loss bound. |
| G6 | Population loss at real splits, by a departure bound or a telescoping population potential. Include charges moved to an immediate child's split. |

## Calibration and sensitivity

The questions were chosen while reading the original, working and extra-log protocols, before the graph load proposal. In particular, every question has a yes in the original cubic proof. That makes E1 useful for tracking what disappears from this family of proofs and a weak basis for rating unrelated architectures. The counts have no calibration against human reading times. R1 still charges the local mathematics. Report the hardest local argument separately.

As a check against counting one idea too many times, merge T2–T5 into one question about enclosing trials, and G1, G4 and G5 into one about spending edges. The profiles become **(2, 4, 4)**, **(2, 3, 4)**, **(2, 2, 4)**, **(2, 2, 2)** and **(1, 2, 2)** in table order. This removes the distinction between the cubic trial schedules and groups all the changes in charging edges together. The graph load proposal still removes one division dependency. The marked count ties the extra-log proof on global accounts under this grouping.

Two other choices could erase the smaller gaps. Separately charging [calibration across discarded trials](extra-log.md) would tie the working trial count under the coarser grouping. Separating the mandated child split from its payment of earlier work adds one division point to both the original and the extra-log proof, bringing the latter level with the working version. The strongest comparison is in global accounting.

For a new review, copy one worksheet, clear the answers, and have another reader code the same questions independently before seeing the totals. Record disputed rows and the alternative reading. A change in scope requires a new version of these questions, applied retrospectively.

## Reproduce the profiles

From the repository root run

```sh
python3 rubric/entanglement/count.py
python3 rubric/entanglement/count.py --coarse
python3 rubric/entanglement/count.py rubric/entanglement/working.md
```

Each worksheet has one row per ID with an answer (`yes`, `no` or `?`), a reason and a source. The [counter](count.py) checks completeness and tallies the judgments. Like the R1 scorer, it cannot validate the reasoning behind them.
