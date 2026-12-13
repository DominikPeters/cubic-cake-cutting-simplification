# Why a second child after many losses is expensive

**Result.** Keep `B.big` and `P.drift`. Under the graph and progress interfaces alone, removing the first-child stopping test can force $\Omega(K^2\log K)$ individual endpoint readings in **one** genuine attempt if its oldest audit still demands exact public grant values. This obstruction survives pooling and even computing only the aggregate grant by label. It does not prove that a particular valuation profile forces this execution of the complete protocol, or that all alternative cubic accounts need the stop. R1 change zero.

## A legal graph path for the counting argument

Use the [binary schedule](../two-child/schedule.md), allowing a second child regardless of the first child's losses. Set $k=K=4r$ to a large power of two. Write $d=K/1024$, $H=\lceil\log_2\lceil\log_2(2K)\rceil\rceil$, $m=\lceil K/1024^H\rceil$ and $s=2^{H-1}$. Then $sm=o(K)$ and $K/1024^H>4$.

Split the matched row-label pairs evenly into groups A and B. Split each group into $r$ heavy and $r$ light labels. A heavy label has all $2r$ readers of its group. A light label has its own row, the first heavy row in the opposite group and the first $d-3$ heavy rows of its own group. All light degrees are $d-1$. This genuine graph qualifies at level one by its $K^2/4$ heavy edges alone. Both components are selected because $r>100d$. The light labels are public between these two classes.

The first child returns a graph keeping the heavy incidences and three readers per light label, its own and the first heavy row of each group. For $sm$ distinct light labels also keep the second heavy row in their own group. This removes $(K/2)(d-4)-sm=\Theta(K^2)$ incidences, enough for the local score at the graph interface. In the second child's full binary retained subtree there are $s$ terminal leaves. Let each leaf remove the extra reader at $m$ of the designated light labels, using disjoint batches. Each earns the enclosed terminal public batch. Every one of these graphs is connected and matching-covered. Contract the diagonal matching and orient incidences from reader to label. All rows of each group reach every heavy index of that group, the first heavy index reaches every light index, and the two groups communicate in both directions. Thus every incidence is on a directed cycle or on the matching.

At every dense descendant each light label stays below the cutoff and spans the two modeled classes. The heavy labels preserve these classes. Thus no intervening [private pool](../compiler/queries.md) absorbs the light grants. A terminal solution may pool its modeled grants internally. Take the separate final payment pass in the incoming measures as the pass of interest.

## Endpoint lower bound for this interface

Consider the local problem with the above graphs and $s$ disjoint positive-length consecutive payment passes. Each pass has a positive grant per label. Supply their coordinates, their totals in every row and even all values of the two representatives for free. Demand the total over the passes for every original reader of each light label. Other holdings may be supplied separately.

Run a deterministic exact reader on strictly positive constant densities. Ignore the representatives and the final label of each pass. For every remaining light label and original reader, the right endpoint of its grant must occur as a query endpoint in that row. Otherwise take two tiny intervals immediately to the left and right of that point avoiding all queried endpoints, within the two adjacent grants. Transfer a small amount of density between them in that row. The new density stays positive, every individual query answer in the execution is still legal and each pass total is unchanged. The requested aggregate for this label has changed. Distinct labels and passes give distinct endpoints. This forces at least

$$
 \tfrac12 s(K/2-1)(d-3)=\Omega(K^2\log K)
$$

individual queries, counting endpoints already read during a pass against its total cost. With the light labels consecutive, one may even disclose to each label’s surviving readers its own individual grants. At a light-light boundary exclude from the perturbation the at most eight readers getting one or both adjacent grants for free, reducing the factor $d-3$ to $d-11$.

This refutes a per-attempt bound from the graph summaries and exact readout alone. A stronger proof could exploit restrictions on attainable grant layouts or charge costly failed trials differently.

## How far a cheaper bound goes

For an unpooled rival retired in child one let $T$ be the intermediate tail and $E$ the final one. Charge that rival **all** of $T\setminus E$ for child two. In both valuations this is a valid upper bound. In modeled units let $t$ be the child tolerance. Against the new matched label, using the old winner as a surviving comparison, the lower bound with this substitution is still

$$
 (2-t)T-(T-E)-tE=(1-t)(T+E)\ge(2-2t)E .
$$

The adjusted comparison thus has the [usual two-child proof](../two-child/settlement.md#two-successive-children). The extra adverse term is a known piece, and overlap cancels in signed-list alignment. This applies only while later grants to this rival stay in that tail. A private recut uses its actual new quota.

The trouble comes when the [payment search](../physical/stock.md) changes the matching on the original graph. For example take the three rows of an old table to be $(0,-2,-20)$, $(0,0,-20)$ and $(-20,-20,0)$. The second child's added values in the first row are $(0,y,2-y)$ with $0\le y\le2$. The old diagonal always has zero shortfall in that row. If a payment alternative then adds one to the second label there, the optimum is uniquely diagonal at $y=0$ and uniquely exchanges the first two rows at $y=2$. All units can be scaled down. Thus an optimistic bound for a rival can overstate a new winner. This is a local table example. A route around it would require, for example, a payment that preserves the old matching or a robust support theorem for interval data.

[check_account.py](check_account.py) checks a scaled graph with selection ratio 100, the actual large-scale size inequalities and the two optima.
