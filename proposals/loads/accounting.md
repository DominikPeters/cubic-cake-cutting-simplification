# What changes in the two rubrics?

The [load proposal](README.md) has the same query target, domain and physical return guarantee as [direct support](../../protocol/README.md). Both are subject to review of the shared physical lemmas. The original R1 chart stays on its historical scale.

## E1

| Version | Trial | Division | Global accounts |
|---|---:|---:|---:|
| [Direct support](../../rubric/entanglement/working.md) | 3 | 3 | 6 |
| [Local scales and graph loads](../../rubric/entanglement/loads.md) | 3 | 2 | 4 |

D4 disappears because two instances with the same current population always use the same scale. G5 disappears because a large panel is unnecessary when few comparisons remain. G1 is the important judgment call. The [one insertion proof](README.md#one-account-for-all-deletions) pays for every edge loss, including at division. A proof of the outer sum no longer needs the union over exposed sets. Count the weighted deletion argument under G4. Even if the rerouting step is treated as a separate G1 account, there are **five** global accounts.

Under the [coarser E1 questions](../../rubric/entanglement/README.md#calibration-and-sensitivity), the comparison is $(2,3,4)$ to $(2,2,4)$. All edge arguments were already grouped. Only the removal of the inherited scale changes the numbers at that resolution.

## R1

| From direct support | Rules | Branches | Roles | Handoffs | Proofs | Total |
|---|---:|---:|---:|---:|---:|---:|
| Before | 50 | 27 | 4 | 24 | 70 | 175 |
| Retired | 0 | 0 | 0 | 0 | 1 | 1 |
| Introduced | 0 | 0 | 0 | 0 | 1 | 1 |
| After | 50 | 27 | 4 | 24 | 70 | 175 |

- Replace the first-exposure argument `P.public` with `P.load`. The latter pays for a new inference about reassigning edges at a heavily loaded reader. The local degree bound for the audience of one launch stays with `P.classes` and `P.launch`. A proof-only maximization adds no query or selection algorithm.
- Keep `P.bulk`, `P.last` and `P.lastPublic`. The logarithmic edge estimate goes away, but terminal certification, the payment for a terminal placement and the public batch at an enclosed terminal all need checking. Keep `P.split` for the two retained successors and `P.all` for the attempted work.
- Keep `A.fixedratio`, `A.entry`, `B.big` and `A.best`. Computing the current scale, capping the panel and replacing two terms of the score change the parameters of existing rules. No extra layout, conditional dispatch, returned field or precision choice appears.
- Keep `P.depart` and `P.phases`. The phase decomposition now happens entirely in the proof. A real child can choose a different level from the one it would have entered under the old protocol.

The [sensitivity overlay](sensitivity.json) charges the panel cap and the sharper terminal cost estimate separately. This gives **177**, a trade-off under the joint criterion. Applying the [six inherited objections](../direct-support/strict.json) gives 181 before those two charges and 183 with them. No further R1 saving is claimed.

## Checks

Run from the repository root. The [ledger script](check_ledger.py) derives the full change from the pinned direct-support ledger and checks both overlays. Its `--json` option emits the candidate in the R1 scorer's input format.

```sh
python3 proposals/loads/check_ledger.py
python3 proposals/loads/check.py
python3 proposals/loads/check_exchange.py
python3 rubric/entanglement/count.py
python3 rubric/entanglement/count.py --coarse
```

[Finite checks](check.py) enumerate all assignments of the nine possible edges to an endpoint, the pool or absence. They bound the optimum on all 512 graphs by integer tenth roots with outward rounding. They test all 19,171 proper subgraph pairs, with nine small cutoff choices to exercise both kinds of public label. Further checks exercise an overloaded reader, the size bands and the cap at synthetic sizes up to $2^{1024}$. The proof of the unrestricted charge is in the [proposal](README.md). These tests do not simulate the physical protocol.

The [signed exchange check](check_exchange.py) tests all 552 ordered positions on the [sparse certificate example](limits.md#certificates-can-be-the-only-large-term) with 24 readers. It checks 27,008 forced incidences across 73 distinct graphs.
