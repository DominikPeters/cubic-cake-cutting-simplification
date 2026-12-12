# How many new cuts are needed after combining everyone's grids?

Changing the cutter and merging all quantile grids does not in general solve the [whole-cell problem](../parallel/exact.md#exact-allocation-from-separated-directions-on-a-measured-grid). There is an exact threshold for the number of *other* cuts on one class. The successful construction uses just two grids, a sort, and cuts by a single reader.

Let $k=m+r$, $m\ge r\ge2$. There are $m$ readers with normalized measure $A$ and $r$ with normalized measure $B$. Start with empty holdings and no restrictions on reassignment. Count a rank mark on a row as preset if its target cumulative value on the original interval belongs to a fixed countable menu, for example all rational numbers. One may use the entire population as cutters, interleave all operations, choose the next preset rank using the complete history, read all marks publicly, and search **all** partitions into unions of the final cells. An ordinary cut at a rank outside these menus will be called an additional cut. Evaluation queries and probes at arbitrary given coordinates are also allowed. All charges for the total individual-query budget still count preset marks and readings.

* On some inputs at least $r-1$ additional cuts are necessary. This holds with positive densities arbitrarily close to uniform, even with arbitrarily many preset marks and readings. Any fixed menu includes at most countably many constants and can be enlarged to include all rational numbers.
* When a measured discrepancy condition below holds, **at most $r-1$** additional cuts suffice. Indeed it suffices to measure two $kq$-cell grids, rearrange the pieces, and ask the second reader to cut her part into $r$ equal shares. The total is $O(k^2q)$ individual queries including publication, at most cubic for $q=O(k)$. The lower bound holds inside this class as well.
* A [second construction](#a-scale-free-alternative-when-more-cuts-are-allowed) tolerates arbitrarily small discrepancies under a measured concentration bound. It uses at most $k-2$ additional cuts for two types and extends to an indifferent group and many distinct readers on a ray.
* The correctness test needs no prior promise that the readers fall into two groups. Use any two representatives and candidate group sizes, then find a perfect matching of actual favorites if one exists. Every success is an exact, complete allocation. The proof of guaranteed success on two types only needs their agreement on the pieces actually used.

An additional cut here is an ordinary scalar Robertson–Webb cut. A mark at a specified distance in value from a previously measured arbitrary endpoint can be additional, since its **absolute** rank can depend on the measured value there. The distinction isolates what is missing from an overlay of grids. The lower bound is about this resource and does not give a supercubic query lower bound.

## The positive construction

Ask $A$ to cut $N=kq$ consecutive cells of equal $A$ value, and read their $B$ values $b_i$. Define the total positive difference and a cell count by
$$
 D=\sum_{i=1}^N(b_i-1/N)_+,\qquad t=rq-2m .
$$
Use the following sufficient conditions.
$$
                  t\ge rq/2,\qquad Dt\ge4m.                 \tag{1}
$$
The conditions are tested on answers to the first grid. No lower bound on density, geometric regularity, or agreement between two refinements is needed. When $D=0$ the first grid itself works by giving $q$ cells to each buyer. In all other cases the procedure can try the construction whenever $t>0$ and check its result even if (1) fails.

### Leave the larger cells to the second group

Take the $t$ largest cells by $B$ for a reserve $R$, resolving ties deterministically. Write $a=A(R)=t/N$ and $b=B(R)$. There are $m(q+2)$ cells left. In decreasing order of $B$ value give them cyclically to the $m$ readers of type $A$. Each gets the same $A$-value
$$
                           p=(q+2)/N .
$$

The sum of the $t$ largest differences $b_i-1/N$ is at least $Dt/N$. Indeed if there are at least $t$ positive differences, averaging over the positive ones proves this. Otherwise the omitted $N-t$ most negative differences have magnitude in sum at least $D(N-t)/N\ge Dt/N$ since $t\le N/2$. Thus
$$
 b-r/k\ge (Dt-2m)/N\ge 2m/N .
$$
The target $B$ value $y=b/r$ for each member of the second group exceeds the average $B$ value among first-group awards by at least
$$
 y-\frac{1-b}{m}=\frac{k}{mr}(b-r/k)\ge \frac{2k}{rN}
                  =\frac2{rq}\ge\frac1t .
$$
Every cell outside $R$ has $B$ value at most $1/t$. The difference between the highest and lowest cyclic bundle values is at most the value of the first cell outside $R$. To see this, compare the first and last position in each consecutive batch of $m$ cells. The last in each batch is worth at least the first of the next, so the sum of the gaps telescopes. In particular every $A$ award is worth at most $y$ to $B$.

### Split the reserve in one reordered pass

Take a second grid on the **whole** original interval, this time $N$ cells of equal $B$ value. Overlay the grids and work only with the resulting atoms in $R$. Each atom $J$ has both measures at most $1/N$. Put
$$
                z(J)=A(J)-(a/b)B(J).
$$
The sum of these numbers is zero, and each has magnitude at most $1/N$ since $a\le b$. Build an order by always appending a nonpositive term when the running sum is positive and a nonnegative term when it is negative. At zero take an arbitrary remaining atom. Fix ties in advance. Every sum at an atom boundary now has magnitude at most $1/N$. Every prefix, even one ending *inside* an atom, has discrepancy at most $2/N$ in absolute value by nonnegativity of both measures.

Using this order, $B$ cuts at cumulative reserve values $y,2y,\ldots,(r-1)y$. The [ordered-piece convention](../../manuscript/sections/app5.tex#L8-L20) gives at most one additional cut for each target and allows every legal mark on a plateau. Give one consecutive part to each $B$ reader. Each such part has $B$ value $y$. Its $A$ value is bounded by
$$
 (a/b)y+4/N=a/r+4/N\le p,
 \qquad p-a/r=\frac{2k}{rN}\ge4/N.
$$
The two groups thus have no envy within or between them and no cake remains.

The two independent grids can be prepared before any assignment. All representatives are actual readers. Public measurements of the $O(N+r)$ endpoints in all rows and all cuts cost $O(k^2q)$. For example when $r$ is a fixed positive fraction of $k$ and $D$ is bounded below by a positive constant on this grid, a sufficiently large constant $q$ gives quadratic cost. For every $r\ge2$ a sufficiently large $q=O(k)$ accommodates constant $D$.

### A total procedure on two types with a discrepancy-dependent cost

If $D>0$ on the first grid, doubling $q$ repeatedly with nested equal-$A$ grids can only increase $D$, by the triangle inequality. Preserve the existing endpoints on refinement. Thus the two-type problem always terminates by (1), including the case $D=0$ at the start. The cumulative individual bill beginning at $q=1$ is $O(k^2(1+m/(r D)))$ when $D$ is the initial positive value. No uniform cubic conclusion follows from this bound for tiny $D$. One can impose a fixed cubic budget, for example trying all powers of two up to $k$ and checking each result, at the cost of a possible unresolved exit.

## A scale-free alternative when more cuts are allowed

One can drop the discrepancy-size condition on a large class by allowing cuts in **both** groups. This construction also handles many distinct readers on a ray. Here $m,r$ may have either order. Use $m$ readers with common measure $A$ and $r$ readers with measures
$$
 V_i=(1-u_i)A+u_i B,\qquad 0<g\le u_1\le\cdots\le u_r=1 .
$$
As in the [ordered trimming proof](ray.md), agreement on the pieces used suffices. Take one grid of $N=kq$ cells of equal $A$ value. Use $D$ as before and set $R_0=\max_i b_i-\min_i b_i$. If $D=0$ give each reader $q$ whole cells. Otherwise set $L=NR_0/D$. This measures concentration and is unchanged when all differences from the cutter shrink by a common factor.

* Give the $mq$ lowest-$B$ cells to the $A$ readers by cyclic distribution in sorted order. The $rq$ highest cells supply $r$ provisional bundles distributed cyclically in the same way. Every initial bundle has $A$ value $1/k$.
* Use [ordered trimming](ray.md#an-ordered-trimming-lemma) on the $r$ provisional bundles only. Divide the union of all trims **equally by $A$** among the $m$ others. Empty or zero-$A$ trimmings may go to a single $A$ holder.

This gives an exact completion if
$$
 \frac{D}{\max(m,r)}
 \ \ge\ (r+1)R_0 + \frac{1-g}{g}A(Y),                 \tag{2}
$$
where $Y$ denotes all the trims. To prove it, write $x,y$ for the average $B$ values of the initial bundles in the first and second groups. Averaging the top $rq$ differences as before gives total surplus at least $D\min(m,r)/k$, so $y-x\ge D/\max(m,r)$. Both groups have initial $B$ spread at most $R_0$. The $A$ holders remain tied in their own measure and see no trimmed bundle worth more than $1/k$.

The ordered lemma supplies all internal comparisons for the other group. Each such holder $i$ gets at least $(1-u_i)/k+u_i(y-R_0)$. Moreover, if $z$ is the initial minimum $B$ value on those bundles, the lemma's minimum-value guarantee shows that a bundle initially worth $w$ in $B$ loses at most $u_i(w-z)$ in its final holder's measure. Thus it loses at most $w-z$ in $B$. Summing gives $B(Y)\le(r-1)R_0$. Even if **all** the trims went to one first-group label, reader $i$ would see that award worth at most
$$
 (1-u_i)/k+u_i(x+R_0)+(1-u_i)A(Y)+u_i(r-1)R_0 .
$$
Condition (2) is sufficient.

For two repeated types $g=1$, just trim every second-group bundle to the minimum $B$ value. At most $r-1$ such cuts and $m-1$ cuts to divide $Y$ suffice. Here
$$
                  q\ge L(r+1)\max(m,r)/k
$$
is enough, independent of the size of $D$. For general positive coefficients suppose $A(Y)\le K(r-1)R_0$, for instance from a common bound $A\le K V_i$ on all trims by summing the holder losses. Then it suffices that
$$
      q\ge \frac{L\max(m,r)}{k}
         \left[r+1+\frac{1-g}{g}K(r-1)\right] .
$$
For bounded $L,K,1/g$ this uses $O(r)$ cells per buyer whenever the bound holds on the grid actually measured. The additional costs are $O(k r^2+k m)$ including full readings of every ordered trim. With the grid the total is $O(k^2q+kr^2+k m)$, at most cubic for $q=O(k)$. No positive lower bound on the differences between distinct coefficients is used.

The first cutter can be chosen without knowing the type sizes in the two-type case. If the measured grid has more than one distinct row, the other type and both multiplicities are identified under that promise. The scale-free construction tolerates either order of the sizes. Without the promise its outcome still has a complete numerical test.

## A sharp lower bound even with all the grids

First consider just two normalized increasing cumulative functions $A(x),B(x)$. We use the same letters as for measures. Reveal the values of **both** functions for free at every introduced endpoint. Record endpoints in order of first introduction, including coordinates of fresh evaluation arguments, cut arguments and cut replies, and any fresh coordinates used for a finite final allocation. Coincident endpoints are a single record. Every new interior point has one of these two forms.

1. A cut reply prescribing one row's cumulative value at the point. This is the one prescribed coordinate. Such a cut is additional if that rank is outside the preset menu. A relative cut from an unrecorded starting point first introduces that starting point.
2. A coordinate chosen without prescribing either cumulative value. Neither coordinate is prescribed.

The premise of ordinary Robertson–Webb queries allows at most one prescribed coordinate at a fresh point. A step-density cut or a prefix on a reordered piece reduces to one such cut inside a known component. Endpoints $0$ and $1$ have fixed values.

### Answering the queries

Enlarge the menu to a countable field $K$ containing both menus and the rationals. Classifying all cuts with targets in $K$ as preset can only strengthen the lower bound. At every new interior point take each unprescribed coordinate outside the field generated by $K$, all previously recorded coordinates and cumulative values, and any value prescribed now. In particular it satisfies no nontrivial linear equation over that field. For two free values choose successively. The field is countable at every finite stage.

These choices are feasible even if the density should stay close to one. Keep both cumulative functions strictly increasing with all measured secant slopes inside a prescribed open interval around $1$. At a fresh point with prescribed rank interpolate the corresponding cumulative function linearly on the containing gap to locate the answer. If the rank already occurs at an endpoint return it. Interpolating the other function there leaves an open interval of possibilities satisfying all slope requirements. The same is true of both coordinates at a freely chosen interior point. Neighboring secants suffice since all longer ones are averages. Linear interpolation at termination realizes the complete transcript with strictly positive densities. All members of each type see the same measure. Even an infinite sequence of these answers extends to valid cumulative functions, by continuity on the closure and linear interpolation on gaps, since all secants have common positive lower and finite upper bounds. A solver required to terminate on every input cannot avoid the result by querying forever.

To obtain instances passing the first construction's test, choose a small rational $d>0$ with $1\pm4d$ strictly inside the allowed slope interval. Initially give a midpoint mark with $A(1/2)=1/2$ and $B(1/2)$ in $(1/2+d,1/2+2d)$ outside $K$. Regard this as the first new point prescribed by $A$ only. Every even $N$ equal-$A$ grid then satisfies $D>d$ from its first half alone. Choose even $q=O(k)$ large enough for (1). This construction gives hard inputs inside the success class for that grid.

### The last change of type

Suppose a complete envy-free assignment was obtained. Ignore seams separating parts of the same award. Every reader has a positive award by comparison with the average. Each type has identical members, so all $m$ awards of the first type have exactly the same $A$ value, and all $r$ of the other type have exactly the same $B$ value.

There is at least one boundary where the adjacent awards belong to different types. Let $x$ be the **last introduced** such point. Every used boundary introduced later separates awards of the same type. For each type construct a graph on that type's award labels. Join two labels if some boundary between their pieces was introduced later than $x$ by an additional cut. If fewer than $r-1$ additional cuts occurred, both graphs are disconnected.

Choose a type $H$ whose cumulative value at $x$ was unprescribed. There is at least one. Let $S$ be the component containing the adjacent label of that type, and $T$ all other labels of that type. Both are nonempty. Write $Y_i$ for the physical awards. Equality of the per-reader values forces
$$
 |T|\sum_{i\in S} H(Y_i)- |S|\sum_{i\in T}H(Y_i)=0.       \tag{3}
$$
Expand in the cumulative values at physical endpoints. At $x$ the coefficient is $\pm|T|$, since the other side belongs to the other type. Every later additional boundary has coefficient zero. Indeed its adjacent labels have the same type and are in one component, or neither is of type $H$. Every other later boundary with a nonzero coefficient has its $H$ reading either in $K$ or unprescribed. Among $x$ and all later points with nonzero coefficient and unprescribed $H$ reading, take the latest. Equation (3) makes that reading a linear combination of earlier readings and members of $K$, contradicting the way it was chosen.

Consequently **at least one type's labels are connected by additional seams introduced strictly after the last change of type**. This requires at least $r-1$ additional cuts. It is stronger than a failure of any particular sorting, favorite matching or choice of cutter. Even unbounded finite searches over the overlay do not bypass it. In the successful construction all later seams can lie entirely inside the smaller type's region.

For a deterministic protocol with a uniform finite query bound the same obstruction remains if inputs are required to have pairwise distinct measures. Perturb the final densities independently on an interval avoiding every recorded endpoint, preserving its total in each row. One can use distinct small zero-integral perturbations maintaining the density bounds. The transcript, all final comparisons, and the measured success test are unchanged. If such a protocol tried to continue indefinitely on the repeated-row answers, already a finite prefix exceeding its bound would have a distinct-row realization. This last observation concerns a uniform bound, since the distinct-row realization can depend on the finite transcript.

## What remains open

The positive step transfers exactly one constraint from the first group to the second. A single scalar discrepancy keeps the first group's comparison to **every** final award valid. Giving a different constraint for every other reader, or handling very small $D$ and large concentration at bounded cost, requires further work. Checking a final matching merely certifies an instance. A failed check gives no retirement of a general fallback.

[Finite checks](check_free.py) exercise the cyclic allocation, the ordering of overlay atoms, both extreme ways to split an atom on a plateau, concentration of all trimmings at a single label, and the component argument for different orders of introduced seams. The lower bound uses the field argument above.
