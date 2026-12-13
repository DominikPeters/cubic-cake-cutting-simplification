# Extra-log manuscript

[E1 questions](README.md) · [Working cubic comparison](working.md)

*Exact envy-free cake cutting in $O(n^3\log n)$ queries*, 21 pages. Theorem 1 gives the same deterministic, complete, exact envy-free guarantee for all finite nonnegative nonatomic valuations and legal Robertson–Webb replies, with a worst-case bound of $O(n^3\log(2n))$ individual queries. This is a comparison of proof structure. The extra factor rules out adopting the protocol as a cubic candidate.

Page numbers refer to the supplied manuscript, SHA-256 `9a3d64242cb8ac340d6190b4bc21dde230bd02b85da7501fc2ed7a6c15c1122d`. The manuscript itself is outside this repository.

| ID | Answer | What has to be checked | Source |
|---|---|---|---|
| T1 | yes | The withdrawal determines a witness pair in one trial. The other trial supplies the payment and matching and must still have the first trial's private pieces intact. One cannot discard either trial in advance. | Proposition 11, pp. 10–12, especially (W3) |
| T2 | no | Neither the preliminary nor the final pair of trials invokes another ordinary stage in modeled valuations. The numerical placement is a local computation. Modeled recursion depth is zero. | Proposition 9, pp. 7–15 |
| T3 | no | Temporary parking is undone before the actual trials on this path. A second tentative continuation never spends the first one's tail while keeping its closures for a later audit. | Sections 3.2 and 3.5–3.6, pp. 8–9, 13–15 |
| T4 | no | Chart endpoints carry recorded values. Private marks require only local readings until selected. No order has to refine partitions belonging to several waiting callers. | Section 1, pp. 1–2 and stage cost, p. 15 |
| T5 | no | A fixed fraction of certificates pays for a successful continuation. No child reports a weight that determines whether to run another trial. | Proposition 9, p. 7 and Lemma 15, p. 20 |
| D1 | yes | When too many classes appear, recorded tests separate pairs within the largest group. Those tests determine a statistic and designated buyers on the next attempt. | Lemmas 13–14 and Section 4.2, pp. 16–18 |
| D2 | no | The second rounding pass works on a color in the original units. Either overrun discards the proposed pieces and restarts on the original bank. There is no committed award followed by renewed division on the same population. | Section 4.2, pp. 17–19 |
| D3 | yes | After a successful retry the largest child must immediately separate two specified sets. Its minority has size at least a constant times the number of classes, so its decrease pays for the parent's expensive attempt. | Section 4.3, pp. 19–20 |
| D4 | no | Precision for that prescribed split is translated into the child's units. The next ordinary stage uses the current size. No older phase size determines its execution. | Section 1, pp. 2–3 and Section 4.3, p. 19 |
| G1 | no | Individual readings are paid within the quadratic stage bound. The total needs no first-exposure count across stages. | Proposition 9, p. 15 and Theorem 1, p. 21 |
| G2 | no | Connectivity determines when to divide. The sum of stage costs never uses a separate count of rank drops. | Section 1, p. 4 and Lemma 15, p. 20 |
| G3 | yes | A continuation destroys at least one tenth of the certificates. An injection bounds the product of descendant counts by the parent's count, including across prescribed splits. Their logarithms pay for all ordinary continuations. | Proposition 9, p. 7 and Lemma 15, p. 20 |
| G4 | no | Finite edge deletion proves termination. No query surcharge is paid by counting distinct deleted pairs. A deletion forcing division costs at most one extra stage at that node. | Proof of Theorem 1, pp. 20–21 |
| G5 | no | The only logarithmic progress sum counts certificates. There is no further sum of log ratios for the number of open edges. | Lemma 15, p. 20 |
| G6 | yes | At a split with $s$ buyers outside the largest positive group, $k^3-\sum_j k_j^3\ge k^2s$. A decrease pays at most twice, for the node itself and its parent. The population tree also bounds the number of dividing and finishing stages. | Lemma 12, Section 4.3, pp. 19–20 and Theorem 1, p. 21 |

**What remains difficult locally.** Lemma 6 places many pairs and Lemma 8 exchanges one. The step I would ask a reader to reconstruct is how Proposition 11 obtains the hypotheses of Lemma 8 *after* the witness has been chosen and the bank enlarged. Lemma 15 can be checked without reconstructing any of that step.

**A close call.** In Section 3.5 the temporary bank includes both sets of calibration prefixes. On the path through (W4), the parking allocations disappear, but the bounds they establish still control the two actual templates. T1 counts the interaction of alternative allocations once. Scoring this transfer of scale separately would raise the trial count to two. That would tie the working cubic draft under the coarser grouping of recursive dependencies.
