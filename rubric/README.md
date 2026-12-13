# Simplicity rubric R1

[Browse the inventory](INDEX.md) · [Machine-readable rows](inventory.csv) · [Scorer](score.py) · [First comparison](../proposals/pass30/README.md) · [Entanglement rubric E1](entanglement/README.md)

**Question.** What would a reader have to reconstruct to execute the algorithm, prove the guarantee and explain the worst-case cost? Count independent obligations. Manuscript length, lemma count, code size and how often a case occurs have no direct weight.

The [review of `20261213.zip`](20261213.md) compares two further protocols using R1 and E1. Its provisional scores are separate from the project ledger.

## Where the baseline comes from

R1 is a **reconstruction**. The earlier v1 program and its full case list were unavailable during reconstruction. The [originals have since been recovered](../archive/v1/README.md). The earlier total and five separate counts were known in advance and used to calibrate how finely to divide obligations. Reproducing those numbers is a compatibility check. It gives no independent evidence that this is the unique or best way to count.

The [experimental manuscript](../manuscript/simpler-cubic.pdf) supplies the mathematical reference for R1. [baseline.json](baseline.json) pins the CSV and the seven LaTeX files cited in the inventory. The previous inventory fingerprint began with `582df3624e4e`. The R1 fingerprint is different. Its 366 named uses were reconstructed at a finer granularity than the 330 uses reported for v1. A use labels a consumer or situation. Splitting a use earns no point.

| Origin of baseline ID | Count | What is known |
|---|---:|---|
| proposal | 57 | The saved report names 53 proposed retirements and four partly changed items. |
| excerpt | 152 | The identifier appears in surviving excerpts from the earlier inventory or comparison. |
| inferred | 19 | A missing identifier was supplied from the manuscript. Review these first when reconciling with v1. |

All descriptions, source pointers and case boundaries are reconstructed. Provenance applies to **names** only. The 18 proposed additions have names preserved in the historical change list. The source ranges are starting points for review, not a claim that every occurrence is indexed.

## What one point buys

| Axis | R1 | Unit | Independence test |
|---|---:|---|---|
| A · Protocol rules | 71 | One construction, query policy or computational method | Would an implementer have to learn another method to perform it? |
| B · Branches | 42 | Each extra outcome with a distinct downstream action | Would a different answer change the next commitment? A genuine choice of k actions counts k−1. |
| R · Recursive roles | 5 | One distinct contract for solving and consuming a subproblem | Could both calls use precisely the same induction promise and interpretation of their outputs? |
| I · Handoffs | 29 | A separately breakable promise between stages | Could this promise fail while the other promises still hold? |
| P · Proof arguments | 81 | One nontrivial inference with a distinct method or failure mode | Could the other derivations stand if this inference failed? Include termination, precision and accounting. |

The five recursive roles are solving true daughter populations, running a speculative modeled trial, compiling a prescribed follow-on split, solving a corrected market reserve and solving independent market leftovers. Two successive trials can change the query proof without changing the number of roles.

### Counting rules

1. **Track a use until its last case disappears.** Group the consumers of a shared operation under one ID. If the same derivation works without a new idea at several depths, count it once. When it survives at a single depth, keep the full point.
2. **Test the proposed replacement.** If a general rule still dispatches internally on the old distinction, retain the branch. If it uniformly enumerates candidates using the same criterion, the dispatch can disappear while several existence proofs remain.
3. **Charge both sides.** Include new algorithms, choices, recursive contracts, invariants and proofs even when they are implicit. A new algorithm does not automatically imply a new proof, and a retained algorithm can need a new proof.
4. **Do not score presentation.** A shorter exposition, moving a lemma into an appendix or changing recursion into an equivalent loop scores zero. A helper with the same prerequisites and duties inherits the old ID. A separately necessary imported theorem is still an obligation.
5. **Check all inputs.** Include null rows, tied marks and plateaus, small populations, genuine and enclosed calls, failed and abandoned trials, inherited obligations and exits. Frequency does not matter. Removing a whole case requires an all-input argument that it has become impossible.
6. **Count once across edits.** Combining two improvements may remove the same rule or require an extra compatibility argument. Score the combined change against the same baseline. Avoid adding independently computed net scores.

**Calibration example.** Removing the rank argument on wide exchanges saves zero rank points if the movable-piece proof still uses rank. A new use can also keep a supposedly retired rule alive. Conversely, removing the last use of one helper at three sites saves one point.

## Report results

For each axis, report the number before, retired, introduced, after and saved. Savings equal retirements minus additions. Adding across axes with unit weights is a convenient search objective. The original target was 30 saved. The [next milestone](../README.md#where-the-research-stands) is 60 saved and the [longer-term goal](../proposals/flat/README.md) is at least 100. Treat a gain on one axis and a loss on another as a trade-off. A change is a Pareto improvement if at least one axis improves and none worsens.

Also report the hardest new inference and any computation or constants made worse. The five counts do not measure proof ingenuity or running time. As a sensitivity check, ask whether the result survives plausible extra charges. If an axis deletes d items and adds a positive number b, its gain vanishes when new items cost d/b times as much as the old ones.

For changes to the structure of the protocol or proof, report the experimental [E1 profile](entanglement/README.md) alongside R1. R1 already counts each independently breakable promise. E1 asks which attempts or populations have to share information and which resources the global query proof must track. At the same guarantee, breaking a dependency can count as progress even if all five R1 counts stay fixed. Keep the two assessments separate so the historical R1 scores and targets remain comparable.

## Enter a new proposal

Run these commands from the repository root with Python 3.10 or later. The program has no third-party dependencies.

```sh
python3 rubric/score.py
python3 rubric/score.py --json
python3 rubric/score.py --template > my-change.json
python3 rubric/score.py my-change.json --require-coverage
```

The template is a no-op. Give a proposed change a name and keep its inventory fingerprint. Use [the worked comparison](../proposals/pass30/change.json) as a schema example.

| Field | Content |
|---|---|
| `add` | New ID mapped to a meaning, nonempty list of cases and proof reference. Use the prefix of the axis being charged. |
| `extend` | Existing ID mapped to new cases in which the same obligation is reused. |
| `edits` | Each edit specifies `remove`, a map from an old ID to named original cases, `by`, a list of replacement or surviving IDs, `why`, and `ref`. Cite the argument that covers the removed uses. |
| `claim` | IDs for which the proposal seeks a whole point. Any original or newly added use still present blocks the point. |
| `evidence` | Review citations for the six mathematical checks below. Leave a gap empty by omitting its key. |

The scorer rejects unknown cases, duplicate removals, unreported full deletions, stale fingerprints and reliance on a retired replacement. A partial deletion may remain unclaimed. A premature claim is listed as withheld and receives zero. With `--require-coverage`, exit 1 denotes premature claims. Exit 2 denotes invalid input. Passing this check alone says nothing about the truth of the declared replacement.

An optional `--overlay` restores disputed uses or charges more items without altering the archived proposal. Overlay fields are `name`, `baseline`, `restore` and `add`. Each restored use needs an ID, the exact original case and a reason. The same case cannot be restored twice. Overlays can be combined.

## Before accepting a new baseline

| Citation key | What the review should establish |
|---|---|
| `domain` | Deterministic procedure for all finite nonnegative nonatomic valuations and all legal oracle replies. |
| `allocation` | Complete, disjoint allocation and exact envy-freeness, including every null or completion exit. |
| `queries` | Legal individual Robertson–Webb cuts and evaluations, with worst-case O(n³) cost including discarded work and nested readings. |
| `precision` | A noncircular order of tolerances and stability of all inherited errors, margins and measured gaps. |
| `progress` | Termination and valid progress accounting for every branch, including failures and division. |
| `coverage` | Every old use is replaced or retained. Every new duty is charged. The proposed changes work together. |

The program records citations and never promotes a proposal. For a genuine review, have a second reader try to produce an input or path requiring each disputed item. Record their specific argument in the proposal directory. Resolve disagreements with the larger count or publish both readings. A new baseline needs its own inventory, fingerprint and explicit mapping of changed cases. Keep R1 intact so historical comparisons can be reproduced.

## Reproduction

```sh
python3 -m unittest discover -s tests -v
python3 rubric/build_index.py
```

The tests compare the complete list of named changes, the eight section totals and the five-dimensional result with the archived report. They restore each of the proposed deleted uses individually and check that its item earns no point. The generated [index](INDEX.md) can be rebuilt from the CSV and proposal files.
