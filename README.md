# Simplifying cubic envy-free cake cutting

Can we divide the entire cake deterministically so that nobody strictly prefers another person's share, using at most $O(n^3)$ individual Robertson–Webb queries in the worst case? This project takes the [experimental protocol](manuscript/simpler-cubic.pdf) as its starting point and asks **how much of the procedure and its proof can we remove?**

Every proposed simplification must handle all finite nonnegative nonatomic valuations and every legal cut reply, including ties and plateaus. Both cuts and evaluations count, even in discarded trials.

## Where the research stands

[![R1 obligations fall from 228 to 194, 191, 188, 184 and 175 across successive proposals. The dashed step to 174 is disputed. The next milestone is 168.](rubric/progress.svg)](proposals/README.md#from-the-manuscript-to-direct-support)

The [consolidated draft](protocol/README.md) follows the working candidate, [direct support and one physical account](proposals/direct-support/README.md). When a trial returns, keep compensation or repayment in place. Compare the available actions on the same remaining cake. This removes several decisions about when to undo a payment and start again.

The [R1 rubric](rubric/README.md) counts 228 obligations in the manuscript. A rule still needed in even one case stays fully charged. The working candidate retires 73 obligations and introduces 20, for **53 saved**. Six disputed charges reduce that to 47.

The experimental [entanglement rubric E1](rubric/entanglement/README.md) asks which parts of the proof have to be understood together. The [graph load proposal](proposals/loads/README.md) bounds the cost of a whole continuing trial from its entrance and exit graphs. Real children also compute their own size scale. This takes E1 from **(3, 3, 6) to (3, 2, 4)** for trial dependencies, division dependencies and global accounts. It preserves the conditional cubic bound and [scores 175 under R1](proposals/loads/accounting.md).

A new [marked certificate count](proposals/certificates/README.md) pays for lost connectivity, individual deletions and signed exchanges, even across divisions. This gives **E1 (3, 2, 2)** under the [global accounting questions](rubric/entanglement/certificates.md), matching the extra-log proof on that last column. The [R1 count rises to 176](proposals/certificates/accounting.md). The simpler global sum comes with more local work and expensive enumeration.

[Larger jumps between trial levels](proposals/jumps/README.md) lower the proposed cubic protocol’s worst-case speculative depth from $O(\log\log n)$ to **$O(\log^* n)$**. The proof uses a [pivot chosen after the base test](proposals/jumps/exchange.md). Batches can have more consecutive calls. A [graph test](proposals/jumps/reach.md#a-bounded-diameter-corollary) removes all nested trials at bounded-diameter entrances, including the earlier [small-group obstruction](proposals/flat/satellite.md). The unrestricted schedule still needs a growing number of levels, so [E1 stays at (3, 2, 2)](proposals/jumps/checks.md#entanglement).

[One market feasibility test](proposals/credits/market.md) could raise the saving to **54**. The extra point depends on whether one execution branch has disappeared. The proof still has to cover extreme ratios. The [composition argument](protocol/README.md#why-the-composition-would-be-cubic) is conditional on the local lemmas and still needs independent review.

**60 saved is an intermediate milestone.** The longer-term aim is [100 or more](proposals/flat/README.md), leaving at most 128 obligations. One approach is to replace the nested trials with a single quadratic step.

The [median step](proposals/flat/median.md) gives this guarantee when all comparisons are open. The [dense step](proposals/flat/dense.md) extends it to arbitrary inherited holdings within the entrance bound when each reader and label is missing at most $k/128$ comparisons. In $O(k^2)$ queries it finishes, supplies a division input or permanently closes at least $\lceil k/128\rceil$ comparisons.

[Trying the terminal procedure first](proposals/flat/direct-first.md) avoids speculative recursion on all sufficiently sparse graphs and on many dense ones, including the [example with two exceptional labels](proposals/flat/corner.md). The existing score tells us when to keep the result. The same conditional cubic bound covers even discarded attempts. A [dense core with many small groups](proposals/flat/satellite.md) still needs a new argument, so the whole-protocol scores stay unchanged.

A [permutation argument](proposals/flat/packets.md) gives a new target. With the right pieces, one placement leaves at most a $2/k$ fraction of the certificates or supplies a split. It works on the [example that forces repeated scans](proposals/physical/global.md). However, [one known discrepancy can stay on two labels](proposals/flat/concentration.md) after any bounded number of queries. Redistributing just the hosts with the payment reserve fixed cannot guarantee this progress on all local inputs.

## Reading paths

- **Learn the protocol.** Start with the [three-page guide](manuscript/protocol-guide.pdf), then use the [manuscript map](manuscript/README.md) to find the recursion, physical routines and query bound.
- **Review the candidate.** Follow the [proposal history and alternatives](proposals/README.md), then read the [combined return rule](proposals/direct-support/settlement.md) and [supporting prices](proposals/direct-support/support.md).
- **Check the marked count.** The [forest extension](proposals/certificates/README.md#a-retained-forest-connects-the-old-heavy-edges) handles single-edge shortcuts. The [division proof](proposals/certificates/README.md#through-divisions-without-coverage) handles several consecutive graphs without coverage.
- **Check the graph load proof.** Start with the [three edits](proposals/loads/README.md#three-edits), then check the [edge inequalities](proposals/loads/README.md#one-account-for-all-deletions) and [sparse terminal cost](proposals/loads/README.md#genuine-terminal-cost).
- **Audit a score.** Start with the [175 remaining obligations](protocol/obligations.md) or look up a baseline obligation in the [source index](rubric/INDEX.md) and compare its uses with the [candidate ledger](proposals/direct-support/change.json). The [archive](archive/README.md) explains the earlier inventory.
- **Look for a simpler argument.** The [open questions](proposals/README.md#open-questions) summarize what a replacement must handle. The [three-type example](proposals/elementary/groups.md) is a self-contained starting point for restricted inputs.

## Reproduce the results

From the repository root, use Python 3.10 or later with assertions enabled. These commands check the baseline, score the working candidate, reproduce the E1 comparison and compare the market and payment alternatives.

```sh
python3 -m unittest discover -s tests
python3 rubric/score.py proposals/direct-support/change.json --require-coverage
python3 rubric/entanglement/count.py
python3 proposals/credits/compare.py
```

Run `sh checks/run.sh` for the [full set of local checks](checks/README.md), including the Node.js checks. These programs test accounting and selected mathematical claims. They do not simulate the full recursive protocol.
