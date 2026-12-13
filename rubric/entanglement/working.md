# Working cubic

[E1 questions](README.md) · [Consolidated draft](../../protocol/README.md) · [R1 inventory](../../protocol/obligations.md)

Use the direct-support candidate without the optional market change. It targets the same theorem as the [original](original.md). This review takes its local lemmas as hypotheses. The R1 count is 175, or 181 under the strict overlay.

| ID | Answer | What has to be checked | Source |
|---|---|---|---|
| T1 | yes | A diagnostic pair comes from one layout. Withdrawal first uses the other. On failure the intact hosts must support repayment on the source. | [Settlement](../../protocol/trial.md#settlement) |
| T2 | yes | A child works with substituted measures on a slot. Its proposal requires a new audit in the caller's units. The schedule allows descent through level $H+1$ with $H$ the ceiling of a double logarithm. | [Contract](../../protocol/README.md#state-and-contract), [depth](../../protocol/README.md#why-the-composition-would-be-cubic) |
| T3 | yes | A second continuation can spend the first tail. The union guard and the proof counting retained payments both require the earlier closures. | [Guard](../../protocol/trial.md#stopping-and-auditing), [retained work](../../proposals/two-child/schedule.md#counting-retained-payments) |
| T4 | no | Each recut uses its immediate parent's frozen partition. Older readers still affect the cost, but no older partition is needed simultaneously to choose that order. | [One-level rule](../../proposals/compiler/queries.md#the-one-level-rule) |
| T5 | no | The stopping rule uses the first child's outcome and graph difference. The binary weight tree exists in the proof only. | [Two-child rule](../../proposals/two-child/schedule.md#replacement-instructions) |
| D1 | yes | A failed scalar split enlarges the listed readers and updates a separating statistic. Both survive discarded attempts on the same bank and shape later offers. | [Loop](../../protocol/division.md#the-loop) |
| D2 | yes | Successful offers change the physical holdings and restart division on a common reserve. The new support must restore the gap. Ballot rounds can also move to a smaller bank. | [Renewal](../../proposals/compiler/common.md#the-true-supported-target-on-the-common-reserve), [ballots](../../protocol/division.md#ballot-exit) |
| D3 | no | A renewal is still inside the division on the same population. The actual children can resume the ordinary solver. No prescribed child split has to pay for the parent. | [Release](../../protocol/README.md#execution), [cost](../../protocol/division.md#cost) |
| D4 | yes | A child larger than half the phase size keeps the old $K$. Its entry level and stopping threshold still use that scale. | [Phase rule](../../protocol/README.md#execution), [levels](../../proposals/two-child/schedule.md#replacement-instructions) |
| G1 | yes | The public-loss term needs the bound on first exposures at each depth. | [Continuation sum](../../protocol/README.md#why-the-composition-would-be-cubic), [exposures](../../manuscript/sections/app2.tex#L290-L310) |
| G2 | yes | The heavy incidence rank drops telescope separately at each depth. | [Rank term](../../protocol/README.md#why-the-composition-would-be-cubic) |
| G3 | yes | The logarithm of the certificate count pays across continuations and survives division by the tree injection. | [Certificate term](../../protocol/README.md#why-the-composition-would-be-cubic) |
| G4 | yes | The absolute edge difference pays for batches. Division also charges each newly closed comparison at most once. | [Edge term and division](../../protocol/README.md#why-the-composition-would-be-cubic) |
| G5 | yes | The logarithm of the ratio of edge counts has a separate bound along the large child path. | [Log edge term](../../protocol/README.md#why-the-composition-would-be-cubic) |
| G6 | yes | The number outside the largest actual child is charged to the decrease of cubed population sizes. Phase costs sum by halving. | [Division and phases](../../protocol/README.md#why-the-composition-would-be-cubic) |

The five continuation terms sit inside one score. To remove G2 one would need to bound all continuations without the rank argument. A [change in the numerical selection rule](../../proposals/direct-support/potential.md) can avoid computing rank and still need it in the proof.
