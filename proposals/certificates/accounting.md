# What did the certificate count simplify?

[Proposal and proof](README.md) · [E1 worksheet](../../rubric/entanglement/certificates.md) · [R1 ledger](check_ledger.py)

**A trade-off at the same conditional cubic bound.** A reader checking the outer cost needs just the number of surviving certificates and the population sizes. Defining the certificates and relating them to individual graph changes requires more local work. The working draft and its score stay unchanged.

| Protocol | Rules | Branches | Roles | Handoffs | Proofs | R1 | Trial | Division | Global |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [Working draft](../../protocol/README.md) | 50 | 27 | 4 | 24 | 70 | 175 | 3 | 3 | 6 |
| [Graph loads](../loads/README.md) | 50 | 27 | 4 | 24 | 70 | 175 | 3 | 2 | 4 |
| [Marked certificates](README.md) | 51 | 26 | 4 | 24 | 71 | 176 | 3 | 2 | 2 |

The [extra-log proof](../../rubric/entanglement/extra-log.md) also has two global accounts. Its trial has just one E1 dependency. Our two speculative children, growing depth and audit are still present.

## What happened to the other accounts?

In [the graph load proof](../loads/README.md#cost-of-an-entire-trial) the outer sum needs separate bounds on the total load, the sum of heavy ranks and the size of the certificate family. Combining those terms typographically earns no credit under E1. Here the proof of the total cost uses one estimate on the size of a family of marked objects, one restriction argument and one telescoping logarithm. The same construction works at every scale.

* **G2.** In the [shortcut example](../loads/limits.md#rank-can-be-the-only-large-term), losing a reader's sole heavy edge used to require a separate payment by rank. Now only bad entrance pairs can survive that deletion. They have at most a $1/(2K^2)$ share of the weight, even when the old unmarked certificate count hardly changes. No rank difference is computed or summed.
* **G4.** Restore any one edge. It can be sampled in every old certificate, including those whose forest and matching-covered subgraph do not change. The count itself must increase. No upper bound on the total number of distinct reader–label pairs lost is invoked, even for [physical division](README.md#through-divisions-without-coverage).

The dependence within a certificate matters. The completion edges available depend on the forest. Taking more unmarked edges away from the samples changes the weight of that particular completion. The wide exchange argument counts the same objects that pay for the shortcut and for ordinary losses. One cannot simply replace the sample weight by an overall factor common to all subgraphs in the defining sum.

Count three global accounts if any per-deletion estimate is charged G4. Also charge G2 for using a forest to establish a local connectivity claim and there are four. The [literal questions](../../rubric/entanglement/README.md#global-accounts) ask for uniqueness and a separate telescoping bound respectively. On that reading both are absent. The coarser profiles are $(2,2,4)$ for graph loads and $(2,2,2)$ here.

## R1 changes

Relative to graph loads, remove three baseline uses and replace one proposed proof. Charge five additions.

| Change | Rules | Branches | Roles | Handoffs | Proofs | Total |
|---|---:|---:|---:|---:|---:|---:|
| Removed | 1 | 1 | 0 | 0 | 2 | 4 |
| Added | 2 | 0 | 0 | 0 | 3 | 5 |

* Remove `A.rank`, `B.rank` and `P.rank` at both dense signed exchange and pendant placement. The score contains no rank test or rank contribution. Keep `A.heads` for the stock and `P.flat` for the color argument. Keep `B.terminal` under the same conservative convention as [direct support](../direct-support/potential.md).
* Remove `P.load`. Charge `A.forest` for enumerating marks, `A.sample` for computing outside weights, `P.extend` for the bound on deficient forests, `P.sample` for the insertion inequalities and `P.bridge` for retaining a sparse core across uncovered states.
* Keep `A.cert`, `A.best`, `I.certificate`, `P.certificate` and `P.sharedcount`. Their tasks include counting and choosing, preservation at division, extending the child and bounding multiplicity across nonnarrow heads. Keep the local cost and progress arguments, including terminal placement, and the population sum. No change to the market routine is included.

From the original 228 this retires 77 and adds 25, leaving **176**. With [the two sparse stock objections](../loads/sensitivity.json) it gives 178. With [the six inherited objections](../direct-support/strict.json) the corresponding counts are 182 and 184. If `B.rank` was already obsolete before the change, the incremental cost is two points. Treating sample weights as part of `A.cert` would instead save one point on our count. There is no robust R1 saving over graph loads.

**Cost of the change.** The hardest new step is [keeping the closure surcharge inside the count through uncovered graphs](README.md#through-divisions-without-coverage). Enumerating the possible forests and unmarked edges can take $K^{O(K)}$ arithmetic operations. The sample weights have an explicit product formula. Neither computation requires cuts or evaluations. As with the earlier dense proof, the cutoff can be enormous. At $K=2^{180}$ even the test $4K/[d_H(d_H-2\lfloor d_H/1000\rfloor)]<K^{-1/2}$ fails. The theorem uses a sufficiently large fixed cutoff, with a bounded solver below it. The comparison is asymptotic.

## Checks

Run from the repository root with assertions enabled.

```sh
python3 proposals/certificates/check.py
python3 proposals/certificates/check_ledger.py
python3 rubric/entanglement/count.py rubric/entanglement/certificates.md
```

[The graph checks](check.py) enumerate every connected matching-covered graph on two and three pairs for three reduced threshold choices. They cover 36,307 marked subgraphs before colors, 420 inclusions and 135 pairs of subgraphs with disjoint matching families, counting repeated threshold cases. They test the deficient weight bound, connectivity, insertion inequalities and the terminal half bound using exact integers. Additional examples exercise marking at the unmarked cap and extending four child subgraphs through two uncovered states. There are 103 arithmetic checks of large scales. These tests do not verify the local cake-cutting lemmas. The two scoring scripts check the declared ledger and judgments.
