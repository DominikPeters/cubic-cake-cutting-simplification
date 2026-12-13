# One discrepancy can stay on two labels

Can we turn the [two physical arms](packet-cuts.md) into a graded family by cutting all the hosts together? Even seeing the discrepancy exactly and having just two types of reader does not suffice. The ratio between the hosts and the reserve matters.

**Local limitation.** Fix a sufficiently large $k$ and any finite deterministic query budget $q=q(k)$. Start with $k$ hosts, each worth one to every reader, a common reserve $U$ and a known discrepancy of range $g=k^{-20}$ in payment units. Even with densities in $[1/2,3/2]$ on the hosts there is no guarantee of either of the following by cutting up and redistributing the hosts while keeping $U$ fixed.

* A [graded packet table](packet-cuts.md#fractional-targets-and-their-physical-test) at error $\epsilon<g/k^5$.
* A split of the [raw-support successor](../direct-support/support.md) or a reduction of its certificate count by a factor $k^\alpha$ for a fixed $\alpha>0$ on all the [small-group graphs](satellite.md).

Here a redistribution assigns every host fragment to one of the $k$ labels. It can depend on the whole transcript. Even an arbitrarily long finite list of unqueried output boundaries is allowed. The second assertion concerns the support of the single chosen redistribution with a tied base on open edges. It includes [simultaneous swaps](swaps.md) of fragments. Giving the procedure free computation, ignoring affordability and allowing it to choose its best permutation still leaves this obstruction.

This is a statement about that input contract. It does not establish that such an entrance is forced by the stock procedure, or exclude a finish, a new choice of bank, an alternative physical division or a different way of paying for small losses.

## Two types, one hidden difference

Use length units on $[0,k+u]$. The hosts are consecutive unit intervals and the reserve is the last interval of length $u=\delta/g$. Choose
$$
 0<\delta<\min\{g,2^{-2q-8}/k\}
$$
before answering queries. It may be arbitrarily smaller. Divide all measures by the same total $k+u$ if normalized inputs are wanted.

Low readers have density one. High readers have that same density except for the following changes inside the first host.

* Add total value $\delta$ at extra density $1/2$ within $[1/8,3/8]$.
* Remove total value $\delta$ by decreasing the density by $1/2$ within $[5/8,7/8]$.

Each change will have support of total length $2\delta$, possibly in several intervals. Supply all host, half-host and reserve values and the reader types. The first halves of hosts one and two are the arms $X,S$. The score $(v_i(X)-v_i(S))/v_i(U)$ is $g$ for a high reader and zero for a low one. All host totals agree exactly. The two measures span dimension two.

On the entire pile with the reserve returned, even the largest difference on a measurable set in normalized units is just $\delta/(k+u)$. This can be below any positive threshold fixed by $k$. Thus the [first test](packet-cuts.md#first-try-returning-the-hosts) need not settle the example.

## Answering cuts without revealing the supports

Maintain two open intervals where the changes may still be placed. Initially these are the interiors of the indicated windows. Keep all resolved coordinates outside these intervals. Wherever resolved, the high cumulative value is $x+e(x)$ with $e$ zero before and after the windows and $\delta$ between them. The low cumulative value is $x$.

To resolve an endpoint $x$, discard it from each remaining interval and keep a longest component. For an evaluation resolve both endpoints. For a low cut resolve the start and the returned coordinate. For a high cut from $a$ of value $t$ first resolve $a$ and form
$$
 w=a+e(a)+t .
$$
Discard the entire interval $[w-\delta,w]$ from each window, again keeping a longest component. On that discarded interval, clipped to the cake, the offset now has a constant determined value $e$. Return $w-e$. This lies on the cake, including at the two extremes since both windows stay inside the first host. The cumulative value there is exactly $w$. All densities will be strictly positive, so the answer is unique. An infeasible request can also be detected from the start value and the known total.

Each resolution leaves length at least $(\ell-\delta)/2$ from old length $\ell$. After at most $2q$ resolutions each remaining interval has length at least $2^{-2q}/4-\delta>2k\delta$. Every completion supported in the remaining intervals with the prescribed totals realizes the full transcript.

Now inspect the actual output. In each remaining interval some destination occupies length more than $2\delta$. Pick a finite union of subintervals there of total length $2\delta$ for that change. The destinations $p,m$ for the increase and decrease may coincide. Determinism gives the same output on this particular input. If all candidate boundaries were already resolved, each remaining interval is indivisible for the entire menu and the same completion works for every candidate at once.

## What the output can do

In reserve units, up to row and column constants, the change to the table is exactly
$$
 g\,\mathbf1_{\{i\text{ high}\}}
       (\mathbf1_{\{j=p\}}-\mathbf1_{\{j=m\}}).
$$
Common lengths of the fragments contribute only column terms. If $p=m$ the signal disappears.

**Packet test.** Take two untouched destinations. The high-minus-low difference at both is the same. For the desired table it would differ by at least $2g/k^2$ between them, with error at most $4\epsilon$ in that contrast. This is impossible even if extra row and column constants are free. For swaps of disjoint pieces with resolved boundaries, only pieces containing one of the two hidden supports can contribute a nonconstant difference. There can be at most two visible switches.

**Actual successor.** Use the graph and high readers of the [dense-core example](satellite.md#graph-and-signal) with cutoff $0<s_*<g$. For each column the maximizing readers can be matched simultaneously, and each maximizing edge extends to such a matching. This is the [two-position argument](satellite.md#the-actual-successor-at-every-order), also when one or both positions lie outside the special block. Hence all maximizers are tight in every support. Their graph is connected, so the other edges have slack exactly $g$. Row and column constants do not affect these slacks. There is no split. With $s=8\lfloor\lceil\log_2(2k)\rceil^{1/3}\rfloor$, the [certificate replacement](satellite.md#what-happens-to-the-accounts) gives
$$
 \frac{C(G')}{C(G)}\ \ge\ 3^{-(s^2+s+1)}=k^{-o(1)} .
$$
In particular an arbitrarily elaborate redistribution can do as little as a single signed exchange. The [positive bounded-dimension construction](packet-cuts.md#a-bounded-dimension-construction) also requires a lower bound on relative accuracy. Here $\nu_i(W)=k/u$ can exceed any function of $k$ chosen in advance.

[Exact checks](check_concentration.py) replay adaptive queries against actual interval densities and test the final changes on fragmented outputs. The asymptotic graph bound uses the separate [graph checks](check_satellite.py).
