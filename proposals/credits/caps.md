# What a physical price shift would have to avoid

There are two independent findings. A scaled failed test simplifies the ordinary choice of whole offers. A lower bound applies even when the amount, beneficiaries and physical payment sets are decided after the queries. Both results concern unrestricted valuations. Neither suffices to remove the high-rank dispatch.

## One change to the ordinary statistic

At a [failed scalar test](../physical/scalar.md), in current residue units, choose a positive row attaining $M=\max_i|\int F\,d\mu_i|>e_o$. Insert that row with the [usual update](../compiler/rounding.md#online-separation-proof), using $F'=(e_o/M)F$. The inserted reading has magnitude exactly $e_o$, so consecutive candidate increments differ by $e_o/(4k^2)$. Each previous reader still forbids at most one multiplier. The bounds on the drift of all listed means and the final separation are unchanged. Additionally
$$
 \left|\int Q\,d\mu_i-\tfrac12\right|\le e_o/4
$$
for **every** positive reader, including unlisted ones. Each update moves any one mean by at most $e_o/(4k)$ and there are fewer than $k$ updates.

Take the [whole-offer construction](../physical/whole.md) with $s=1$ and the ordinary midpoint of the central **listed** gap. There is no clipping or search for qualifying central quantiles. Use the $p$ offers of each sign there. In reserve-scaled units each physical arm has error at most $2\eta$ in every row. The intended plus-minus difference at any reader is bounded by $\Lambda e_o/2$ because the reader and midpoint are both within $e_o/4$ of one half, and scaling costs at most two. Consequently **all** offers, including opposite signs, have spread at most $5\eta$ within every row. The fresh assignment of the unused whole offers has maximum normalized subtractive price at most $5\eta$ by comparison with any zero-price offer. Combined with the supported base and first choices this gives total correction at most $k(4k+10)\eta/\gamma\le N^{-12}$ for large $k$. The original gap proof and charging apply. The same holds with the small shift from [the size rule](sizes.md). No offer needs cutting again. Using scaled updates costs no new queries.

The same spread simplifies the one-assignment version of [the ordinary two-copy construction](../unify/ordinary.md). There are $3p$ leftover arms. Give each buyer three by three complete assignments on any partition into blocks of $p$. Every block has price spread at most $5\eta$. The leading choice and each further assignment are separately supported. Translate the sum of all corrections as before. The total bound becomes $k(4k+20)\eta/\gamma$. This still uses the redistribution and rematching duties. It does not establish a full point for removing A.cleanup.

## Adaptive numerical credits have a cost

Normalize on a designated payment stock. Fix $A>1$. Consider any requested family of payments to distinct buyers. A payment to buyer $j$ uses
$$
 \psi_j=\mathbf1_{Y_j}-\mathbf1_{Z_j},
$$
where each family is separately disjoint. Empty $Z_j$ is allowed. After all queries the protocol may select the actual beneficiaries, sets and real amounts $c_j$ with $|c_j|\ge k^{-A}$. It requires just
$$
 \nu_j\psi_j\ge c_j-\epsilon_j,\qquad
 \nu_i\psi_j\le c_j+\epsilon_j\quad\text{for all }i,\qquad
 \epsilon_j=k^{-3}|c_j|. \tag{1}
$$
These are the inequalities that allow a common numerical credit to be added to a winner's score and used as an upper bound against that winner in every other row. The intended holder must receive at least the announced value less the permitted error. Each rival may see less. The upper bound can even omit the intended holder when a second public reader has the same measure. There is no two-sided accuracy requirement for any individual payment. Neither common amount across payments nor a prescribed partition is required.

**Claim.** Guaranteeing at least $\beta k$ payments for any fixed $0<\beta\le1$ requires $\Omega_{A,\beta}(k^3\log k)$ individual Robertson–Webb queries, even with all densities in $[1/2,3/2]$. More precisely, the hard profile charges $\Omega_A(k^2 r\log k)$ for $r=\omega(1)$ beneficiaries with a particular common public measure when a fixed positive fraction of the population serves as coded observers. The latter statement permits naming the beneficiaries beforehand.

### Adapting the erasure construction

Use the [binary-unit adversary](../physical/signs.md#two-incompatible-units) with the following substitutions. Take $m=\lfloor\beta k/8\rfloor$, $d=\lfloor m/10^5\rfloor$, $\sigma=k^{-1/4}$ and the same erasure matrix $C$ of size $d\times m$. Use the uniform measure $\mu$ on the whole stock. Partition it into $d$ equal, publicly measured intervals $J_h$ with alternating binary units $1,\alpha$. Put a probability $B_h$ on $J_h$, initially uniform there. The $2m$ coded readers are
$$
 \nu_i^\pm=\mu\pm P_i,\qquad
 \sum_i C_{hi}P_i=\sigma(B_h-\mu)
$$
for signed measures $P_i$ of total mass zero. Every other reader has the publicly known measure $\mu$. This is exactly the [coded update](../physical/signs.md#physical-readers-and-the-comparison-identities) with one whole region and no background difference $\rho$. Use its initial right inverses and, for each signed change $\Delta$ to $B_h$ inside a leaf, add $\sigma z_i\Delta$ to $P_i$, where $Cz=e_h$, $\|z\|_\infty\le64/m$ and $z$ vanishes on all interior queried pair indices of the leaf.

At least $r\ge\beta k-2m$ recipients have measure $\mu$. For any such recipient, (1) implies $|\mu\psi_j-c_j|\le\epsilon_j$. Applying the upper bounds of (1) to both rows of each coded pair gives $|P_i\psi_j|\le2\epsilon_j$. Therefore
$$
 |B_h\psi_j-c_j|\le (1+2m/\sigma)\epsilon_j=\tau |c_j|,
 \qquad \tau=O(k^{-7/4}). \tag{2}
$$
The inequality applies also after each hidden alteration of an auxiliary measure. The algorithm has exactly the same transcript, hence the same announced credits, readers and sets. Even if the scalars are only asserted to exist, using $\mu\psi_j$ in place of $c_j$ makes the center invariant and costs a factor of at most three in (2).

For clarity, the remaining ingredients from [the subdivision proof](../physical/signs.md#learning-a-subdivision-costs-a-linear-number-of-queries) apply as follows.

* Choose its $b=\lceil A\rceil+8$, $u=k^{-b}$, $R=\lceil b\log_2 k\rceil$, $s=\lfloor c_b\log_2 k\rfloor$ and incompatible $\alpha$. The binary sums of at most $s$ terms $\pm 2^{-r}$, $0\le r\le R$, are separated from $\alpha$ times any nonzero such sum $w$ by more than $10k^{-1/2}|w|$.
* Subdivide leaves of mass above $u$ at the median endpoint after $\lfloor m/32\rfloor$ incidences, using the same rounding to a constant number $p_b$ of binary digits for the shorter child. The erasures preserve all replies. The initial sum of absolute densities of $B_h-\mu$ is at most $2d$ and each later change uses the same coefficients as before. Thus the [density proof](../physical/signs.md#positive-densities-throughout) gives $1+O_b((d/m)k^{-1/4+1/100}\log k)$ pointwise densities, including the final tilt. Queries at the original seams are free. Every subdivision costs $\Omega(k)$ incidences not charged to any other subdivision.
* Assume fewer than $k^4$ queries, since otherwise the bound already holds. The final [undetectable tilt](../physical/signs.md#arbitrary-output-cuts-cannot-avoid-the-count) on unstopped leaves in $J_h$ lowers $B_h\psi_j$ by half the sum of mass times conditional variance. Both versions obey (2), so this sum is at most $4\tau|c_j|$. Replacing each leaf by a majority sign and omitting stopped leaves incurs total error at most $16\tau|c_j|+3k^4u$. Truncation at $R$ then gives a signed sum of leaf terms within $17\tau|c_j|+(3+8p_b)k^4u\le k^{-1/2}|c_j|$ of $c_j$. At most two payments can use any particular leaf.
* In each adjacent pair of intervals with different units, at least $r-4$ of these payments use no special root term. For each such payment one of the two sums uses more than $s$ binary terms by incompatibility. This is unchanged for negative $c_j$. The [term count](../physical/signs.md#counting-the-binary-terms) now gives $4p_b(n_h+n_{h+1})\ge(r-4)(s+1)$, where $n_h$ counts subdivisions in $J_h$. Summing over $\lfloor d/2\rfloor$ disjoint pairs proves $\Omega(k^2r\log k)$ individual queries.

### Relation to high rank

At the interface of a separate payment stock, take $B=\lceil k^{19/20}\rceil$ designated readers uniform there, $\Theta(k)$ coded pairs as above, and a second publicly known signal stock of equal total value for each reader. Use bounded positive densities differing on the signal stock to generate the two witness lists of size $\lfloor B/2\rfloor$. This can even realize numerical failed-test records. In the signal region make $B-1$ disjoint pairs of intervals of equal lengths, each interval having total uniform mass $1/(4(B-1))$ in original units. Readers other than the $B-1$ specials are uniform on this region. Special $j$ has relative density $3/2$ then $1/2$ on its two intervals and one elsewhere in the signal region. Start the list with a reader uniform on both stocks. On the $j$th pair use the test $F_j$ which is $1/2,-1/2$ on these intervals and zero elsewhere. Only special $j$ has a nonzero reading, $1/(8(B-1))$. Each test has the scalar failure form with intended fraction $1/2$, and the usual update, including its scaled variant, yields separated listed means. If a credit is paid to one whole sign with its designated witnesses, either sign has $r=\Omega(B)$ uniform payment readers. Hence (1) costs $\Omega(k^2 B\log k)$ on that interface. This exceeds the local $O(k^2 B)$ target, though it is separately subcubic. No particular implementation is claimed to generate exactly this sequence of tests.

The unrestricted lower bound is supercubic for linearly many beneficiaries. One can include the same public signal stock with $B$ witnesses there as well. The hard stock is supplied, and the payment inequalities are required on that stock. Allowing the credit to use a different part of the cake, varying the credited amount by **observing row**, or settling the bonus jointly with the main allocation can avoid these hypotheses. In particular the [whole-count adjustment](../unify/split.md#one-perturbation-for-every-buyer) uses buyer-dependent readings of the same counts. The lower bound does not apply to that adjustment or to unrestricted envy-free division.

### Positive payments even with the list on the payment stock

For $\psi_j=\mathbf1_{Y_j}$ and $c_j>0$, the numerical high-rank entrance and the difficult stock can coincide. Initially split each $J_h$ into two equal public subcells. Give each subcell $B_h$ mass $1/2$ and run the subdivision adversary separately within the subcells. No update changes their masses. The density argument still holds. In the term count allow two initial special terms of mass $1/2$ per $J_h$ instead of one term of mass one. Comparing adjacent units can now exclude at most eight of the $r$ payments, so the asymptotic result is unchanged.

For large $k$, $d>B$. Keep the coded pairs. Among the remaining readers make one public uniform reader and $B-1$ special readers. Reader $h$ has density $1+k^{-4}$ on the first half of $J_h$, $1-k^{-4}$ on its other half, and one everywhere else. For each $h$ use $F_h$ equal to $1/2,-1/2$ on these subcells and zero outside. Its integral vanishes in every coded reader because all $B_l-\mu$ and all changes within a subcell integrate it to zero. Only special $h$ has a nonzero reading, $k^{-4}/(2d)>e_o$. Starting with the uniform reader, these tests permit inserting all $B-1$ special readers, including under the scaled maximum rule. The list witnesses and $Q$ are recorded using only the given public cells. Additional readers can duplicate any of these public types, ordering the designated insertions before the duplicates in the fixed tie order. This gives, if desired, a linear-sized population of each listed sign collectively.

For any public-type recipient satisfying (1),
$$
 \mu(Y_j)\ge(c_j-\epsilon_j)/(1+k^{-4})\ge c_j-2\epsilon_j.
$$
The coded pairs' caps imply $\mu(Y_j)\le c_j+\epsilon_j$ and $|P_i(Y_j)|\le3\epsilon_j$. This changes (2) by at most a constant factor. Therefore even on this numerical list the $\Omega(k^2B\log k)$ obstruction applies when one whole sign, containing $\lfloor B/2\rfloor$ of the listed witnesses, must receive the positive credits. The $\Omega(k^3\log k)$ obstruction applies if linearly many public-type buyers receive them. The latter applies to any choice of linearly many beneficiaries when the coded fraction is chosen sufficiently small. The same proof also works at relative tolerance $k^{-2}$ since the new $\tau=O(k^{-3/4})$ in (2) remains $o(k^{-1/2})$. The proof does not require the bonuses to cover a prescribed region. It does require the scalar inequalities on the credits themselves.

For example, at a **supplied** two-score interface both signs may contain linearly many strong public-type buyers, with one further buyer exactly tied. The tie prevents using credit zero if the numerical scores must be separated by an inverse-polynomial amount. A common credit smaller than half the strong gap preserves the strong buyers, so whichever sign receives that credit has linearly many such beneficiaries. This example is about the score interface. It does not assert that a particular implementation of the two-copy call is forced to output those scores on the adverse stock.
