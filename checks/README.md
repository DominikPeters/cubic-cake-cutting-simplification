# Reproducing the comparisons

Run commands from the repository root. Python 3.10+ with assertions enabled is enough for the rubric and Python checks. The full run also uses a POSIX shell and Node.js 18+. No third-party packages are needed for these checks.

```sh
sh checks/run.sh
```

The [runner](run.sh) stops on the first failure. It runs the following groups.

| Group | What it checks |
|---|---|
| [Rubric tests](../tests/test_rubric.py) | Pinned inventory, source consistency, scoring rules and historical comparisons |
| [E1 tests](../tests/test_entanglement.py) | Worksheet completeness, published profiles, coarser groupings and disputed answers |
| [Manuscript checks](check_simplifications.py) | Finite examples for B.2, C.2, C.4 and C.6 of the experimental protocol |
| [R1 comparisons](../rubric/README.md) | Recorded retirements, introduced obligations, review charges and generated ledgers |
| [Graph loads](../proposals/loads/accounting.md#checks) | Exact small-graph bounds, stock caps, population scales and the alternative R1 ledger |
| [Direct trials](../proposals/flat/direct-first.md) | Required edges, size bounds, minimum partitions, signed losses and certificate replacement in small groups |
| [Many simultaneous moves](../proposals/flat/packets.md) | Permutation counts, physical host cuts, mixed-label splits, measured exits and antichains of swaps |
| [Proposal checks](../proposals/README.md) | Local examples, inequalities and counterexamples in each proposal's `check*.py` and `check*.mjs` files |

The recovered [v1 programs](../archive/v1/README.md) use a different inventory and run separately. A successful run leaves the proof of the full protocol and its worst-case query count open.

## Check just the current candidate

```sh
python3 proposals/direct-support/ledger.py
python3 rubric/score.py proposals/direct-support/change.json --require-coverage
python3 rubric/score.py proposals/direct-support/change.json --overlay proposals/direct-support/strict.json
python3 proposals/credits/check.py
python3 proposals/credits/compare.py
```

Expect 53 saved for direct support and 47 with the strict overlay. The final command reports the [market test and payment alternatives](../proposals/credits/README.md#r1-comparisons) separately. See [what the direct-support checks cover](../proposals/direct-support/README.md#review-and-reproduction) before interpreting the results.
