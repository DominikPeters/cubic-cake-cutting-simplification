# One prepared base and one physical division

**Result.** The compiler can keep all $k$ agents together until it returns an actual division. If it needs more representatives than a proposed split can pay for, it prepares a stronger split on a common reserve. It can discard the old partition, even when that partition came from graph components. The eventual division pays for all earlier attempts. No child inherits a division to perform or a bill for work already done.

The two offer families still serve a purpose. Their true supported assignments turn a small separation of valuations on the old piece into a fresh margin in units of the new reserve. The unused offers return to the ordinary base rounding pass. The construction needs neither a separate cleanup pass nor a second kind of recursive compiler call.

This is a local replacement for [compiling a fractional division](../../manuscript/sections/app5.tex#L636-L773) and [charging the result](../../manuscript/sections/app3.tex#L434-L457). It assumes the [private-block lemma](../../manuscript/sections/app5.tex#L315-L333), [batch rounding](../next/division.md#audit-of-common-rounding), the [running statistic](rounding.md) and the [high-rank exit](ballots.md). The main protocol can accept any valid physical division. As with the original high-rank exit, this procedure does not guarantee an externally mandated partition.

## One contract

Keep $k$ and $N=1000k$ fixed throughout the compiler call. On the current residue $U$, normalize each positive valuation by $v_i(U)$ and denote it by $\mu_i$. Write $p$ for the number of positive agents. A null agent values all of $U$ at zero. Return immediately if every agent is null. Use the original direct rounding below the constant population cutoff. Make all numerical choices deterministically in a fixed order.

At every new $U$ maintain these [two inputs](../../manuscript/sections/app5.tex#L63-L84) on the same old holdings and open graph.

- A fractional target has a proper partition, matching, margin $\beta$, and constant spare rate $S\ge\beta$. Its rates have span $O(H+1)$ and are recorded on a finite physical partition. In positive rows the internal shortfall is at most $N^{-12}\beta$, and the advantage over an open outside rival is at least $4\beta$. A null row holds an actual favorite.
- A separate unspent allocation is available if the target is abandoned. It has a matching and at most $O(H+1)$ named refund rates leaving density $w\ge r_*>0$. After the refunds its shortfall is at most $N^{-8}\int_U w\,d\mu_i$ on **every** open edge in each positive row. Each null row still holds an actual favorite. These are the conditions for the high-rank exit.

The initial inputs are supplied by the [physical plan constructions](../../manuscript/sections/app5.tex#L53-L121) and the genuine unspent account. Fix absolute inverse-power lower bounds $\beta_0$ on the initial margin and $s_0\le 3/4$ on the initial spare, for example $s_0=\min(\beta_0,3/4)$. After every successful restart the new spare will be at least $3/4$ and its unspent allocation will be refund-free. No promise is made about the size of a normalized gap inherited by simply restricting a statistic to a new piece.

An attempt uses the positive and frozen labels of the **prepared target matching**. The unspent matching, including its choice of null labels, is used on restoration for the high-rank exit. Never mix the two choices. Neither a proposed partition nor a speculative assignment closes an open comparison.

## Precision and control

Let $P_0=L_0(k+2)$ with $L_0\ge1000$. Fix $\Lambda=P_0^{-D_0}$ once per compiler invocation. Use throughout

$$
 \gamma=\frac{\Lambda^{15}}{P_0^3},\qquad
 \eta=\gamma\Lambda^{10},\qquad
 \delta=\Lambda^5\eta,\qquad
 d=\frac{\eta}{P_0^9},\qquad
 g=\Lambda^3\eta .
$$

Take $D_0>10$ large enough that

$$
 \Lambda^{15}\le\beta_0,\qquad
 20k\Lambda\le s_0,\qquad
 16k^2\Lambda^{10}\le\min\{1/4,N^{-12},\tau_{\rm next}/10\},
$$

where $\tau_{\rm next}$ is a lower bound on the desired relative child tolerance, tightened if a summed allowance is required. These choices have absolute exponents. Use the same margin lower bound $\Lambda^{15}$, spare lower bound $s_0$ and normalized accuracies on every later $U$. This keeps the exponent independent of the number of restarts.

1. Prepare the target as below. For a largest positive part $C$ let $s=k-|C|$. Begin with a budget $8(s+1)$, one positive row on the list, and a running statistic $Q=1/2$. Try the ordinary group reserves and base grants. Success returns the actual division.
2. A failed batch appends one reader and updates $Q$. Retry that batch unless the stopping rule or budget intervenes. At overrun with $t$ listed readers, discard the attempted allocation on $U$, take a snapshot of the list and $Q$, set budget $2t$ and run an offer attempt on the same prepared base. At another overrun on the same $U$, repeat this step. The list and running statistic persist through all attempts on that $U$.
3. Before another cut, if the list has reached $k^{0.95}$ readers, give the high-rank exit priority. Restore the unspent allocation on the current $U$. Take a central gap of the latest listed means and a largest subgap left by all positive means. Its width is at least $d/(k+1)$, with at least $\lfloor |\mathrm{list}|/2\rfloor$ agents on either side. Apply the [ballot rounds](ballots.md) to these physical means and return their division.
4. A successful offer attempt commits the actual awards and keeps just one common piece $W$. It creates a new ordinary target and unspent allocation there. Clear the old list and $Q$, set $U=W$ and return to step 1. The population and all open edges stay unchanged.

Only step 4 changes the current restore point before a real division. All earlier physical grants that were already fixed remain fixed.

### The list used by the control rule

Use [the online update](rounding.md) with $M=8(k+1)$, ordinary moment tolerance $e_o=\eta/(4M^2)$ and fine tolerance $e_f=\delta/(4M^2)$. Impose error at most $e_f/4$ on every listed reader for each new batch. Test every positive reader to $e_o$. Keep the normalization on the entire current $U$, even during the later base pass on a subset.

On failure the test supplies a recorded signed function $F$ on $U$, with $|F|\le1$, extended by zero off the current remainder. For a color of conditional rate $a$ and moment weight $u$, the function on that remainder is $u(\mathbf1_Y-a)$ where $Y$ is the physical color. The failing row has absolute integral above $e_o$, each listed row at most $e_f/4$. Update $Q$ by adding $jF/(4k^2)$ for the first $0\le j<k$ that puts the new row's mean more than $e_o/(10k^2)$ from every old listed mean before the update. Each old mean excludes at most one choice. With fewer than $k$ updates, $Q$ stays in $[1/4,3/4]$ and total drift of a listed row is at most $e_f/16$. The separation stays at least $e_o/(20k^2)\ge d>\Lambda\eta$. Only publicly read physical endpoints enter the update.

When a menu is already under construction, its rates use the fixed **snapshot**. New readers added during an attempt need only ordinary accuracy on earlier batches. The next whole attempt gives every new snapshot member the fine guarantee from the first batch.

## One prepared base

Use the [usual preparation](../../manuscript/sections/app5.tex#L643-L649) for both types of attempt. Freeze the null labels. Rematch in each positive part, add supporting prices within each part and the additional constant rate $\beta/(8k)$ to each positive label. Call the resulting rates $a_j$. The prices cost less than $\beta/8$ in total, and the positive-label addition at most $\beta/8$. Thus the prepared constant spare

$$
 S'=1-\sum_j a_j \ \ge\ S-\beta/4\ \ge\ 3s_0/4
$$

covers $4p\Lambda+k\gamma$. The matching is exactly supported inside each positive part. Every open comparison to another part or a frozen label has advantage at least $\beta/(20k)$. This weaker bound matters when the frozen label formerly belonged to the same part. Consequently the prepared matching is supported on the **entire** open positive subgraph. Each such comparison includes its fixed old entry as well as the prepared grant.

For an attempt reserving a total constant rate $x$, put

$$
 b_j=a_j+(S'-x)/k .
$$

The common addition preserves every comparison. With $q$ group reserves in an ordinary attempt, take $x=q\gamma$ and round a color of constant rate $\gamma$ for each group together with the $k$ base grants. Any frozen reserve may go to a frozen label. With ordinary errors at most $\eta$, the internal shortfall is at most $2\eta$, the actual reserves have values in $[\gamma-\eta,\gamma+\eta]$ in every positive row, and the pre-reserve outside advantage is at least $\beta/(20k)-2\eta>20\gamma-2\eta$. This covers the whole rival reserve and gives $2\eta/(\gamma-\eta)\le\tau_{\rm next}$. Null rows see no change. The division is now complete.

## Offer attempt

Use the same $a_j$, with $x=\gamma+2p\Lambda$ instead. Take the midpoint $c$ of a central gap of the $t$ snapshot means. At least $\lfloor t/2\rfloor$ lie on each side at distance at least $d/2$. The snapshot statistic is $Q_0$. Add a common reserve color of rate $\gamma$ and $p$ offers of each family with rates

$$
 f^\pm=\Lambda(1\pm(Q_0-c)/4).
$$

These rates and the $b_j$ sum to one. The extra functions add only a constant to the span. Round the reserve $W$ and all offers **before any base grant**, making a batch boundary between the offers and the base. Carry the pending base grants through the continuation moments of the ordinary batch rule. Every positive row has $\mu_i(W)\in[\gamma-\eta,\gamma+\eta]$. Scale each positive row's readings by

$$
 c_i=\gamma/\mu_i(W)\in[1-2\Lambda^{10},1+2\Lambda^{10}].
$$

In these units every row values $W$ at $\gamma$. Dividing by $\gamma$ gives its next normalized units.

### Choosing one offer per positive agent

For each family separately solve a complete maximum-weight assignment in scaled units to all positive agents. Use subtractive support prices with minimum zero, by negating and translating [additive prices](../../manuscript/sections/prelim.tex#L72-L105). The spread of each family's values in one row is at most $4\eta$. Each price is therefore at most $4\eta$ by comparison with a zero-price offer. The best net value lies between the raw value of a zero-price offer and the largest raw value.

Every snapshot reader was served finely throughout. For such a reader the difference of the two best net values lies within $4\delta$ of

$$
 c_i\,\frac{\Lambda}{2}\left(\int_U Q_0\,d\mu_i-c\right).
$$

At least $\lfloor t/2\rfloor$ have difference greater than $g$, and as many below $-g$, since $(1-2\Lambda^{10})\Lambda d/4-4\delta>g$. Shift all plus prices by the midpoint of a widest subinterval of $[-g,g]$ with no positive reader's net difference in its interior. Each positive agent takes her assigned offer in the preferred family. These offers are disjoint. Each agent weakly prefers her net offer to every selected offer and leads every selected offer of the other family by at least $g/(p+1)$. Both signs still occur at least $\lfloor t/2\rfloor$ times. The final offer prices have range at most $4\eta+g$.

The offer graphs are complete regardless of which old labels a row compares. Assigning the selected offer to a physical label waits until after the true base rematch.

### Splicing the unused offers into the base pass

Let $Y$ be the actual remainder after removing $W$ and **all** offers. Let $L$ be the union of the unselected offers, determined once for all rows by the two assignments and sign choices. Use the conditional base rates on the disjoint union $Y\sqcup L$ given by

$$
 H_j=\mathbf1_Y\frac{b_j}{1-\gamma-2p\Lambda}+\mathbf1_L\frac1k .
$$

Every label, including a frozen label, has rate $1/k$ on $L$. Its total value may differ greatly between readers. There is only one physical $L$. Keep the list and the original normalization on $U$. Finish the ordinary batch algorithm with these $k$ pending rates and no additional cleanup allocation.

Here is the error calculation. At each early step the continuation probability times a pending conditional rate equals that rate's previous conditional value, including the [zero-denominator convention](../next/division.md#audit-of-common-rounding). A maximum-minor basis of those future rates expresses each rate with coefficients of absolute value at most one. There are fewer than $M$ basis elements. Hence each accepted step changes the expected mass of any pending color by at most $M e_o$, or $M e_f/4$ for snapshot readers. Immediately before adding $L$ the remaining rates are $b_j/(1-\gamma-2p\Lambda)$ on $Y$, because the total of the base rates is this positive constant. The new targets satisfy the identity

$$
 \int H_j\,d\mu_i=\int_Y \frac{b_j}{1-\gamma-2p\Lambda}\,d\mu_i+\frac{\mu_i(L)}k .
$$

The last term is the same for every label in row $i$. Late batches obey the same error bound on $Y\sqcup L$. Direct assigned colors use their individual moment tests. There are fewer than $M$ accepted batches altogether, since there are $1+2p+k$ colors before the splice. The actual base grants $G_j$ consequently satisfy

$$
 \left|\mu_i(G_j)-\int_U b_j\,d\mu_i-\frac{\mu_i(L)}k\right|\le\eta.
$$

The same summation gives error at most $\delta$ for snapshot readers on every early color. No fine guarantee on previously accepted colors is used for a reader added later. All failed late tests can use the same signed update on $U$, with zero extension off the current remainder.

The rates $H_j$ have span at most one greater than that of the $b_j$, by restriction to $Y$ and adjoining $\mathbf1_L$. All seams and actual award boundaries used in this splice are public. Reusing the offer material once in the base pass preserves the physical partition. The selected offers, $W$, and $Y\sqcup L$ are disjoint and cover $U$.

## The true supported target on the common reserve

Take the table of old holdings plus $G_j$, in scaled units. The prepared matching has shortfall at most $4\eta$ against any open positive label. Indeed the added common term $\mu_i(L)/k$ cancels, and scaling is by at most two. [Rematch and support](../../manuscript/sections/app5.tex#L49-L52) in the actual table over all positive agents and their open positive labels. The old matching is feasible. The optimum's shortfall and nonnegative supporting prices $u_j$ are at most $4k\eta$.

Attach each agent's selected offer to her newly matched label. Write $h(j)$ for its subtractive offer price. Translate $u_j-h(j)$ to minimum zero over all positive labels, giving $\pi_j\in[0,(4k+6)\eta]$. Set $\pi_j=0$ at frozen labels. On $W$ use constant rates $\pi_j/\gamma$. For a positive rival the scaled price-adjusted advantage is the sum of the true supported base advantage and the true net offer advantage. Both are nonnegative. For a rival of the other family, in the new normalized units the sum is at least

$$
 \frac{g}{(p+1)\gamma}=\frac{\Lambda^{13}}{p+1}>4\Lambda^{15}.
$$

These comparisons use the actual rounded values. The rounding error need not be smaller than $g$.

For a frozen rival the old advantage in $U$ units was at least $\beta/(20k)$. The two rounding errors lose at most $2\eta$, and the rematch loses at most $8k\eta$ more on returning to the original units. The selected offer and nonnegative price of the positive label can only help. The remaining advantage satisfies

$$
 \frac{\beta}{20k}-(2+8k)\eta\ge\frac{\beta}{40k}
 >4\Lambda^{15}\mu_i(W),
$$

using $\gamma\le\beta/P_0^3$ and $\mu_i(W)\le\gamma+\eta$. A null reader keeps her actual favorite.

The two signs and any frozen group thus give a new ordinary fractional target with $\beta'=\Lambda^{15}$. Its spare is at least $1-k(4k+6)\Lambda^{10}\ge3/4$. Before paying these virtual prices the actual matching has shortfall at most $(4k+6)\Lambda^{10}$ in $W$ units and provides a refund-free unspent allocation. Every positive row values $W$ positively. Each null row stays null. Old closed comparisons remain protected because all additions come from the former residue. The new target has constant rates. Neither old offer prices nor former group assignments have to be communicated to a child.

## Cost and termination

List all triggering list lengths $t_1,t_2,\ldots$ in chronological order. On the same $U$ the next overrun exceeds $2t_i$. After a successful offer attempt the new largest positive group leaves at least $\lfloor t_i/2\rfloor$ agents outside it. The next triggering length then exceeds $8(\lfloor t_i/2\rfloor+1)>2t_i$ even after the list resets. The lengths never exceed $k$, so there are $O(\log(2k))$ offer attempts. Between overruns a failed batch increases the list length and every accepted batch finishes at least one color. A new residue arises only after a successful offer attempt. This proves termination.

Let $a$ count agents outside the largest group of the **actual** division, counting the frozen group among all groups. The sum of peak list lengths over attempts is $O(a)$.

- On ordinary success with a largest positive group, the final peak is at most $8(a+1)$. The last triggering length, if any, is at most $2a+1$. A successful offer attempt has peak at most $2t_i$. Sum the geometric series over these and the failed attempts.
- If the largest group at ordinary success is frozen, $a=p$. If the initial target had a largest frozen group the initial budget exceeded $k$, so there was no overrun. After any overrun the fixed number of null rows is below $t_i/8$ and both positive signs of a successful replacement have size at least $\lfloor t_i/2\rfloor$. Thus this exit never follows a successful replacement. Only positive agents join the list.
- At high rank the sum of these peaks is $O(k^{0.95})$. Both sides of the chosen physical gap have $\Omega(k^{0.95})$ agents, even if the frozen group is largest. The [ballot exit](ballots.md) also costs $O(k^{2.95}+ke)$, where $e$ counts newly closed incidences.

For an attempt of peak list size $R$ use width $b=\lceil k^{1/40}\rceil$. The [batch charge](../next/division.md#audit-of-common-rounding) is $O(kbR)$ per batch with $O(k/b)$ successes and at most $R$ failures. The one extra batch boundary is harmless. Since $bR=O(k)$ up to the high-rank stop, $O(k^2R+kbR^2)=O(k^2R)$ bounds this attempt. The last failing batch pays at the pre-insertion count. Every change of $U$ reuses the published seams of $W$. A running statistic with many jumps has all breakpoint values recorded. The private-block and direct rounding algorithms charge the fractional cells after vertex reduction, independently of the number of such seams. Take a recorded endpoint at an exact seam and preserve the same physical cut on plateaus, as in the [ordered-piece rules](../../manuscript/sections/app5.tex#L8-L20).

The total charge for this compiler invocation is $O(k^2a+ke)$ individual Robertson–Webb queries. The [phase sum](../../manuscript/sections/app4.tex#L229-L248) applies with no charge to another division. No abandoned target contributes to the graph count. The [certificate injection](../../manuscript/sections/app5.tex#L191-L201) uses only the actual matching and the descendants' subgraphs.

## Scope of the simplification

The call that prescribes a further split for the largest child is absent, including at [bounded dispatches](../next/leaves.md). The replacement can reassign agents across the first proposed groups before any division. It makes the first actual division pay the entire invocation. Merely executing the old child call inside a loop would not give this result.

The stronger internal target, minority guarantee, offer assignments, reallocation of unused offers and actual base rematch remain necessary in this argument. In particular the splice saves a separate physical pass, while the mathematical duty to account for every unused offer remains. This local argument assumes the other physical and main-protocol lemmas. It does not verify the complete protocol.
