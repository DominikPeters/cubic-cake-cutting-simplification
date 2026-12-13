# Even flexible trimming can cost a logarithm too much

The [trimming procedure](trim.md) works with few near ties. Here is a worst-case obstruction when the reference awards and menu are supplied. It allows **any** supported whole-offer assignment, **any** choice of subsets retained from the awards, the full actual surplus of every offer comparison and private queries. It requires only approximate envy-freeness of the combined awards and **one** intact reference award. It does not impose a separate rounding tolerance on the trims.

## Statement

Let $k$ be sufficiently large and $p=k$. Use the scales $\alpha=(1000k)^{-12}$, $B=\lceil k^{19/20}\rceil$, $\Gamma=k^{-4}$. The reference cake has $k$ disjoint awards $X_j$, each worth $u=1/(3k)$ in every row. Each buyer initially owns one, an exactly envy-free reference division. A separate stock of value $\alpha$ in every row consists of $2k$ entire offers, with the two recorded sign families and the $B$ listed accuracies of [the assignment construction](assignment.md). The reference awards, offer boundaries and their coarse values are free.

Use units of $u$ in every row in the rest of the proof. A protocol may choose any two distinct offers per buyer, using all the offers exactly once, such that some common subtractive prices support the resulting bundles $O_i$:
$$
 v_i(O_i)-h_i\ge v_i(O_j)-h_j \qquad(i,j).
$$
Here $v_i$ now denotes value divided by $u$. Actual cross margins and membership rules may be dropped. A reference award can be relabeled before trimming. Keep $Z_j\subseteq X_j$ at each buyer, with at least one $X_j$ kept intact. For $\zeta=\alpha k^{-8}$ require only
$$
 v_i(Z_i)+v_i(O_i)\ge v_i(Z_j)+v_i(O_j)-\zeta\qquad(i,j).
$$

On this class the worst-case deterministic individual query count is $\Theta(k^3\log k)$. The upper bound follows by the three supported assignments and full-audience proportional trims to sufficient inverse-polynomial accuracy with the minimum price normalized to zero. The same lower bound applies if the intact award can lose at most $\zeta$ in uniform units. All other trimmings can be held back for later use. The common-price rule in [the main construction](trim.md) leaves a minimum-price award unchanged. Its requested errors in the new units are smaller than $\zeta$.

A second version at the end drops the intact-award hypothesis completely when the reference owners are fixed.

**Scope.** The conclusion concerns awards indexed by buyer, with offers and retained reference cake tested before any further main grant. There need not be a lower bound if the reference partition can be redesigned, all awards can be substantially reduced while also changing owners, or the later main allocation can pay for earlier discrepancies. This is a supplied-data theorem. It does not force any particular upstream cutter to return this menu.

## A few expensive offers

Call $s=\lfloor k/8\rfloor$ of the plus offers heavy, with the rest of both families light. In addition to the $B$ listed buyers, use $\lfloor k/4\rfloor$ ordinary buyers with a high premium. Put the remaining buyers in low-premium pairs, leaving at most one spare high-premium buyer. Set
$$
 \beta=\alpha/10,\qquad \beta'=\beta-\zeta .
$$
High-premium buyers value a heavy offer $\beta$ above a light one. Low-premium buyers value it $\beta'$ above a light one. All light offers are equal within either such row. The light value for premium $z$ is $(3k\alpha-s z)/(2k)$, which ensures the stock total. The high-premium and listed buyers are uniform on each $X_j$.

The $B$ listed buyers see all offers within a sign as equal. Give them distinct means $q_i$ on either side of $1/2$ with at least $\lfloor B/2\rfloor$ of each sign and $|q_i-1/2|\in[\Gamma/2,\Gamma]$. The two per-offer values are exactly
$$
 \frac{3\alpha}{2}\big(1\pm(q_i-1/2)/2\big).
$$
Hence even two offers differ in total across bundles by at most $3\alpha\Gamma<\beta'$ for a listed reader. These readings are physical. Make $Q$ binary on the stock, distributing the listed row mass $q_i,1-q_i$ on its two levels in normalized stock units and using the prescribed conditional rates $(1\pm(Q-1/2)/2)/(2k)$ on each level. The other readers can split the mass of each offer equally between levels. Use constant positive densities inside these subcells. The measured means can be extended to the full residue by taking $Q=1/2$ on the reference third and adjusting the two level masses on the remaining material. All means are within $\Gamma$ of half. No additional seam within an $X_j$ is required for this statistic. The tail can take the same means as the stock, with the main portion absorbing the adjustment.

## What is forced before any trimming

Write $r_j\in\{0,1,2\}$ for the number of heavy offers received by buyer $j$. Some high-premium buyer receives no heavy offer since there are more such buyers than heavy offers. Comparing to this buyer in both directions in the supported table forces every holder of a heavy offer to be a high-premium buyer. Otherwise the high-premium buyer demands a price difference of at least $r_j\beta$, whereas the holder permits at most $r_j\beta'$ or $3\alpha\Gamma$. This argument works even for a price vector selected after all queries.

Consider any $j$ with $r_j>0$, and put $Y_j=X_j\setminus Z_j$. Let $\mu$ be the uniform probability on this $X_j$. The high-premium holder compares to the intact award. Every buyer's offer bundle contains at least two light offers' worth in this row. Therefore
$$
 \mu(Y_j)\le r_j\beta+2\zeta .
$$
Every low-premium reader $i$ receives two light offers and can keep at most its entire reference award. Comparing with $j$ gives
$$
 v_i(Y_j)\ge r_j\beta'-\zeta .
$$
No individual price bound or rival cap was used in these two deductions.

Make the low-premium pairs on each reference award have measures $\nu_i$ and $2\mu-\nu_i$ in the new units. Their average is uniform. Both members have the same menu values. Thus, writing $a=r_j\beta$,
$$
 |\mu(Y_j)-a|\le3\zeta,\qquad
 |\nu_i(Y_j)-a|\le7\zeta .
$$
Indeed the lower bound is $a-3\zeta$ for both and the upper bound follows from twice the uniform upper bound minus that lower bound. This forces a small, strictly positive, very accurate cut on **every** heavy holder's award. At least $s/2$ awards must meet these requirements, whatever the assignment and relabeling.

## Why all these cuts are expensive

Run the [private-query construction](../physical/round.md#a-matrix-allowing-omissions) independently on each of the $k$ initial awards. Let $m=\Theta(k)$ be the number of low-premium pairs. For $d=\lfloor m/10^5\rfloor$ take the sign matrix $C$ there with a bounded right inverse even after any $m/16$ coordinates are erased. On one award put one auxiliary probability $B_h$ on each of $d$ equal intervals, initially uniform on that interval. Here there is just **one band per interval**. Set $L=\lceil\log_2 k\rceil$, $\sigma=2^{-L}$, and maintain
$$
 \sum_{i=1}^m C_{hi}(\nu_i-\mu)=\sigma(B_h-\mu).
$$
Use the cited initialization and half-band updates. For a change $D$ in $B_h$ supported on its current band, add $\sigma x_iD$ to $\nu_i$ with $Cx=e_h$, $|x_i|\le64/m$, and $x_i=0$ at any pair with an endpoint inside that band. Its mate changes oppositely. Both remain positive by the same [density bounds](../physical/round.md#validity-of-the-densities). The bound uses the initial auxiliary density $d$ and the geometric sequence up to $2^L d$, unchanged with one band per interval. All reference totals, public seam values and menu entries remain fixed.

Count both copies' endpoints together. After $\lfloor m/32\rfloor$ incidences in a current unfinished band shrink to the less queried half. At most $m/16$ pair indices need erasure, including the last query. Each shrink beyond the first needs $\Omega(m)$ fresh incidences. As in the original proof, only interior endpoints matter, since the total on the changing interval is preserved. A private query adds at most two such endpoints, even if it spans many awards. The free public seams at the initial interval boundaries give none.

On a heavy holder's award the forced bounds and the signed identities imply
$$
 |B_h(Y_j)-a|\le 3\zeta+10m\zeta/\sigma<a/10
$$
for every $h$ and sufficiently large $k$. This must hold on every transcript-consistent profile. Suppose the band for one $h$ is unfinished. Put $z=B_h(Y_j)$, so $0.9a\le z\le1.1a$. Multiply that band's current auxiliary density by $1+z-\mathbf1_{Y_j}$. This preserves its mass, has multiplier in $[0,2]$, and can be implemented with the same erasures as another update. The new $B_h(Y_j)$ is $z^2<0.9a$. The entire transcript, including the chosen holder and menu, is unchanged. This is impossible.

Thus $\Omega(k)$ awards each have $\Omega(k)$ finished bands at $\Omega(k\log k)$ individual incidences each. This proves the claimed lower bound even for a protocol choosing the heavy awards strategically. The hard step here is already binary on each award. The positive result for [sparse trim audiences](trim.md) and this dense example are consistent.

[Finite checks](check_directed.mjs) test the price comparison, the paired bounds and the final squaring perturbation. The asymptotic proof uses the earlier signed matrix lemma.

## Fixed owners need no intact award

Here all $X_i$ must stay with their original buyers during the comparisons, but they may **all** be trimmed by any amounts. There is no lower bound on any retained mass. Keep the same menu and its support requirement. Run the signed construction only on the high-premium buyers' reference awards. Every buyer's value on a low-premium buyer's original award is uniform. Every high-premium buyer's value on every reference award is uniform as before.

At least $k/8-O(1)$ high-premium buyers receive two light offers. Fix one of them, and let $c$ be the uniform probability removed from her award. For each high-premium holder $j$, the two actual envy comparisons with this buyer give
$$
 |\mu_j(Y_j)-(c+r_j\beta)|\le\zeta
$$
where $\mu_j$ means uniform probability on $X_j$. Every low-premium buyer $i$ receives two light offers and has lost at least $c-\zeta$ in her own units. Indeed the fixed high-premium buyer sees this much removed from $X_i$ by her comparison to $i$, and $X_i$ is uniform in both rows. Consequently
$$
 v_i(Y_j)\ge c+r_j\beta'-2\zeta
$$
for every high-premium holder $j$. For target $a_j=c+r_j\beta$, the paired bounds give $|\nu_i(Y_j)-a_j|\le6\zeta$, by using twice the uniform upper bound and the lower bound $a_j-4\zeta$.

If $c\le1/2$, use the heavy holders, of whom there are at least $s/2$. Every target lies between $\beta$ and $1/2+2\beta$. If $c>1/2$, use the high-premium holders of two light offers. Their target $c$ is at most $1-\beta+\zeta$, by the uniform upper limit of one at any heavy holder. In either case $\Theta(k)$ high-premium awards have targets at distance at least $\beta/2$ from **both** endpoints.

For each such award the signed identities force $|B_h(Y_j)-a_j|\le 3\zeta+10m\zeta/\sigma<\beta/100$. The final perturbation changes $z$ to $z^2$ as before, now a displacement $z(1-z)>\beta/8$. The target $a_j$ is fixed by the same output, the same menu and the same uniform reference measures on both profiles. The displacement is impossible. The query lower bound follows unchanged. In this fixed-owner version even abandoning the nominal price payments and testing only actual envy after the removals cannot suffice at the desired cost.
