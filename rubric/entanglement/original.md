# Original cubic

[E1 questions](README.md) · [Experimental manuscript](../../manuscript/README.md) · [R1 inventory](../INDEX.md)

The target is exact, complete, deterministic envy-free division for unrestricted finite nonnegative nonatomic valuations in $O(n^3)$ individual queries. The sources below are the pinned manuscript sections.

| ID | Answer | What has to be checked | Source |
|---|---|---|---|
| T1 | yes | A failed comparison in one trial is diagnosed using pieces that the other layout must leave intact. | [Alternative trials](../../manuscript/sections/app6.tex#L411-L415) |
| T2 | yes | A representative solves on a working slot, then the parent tests the returned claims in the incoming measures. The schedule permits modeled descent through level $H+1$, with $H$ growing with phase size. | [Procedure](../../manuscript/sections/app1.tex#L85-L123), [depth](../../manuscript/sections/app4.tex#L52-L68) |
| T3 | yes | Trial continuations append to a list and spend the preceding tail. The end-of-trial guard must still cover each earlier rival. | [List](../../manuscript/sections/app1.tex#L105-L111), [guards](../../manuscript/sections/app6.tex#L397-L409) |
| T4 | yes | A common refinement of live private partitions determines the order and block count for reading grants. Forgetting a grandparent partition can change that refinement. | [Ordering](../../manuscript/sections/app6.tex#L1086-L1093), [cost](../../manuscript/sections/app4.tex#L102-L117) |
| T5 | yes | A slot accumulates child weight until its quota. Retained lists and local replacements return weight by different rules. | [Quotas and returned weights](../../manuscript/sections/app4.tex#L155-L194) |
| D1 | yes | After a class overrun, earlier tests distinguish the designated readers. Their separating statistic determines the extra colors on restart. | [Tests and restarts](../../manuscript/sections/app5.tex#L668-L712) |
| D2 | yes | The high-rank procedure commits awards before all mixed labels are settled. The next round on the small reserve must preserve the gap and renewed accuracy. | [Repeated awards](../../manuscript/sections/app5.tex#L527-L552), [next reserve](../../manuscript/sections/app5.tex#L568-L604) |
| D3 | yes | A representative restart can prescribe the largest child's split. Its minority pays for the parent's work. | [Prescription](../../manuscript/sections/app5.tex#L746-L767), [billing](../../manuscript/sections/app3.tex#L448-L455) |
| D4 | yes | The large child inherits $K$. Its degree thresholds, pair counts and depth schedule depend on that earlier population size. | [Phase scales](../../manuscript/sections/app1.tex#L14-L28) |
| G1 | yes | Public incidents at a depth need a separate union bound over exposure history. | [Bulk payments](../../manuscript/sections/app4.tex#L196-L204) |
| G2 | yes | The heavy incidence rank pays at most $2K$ times per depth. | [Rank](../../manuscript/sections/app4.tex#L209-L211) |
| G3 | yes | Strong and terminal certificate decreases spend the same logarithmic stock. | [Certificate charges](../../manuscript/sections/app4.tex#L213-L219) |
| G4 | yes | Large batches spend distinct edges. Division also bills newly closed comparisons once. | [Batches](../../manuscript/sections/app4.tex#L205-L207), [division](../../manuscript/sections/app4.tex#L229-L238) |
| G5 | yes | Genuine terminal placement loses a fraction of the remaining edges. The sum uses the logarithm of the edge count. | [Last level](../../manuscript/sections/app4.tex#L220-L227) |
| G6 | yes | Agents leaving a phase pay once. Geometrically decreasing phase sizes bound the sum per agent. | [Population charges](../../manuscript/sections/app4.tex#L229-L245) |

A useful stress test is T5. Dropping the quota proof alone leaves an algorithm that still asks for the weight to decide whether to launch another child. The [fixed schedule](../../proposals/two-child/schedule.md) changes that decision.
