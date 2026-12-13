# Let the approximate allocator choose both sides

**Claim.** Two top-level calls to the ordinary variable-precision allocator suffice for the [physical high-rank entrance](../compiler/common.md). The first finds separated bonus awards. The second settles the old holdings. There are no repeated ballots, exceptional payments or retries within this exit. The population can have arbitrarily many valuation types and the cost bound has no term for newly closed comparisons. The approximate allocator itself still recurses. The [counterexample](limit.md) explains the role of the small awards.

## The main observation

For $p$ positive buyers make $2p$ temporary labels. Each label $j$ has a pair of options $O_j^+,O_j^-$. All $4p$ pieces are disjoint. Make two copies of each buyer, one per sign. **Both copies compare all the same labels.** The only difference is which option they value there.

Suppose each temporary label gets an additional grant $X_j$ and each copy $(i,\sigma)$ wins a distinct label $j_i^\sigma$. Write
$$
 a_i^\sigma(j)=v_i(X_j)+v_i(O_j^\sigma),\qquad
 A_i^\sigma=a_i^\sigma(j_i^\sigma).
$$
We will obtain
$$
 A_i^\sigma\ge \max_j a_i^\sigma(j)-\epsilon. \tag{1}
$$

* If $i$ prefers plus by at least $g$ at **each** label, then $A_i^+\ge A_i^-+g-\epsilon$. Compare the plus copy to the very label won by the minus copy. The same holds with the signs exchanged.
* If $h$ redeems sign $\sigma$, buyer $i$ values that award at most $A_i^\sigma+\epsilon$. Apply (1) for $i$'s copy of **the rival's sign**, even if $i$ personally chooses the other sign.

It remains to give everyone a strict gap between their scores, preserving the witnesses on both sides. Redeem just the better choice for each buyer. The redeemed labels are distinct by the matching, and all unused cake can still be allocated. This works even if an unlisted buyer prefers different signs at different labels.

Putting plus options in one block of labels and minus options in another would spoil the first inference. For example, suppose each plus option is worth 2 and each minus option 1 to a witness. Base awards worth 0 throughout the plus block and 3 throughout the minus block would reverse the preference. This is a failure of that inference alone.

## Contract

Use the [current candidate](../direct-support/README.md) at the **unchanged** high stop $B=\lceil k^{19/20}\rceil$. On the restored cake $U$ normalize positive readers to one. There are $k$ real people, $p\ge B$ positive. The inherited matching has shortfall at most $N^{-10}$ on old open incidences, $N=1000k$. Null holders are at actual favorites. All real refunds have been paid.

The [existing statistic](../compiler/rounding.md#two-consumers-of-the-statistic) $Q\in[0,1]$ has recorded cell readings and two lists of $\lfloor B/2\rfloor$ positive readers each, with means at least $z+\Gamma/2$ and at most $z-\Gamma/2$ respectively. Here $z\in[0,1]$. A gap on these lists suffices. The resulting partition may differ from the one suggested by $Q$.

Let $\tau\le1$ be a positive lower bound on the child tolerances. Take a fixed integer $C\ge100$ so that $\Gamma,\tau\ge k^{-C}$. Set
$$
 \alpha=N^{-20},\qquad r=C+40,\qquad
 \lambda_j=k^{-r-4j}\ (1\le j\le20),\qquad
 w=k^{-r-90},\qquad \epsilon=k^{-4r-400}.
$$
Put $D=\lceil k^{1/16}\rceil$ and $K=(3+20D)k$. As elsewhere enlarge the absolute bounded-size cutoff to validate the large-$k$ estimates. Resolve all finite choices deterministically.

Use [direct rounding](../../manuscript/sections/app5.tex#L231-L251) with mass error at most $\epsilon$ in all positive rows to set aside the following pieces.

| Piece | Rate | Purpose |
|---|---:|---|
| $T$ | $\alpha$ | Paired options |
| $G$ | $1/4$ | Grants for temporary labels and a base award for each buyer |
| $F_j$ for $1\le j\le20$ | $\lambda_j$ | Small awards for breaking ties |
| $W$ | $w$ | Final child reserves |

Leave the balance for the real labels. Preserve the $Q$ moment of $T$ to the same accuracy. Every designated mean on $T$ differs from its mean on $U$ by at most $2\epsilon/(\alpha-\epsilon)<\Gamma/4$. All these pieces are positive in all active rows. The uncommitted balance is worth at least $1/2$ to each.

## One pair per temporary label

On $T$, the two rates at **each** of the $2p$ labels are
$$
 f_j^\pm=\frac{1\pm(Q-z)/4}{4p}.
$$
They sum to one over all options. Use [private blocks](../../manuscript/sections/app5.tex#L315-L333) for accuracy $\Gamma/(1000p)$ in normalized $T$ units on the two lists only. Use the same [scalar extraction](../physical/scalar.md) as at the ordinary overrun. Split at rate $Q$, then divide each of the two pieces in sequence at the constant conditional proportions using $Q=0,1$. Use error $e=\Gamma/(1000p(8p+2))$ per split in original $T$ units. The first error contributes at most $e$ to any color since its two constant rates differ by at most one. On each side the error in the remaining mass grows by at most $e$ per extraction, so the two sides together contribute at most $8pe$. No unlisted failure can restart this operation, since only the two lists need guaranteed values. Record the actual endpoints and values in every row. Each witness strictly prefers its own sign at every label, with advantage in $U$ units at least
$$
 v_i(T)\left(\frac{\Gamma}{32p}-\frac{2\Gamma}{1000p}\right)
 >g:=\frac{\alpha\Gamma}{100p}. \tag{2}
$$
Here $v_i(T)\ge\alpha/2$. The same witnesses evaluate the entire menu accurately, independently of the incidence graph of the genuine old labels.

## First call. Get a favorite for each sign

Run the [ordinary approximate allocator](../../manuscript/sections/app5.tex#L368-L386) on $G\sqcup F_1\sqcup\cdots\sqcup F_{20}$. Use $2p$ primary labels and one further label for every auxiliary row. Make the following rows per buyer.

| Rows per buyer | Measure on the available cake | Compared labels | Fixed value at a compared label |
|---|---|---|---|
| Two, one per sign $\sigma$ | $v_i$ restricted to $G$ | All $2p$ primary labels | $v_i(O_j^\sigma)$ |
| One base row | $v_i$ restricted to $G$ | All labels | Zero |
| $D$ rows for each $j=1,\ldots,20$ | $v_i$ restricted to $F_j$ | All labels | Zero |

These are virtual buyers. If a physical interpretation of the scores is desired, let each primary label initially contain both arms. Each sign copy sees only its own sign on that stock. Auxiliary rows see none of it.

There are $P=(3+20D)p\le K$ rows and labels. Match the $2p$ sign rows bijectively to the primary labels and the others arbitrarily to the rest. Every auxiliary row starts at a favorite. The shortfall of a sign row is at most $2\alpha<3(1000K)^{-8}v_i(G)$. Thus the ordinary entrance applies at parameter $K$. Use a fixed precision exponent giving absolute error at most $\epsilon$ in every row. The sign rows must end up on the primary labels. The cited lemma needs a matching of small shortfall, with no requirement that every compared edge be in a perfect matching.

Alternatively use complete numerical tables. Give a sign row an extra constant 2 at every primary label, and zero at all nonprimary labels. This does not change its starting shortfall. All of $G$ together is worth at most one, so a sign row must win a primary label. This equivalent implementation also preserves all the required comparisons.

Restrict the grant at each label to the piece its winner reads, retaining the discarded material for the main call. A winner's own reading stays unchanged and a rival's can only fall. In particular all primary winners read $G$, so the primary grants $X_j$ satisfy (1).

Let the base row's restricted award be $Y_i$. For each $j$ let $s_{ij}$ be the least value to $i$ of its $D$ small awards on $F_j$. Then
$$
 v_i(Y_i)\ge v_i(G)/P-\epsilon>1/(10K),
 \qquad s_{ij}\ge v_i(F_j)/P-\epsilon.
$$
Sum the comparisons against **all** $P$ labels before discarding anything. The right sides do not require the allocator's top-round floor proof. Each other base award is worth at most $v_i(Y_i)+\epsilon$ to $i$, and every other small award on $F_j$ is worth at most $s_{ij}+\epsilon$. Since $P=o(k^2)$ and the $D$ awards are disjoint,
$$
 k^{-r-4j-2}\le s_{ij}\le 2k^{-r-4j}/D. \tag{3}
$$

The restricted rows are legitimate nonnegative nonatomic measures. On inherited ordered pieces, all compartment seams are recorded. A logical cut or evaluation uses the component containing its endpoint and the known values up to that component. A target at a seam uses the recorded point. Zero regions and arbitrary legal cuts use exactly the [ordered-piece convention](../../manuscript/sections/app5.tex#L8-L20). The allocator's public endpoints can also be read in all $k$ real measures within its $O(K)$ publication charge. This supplies the readings for the main call, including on pieces returned after the restriction.

## One perturbation for every buyer

For a common vector $h\in\{0,\ldots,D\}^{20}$ compare
$$
 S_i^+=A_i^+ +\sum_j h_j s_{ij},\qquad S_i^-=A_i^- .
$$
Take the first $p+1$ different vectors in a fixed order and use the first for which $|S_i^+-S_i^-|>\Delta=k^{-r-84}$ for every buyer. All choices can be examined numerically.

For two distinct vectors with first difference at coordinate $j$, the contribution there differs by at least $k^{-r-4j-2}$ in every row. By (3) the total difference possible later is at most $2\sum_{\ell>j}k^{-r-4\ell}$. For sufficiently large $k$ the later sum is bounded by $2k^{-r-4j-4}/(1-k^{-4})$, less than half the first term. Even at the last coordinate the resulting separation is at least $\tfrac12 k^{-r-82}>2\Delta$. Thus one buyer can forbid at most one vector. There are $(D+1)^{20}>k$ choices. The entire perturbation is at most $2\sum_j\lambda_j<g/2$. By (1) and (2), both witness lists still strictly prefer their designated signs.

Give each buyer $Y_i$, the grant at the label of its winning copy and that copy's option there. A plus winner also gets its first $h_j$ small awards on each $F_j$ in a fixed order. A minus winner gets none of these. Every physical award is used at most once. Call the resulting bundle $Z_i$, and write $\sigma_i$ for the winning sign.

For any buyers $i,\ell$, including opposite choices, the two score bounds give
$$
 \begin{aligned}
 v_i(Z_i)&\ge v_i(Y_i)+S_i^{\sigma_i},\\
 v_i(Z_\ell)&\le v_i(Y_i)+S_i^{\sigma_\ell}+(2+20D)\epsilon .
 \end{aligned}
$$
The second line pays one error for the base, one for the sign copy and at most $20D$ for the small awards. This is why an **unlisted** buyer who values the two options quite differently on different labels is still protected.

## Second call. Settle all old holdings

Return the complete physical complement of $W$ and all $Z_i$ to one main piece $M$, including discarded restrictions, unselected grants, unused arms and unused small awards. Each positive row sees at least the untouched balance of $1/2$. Run the ordinary allocator on $M$ with the original fixed holdings and open positive graph, freezing null holders. The initial $N^{-10}$ shortfall is below $3N^{-8}v_i(M)$. Choose precision giving absolute error at most $\epsilon$.

Attach $Z_i$ to the **real** label won by $i$. No agreement between the two calls' matchings is required. Against open positive rivals the resulting shortfall is at most $E=(3+20D)\epsilon$, and the lead over any opposite-sign rival exceeds $\Delta-E$. Against a frozen label, the main winner can compare to its originally matched positive label. Its gain with $Y_i$ leaves a lead of at least
$$
 1/(10K)-N^{-10}-\epsilon.
$$
Null holders see no change. The chosen scales give
$$
 kE<\tau w/100,\qquad
 \min\{\Delta-E,\ 1/(10K)-N^{-10}-\epsilon\}>2w .
$$
Thus the entire $W$ fits under every required cross-group lead. For each newly closed edge use the buyer's final real label as witness. If an older edge's witness is closed in this step, follow that witness to the new one. Older guards persist since every new grant comes from $U$ and the remainder available to that rival shrinks by at least the same value. Frozen null buyers need only weak comparison since they value all of $U$ at zero.

Split $W$ between the positive groups at half rates to accuracy $1/8$ in normalized $W$ units by direct rounding. Each side receives at least $3w/16$ in its own positive rows, since $w/2\le v_i(W)\le2w$. Even summed shortfall is below the child tolerance. Frozen nulls may form a separate finished group. The two positive groups each have at least $\lfloor B/2\rfloor$ members. These are genuine disjoint children for the exact procedure.

## Query accounting

* The initial and final direct splits have $O(k)$ moments at inverse-polynomial accuracy and cost $O(k^2\log(2k))$ individual queries.
* For the $4p$ options there are $O(k)$ scalar splits, with at most $B$ constrained readers in each. With $\ell=\max(1,\lfloor\log_2(k)/100\rfloor)$ private levels and a constant number of blocks, $B2^\ell=O(k)$. Thus the cost including public readings is $O(k^2 B)$. The virtual population is created only **after** this operation. There is no factor $D$ here.
* The approximate calls at parameters $K,k$ cost
  $$
  O(K^{2.76}\log(2K))=O(k^{2.9325}\log(2k))=O(k^2 B)
  $$
  at fixed exponents. This counts the copies as separate people and includes the allocator's recursion. The twenty small components still require physical work. Combining them in a call does not omit their cost.

The [earlier compiler attempts](../compiler/common.md#cost-and-termination) cost $O(k^2 B)$ on this entrance. With $s$ people outside the largest real child, $s=\Omega(B)$ even if the frozen group is largest. Hence the division costs $O(k^2s)$ without a closure term. It fits the [phase sum](../../manuscript/sections/app4.tex#L229-L248) for worst-case $O(n^3)$ individual queries. This local substitution assumes the same approximate allocator, recorded rounding and entrance contracts as the parent. It is not an independent proof of the entire parent protocol.
