# Marked certificates

[E1 questions](README.md) · [Proposal](../../proposals/certificates/README.md) · [R1 and sensitivity](../../proposals/certificates/accounting.md)

Compare with [graph loads](loads.md) on the same unrestricted domain, with the same conditional exact envy-free guarantee and cubic query target. Only the selection rule and the proof of its global cost change. The R1 count rises to 176.

| ID | Answer | What has to be checked | Source |
|---|---|---|---|
| T1 | yes | The witness chosen on one layout still needs intact hosts on the other. A failed withdrawal still switches layouts. | [Settlement](../../protocol/trial.md#settlement) |
| T2 | yes | The trial still substitutes measures on a working slot and audits the resulting allocation. The permitted depth grows through level $H+1$. | [Scales](../../proposals/loads/README.md#three-edits), [audit](../../protocol/trial.md#stopping-and-auditing) |
| T3 | yes | The second child uses the first child's tail. Its return must protect earlier closures even though the outer cost proof needs only the endpoints. | [Audit](../../protocol/trial.md#stopping-and-auditing), [induction](../../proposals/certificates/README.md#why-the-selected-graph-pays-for-the-trial) |
| T4 | no | A recut uses only the immediately enclosing frozen partition. | [Order](../../proposals/compiler/queries.md#the-one-level-rule) |
| T5 | no | The parent still tests the child's graph difference directly. Neither the potential nor an account of the child's work is returned. | [Schedule](../../proposals/two-child/schedule.md#replacement-instructions) |
| D1 | yes | A discarded scalar split can still change the listed readers and separating statistic of the next attempt. | [Loop](../../protocol/division.md#the-loop) |
| D2 | yes | An accepted offer can still require renewed separation on a smaller real bank with the same population. | [Renewal](../../proposals/compiler/common.md#the-true-supported-target-on-the-common-reserve) |
| D3 | no | A released child starts the ordinary solver. No prescribed operation in that child pays for its parent. | [Cost](../../protocol/division.md#cost) |
| D4 | no | The child computes the next power of two from its own size. The size of the population that began a path is irrelevant to execution. | [Entry](../../proposals/loads/README.md#three-edits) |
| G1 | no | A public comparison qualifies for extra samples by inspecting the immediate enclosing entrance. No union of exposures is bounded. | [Public losses](../../proposals/certificates/README.md#restoring-an-edge-always-adds-choices) |
| G2 | no | A sufficiently large surviving count ensures one forest connects the initial heavy edges. No rank decrease is summed across steps. | [Extension](../../proposals/certificates/README.md#a-retained-forest-connects-the-old-heavy-edges) |
| G3 | yes | Logarithmic loss of marked certificates pays every continuation and the closure surcharge at division. The count must also survive restriction to a smaller population. | [Count](../../proposals/certificates/README.md#what-is-counted), [division](../../proposals/certificates/README.md#through-divisions-without-coverage) |
| G4 | no | Each deletion destroys sample choices. A single-step lower bound translates the bill into G3. There is no separate bound on the total number of distinct pairs consumed, including in uncovered graphs. | [Insertion](../../proposals/certificates/README.md#restoring-an-edge-always-adds-choices), [padding](../../proposals/certificates/README.md#through-divisions-without-coverage) |
| G5 | no | The smaller terminal panel remains in force. A local bound on ordinary deletions suffices, without any sum of ratios of edge counts. | [Sparse cost](../../proposals/loads/README.md#genuine-terminal-cost) |
| G6 | yes | Population loss bounds the additive allowance for each padded division, pays minority costs and makes the successive bands summable. | [Sum](../../proposals/certificates/README.md#cubic-sum) |

**Sensitivity.** The outer proof uses only a count bound and population loss. Charging G4 for any local argument that prices individual losses gives three global accounts. Also charging G2 for any use of a forest to guarantee heavy connectivity gives four. Neither alternative changes the local procedures or the R1 charges. The main new mathematical difficulty is keeping the division surcharge inside the count when several consecutive graphs lack coverage.
