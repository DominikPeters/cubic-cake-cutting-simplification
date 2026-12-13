# Local scales and graph loads

[E1 questions](README.md) · [Proposal](../../proposals/loads/README.md) · [R1 and sensitivity](../../proposals/loads/accounting.md)

Compare with [working cubic](working.md) on the same domain, deterministic exact envy-free guarantee and worst-case $O(n^3)$ query target. The changed analysis depends on the same local physical hypotheses. The ordinary R1 count is 175.

| ID | Answer | What has to be checked | Source |
|---|---|---|---|
| T1 | yes | The witness chosen on one layout still needs intact hosts on the other. A failed withdrawal still switches layouts. | [Settlement](../../protocol/trial.md#settlement) |
| T2 | yes | The trial still substitutes measures on a working slot and audits the resulting allocation. The permitted depth grows through level $H+1$. | [Scales](../../proposals/loads/README.md#three-edits), [audit](../../protocol/trial.md#stopping-and-auditing) |
| T3 | yes | The second child uses the first child's tail. Its return must protect earlier closures even though the outer cost proof needs only the endpoints. | [Audit](../../protocol/trial.md#stopping-and-auditing), [induction](../../proposals/loads/README.md#why-the-paid-successor-suffices) |
| T4 | no | A recut uses only the immediately enclosing frozen partition. | [Order](../../proposals/compiler/queries.md#the-one-level-rule) |
| T5 | no | The parent still tests the child's graph difference directly. Neither the potential nor an account of the child's work is returned. | [Schedule](../../proposals/two-child/schedule.md#replacement-instructions) |
| D1 | yes | A discarded scalar split can still change the listed readers and separating statistic of the next attempt. | [Loop](../../protocol/division.md#the-loop) |
| D2 | yes | An accepted offer can still require renewed separation on a smaller real bank with the same population. | [Renewal](../../proposals/compiler/common.md#the-true-supported-target-on-the-common-reserve) |
| D3 | no | A released child starts the ordinary solver. No prescribed operation in that child pays for its parent. | [Cost](../../protocol/division.md#cost) |
| D4 | no | The child computes the next power of two from its own size. The size of the population that began a path is irrelevant to execution. | [Entry](../../proposals/loads/README.md#three-edits) |
| G1 | no | A local public loss satisfies the insertion inequality. No sum over first exposures or bound on their union is used. An immediate parent partition is still needed locally. | [Reassignment proof](../../proposals/loads/README.md#one-account-for-all-deletions) |
| G2 | yes | The heavy rank drops have a separate bound of $2K$ per level and sum with geometric weights. | [Potential](../../proposals/loads/README.md#cost-of-an-entire-trial) |
| G3 | yes | The logarithm of the certificate count still pays for signed exchanges. Its behavior across divisions still uses the injection. | [Progress](../../proposals/loads/README.md#why-the-paid-successor-suffices), [sum](../../proposals/loads/README.md#global-sum) |
| G4 | yes | Deleting an open pair spends its contribution to a single weighted count of remaining pairs. This includes costly physical divisions. A lost pair cannot reappear. | [Insertion](../../proposals/loads/README.md#one-account-for-all-deletions), [division](../../proposals/loads/README.md#global-sum) |
| G5 | no | The panel cap lowers the cost of a sparse genuine terminal to $O(K\sqrt e)$. Absolute losses pay for it through G4. There is no sum of log ratios of edge counts. | [Sparse bound](../../proposals/loads/README.md#genuine-terminal-cost) |
| G6 | yes | Exits from a size band pay the minority cost. Successive bands along a reader's path at least halve. | [Population sum](../../proposals/loads/README.md#global-sum) |

**Possible disagreement.** The edge argument has two local inequalities, for arbitrary and public losses. Both are lower bounds on exactly the same decrease, with a single initial bound and a single telescoping sum. I charge one weighted G4. A reader counting the special reassignment for public losses as a separate G1 argument gets five global accounts. R1 charges the reassignment proof in either reading.
