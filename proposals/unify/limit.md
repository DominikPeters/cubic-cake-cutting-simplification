# Why a fixed tie rule or one small stack can fail

A limit on what can be deduced from the two near-favorite calls alone. It applies even if the allocator returns **exact** favorites. It does not give a lower bound on other ways to divide the cake.

Consider [the construction](split.md) with $p=k$ positive readers, identical old holdings (empty will do), the complete graph and no frozen readers. Give the protocol a list of $m$ permitted bonus choices. Each choice $h$ adds a common value $c_h$ to every plus winner in the example below. The allowed values come from equal whole awards on one or several small pieces, fixed before the unlisted rows are specified. Assume

$$
0\le c_h\le \frac{\alpha}{64p},\qquad
m\le p-2\lfloor B/2\rfloor .
$$

For each choice we can supply a different unlisted reader who sees all final pre-reserve labels as **exactly equal**, however the choice between tied signs is resolved. Here is a physical family realizing the obstruction.

* Take a binary statistic $Q$ with midpoint $z=1/2$. Give the two listed groups distinct, symmetrically paired means in $[3/4,7/8]$ and $[1/8,1/4]$. For each $h$ give a different unlisted reader mean
  $$
  q_h=\tfrac12-8p c_h/\alpha\in[3/8,1/2].
  $$
  Fill any excess rows arbitrarily. Only the two separated lists are required by this input contract.
* Give every reader the specified total mass on each stock, with the same fraction $q_i$ of each stock's mass on its $Q=1$ part. Use positive constant row densities on each of the two cells per stock. Dividing cells in common length fractions realizes all relevant readings simultaneously. This gives exact masses and moments for the preliminary split.
* Divide both binary cells of $T$ exactly according to the two offer rates. The raw plus-minus difference at **every** label in row $i$ is $\alpha(q_i-1/2)/(8p)$. All options of a given sign are identical in that row.
* Give each of the $P$ virtual labels exactly $1/P$ of every cell of $G$ and of each small stock before restriction. Every allowed assignment is then supported at zero prices, with zero error. In particular an award on a small stock of rate $f$ is worth $f/P$ to every reader. Restrict just as in the proposed construction.
* For the realized choices give each real label $1/p$ of each remaining main cell. This is an exact legal output under the second call's contract, regardless of which objects came back. Keep the positive tail $W$.

If choice $h$ is used, the reader indexed by $h$ sees the difference $-c_h+c_h=0$. The base award, the grant and the main allocation are each uniform across holders in that row. Therefore that reader has no lead over **any** label. Every proper split leaves a rival outside the reader's group whose possible future cake has positive value in that row. Rematching cannot create the required guard.

The zero choice alone disproves reliance on a deterministic tie convention. A single stock with $D$ whole awards offers $D+1$ fixed choices $c_h=hf/P$, all within the bound for the small rates in use. For large $k$, $D+1$ is smaller than the available number of unlisted people. Thus there really can be a different obstruction to every one of those counts on **one input**. More generally a fixed menu here needs order $k$ choices in the worst case, even though one choice is ultimately used. Twenty count coordinates are convenient, with no claim that twenty are necessary.

This example concerns a fixed list of uniform credits and a proof based on the allocator's output inequalities. It does not force the specific implementation of the allocator to make these cuts. An adaptive choice of physical credits, a stronger joint allocation guarantee or a method which uses the rest of the cake differently may escape it. The example also makes no claim of reachability through a particular history of failed tests.
