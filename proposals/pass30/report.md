# Simplifying exact cubic cake cutting

[Live report](https://chatgpt.com/space/page_0ff2af86afc08191807572433046d0fb) · Static copy from 11 December 2026

**35 net points saved provisionally.** A continuing trial can return the graph it reached, one surviving matching, the actual holdings and the cake left over. This lets the caller certify all deleted comparisons together. The history of which batches paid for the trial can disappear from the protocol. That change and its scheduling consequences account for the largest part of the saving.

The target is deterministic, complete, exact envy-free allocation under arbitrary finite nonnegative nonatomic valuations and all legal cut replies. Count every individual Robertson–Webb query, including discarded experiments. The analysis allows very expensive finite computation on the answers.

**Scope of the result.** This is a candidate against the 228-item working revision. The [available source](https://github.com/YQL-Skorpion/cubic-EF-cake-cutting-slop/tree/7e35f195a8dedc1ef86242293a5941fb7af4c7f9) is earlier. The revised paper and patch were unavailable for an end-to-end check. The substitutions below depend on its stated interfaces. The baseline stays frozen until those conditions are verified.

# Scoring the proposed change

Each point represents one net obligation removed. An obligation with one surviving use costs a full point. Editing or moving the argument saves nothing. The five scores count distinct operations, choices that change what happens next, kinds of recursive call, promises passed between stages, and mathematical inferences with independent failure modes.

| Dimension | Before | Retired | Added | After | Saved |
|---|---:|---:|---:|---:|---:|
| Protocol rules | 71 | 20 | 5 | 56 | 15 |
| Branches | 42 | 10 | 1 | 33 | 9 |
| Recursive roles | 5 | 0 | 0 | 5 | 0 |
| Handoffs | 29 | 4 | 2 | 27 | 2 |
| Proof arguments | 81 | 19 | 10 | 72 | 9 |
| Total | 228 | 53 | 18 | 193 | 35 |

The proposed decrease is 15.4% of the inventory. The execution side loses 24 rules and branches in total. The net reduction in proof arguments is nine. The same five subproblem types are needed.

## How sensitive is the target

One stricter reading charges separately for choosing the transfer path, forming signed prefix expressions, proving the mark count, proving the moment buffer, and conveying a separate per-edge witness despite the common matching. This leaves 13 fewer rules, nine fewer branches, one fewer handoff, seven fewer arguments and no change in roles. That is **exactly 30**. One more independent charge would give 29. The range measures sensitivity to counting conventions. If each added argument costs twice as much to understand as each removed one, the proof comparison alone changes from nine saved to one extra.

[Open the interactive sensitivity comparison in the live report](https://chatgpt.com/space/page_0ff2af86afc08191807572433046d0fb).

| Change | Items retired | Added | Net |
|---|---:|---:|---:|
| Fixed pairs, common graph and transfer path | 18 | 7 | 11 |
| Prefix prices | 7 | 3 | 4 |
| Single settlement and numerical bonuses | 6 | 2 | 4 |
| Refund screen and signed comparisons | 5 | 1 | 4 |
| Common selector and fixed pivot | 9 | 4 | 5 |
| Posted choices on comparable stock | 2 | 0 | 2 |
| Rounding and reserve | 3 | 1 | 2 |
| Bounded populations | 3 | 0 | 3 |

The first five changes account for 28 points. The last seven points matter for the target. Changes interact. For example, settlement can reuse the chosen matching because the price error bound is one-sided on every edge. Those rows need to be integrated together.

# The proposed protocol

An open edge joins a reader to an eligible bundle label. An old deletion remains valid when some witness beats that rival by enough to cover every possible later addition. A table entry is the row's value of the corresponding label, including any modeled credits. A matching assigns each reader one distinct label. Each connected matching-covered graph has every open edge in some perfect matching.

1. Save the entrance graph and table. Prepare two layouts, each leaving intact the hosts needed by the other. For a modeled class prepare private prices by the prefix optimization below. Pay an excessive price error immediately if it reaches the old entrance threshold.

2. In each dense layout try one child, then a second on its residue only if the first continued after fewer than K deletions. Preserve the existing setup, null, division and completion exits. Test the two stopped trials from their common entrance and take discrepancy demands over both. Either can win.

3. Use the path for compensation. Apply a common refund and share test to a failed compensation or an adverse interval recovered in the opposite layout. Failure gives a new measured discrepancy. A pass permits restoration.

4. On a significant held share, allocate the caller’s calibration cake once. A passing test keeps the selected child’s actual remaining cake, matching, and verified result. A failure uses the saved unspent account for a measured division.

5. A small held share still needs a price payment, a funded exchange or a calibrated placement. Where alternatives are available, evaluate their numerical tables, prefer a splitting successor and otherwise maximize the potential decrease. Execute only that physical payment. Use the original failure mechanism if it fails.

6. Compile real divisions with the common rounding rule. Preserve the high-rank allocator, including its two recursive calls, the prescribed follow-on division and the protected restart. Send bounded populations through the terminal procedure down to a single participant.

# 1 Fixed pairs and the cubic bound

Let K be the size at the start of a phase, k the current size with K/2 < k ≤ K, and e the number of open edges. Choose a sufficiently large absolute degree ratio D > 1000. Set

```math
L=\lceil\log_2(2K)\rceil,\quad H=\min\{h\ge1:2^h\ge L^2\},\quad
A_j=K^2/D^j,\quad d_j=\lfloor K/D^j\rfloor .
```

Enter at the first level j ≤ H with e > 501 Aⱼ, or at the terminal level H+1. A child uses the next level. Return a verified graph and matching. The caller identifies missing edges by subtraction and verifies them simultaneously. A replacement returns only its own verified set. No step continues on an unverified deletion or silently drops an unmarked rival.

**Why expensive failed trials fit.** Each active ancestor proceeded past a first child only after fewer than K deletions. Competing trials start over from the saved entrance. Thus at most HK earlier incidences are stale at any descendant launch. This is little-oh of A at level H because H grows as log log K and D to the power H is polylogarithmic. The earlier public-label audience bound therefore survives, provided descendants merge whole incoming classes and only delete edges.

Assume the revised local charge including ancestor readings is bounded by a fixed polynomial in j times K² divided by D to the power j−1. The prefix count below and the ordered transfer path fit that bound under the revised audience rules. For a large constant C the charge fits half of Wⱼ below. At most four attempted children consume the other half, including all descendants.

```math
W_j=CK^2/8^{j-1},\qquad 4W_{j+1}=W_j/2.
```

**Why the winning trial pays for it.** Use a potential computed from the graph alone. Let Rⱼ be the graphic rank of individual heavy incidences at threshold dⱼ, keeping departed vertices as isolates. Let hᵦ(i) count heavy neighbors of row i at threshold dᵦ. A certificate counted by C(G) consists of a perfect matching and a connected spanning matching-covered subgraph containing it with at most 2(k−1) extra edges. Require the revised bound C₀d on the heavy degree of every reader in a suppressed component.

```math
U_j=\min(e,501A_{j-1})+\sum_{\ell}\min(\deg\ell,d_{j-1})+\sum_i\min(h_{j-1}(i),C_0d_{j-1}).
```

```math
X_j=A_{j-1}2^{-2^{\lceil(j-1)/2\rceil}} .
```

```math
V(G)=\frac eK+\frac{\log_2 C(G)}{L}
+\sum_{j=1}^{H}2^{1-j}R_j
+\sum_{j=1}^{H+1}2^{1-j}K\log_2(1+U_j/X_j).
```

All terms are nonincreasing under deletion. Compare certificate counts only at connected matching-covered states. At a split, extend the descendant certificates by contracting their matchings and connected parts, then adding an in-tree and out-tree on the strongly connected quotient. Restriction recovers the original choices. With only O(K) edges per certificate, the logarithm of the count is O(K log K). The last sum is O(K) because the logarithms are bounded by a constant times one plus 2 to the power ⌈(j−1)/2⌉. Thus V is O(K). Comparisons of the displayed values reduce to exact comparisons of integer powers of rationals after clearing denominators.

At direct entry the first term of U sees every deletion. At an enclosed launch a preceding-public deletion is visible in the second term if its label is now light. Otherwise the label was heavy in a suppressed component, and the reader's heavy degree has only decreased. The third term sees the loss. These contributions add even if a label becomes light during the batch.

Require a comparison batch losing order min(d at the preceding level, e/K) eligible edges. At dense levels this uses a fixed degree ratio. At terminal depth it uses the maximum-degree bound at a genuine launch and a common private mate yielding the full public batch at an enclosed launch. Then X + U is at most a constant times min(Kd, e). At terminal depth use X ≤ K/2 ≤ e. A single calculation suffices for all those payments.

```math
K\log_2\frac{X+U}{X+U'}\ \ge\ K\,\frac{U-U'}{X+U}=\Omega(1).
```

A rank loss, a polynomial reduction in certificate count at dense depth, a constant-factor reduction at terminal depth, or a fresh payment of at least k edges also pays a drop of order 2 to the power 1−j. The last level only needs a drop of order 2 to the power −H.

Induct upwards. A verified lift missing at least K edges pays directly. Every other ordinary continuation consists of two consecutive continuing children. Their potential drops telescope to at least the parent’s required drop. Only this induction sees the intermediate graph. All locally substituted continuations have their own event. This requires the revised design to exclude short ordinary returns caused by intermediate interruptions.

Consequently one genuine invocation costs at most a constant times K² times its potential drop. The phase costs O(K³). Real divisions and completions contribute at most O(K) additional launches. Use the previous compilation charge of O(K²) per departing minority agent and O(k) per independently closed edge. Each named comparison closes once. Charging every agent squared phase sizes along a halving sequence gives the global bound.

```math
\sum_{\mathrm{phases}}K^3 \le n\sum_{a\ge0}(n/2^a)^2=4n^3/3 .
```

**Compensation path.** Order labels by the existing common refinement and move the withdrawing host to the end. From each original grant at position i send the next label a prefix of value i/k times the withdrawal in the attainer’s units. Each target fits the reserve cap. Every net debit is one kth of the withdrawal, up to two tested errors. No cut uses a previous incoming transfer. Each label sees at most two path edges, so the old incidence budget covers the tests. The saved hosts and original failed-transfer remedy remain available.

# 2 Private prices from shared prefixes

For h agents sharing one incoming measure, each private label must be matched to a member, so there are at most h such labels. Let x be the old deficit from the row maximum after the usual shift. For each working piece of value w > 0 optimize the following finite family. Use d free prefix values in [0,w] plus a fixed zero prefix. Each edge chooses two indices and an integer q from 0 to 4.

```math
d=2h+\min(k,h^2),\quad x'_e=\min(x_e,4w),\quad
y_e=q_e w+t_{a_e}-t_{b_e}.
```

```math
\min \max_e(x'_e-y_e)
\quad\text{with}\quad 0\le y_e\le x'_e,\qquad
y_e=4w\ \text{when }x_e\ge4w .
```

For fixed indices and integers this is a compact linear program. Resolve ties deterministically. Mark each distinct prefix once. A representative reads those prefixes and whole copies using the same marks. For q = 0 the favorable prefix comes last, and for positive q one whole copy covers the subtraction. Use exact empty and whole endpoints. This handles plateaus and gives at most six raw errors per entry. Retain the true clipped deficit in the upper numerical table, clipping only for conversion. The number of marks per working piece is at most 2k + k√k.

**Why an error funds k edges.** Take the larger optimum b over both working pieces. For a private actual table, new valuations in the common class add row and column constants followed by division by a common scale λ. Dual support slacks s therefore satisfy the following identity for suitable row and label potentials.

```math
x_{i\ell}-\lambda s_{i\ell}=z_i-z_\ell .
```

If b is positive and fewer than k edges have scaled slack at least b, encode those exceptional deficits exactly with one additional residue modulo w apiece. For every other unclipped edge use the positive part of the potential difference. All such differences use the at most 2h residues of the row and label potentials. A positive difference below 4w needs zero through four whole copies. Its deficit error is less than b. Clipped edges use four copies. This feasible solution improves the maximum on the piece attaining b, a contradiction. Hence at least k distinct actual edges have loss at least b/λ. This replaces the four-cycle compression, interpolation and digit correction.

# 3 One settlement for significant returns

Keep the front bonuses as numerical entries until paying the caller’s calibration cake C. A reader with value c for C can lose at most pc from omitting the bonuses, with p the total rate bounded by kq/4. The effective unspent account covers at least c before refund and at least θc/2 after the failed-compensation refund. The resulting total relative error 2kp/θ fits the earlier allowance. The opposite interval case has no bonus. Statistics are defined on that actual account throughout, so there is no release or recentring.

Restore any temporary transfer, keep the child’s E and its previous refunds, and divide C by one positive reference row. If all rows value C at zero, assign it arbitrarily. For every entrance incidence test the grant using

```math
\alpha_\ell=p_\ell+(1-p)/k,\qquad
|v_i(L_\ell)-\alpha_\ell c_i|\le\delta(v_i(E)+c_i).
```

A failed grant gives a statistic on the saved unspent account by centering the grant indicator against its prescribed rate on C, adding one and dividing by two. The reference gets the target exactly, so the preconversion gap is at least δ/2. On success the bonus becomes real, the common fraction cancels and the child’s E and previously measured means remain intact. The pointwise upper table lets the original assignment survive. A rival overestimate is safe. Only the assigned entry’s error needs charging.

**Witness proof.** Use an aggregate continuation tolerance bⱼ and guard Gⱼ as follows, with the usual individual entrance tolerance τ₀. Keep the old division bound aⱼ. The stronger continuation requirement applies to outputs only.

```math
b_j=8^{-j}\tau_0,\qquad G_j=4+j/(H+1).
```

Fresh payments use individual accuracy bⱼ/k and their original guard of thirty. From the time a rival is removed on a tail T until the present held E it can receive at most T outside E. In any modeled row this gives

```math
G_{j+1}v(T)-v(T\setminus E)\ge G_{j+1}v(E).
```

Follow a retired witness forward if it is also deleted. The final surviving matching is within the child’s allowance of the best surviving rival. Compute this inequality before private pooling. Pool only new private grants and preserve each label’s aggregate quota in the common measure, leaving E untouched. The incoming audit checks the actual recut pieces, so it needs no intermediate containment statement after recutting.

For continuations and graph returns the held density is one. Demand that the row error of transfer and successful settlement is O(ε) in E units, with 2a at the next level plus O(kε) below 1/(H+1). This leaves guard Gⱼ on every missing incidence simultaneously. The total continuation error is at most the child’s b plus O(kε), smaller than the parent’s b. On a measured or null second return every grant and refund lies within the first child’s tail, preserving affordability on the full original entrance. Completion has empty E and cannot enter the positive significant case.

**Precision order.** Take N = 1000k and put b = τ₀/N. Above a fixed cutoff 8 to the power H+1 is at most N. First choose the compensation tolerance θ much smaller than b divided by k⁵ times the polynomial list bound P. Next fix a global effective density floor r below the existing bottom floor and θ/4. Take ε = b/(10000k³), the signed-list error much smaller than εr, and the small-share tolerance d much smaller than εθr/(1+P). Choose stock and significance parameters in their earlier order. On a successful reserve with significant threshold e, choose the tax factor so P divided by the product of the tax and e is much smaller than εr, and take any back error much smaller than εer/k. After a failed transfer the restoration bound below controls both calibration and reserve. Finally take δ much smaller than the minimum of εer and εr/(1+4d/θ) over the branches. These choices take fixed inverse powers. No inherited gap is used to set a parent tolerance.

# 4 A common refund and a signed comparison

**Refund.** With calibration C, removed intervals X and Y, and old effective held value s, use the same account for both failed compensation and the opposite-layout interval. Take the absent second interval to be empty. On positive rows define

```math
D=c+v(X)+v(Y),\quad x=v(X)/D,\quad y=v(Y)/D,\quad
\Delta=1-\min x-\min y .
```

Move each intact host to the matched label of a minimizing row, using separate positions. Refund the corresponding minimum fraction on the union. Each holder recovers its loss and a rival receives at most its removed value. Define γ as the larger coordinate range. Since x+y ≤ 1, the spare Δ is at least γ. Rows null on this union lose nothing.

Failed compensation gives γ > θ/2 from the violated ratio. For an opposite interval ensure normalized values at least a in one named row and at most a/8 in another, with 0 < a ≤ 1. Then γ ≥ 3a/8 and Δ ≥ 7/8. The latter bound avoids using a late small gap to set an earlier density floor. To obtain the interval, align the favorable and adverse lists on the failed raw comparison before choosing the common reserve. If the modeled surplus is at least u in calibration units over at most M fragments, one has value at least a = u/M. On the calibrated exit keep the raw failure threshold and the total aligned-error allowance each at most a/16. Their sum bounds the incoming value of every surplus fragment, giving the desired reverse inequality. A conversion discrepancy can supply the interval directly.

Screen the three observable normalized shares z, zx and zy, with z = ΔD/(s+ΔD). Take zero products for D = 0. Resolve effective null rows before normalizing. If any z ≥ d and the first range is below dγ/4, all z are at least 3d/4. The product of z with the wider coordinate then has range at least dγ/2. A single screen below d times the smallest guaranteed γ divided by four therefore either yields a new measurement or implies D ≤ 2ds/Δ on every positive row. This permits restoration and the ordinary significant grant test. There is no independent size branch.

**Signed comparison.** For a signed integrand g−a on E bounded between −21 and 21, use the existing two-color rounding with the following target for the first color Y, constraining just the two readers. The absolute moment tolerance is ξ/172 in each reader’s E units.

```math
f=(g-a+21+\xi/2)/43.
```

```math
\frac{\xi}{4}v(E)\le43v(Y)-21v(E)-\int_E(g-a)\,dv
\le\frac{3\xi}{4}v(E).
```

Append 43 copies of Y to the favorable list and 21 copies of E to the adverse one. The modeled comparison survives and the true overstatement fits the signed error. Keep the ordinary reference-null test. Private endpoints stay with the two readers. Promote only the selected witness. Publishing every exploratory endpoint to every reader would threaten the bound.

# 5 The fixed pivot argument

The selector evaluates the base table and all permitted ordered pairs with both signs, or all permitted heads for a movable piece. Evaluate a table using the loss of each edge, meaning the gap between optimum and the best matching required to contain that edge. Retain edges of loss below λ. Each retained edge has a matching using only retained edges. By summing nonnegative dual slacks, every matching in this survivor graph loses at most kλ. A disconnected graph gives a division if its payment succeeds. Otherwise use the candidate with largest potential drop. Only the winner is physically tested.

**A common certificate.** Intersect the survivor graphs containing a fixed certificate. This intersection I contains its connected matching-covered spanning subgraph. Any proper nonempty set of rows of that subgraph has strictly more neighbors than rows. Equality would force a separate component. Deleting one row and one label therefore leaves a perfect matching by Hall’s theorem. Consequently any one edge, even an edge outside I, can be inserted in a matching whose other edges all belong to I. This also proves matching coverage of I.

**Three neighbors.** Suppose for all distinct labels j and l of a set J, the score difference of their holders ranges over an interval of width at most L across perfect matchings in I. A reader x adjacent to three such labels forces the score range at each of these labels to be at most 2kL.

To prove this, take another reader p at one of these labels j. Removing j leaves a connected graph. Otherwise every remaining component could have a reader matched to j, forcing one more row than label in each component despite a total excess of one. Follow a path from p to x avoiding j and stop at the first label adjacent to x. Close the cycle through x and j. It omits one of x’s other two neighbors l. In the table with scores z at j, −z at l and zero elsewhere, every matching loses at most L. Every edge extends to such a matching, so each dual slack is at most L. The alternating sum round the cycle cancels all row and column potentials. It equals the score difference between p and x up to sign and has absolute value at most kL. Vary p.

Consider indexed alternatives where only the holder-dependent score at j changes apart from a common matching term F, constants and uniformly small errors.

```math
a_j(M)=F(M)+z_{M[j]}+c_j+e_j(M),\qquad |e_j(M)|\le\rho .
```

Subtracting two tables on I gives L = 2kλ + 4ρ. Write Δ = 2kL. Suppose each candidate removes fewer than q = floor(d/1000) eligible heavy edges. On a subset S surviving one certificate, more than half of the candidate labels have lost at most 2q readers in I. If the size of S exceeds 4k/(d−2q), these labels together have more than 2k incidences. One row sees three. Hence some label j loses at most 2q original readers and has surviving range at most Δ.

**Wide signed exchange.** There are order d eligible private heavy labels with score range at least R. Take γ = R/(100k) and let λ, the base threshold η and the whole-matching error ρ each be at most R divided by 10⁶(k+1)⁴. Unless the base graph already pays a bulk deletion or splits, there are order d heavy labels with no losses. Fix one of them h as pivot. Use the original median m at each clean label.

Call a clean partner j bad if every matching of the base survivor graph satisfies the next inequality.

```math
|(z_{M[j]}-m_j)-(z_{M[h]}-m_h)|<\gamma .
```

Differences between any two bad partners have range below 4γ. A row seeing three would force range at most 8kγ, contradicting cleanliness and width R. Thus there are at most 2k/d bad partners. Since d is K divided by a polylogarithmic factor, there are order d good partners for the same sign. With signed scores y and medians μ each has a base matching P with

```math
y_{P[j]}-y_{P[h]}\ge \mu_j-\mu_h+\gamma.
```

Now F is the base matching weight minus the score at h. For a nearly flat surviving j obtained above, an original lower-half reader remains. Thus every surviving holder at j has score at most μⱼ + Δ. In the individual j-candidate graph, at least one upper-half edge at h survives. **Insert just that edge** using Hall’s theorem. Every other edge comes from I, so the resulting matching is in the individual graph. The witness P beats it by at least γ − Δ − kη − 2ρ, greater than kλ. This contradicts its survivor loss bound. The pivot median need never survive in the full intersection.

A certificate therefore survives at most 4k/(d−2q) of order d alternatives. Double counting supplies a fraction O(k/d²) of certificates surviving some alternative, at most K to the power −1/2 in a sufficiently large phase. This is the polynomial drop required in section 1. The pivot is only used in this proof.

**The other cases still count.** With a flat mate, use the widest score gap g/k or larger and retain heavy connectivity through whole incoming classes unless rank drops. A mixed label paired with a mate of range below g/(100k) exposes at least half its readers by favoring the smaller color. At terminal depth pick the side of a mixed label used by fewer original marked matchings and a base matching with that holder. Its label assigned to a global score minimizer is a distinct mate. No competing matching has a better mate term. At least half the original certificates disappear. These are existence proofs for the common numerical selector.

For a movable piece the same intersection calculation applies with F the base table. The original top-up hypotheses supply at least d/2 small nonpendant readers at each head, all nonpendant scores bounded by R/100, and a largest absolute score g ≥ R at a protected pendant edge. If no rank drops, protected edges survive everywhere. A nearly flat head consequently has every original score bounded by u = R/100 + Δ. Its survivor matchings are within kλ + 2u + 2ρ of the base optimum. At the extreme head, both a protected and a small nonpendant edge still have such matchings. A positive extreme forces bulk loss of all small holders. A negative extreme forces loss of the protected edge. Both contradict the hypothesis of no event. This protected-edge argument remains charged.

# 6 Posted choices for comparable stock

For a mixed front with arm values P and Q, choose a threshold c with every reader’s score P−Q at least α away from it. On the back label require absolute score at most b ≤ α/(8m), where m pairs are used. The reference score is zero. Absence of an absolute neutral mate supplies the earlier disagreement for the angle construction.

At the calibrated exit post max(P,Q+c) on the front and min(P,Q) on the back. Optimize the matching on this one table. Give the actual front holder its preferred arm and send the other to the back. Credit the front column by c when Q went there. This is a numerical column constant, possibly negative, in every complete matching.

The winning matching reaches its posted weight. Any other realized matching is at most its posted weight plus mb and loses at least α for a wrong front bit. The common column credits cancel. A wrong bit therefore costs at least α−mb in actual assignment loss. This uses the same inequality as fine stock. Keep the reorientation error allowance, and choose the relative scale of the comparable trigger large enough to cover whole-matching movement before choosing the final stock precision.

# 7 Common rounding for real divisions

Round a fixed-order batch of ⌈k^(1/40)⌉ colors at a time. Use one continuation color representing every remaining target. For a set J of remaining rates write h for each rate divided by the sum over J, with a uniform choice at zero denominator. If K is the remaining set after removing a batch, set p equal to its combined conditional rate. The identity below includes the zero cases.

```math
p h_j^K=h_j^J\qquad (j\in K).
```

If the original rates span dimension d, the new continuation targets span at most d+1 because the denominator is common and the zero set adds at most one dimension. Preserve a maximum-volume basis of these targets as continuation moments. Cramer's rule bounds coefficient magnitudes by one. With m colors use per-moment tolerance equal to the old tolerance divided by 2m(d+2). The cumulative error then fits the old ordinary and designated allowances.

Use the earlier few-switch theorem for constant surrogate densities on recorded cells. With D moments it leaves at most 2D cells with switches and 4D active cell-color incidences. Restore fractional surrogate lengths there and refine privately by weighted medians of half-value marks. On either side the aggregate active mass shrinks by a factor at most 3/4. Reapply the switch theorem and publish only changes of color and remaining active boundaries. At low rank the depth floor(log₂(k)/100), at least one, allows a constant number of blocks for inverse-polynomial accuracies. Keep the ordinary prefix failure test.

For R representatives below k^0.95, the constraint count per batch is O(bR) with b the batch size, using the revised bound on the dimension of the rates. With doubling budgets ending at a final count R★ and persistent refinements the previous charges sum to

```math
O(kbR_*(k/b+R_*))=O(k^2R_*).
```

At the final high-rank reserve use two equal target colors with mass tolerance 1/8 in every positive row. Each side gets at least 3/8 of the reserve. Use the original accuracy with a sufficient constant margin for that value. All retired edges were protected against the entire reserve. This eliminates a final separate proportional allocation. The restart proof, cleanup and both high-rank children remain.

# 8 Uniform bounded populations

Use the genuine bounded terminal procedure also with one and two people, preserving null and prescribed-division priorities. With one positive row the representative is the reader, the sole matched deficit is zero, and equal stock gives the ordinary empty-calibration completion. No nonconstant pair is requested. With two positive rows a connected matching-covered graph is the complete two by two graph. The two labels supply a four-cycle and opposite positions, including when the intermediate path has length zero. The alternating weight changes by twice the absolute difference. A transfer is one half-weight step. A paid deletion leads to the ordinary graph division.

This saving of three points requires routing every such input through the same rule, including solver leaves. The market with one positive buyer must accept one unit of demand using the original population parameter. If even one direct singleton output survives, restore its branch to the inventory.

# What survived the checks

The frozen scorer reports 53 retirements and 18 additions. The four partly retired items for the budget, the statistic, the fee cap and the cycle proof remain counted. The baseline fingerprint begins with 582df3624e4e. The score is marked conditional.

- All 6,785 connected matching-covered labeled four by four graphs passed 108,560 edge insertions and 1,572,168 three-neighbor inequalities with ternary scores.

- All 786,432 three-agent predecessor, current and successor graph chains in the cutoff test passed the public-incidence inequality. There were also 140,943 prefix arithmetic examples, 37,044 refund cases and 5,000 one-pair posting tables.

- A separate two-pair test checked 209,382 matchings across 5,000 tables with nonzero back errors, including 130,352 with wrong choices. All satisfied the bound. Another 23,760 exact numerical checks covered the witness inequality and cancellation of numerical bonuses even with calibration value far larger than the residue.

Finite tests verify local identities. They cannot establish coverage of all nonatomic inputs or all paths through the protocol.

## Two shortcuts that failed

**Dropping the opposite layout.** Take a terminal equal-stock example with uniform representative, empty calibration and equal grants inside one working piece. Perturb two other readers identically, increasing density by ε on the final half of a common label’s grant and decreasing it by ε/(k−1) on the final halves of the other grants. Total stock readings stay fixed. Both strictly prefer one label. The modeled assignment is complete, and no untouched host outside that working piece detects the discrepancy. A single-layout rule retaining that assignment and seeking an intact witness only outside it can fail. This is a local counterexample to that rule.

**Making a flat schedule cheap by adding tiny connectors.** In a dense matching-covered core with h interchangeable leaf labels, activating a two-edge path can connect a new reader to the core at every leaf. A cost argument based on losing contact with that core can spend the same contact again at the next activation. One construction forces h(h/2−1) restrictions. A balanced version gives h(log₂ h−1) restrictions even when every selected label loses half its readers. The graph histories were checked at h = 4, 8, 16 and 32. This rules out that accounting argument, without a general lower bound on flat protocols.

# Inventory changes by section

The codes below allow a direct comparison against version 1. A means rules, B means branches, R means kinds of recursive call, I means handoffs and P means arguments. Retire an item only if every original use is covered. Keep I.budget, I.stat, I.fees and P.cycle for their surviving uses. No R item changes.

**Section 1**

- Remove `A.scales`, `A.quota`, `I.weight`, `A.early`, `B.early`, `I.memo`, `I.winner`, `P.early`, `P.overshoot`, `P.reject`, `P.product`, `A.cap`, `B.cap`, `P.cap`, `A.replay`, `I.list`, `A.deputy`, `P.lastPublic`.

- Add `A.fixedratio`, `A.twocalls`, `I.two`, `P.all`, `P.split`, `B.big`, `P.scale`.

**Section 2**

- Remove `A.cycles`, `A.skeleton`, `A.grid`, `B.store`, `P.size`, `P.grid`, `P.cycles`.

- Add `A.expression`, `P.realize`, `P.anchor`.

**Section 3**

- Remove `A.install`, `B.measured`, `P.install`, `A.release`, `B.fee`, `P.release`.

- Add `P.direct`, `I.accuracy`.

**Section 4**

- Remove `A.opposite`, `P.opposite`, `B.bite`, `A.dyadic`, `P.dyadic`.

- Add `P.fragment`.

**Section 5**

- Remove `A.median`, `A.simple`, `A.signs`, `B.range`, `B.pendant`, `P.median`, `P.path`, `P.half`, `P.count`.

- Add `A.best`, `P.sharedcount`, `P.bad`, `P.insert`.

**Section 6**

- Remove `A.joint`, `P.joint`.

- Reuse existing items without additional charges.

**Section 7**

- Remove `A.exceptional`, `P.exceptional`, `A.proportional`.

- Add `A.batch`.

**Section 8**

- Remove `A.short`, `B.two`, `B.single`.

- Reuse existing items without additional charges.

## Decision before promotion

Check the revised manuscript for a short ordinary return through a monitored split, heavy selection based on individual degree, and availability of the common terminal mate. Verify host geometry, recutting and true costs of all ancestor readings. Confirm both trials enter the discrepancy maximum, every candidate table is already readable, and whole-matching errors fit the changed thresholds. Finally audit the bounded solver leaves and all discarded work. The 35 points are a useful integration target until those checks are complete.
