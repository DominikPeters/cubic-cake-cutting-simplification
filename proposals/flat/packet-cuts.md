# Making the permutation physical

The [permutation lemma](packets.md) needs a family of *actual* awards. This note gives two local constructions and explains why cutting the arms in proportion to one reader's values is insufficient in general.

## A common starting point

At a genuine terminal [signed exit](../direct-support/funding.md#use-the-physical-scores) let $U$ be the unspent payment reserve, $U_i=v_i(U)>0$, and $\nu_i=v_i/U_i$. Let $X,S$ be the actual disjoint arms, possibly with one empty. Use
$$
 z_i=\nu_i(X)-\nu_i(S),\qquad |z_i|\le1,\qquad \operatorname{range} z\ge g>0.
$$
The formula uses the physical readings, with no numerical arm. Use the following additional **local hypothesis**.

One can take back one intact fresh host $H_j$ per label, with union $W$ containing $X,S$. The old allocation and every boundary needed to restore it are saved. All open holdings are recorded. With $\bar h_i=\nu_i(W)/k$, suppose
$$
 |\nu_i(H_j)-\bar h_i|\le\eta
$$
on every open edge. Assume $W$ and its two arms are ordered pieces described on $O(k)$ recorded cells. All required readings can then be obtained in $O(k^2)$ queries. Take the saved matching's shortfall to be at most $b$ in $\nu_i$ units. For the first construction require $b+2\eta\le t_0$.

This condition concerns *whole* hosts. A [local backup](../direct-support/stock.md#one-constructor) is ordinarily read only at its own label and destination. Closeness on those audiences alone does not establish closeness to the mean of all $k$ hosts. Also check that a preceding payout has not consumed a proposed host. We have not proved this starting point at every signed exit.

## First try returning the hosts

Remove the hosts from the holdings and return $T=U\sqcup W$ as unspent cake, keeping the saved matching and the graph at the genuine entrance. **No new closures** are claimed. Each lead decreases by at most $2\eta U_i$. The required shortfall on $T$ follows from $b+2\eta\le t_0$ and $v_i(T)\ge U_i$. Only grants made inside the present attempt have been removed, so earlier committed witnesses are unaffected.

Write $p_i=U_i/v_i(T)$ and let $i,j$ attain the two extreme $z$ scores, with $p_i\ge p_j$ after renaming. For $\mu_i=v_i/v_i(T)$,
$$
 p_i g\le
 |\mu_i(X)-\mu_j(X)|+|\mu_i(S)-\mu_j(S)|+|p_i-p_j|.
$$
Indeed $\mu_i(X)-\mu_i(S)=p_i z_i$ and $|z_j|\le1$. Test the indicators of $X,S,U$ on $T$. One gives a [measured division input](../../protocol/README.md#state-and-contract) as soon as
$$
 \max(p_i,p_j)g\ge3\sigma^{325}.
$$
Thus even **one** endpoint of the discrepancy with a sufficiently large reserve share suffices. A failure of this sufficient inequality need not make all three tests fail. No packet cutting or restriction on the dimension of the measures is needed here.

The same calculation with the untouched entrance residue in place of $T$ always works if the three indicators have the requisite recorded readings there. It needs no host assumption in that version. Taking back only balanced hosts can improve the denominator substantially.

## Fractional targets and their physical test

If the tests fail, keep the original payment reserve $U$ for the following alternative. Use $t_s$ from the [permutation lemma](packets.md#what-the-pieces-must-do). The desired rates on $W$ for packet $s$ are
$$
 f_s=\frac1k+t_s(\mathbf1_X-\mathbf1_S).
$$
They are nonnegative and sum to one. Their integrals in row $i$ are $\bar h_i+t_sz_i$. The old hosts are removed once. Seek a physical partition $P_1,\ldots,P_k$ of $W$ satisfying
$$
 \left|\nu_i(P_s)-\bar h_i-t_sz_i\right|\le\epsilon
$$
for every $i,s$. These $k^2$ tests are sufficient for **all** permutations. Each open entry changes from the saved table by at most $\eta+\max_i|z_i|/k+\epsilon$. A sufficient price test is
$$
 k^2\left(b+2(\eta+\max_i|z_i|/k+\epsilon)\right)<1/4
$$
by the [ordinary price bound](../../manuscript/sections/app5.tex#L47-L53). Use $s_*+2\epsilon<g/k^5$ too. Prices, graph and payment concern the true partition. On failure use the saved account under the original [payment rule](../direct-support/settlement.md#otherwise-make-one-payment).

The [one-host construction](packets.md#one-split-on-the-repeated-scan-example) uses fixed supplements and gives the desired variation even with arbitrarily small $\delta/H$ in its constant-density model. With general valuations, equal reference fractions need not be equal fractions for any other reader. The true table must be checked.

## A bounded dimension construction

Here is a second way to obtain the physical partition, conditional on the [private block rounding lemma](../../manuscript/sections/app5.tex#L315-L333). Suppose on $W$ the reader measures span a real vector space of dimension at most a fixed $r$. Their restrictions outside $W$ are arbitrary. Suppose
$$
 B=\max(1,\max_i\nu_i(W)),\qquad \gamma=\epsilon/B\ge k^{-c}
$$
for a fixed $c$. Under these two hypotheses $O(k^2)$ queries suffice. One does not need to be told a basis or even the actual dimension.

1. Ignore zero measures on $W$ and normalize each other reader on $W$. Start with one such reader on a list. If none exists the nonzero signal assumption already fails.
2. Round the $k$ rates above on the **original** $W$ to error $\beta=\gamma^{r+1}/(2(r+1)!)$ for all listed readers. Publish the resulting boundaries and test every reader and packet to error $\gamma$ in these normalized units.
3. On success the required error in payment units is at most $B\gamma=\epsilon$. Otherwise add a failing reader to the list and repeat from the same $W$. No attempt uses cake allocated by an earlier attempt.

For a list of size $h\le r$, prescribe $D=hk$ moments. Each color has $h$ active rows. Use $\ell=\lfloor\log_2 k\rfloor$ private levels per block and a constant number $a$ of blocks large enough for $Dh(3/4)^{a\ell}\le\beta$. This is possible above a fixed cutoff because $\beta$ is inverse polynomial. The cost $O(a(kD+hD2^\ell))$ is quadratic, including publication of $O(aD)$ new endpoints. Tests use these readings and the cells already recorded. A packet may be a union of many cells.

**Why the list stays bounded.** For the first listed reader choose a function equal to one on $W$. For each new reader use the error function $\mathbf1_{P_s}-f_s$ of its failed packet in that attempt. If the list reached size $r+1$, integrate these $r+1$ functions against the listed normalized measures, in order. The resulting square matrix has every entry bounded by one, diagonal absolute values at least $\gamma$ (take $\gamma\le1$), and entries strictly above the diagonal bounded by $\beta$. Every nonidentity determinant term uses at least one such entry. Their total magnitude is less than $\gamma^{r+1}$, strictly below the diagonal product. The matrix would be nonsingular, contradicting the dimension bound. Thus at most $r$ rounding attempts suffice.

This result isolates a sufficient cutting condition. It can overlap the easier measured exit. In particular, for $g\ge\sigma^{180}/4$ and $B\le\sigma^{-100}$ the first construction already gives a measured return under the host and shortfall hypotheses. A general inverse-polynomial relation between the two scales does not follow from non-atomicity. At a fixed population $\nu_i(W)$ can be arbitrarily large. Then the displayed rounding bound can depend on the value ratio, which the query model forbids in a worst-case bound depending on $k$ alone. With unrestricted dimension the moment count is also too high.

The dependence on relative accuracy is essential for the stated input contract. With two types of reader and perfectly balanced hosts, [a concentrated discrepancy](concentration.md) can defeat the target table and even a much weaker progress test for every query budget depending only on $k$.

## Uneven increments

The [variance test](variance.md) gives one sufficient condition using true, uneven increments. It works even for pieces with two values per reader. In the [insertion argument](packets.md#the-permutation-lemma) it suffices that for each certificate some two matchings give an ordered list of swaps with consistently signed weight changes larger than the survivor window. The matchings and the ordering may depend on the certificate. Such a condition would avoid reconstructing every reader's prescribed rates to payment-scale accuracy. It still needs a physical construction and an affordability bound.
