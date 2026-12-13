# What the jump checks cover

[Proposal](README.md) · [Exchange proof](exchange.md) · [Query argument](accounting.md)

Run from the repository root with assertions enabled.

```sh
python3 proposals/jumps/check.py
python3 proposals/jumps/check_exchange.py
```

## Schedule and audit

[The schedule checks](check.py) exercise capped jumps, the budget at every possible direct index, a reader seeing both public and private labels and the persistence of old guards.

* 1,935 jump identities include skips to nonadjacent indices. A separate computation maximizes the full attempted cost with a fourth-degree local overhead over all possible next indices in each of two layouts. This tests the geometric estimate on eight lists. The proof works for every fixed overhead exponent.
* 4,653 checks use populations near both ends of a dyadic band and thresholds at equality and one edge to either side. The small-group example satisfies the terminal skip test at every tested scale.
* 7,769 reader incidences survive a random subgraph test with a reduced cutoff constant of one in place of 100. For a small example showing the need to count private neighbors too, take labels with audiences $\{0,1\},\{0,1\},\{0,2\},\{2,3\}$ and classes $\{0,1\},\{2,3\}$. At threshold two the first reader sees just one public label and three large labels in all. This tests the local sample estimate only.
* 7,392 nonincreasing tail and replacement patterns test the guard inequality with exact integers. These include zero last tails and repeated changes of the witness label.

## Exchange

[The matching checks](check_exchange.py) enumerate the 6,785 connected matching-covered graphs on four named reader and label pairs using the existing [enumerator](../two-child/check_placement.py). The first test picks a maximum surviving range on each such base and checks the final oscillation inequality on 306,464 triples with score vectors in $\{0,1,2\}^4$. In 174,576 cases every partner lacks an edge of the complete entrance.

A separate test gives every missing incidence a base cost of three and every other incidence cost zero. On all 61,065 choices of a base, test profile and partner, evaluate both signs with a bounded perturbation. In 109,527 individual orders a near-optimal matching uses an edge absent from the optimal base graph. The two-sided comparison is checked at 57,170 common pivot readers, including 36,570 comparisons with overlapping strict majorities. The test uses the near-optimal matching condition directly. It makes no assertion about which near-optimal graph an actual payment would select.

Four readers cannot satisfy the asymptotic head supply assumptions. These are checks on implications inside the proof. They do not simulate the physical protocol, establish those assumptions at small sizes, or verify the inherited local lemmas.

## Entanglement

The proposal still has the three [trial dependencies](../../rubric/entanglement/README.md#trial) of the marked count. One layout can supply an arm used in the other, a modeled batch returns to an audit, and later siblings can spend a provisional tail. The bound on simultaneous nesting falls, while the cap on consecutive siblings rises from two to $O(\log K)$. The public-degree test uses only the present graph and partition. There is no new handoff to a genuine child. Two division dependencies and, under the [same interpretation](../../rubric/entanglement/certificates.md), two global accounts remain. This gives the same E1 profile $(3,2,2)$.

The proof trades a wide and narrow case split for a single pivot argument and adds distinct work for sizing the batches, choosing heads at a second threshold and auditing a chain of earlier witnesses. The optional skip adds a graph test. The R1 ledger for the earlier protocol cannot simply be carried over. No new R1 number is assigned here.

## Reach test

Run `python3 proposals/jumps/check_reach.py` for the [optional direct route](reach.md). The [enumeration](check_reach.py) uses all 6,785 connected matching-covered four-pair graphs, thresholds two through four and all binary colorings up to reversal. It considers the original and each single-edge deletion as candidate bases on qualifying graphs. There are 1,253,553 cases of the same partition at the first mixed round. Across distinct choices of a mixed label for each entrance, threshold and coloring, 273,108 exclusions obey the halving and slot-weight inequalities, including 1,728 at light labels. Every other entrance edge is allowed back when testing the exclusion.

A 128-reader example with a core of 64, eight groups of eight and threshold 32 goes from 79 readers reached at one label to just four. A 256-reader example with a core of 128 and 32 consecutive blocks of four takes 33 rounds at the same threshold. These reduced sizes exercise propagation without claiming that the asymptotic cutoff applies. The [bounded-diameter corollary](reach.md#a-bounded-diameter-corollary) follows by induction on distance.

The additional count uses the same marked-forest extension, deletion and restriction estimates, with reach sets depending on the round. No independent sum of radii along the execution is needed. It adds local reasoning about the partitions and the choice of which color to lose. The unrestricted fallback keeps both speculative dependencies.
