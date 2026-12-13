# Direct exact completion with groups of similar readers

**Main result.** In the [previous grid method](../parallel/exact.md#exact-allocation-from-separated-directions-on-a-measured-grid), even two identical nonzero directions could make the whole-cell assignment impossible. We can now finish directly with **arbitrarily many groups of repeated directions** under the bounds in [groups.md](groups.md). We also have a [test on the actual cake](certificate.md) that allows arbitrary preferences inside the cells and prices the cost of handling the resulting groups.

There is a genuine change to what the protocol does on these inputs. It exhausts the cake in one allocation. No recursive split, refund, repeated ballot or approximate market is used there. The proof does not yet cover every entrance to the existing compiler. Keep [physical settlement](../physical/README.md) at **44 saved of 228**.

## The procedure to remember

Think of several readers who agree on the ranking of grid cells but have different strengths of preference. A favorite matching on a fixed grid can be impossible because two readers need an exact tie. It is enough to give their **group** a set of cells that looks good to both.

1. A cutter makes $kq$ equal-value cells. Read them publicly. Assign whole cells to groups, giving every group a good **average** score in its direction.
2. Inside each group sort the cells by that group's score and distribute one per buyer from successive blocks. This keeps the spread in that score below one cell range. Choose the permutations to keep every other group's comparison safe.
3. Trim within groups. For a pair use cut and choose. For a triple [at most eight marks](triples.md) suffice. For a group on a common ray [trim in order of preference strength](ray.md). Give the cutter, or a group agreeing with the cutter, all the trimmings.

Only the cutter's group receives something that could make another group envious. This is what makes a single estimate of all the trimmings useful.

### What the theorem needs

For each reader subtract the uniform value from each cell and divide the vector by its root mean square. An active reader has a nonzero vector. A ray group can have many different strengths, and all its normalized vectors point the same way. The ordered rule needs alignment on the later prefixes as well. Pairs and triples need no such condition inside the cells. Success is always checked on the actual final awards.

With bounded entries of the normalized vectors, a fixed angular gap between centers, comparable positive strengths, and bounded relative values of the trimmings and gifts, [the combined bound](groups.md) on exact rays is
$$
 O\left(k^2\left(\min\{d+1,\log(2k)\}+\frac Rm\right)\right)
 \le O(k^3).
$$
Here $d$ is the rank of the centers, $R$ counts active buyers in nonsingleton groups, and $m\ge1$ is the size of the cutter's group. The same order holds for sufficiently close pairs and triples. The common size of the deviations can be arbitrarily small. In particular one cutter and a large aligned group fit the cubic bound. At bounded rank and bounded $R/m$ the cost is quadratic. The hypotheses are on the measured grid, with the stated extra assumptions for subsequent trims. Finite computation between queries can be very large.

### A check without a density promise

[The early certificate](certificate.md) selects one recipient for the trimmings. In each unresolved group ask where each possible owner could trim a given award and still get at least her worst original value within the group. Bound the union of all possible trimmings by recorded prefixes. A slight strict excess in the mark is important on plateaus. Check that the designated recipient can take this whole union without being envied. This test costs $O(k^2)$ beyond the provisional awards.

For arbitrary groups that pass the test, a local certified trimming call gives the required minimum because it leaves at least one award whole. This variant invokes [Aziz, Lemma 7](https://cgi.cse.unsw.edu.au/~haziz/EFcake.pdf#page=13) and adds $O(\sum_G |G|^5\log(2|G|))$ individual queries for the groups using it. It fits the cubic budget, for example, if their sizes are at most order $\sqrt k/\log^{1/4}(2k)$. One difficult group alone can be as large as order $(k^3/\log(2k))^{1/5}$. These restrictions concern the more expensive local procedure. Large exact rays still have the elementary ordered solution.

## What happened to the isolated reader idea?

The first proposal was to give the isolated reader her grid award immediately and solve the remainder among the others. [A counterexample with bounded positive densities](caps.md) shows why the award needs to stay adjustable.

Fix the population and an initial grid. There is one cutter, one isolated reader with a deviation of size $\epsilon>0$ and a group with identical preferences. Even if the isolated reader has a strict advantage on her award, capping her final share at $1/k$ **in the original cutter's measure** costs $\Theta(\log(1/\epsilon))$ in the worst case on this family. This holds for freely chosen subdivisions too. Allow both the cutter and the isolated reader slightly larger awards that the remaining group likes less. The same family then has an $O(k^2)$ exact solution.

There are several ways around different parts of the problem.

| Route | What works | What remains |
|---|---|---|
| [Common payment piece](sliver.md) | If the cluster agrees on the payment piece, an outsider can value it arbitrarily. Give her the largest share in cluster units and let her exchange with any rival she envies. At most $k-1$ exchanges suffice. | Need the price and agreement conditions. Two outsiders with prescribed equal shares can force arbitrarily high precision. |
| [Two small pieces](swap.md) | Exchange two pieces with different relative prices. Set the second group's target **after** measuring what the first received. Both groups can be large and their initial rankings can differ. | The relative price difference must cover the provisional deficits. The pieces need compatible readings. |
| [Two repeated valuation types](free.md) | If the smaller group has $r$ buyers, $r-1$ adaptive cuts beyond arbitrary fixed menus of cumulative ranks can be necessary. A measured class attains that count. A second construction handles tiny, dispersed differences. | The lower bound concerns where cuts can be made. It is no supercubic lower bound for exact division. |
| [Whole cells and lists](cost.md) | Some coincident directions admit exact completion without trimming. Make the cluster indifferent within each of several lists, then give everyone one unit per list. | A general grid need not admit the required lists. The weaker crossing result alone cannot justify a release. |

## Decisions for the next pass

The obstacle in [caps.md](caps.md) concerns an award constraint. The obstacle in [free.md](free.md) concerns the available endpoints. Together they suggest a more useful search target than finding a better fixed grid.

**Next test.** Take two repeated valuation types, each with at least two members. Force a very small discrepancy concentrated on a few measured cells. This defeats the spread estimate for ordered trimming. Look for a rule that either locates the two exchange pieces in [swap.md](swap.md), or uses the absence of such a price difference to settle the remaining ties exactly. Mere near-equality of prices does not imply an exact tie. A successful proof must allow unequal original cutter shares and adaptive marks. No uniform solution by these elementary methods is established yet.

Under the [last-use rule](../../rubric/README.md), even one unhandled case retains the fallback. The [accounting overlay](change.json) adopts no additions or retirements. The high-resolution tests can be tried once at the root with the parent fallback. A general recursive schedule needs [a charge to actual progress](cost.md#3-what-may-be-charged-recursively) for every failed trial. The terminal success cost and a cost that can be repeated at every population are different claims.

## Checks

Run from the repository root with assertions enabled.

~~~sh
for check in proposals/finish/check_*.py; do python3 "$check" || exit 1; done
python3 rubric/score.py proposals/physical/physical.json --overlay proposals/finish/change.json --require-coverage
~~~

The eight programs cover the numerical bounds, finite assignments, actual trims on piecewise-constant profiles, exchanges, adaptive adversary inequalities and query accounting. [check_groups.py](check_groups.py) includes 240,640 cells across ten exact fixtures. [check_certificate.py](check_certificate.py) includes 26,683 three-reader cases and 100 complete seven-reader divisions with hidden variation inside the cells. They are finite checks. They do not implement the external certified trimming theorem or verify every oracle transcript of the complete protocol.
