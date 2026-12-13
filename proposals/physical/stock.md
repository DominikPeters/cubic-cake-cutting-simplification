# A single placement rule by testing all possible grant tables

**Result.** The trial can choose one set of sites, post one debit mark per site and incoming measure, realize the returned matching by a permutation, and offer every permutation at either payment. This same procedure serves genuine and enclosed launches, including empty and partly null cutoffs. It never constructs threshold bits, cycles, designated angles or a list of movable heads. The proofs that suitable sites exist still use those arguments. This is a reduction in the number of protocol decisions at the cost of a very large finite computation.

Use the [paired schedule](../two-child/schedule.md), [audit](../two-child/settlement.md), [reference-held probe](../compiler/precision.md), [signed proof](../compiler/progress.md) and [frozen audiences](../compiler/queries.md). The comparison here is against [the compiler pass](../compiler/README.md), before any other substitutions. The [physical failed-withdrawal rule](refunds.md) also fits. This note concerns placement and its interface to those procedures. It gives no independent proof of the surrounding protocol.

## 1. One stock and one set of marks

Use the same entry graph, reference $r$, classes, size $F$, pair count $m$ and [median and promotion cuts](../../manuscript/sections/app5.tex#L850-L887), including the entrance checks and endpoint reuse. In the modeled class $H$ containing $r$ use $r$'s incoming measure on the working slot. This is an allowed representative when a class is selected. If it is suppressed the incoming class keeps that very measure. At terminal depth $H$ is everyone. This choice does not require the stock reference to be a high-degree reader in an enclosed call. Let $w_i$ be the original public median, $C$ the ordinary cutoff prefix and $c_i=v_i(C)$.

Take the least $b\in[0,q]$ satisfying both conditions below.

- At least $800m+50$ original public pieces $V$ satisfy $|v_i(V)-w_i|\le b c_i$ in every incoming row. Call those originals eligible.
- Every unpromoted local backup satisfies $|v_i(V)-w_i|\le4b c_i$ at its recorded home and destination readings.

These are closed scalar inequalities, meaningful also at zero. The original early pieces and the $4q$ promotion argument prove feasibility. Consequently eligible pieces differ by at most $2b c_i$, and a backup differs from one by at most $5b c_i$ where required. Take eight distinct eligible originals for the two working slots, two payment hosts, two comparison spares, discrepancy host and probe host. Leave home backups and replacements outside the sites below. There are at most $200m$ replacements, chosen after the site pieces. The two ordinary home passes suffice.

Use as candidate stock all public pieces, including promoted ones, except for those fixed special hosts. Take the two ordinary debit marks, one on each working slot $W$, for **every** candidate in each distinct incoming measure. A debit is $F+\delta_{\rm raw}-v_i(V)$, between zero and $2\delta_{\rm raw}$. Use one recorded endpoint for an identical mark on the same slot. Write $d_{iV}$ for the new representative's reading of that prefix on the slot under consideration. Check all newly required readings by the usual entrance tests. No bases have been cut.

Keep the [powers](../compiler/precision.md#a-simultaneous-choice-of-tolerances) $N=1000k$, $\sigma=N^{-B}$, $B\ge81$, $P=\sigma^{-1}$, $\epsilon=\sigma$, $q=\sigma^{34}$, $e_{\rm back}=\sigma^{46}$, $e_{\rm in}=\sigma^{65}$, $\eta=\sigma^{125}$, $\delta_{\rm raw}=\sigma^{260}$. In one further eligible host already counted above mark and publicly read the fixed prefix $Z$ with
$$
 H_C=c_r,\qquad u=e_{\rm in}/N^6,\qquad J=16k,\qquad a=u/J,\qquad v_r(Z)=aH_C .
$$
For a zero target the prefix is empty. It stays intact in both layouts.

### A scalar precision choice

The single search below includes an integer $0\le s\le68$. Use
$$
 e=\sigma^{4+s},\qquad K_t=\sigma^{-24-s},\qquad \chi=\sigma^{33+s},
 \qquad N^{12}b\le\chi,\qquad
 \lambda=\sigma^6 e/4,\qquad \xi=\epsilon\lambda\sigma^{12}.
$$
Here $K_t$ multiplies demands, $e$ controls the small held tail, $\lambda$ is the held-share threshold and $\chi$ the trigger. Keep $\omega=\sigma^{300}$ for share tests and $\delta=\sigma^{310}$ for the final calibration grant. Set $C_3=2$ and $\mu=4C_3 P\chi$. For every such integer,
$$
 K_t\chi=\sigma^9,\qquad P/K_t=\sigma^{23+s}\le\epsilon\lambda,
 \qquad \mu\le\epsilon,\qquad
 P/K_t+\xi+30b\le\sigma^{17}.
$$
These are the [ordinary precision inequalities](../compiler/precision.md#bounds-for-every-population), with extra room on post errors for [physical restoration](refunds.md). The smallest share, payment tolerance and setup tolerances stay inverse-polynomial. No child gap enters these choices.

### One payment test

For a normalized numerical table $A$ on the frozen entrance $G$ let $W(A)$ be optimal matching weight and
$$
 S(A)=\sum_i\max_{\ell\sim i} A_{i\ell}-W(A).
$$
Set $\kappa=\sigma^{200}$. Keep an alternative if $k(S(A)+\kappa)\le1/4$. Its candidate successor removes exactly the edges of assignment loss at least $\kappa$. By the [support and raising argument](../../manuscript/sections/prelim.tex#L72-L108) this inequality suffices for affordable support after raising all marked entries by $\kappa/k$. In fact the total row shortfall at any optimum is $S(A)$ and raising increases the sum of row maxima by at most $\kappa$.

After the affordability test a splitting successor always qualifies. Otherwise use the entire expression already summed in [the schedule](../two-child/schedule.md#counting-retained-payments),
$$
 \Gamma_j(G,G')= S_j(G,G')+\frac{|G|-|G'|}{K}
       +\frac K L\log_2\frac{|G|}{|G'|},
 \qquad \Gamma_j\ge 10^{-9}w_j .
$$
Here $|G|$ counts edges, $S_j=w_j(p/d_j+R_j(G)-R_j(G'))+L^{-1}\log_2(\mathcal C(G)/\mathcal C(G'))$, $p$ counts removed incoming-public edges, $R_j$ is individual heavy rank, $\mathcal C$ counts certificates and $L=\lceil\log_2(2K)\rceil$. For a bounded direct terminal take $K=k$, $w_j=d_j=1$. A single removal then suffices, since every label is public in a genuine connected matching-covered graph with $k>1$. A retained edge extends within the successor. All graph tests are finite calculations, including the logarithm comparisons by clearing rational denominators and taking integer powers. Call an affordable table meeting the split or score condition **successful**.

Increasing the set of removed edges cannot spoil qualification. A disconnected graph cannot reconnect and each term of the score is monotone under further deletions. Thus a guarantee at any larger loss threshold transfers to this one. In particular use the [signed argument](../compiler/progress.md) at its own threshold $\Lambda=\chi/(6.4\cdot10^9(k+1)^5)$, then pass to $\kappa\le\Lambda$. There is no requirement that the host error be as small as $\kappa$. The needed $20kb\le\Lambda$ follows from $N^{12}b\le\chi$. The supported slack $\kappa/k$ is above $\sigma^{320}$ as required in the compiler precision audit.

## 2. The numerical search

Select $4m$ distinct candidate pieces, called arms, and $4m$ sites, one label per site with repetitions allowed. Every arm and site is used once. The two layouts use the same sites. Each placement $\pi$ is a permutation of the arms onto the sites. Let $F_{i\ell}(\pi)$ be the sum of their raw incoming values in row $i$ at label $\ell$. The rest of the stock keeps its ordinary positions.

Along with $s$, choose for each incoming measure $i$ a number $x_i$ equal to zero or to the absolute difference of two selected arm readings. Thus $0\le x_i\le2\delta_{\rm raw}$. This is simply another entry in the ordinary maximum reserve demand. Use the following test separately for each slot, with the **same** $(s,x)$ and physical choices.

**Before cutting bases** require that for every real table $T$ on the entrance edges the following finite choice can be made. **After cutting bases** make it for the observed $T$, the converted table before any working-slot grant with the site debit terms omitted. The position counts, and hence the caps and this table, do not depend on which arm occupies a site.

Choose one arm name for each site and each incoming valuation. Names may repeat. Let $B_{i\ell}$ sum their raw values at $\ell$ and $D_{i\ell}$ sum their converted debits $d_{iV}$. Use $T-D$ as the child table. For every perfect matching $M$ choose a permutation $\pi_M$ satisfying
$$
 F_{iM(i)}(\pi_M)\ge B_{iM(i)},\qquad
 F_{i\ell}(\pi_M)\le B_{i\ell}+\xi c_i\quad(i\ell\in G). \tag{1}
$$
The choices must pass both implications below for every $M$. All comparisons in them use raw numerical entries or normalized numerical entries as indicated. The symbol $B_{i\ell}$ here is distinct from a payment account.

### Calibration implication

Test it under the following simultaneous hypotheses
$$
\begin{gathered}
 c_i>0,\qquad x_i\le4C_3\chi c_i,\qquad
 ac_i/2\le v_i(Z)\le 2ac_i\qquad (\text{every }i),\\
 |v_i(V)-v_i(V')|\le Jv_i(Z)+\mu c_i\quad
 \text{if }i\in H,\ |d_{iV}-d_{iV'}|\le uH_C
 \quad(\text{every selected arm pair}).
\end{gathered} \tag{2}
$$
For arbitrary column constants $g_\ell$, put $U_{i\ell}=T_{i\ell}-D_{i\ell}+g_\ell$ on $H$. Write $\Delta_i A_\ell=A_{iM(i)}-A_{i\ell}$ for an assigned advantage. For every real table $V$ on $G$ and all such $g$ satisfying
$$
\begin{aligned}
 \Delta_i V_\ell&\ge-(12e+\mu)c_i &&(i\ell\in G),\\
 \Delta_i U_\ell&\ge-12eH_C &&(i\in H),\\
 \Delta_i U_\ell\ge aH_C &\implies
 \Delta_i V_\ell\ge v_i(Z)-\mu c_i &&(i\in H),
\end{aligned} \tag{3}
$$
some permutation $\pi$ must give a successful table
$$
 A_{i\ell}=\bigl(V_{i\ell}+F_{i\ell}(\pi)-B_{i\ell}\bigr)/c_i . \tag{4}
$$
The hypotheses guard every division by $c_i$. Equivalently use $A_{i\ell}c_i=V_{i\ell}+F_{i\ell}(\pi)-B_{i\ell}$ in the conclusion, keeping the formula defined even at zero.

### Funding implication

Take arbitrary positive $y_i$ satisfying
$$
 c_i y_i\le1,\qquad x_i y_i\le 1/K_t,\qquad \max_i x_i y_i\ge\chi/3 . \tag{5}
$$
For every real normalized table $A^0$ in which $M$ has row shortfalls at most the current $t_h$, some permutation must give a successful table
$$
 A_{i\ell}=A^0_{i\ell}+ y_i\bigl(F_{i\ell}(\pi)-F_{i\ell}(\pi_M)\bigr). \tag{6}
$$
In this test even the baseline can qualify. If separate signed alternatives are available they need no guarantee from (6).

### Finiteness and order of choice

Fix the first passing choice throughout. Discrete sets of choices are finite. After fixing the arm names and permutations, all remaining quantified conditions are Boolean combinations of **linear** inequalities in real variables. For success one can enumerate the optimizing matching, row maxima, surviving edge set and witnesses of edge losses. The score depends only on that set and the frozen graph. The entire argument of $y_i$ in (6) is known data. In particular $A^0$ is already normalized. No product of unknown entries and reciprocals occurs.

For completeness, eliminate an existential real variable in a disjunction of conjunctions by retaining the constraints independent of it and comparing every lower bound with every upper bound. Use a strict comparison if either endpoint is strict. A one-sided system imposes no pair constraints. Resolve equality by two weak inequalities and a negated equality by a disjunction. Universal elimination follows by negation. This finite procedure works with exact arithmetic and comparisons even on boundary ties. It decides the pre-base condition and, after observing $T$, finds a discrete witness by enumeration. It need never sample a hypothetical grant or make a cut on a hypothetical base.

## 3. Application to the physical trial

The search is only over recorded data. It has no access to a future child's matching or grants. Perform the ordinary two layouts with the chosen sites, actually cut bases and then use the posted debit marks chosen for the observed $T$. A repeated debit contributes only to a numerical list. The ordinary cap and setup bounds are unchanged since each term is an actual arm debit and there are $4m$ sites. Keep a single post per incoming measure at each site. At a stop realize $\pi_M$ for the actual matching. Only this **permutation** consumes physical arms.

Run the usual [worst-comparison transfer](../two-child/settlement.md#one-transfer-test) on the posted entries. In addition use the fixed probe on both layouts as follows, regardless of the search result.

1. Among the comparisons in the second line of (2), if a bound fails, align the interval between the two debit marks against $J$ copies of $Z$ for one failure. The interval has the exact absolute arm difference in row $i$ even on a plateau, and at most $uH_C=Jv_r(Z)$ in the reference. Equal targets use the same endpoint.
2. Compute raw posted gaps in both the incoming and modeled tables after **hypothetically** dropping inherited refunds (none with physical settlement) and assigning $E$ to the usual destination. For each incoming valuation in $H$, among comparisons whose modeled advantage is at least $aH_C$, test a least incoming advantage by adding $Z$ to the adverse side. Include all frozen entrance edges. This adds a single comparison per valuation with any such edges.

Use the same alignment, spare comparison and excessive-discrepancy checks for these lists as in [the fixed probe proof](../two-child/settlement.md#one-fixed-probe-instead-of-opposite-layout-records). The first diagnostic costs $O(k)$ list terms **once** per layout. The second adds one term per tested list. The raw lists include the actual prospective grant of $E$, so its cost is already included in these gaps. Clipping a rival is conservative. The fitted price error can hurt only the assigned entry, and the coefficient $P$ includes it. If alignment uses both $W$ and $Z$, each equal-reference fragment in distinct hosts has value at most $aH_C$. Two fragments in the same host are disjoint. The other layout leaves the required hosts intact. A nonzero signed diagnosis from $H$ requires distinct incoming and modeled readings, so $H$ is selected or the trial is terminal.

Use the ordinary first demand $K_t\max(\widehat D_i,x_i)$, with both layouts included in $\widehat D_i$. Keep its actual attainer and type on ties. Only a signed attainer uses the ordinary spare and possible single extension. Every nonsigned attainer uses the same fixed source choice. All $x_i$ fit because $2K_t\delta_{\rm raw}<F/(100k)$. The stock sites are disjoint from every working, payment, spare, compensation and backup position.

**Returns before payment.** By (1) every realized comparison loses at most $\xi c_i$ from its post. This replaces the former $k e_{\rm back}c_i$ in all settlement estimates. In particular it vanishes on rows null on $C$, fits the significant pass since $\xi\le\epsilon\lambda$, and satisfies the extra failed-withdrawal bound in Section 1. Every failed transfer uses the source layout's own $M$, grants, account and realization. All null, significant and measured returns have the ordinary guarantees.

**Funded payment.** On the compensated physical account $E\sqcup C\sqcup R$ drop any old refund promises as in the [small-tail calculation](../two-child/settlement.md#small-held-piece). Save the physical baseline $A^0$ and $\pi_M$. Use every permutation in (6) with $y_i$ the reciprocal of that row's account value, together with the original signed alternatives when available. If the trigger is supplied by $x$, the attainer bound gives $x_i y_i\ge\chi/3$ for some $i$, while reserve coverage gives the upper bounds of (5). The true baseline has shortfall at most $t_h$. If a private price supplied the trigger, the original [additive lower bound](../two-child/prices.md#why-the-error-buys-progress) instead gives $k$ high-loss edges on the baseline. This contributes at least $k/K>1/2$ in the score. If a signed discrepancy supplied it, [the signed proof](../compiler/progress.md) guarantees a qualifying alternative. All baseline and signed support estimates suffice for $k(S+\kappa)\le1/4$ by the same summed-shortfall bounds. The trigger source only determines which guarantee applies.

**Calibrated payment.** Restore compensation, drop the old rates and assign $E$ as prescribed. Save the realization and matching on plain $C$. The small-tail estimates give $c_i>0$, $E_i\le4ec_i$, $P\widehat D_i\le\mu c_i$ and $x_i\le4C_3\chi c_i$, also for an empty reserve. Indeed $R_i$ covers $K_t x_i$ on exactly the same terms as the diagnosed errors. Excise the probe at $M(r)$ and test its share by the [reference-held rule](../compiler/precision.md#a-probe-with-no-fractional-refund), returning that measurement on failure. The extra loss is at most $(20b+a)c_i$, so this works throughout the scalar range. On success restore exactly. The share bounds in (2) follow. A prior debit diagnostic violation of (2) would exceed $P\widehat D_i$ in its tested row, impossible.

Let $V$ be the restored **posted** raw table including the actual new grants and the grant of $E$. The ordinary transfer bound, charging separately the loss of a refund and the new rival grant, gives its first bound in (3). All modeled grants on $H$ add column constants, also after private pooling, so the modeled table there has precisely the form $U$ in (3). Its shortfall is at most $(2t+2)v_r(E)\le12eH_C$ with child tolerance $t\le1/16$. The second probe diagnostic gives the last bound in (3) for every eligible edge by the least-advantage choice. Thus the actual table of each physical permutation is exactly (4), and success is guaranteed.

In either payment use a splitting alternative first, otherwise maximize $\Gamma_j$ among affordable tables. Make **one** tested payment on the chosen physical table. Restore the saved realization, matching and unspent account on failure. An indicator of the failed grant or tail then gives the usual measurement on that same account. A numerical successor receives no credit unless the physical payment succeeds.

## 4. Why the search always succeeds

Only this existence argument distinguishes the old stock and placement cases. Every witness uses the same variables and implications, and both layouts have the same sites. A witness may select different posted names in its two slots. Pad unused sites with distinct uncommitted pieces, held at the common destination with their own names. All arguments about changing placements can leave this padding exactly fixed. Whenever $x=0$, the funding implication is vacuous.

**Null cutoffs.** When any $c_i=0$ take $s=0$, $x=0$ and arbitrary fixed placements with their own names. Both implications are vacuous. In particular a single positive reader has an empty cutoff and no requirement to find distinct labels, just distinct physical arms.

**Supply for positive cutoffs.** Consider a maximal collection of disjoint pairs differing by at least $\eta c_i$ somewhere among the enlarged public stock. If there are fewer than $40m$ pairs, remove the fewer than $80m$ endpoints and at most $20m$ late originals. The remaining original readings have diameter at most $\eta c_i$ and bracket their original median in every row. There are at least $900m+100$ such originals. A bad unpromoted backup at $4\eta$ would force $100m$ distinct promoted local pieces with positive deviations at least $4\eta c_i$ in witnessing rows by monotonicity at the cutoff. Pair them with distinct original pieces on the opposite weak sides of the respective medians, using at least $500m$ choices per witness. These $100m$ disjoint discrepancy pairs contradict the endpoint cover of size below $80m$. Hence $b\le\eta$ in this situation.

- If $b>\eta$, at least $40m$ disjoint pairs exist. Removing those touching late pieces or any of the eight special hosts leaves at least $20m-8\ge m$ early pairs. Take $m$. Their scores in $C$ units have range at least $g=\eta$ and magnitude at most $2q$.
- If $b\le\eta$, take $m$ of the at least $20m+1$ pieces at or beyond the cutoff, excluding the special hosts. Each has a witness with deviation at least $q c_i$. Pair each with a distinct eligible original on the opposite weak side of that median. At most $200m+50$ originals are ineligible and the other exclusions cost fewer than $2m+8$. Thus each witness still has more than $250m$ choices. These pairs have range at least $g=q$. A near mate and another eligible original differ by at most $2\eta c_i$.

The reference sees zero score for every pair. The ordinary replacements, padding and extra positions all fit because at least $800m+50$ eligible originals were available and only eight special hosts, $4m$ selected pieces and $200m$ replacements are required.

### A witness with small differences at the second sites

Name each pair so that a specific witness has signed score at least $g$ before choosing its threshold. Both supply arguments give this stronger property. For a pair use $\beta=e_{\rm back}g/q$. Suppose at least $m/4$ pairs have a label at which every reader sees absolute score at most $\beta$. This includes every enclosed launch, where **all** pairs can use the same incoming-private mate. Take $s=0$, $x=0$. Apply [threshold block splitting](../two-child/placement.md#1-neutral-pairs-with-no-fees) with bits fixed before the bases. Post the larger value at the first site and the smaller at the second site in each incoming valuation. At every $M$ give the first holder its maximizing arm. Inequality (1) follows from $k\beta\le\xi$ at $s=0$. This proof does not require knowing $T$.

For any table $V$ in (3), work in $C$ units and apply the [delayed threshold proof](../two-child/placement.md#at-the-calibrated-exit-only) to its posted entries. Briefly, lower the first option by the selected threshold $t_s\in[g/8,g/4]$, maximize the revised table, then orient to realize the new holders' choices. A wrong bit loses at least $g/(30(k+1))-m\beta$ in physical assignment weight, since the adjustments at selected columns cancel across all matchings. This exceeds $\kappa$. The new physical shortfall sum is at most
$$
 k(12e+\mu)+km\beta+mq/4 .
$$
That bound controls the support test even for arbitrarily large individual arm values in $C$ units. Wrong-bit incidences lie at labels mixed for that bit and hence incoming-public. The block proof gives at least the number of chosen pairs in distinct removals, or a split. In particular the enclosed terminal witness supplies all $m$ public removals or a split. The search uses the score guarantee rather than requiring that particular method of paying for the work.

### Witnesses with paired incidences

In the remaining cases the entrance is genuine. Write $\Delta$ for the reference degree at the terminal level.

For $b>\eta$ take $s=0$, $x=0$. Assign distinct pairs without a small second site to distinct reference neighbors, using $\min(\lceil m/2\rceil,\Delta)$ at terminal depth or at least $d_j/2$ at dense depth. Each has a second reader differing by more than $\beta$ there. Use the [cycle packing and opposite-sign positions](../../manuscript/sections/app5.tex#L832-L844) on the entire graph. Post fixed physical arms with their own names, so (1) is exact. For arbitrary $V$ in (3), reorientation gives absolute alternating weight at least $\beta/2$ on at least half of the packed cycles. Supported slacks on these disjoint cycles give distinct losses at least $\beta/(2k)>\kappa$. Each physical entry changes by at most $2mq$ in its own $C$ units, giving $S(A)\le k(12e+\mu+4mq)$.

Now suppose $b\le\eta$. At terminal level use the same number of distinct pairs and neighbors with the whole population in $H$. At genuine dense depth consider [the $12d_j$ heavy neighbors](../../manuscript/sections/app2.tex#L30-L43) with at most $d_j/2$ pendants each, and inspect $\lceil d_j/2\rceil$ distinct pairs without small second sites. If every inspected pair has fewer than $d_j$ of these labels where all nonpendants see absolute score at most $e_{\rm in}$, each has more than $11d_j$ possible labels with a nonpendant discrepancy. Greedily give them distinct such labels.

In both cases take $s=68$, $x=0$ and use [edge-disjoint cycles through the indicated angles](../../manuscript/sections/app6.tex#L198-L242). In the dense case the [second-heavy-edge argument](../../manuscript/sections/app2.tex#L97-L106) loses at most $K/d_j=o(d_j)$ singletons and keeps every cycle row in $H$. All designated true discrepancies exceed $e_{\rm in}c_i$. Under (2), each designated converted difference has magnitude above $uH_C$. Otherwise the true discrepancy would be at most $(2u+\mu)c_i<e_{\rm in}c_i$. If a slot fails (2), any fixed posting in that slot suffices.

**One set of sites serves both slots.** At the designated first site take the reader difference from $r$ to the nonreference reader. Follow the rest of that cycle back to $r$. Pick as second site the first transition from the nonreference reader's original strict arm-score sign to zero or to the opposite sign. Such a transition exists because $r$ has zero score. Each converted score (negative first debit plus second debit) has its own original weak sign on **both** slots by monotonicity. Equal targets have identical marks. Thus the second site's reader difference has the opposite weak sign from the designated one in both layouts, even if differences between other pairs of nonreference readers change sign. Flipping the pair changes the alternating weight by at least $uH_C$ in every slot satisfying (2). This also covers the four-cycle at $k=2$.

For any numerical $T$, choose a fixed permutation for posting in that slot, using the [orientation average](../../manuscript/sections/app6.tex#L230-L242) to make at least half of its usable cycles have absolute alternating weight at least $uH_C/2$ in $T-D$. This choice precedes $g_\ell$, $M$ and $V$. It realizes (1) exactly at every matching. Column constants preserve all alternating weights. Since modeled shortfall on $H$ is at most $12eH_C$ by (3) and $12e<a$, each passing cycle has a modeled advantage at least $aH_C$. Otherwise the magnitude of its alternating weight would be at most $2kaH_C<uH_C/2$ after subtracting row constants. By (3) the corresponding true normalized advantages are at least $a/2-\mu$. Every matching using one of those distinct edges therefore loses at least
$$
 a/2-\mu-k(12e+\mu)>a/3>\kappa
$$
by comparison with $M$. The same fixed orientation gives $S(A)\le k(12e+\mu)$.

### A witness from the reserve demand

It remains possible that an inspected pair in the dense $b\le\eta$ case has $d_j$ of the indicated heads with all nonpendant scores at most $e_{\rm in}$ in absolute value. Use $s=23$. Let $X$ be its original outlier, $Y$ its eligible mate and $J_0$ any $d_j$ such heads. Take
$$
 x_i=|v_i(X)-v_i(Y)|
$$
on the union of their readers and zero elsewhere. Each head has a witness above $e_{\rm back}$ in absolute $C$ units, since this pair has no small second site. Thus (2) is impossible because $4C_3\chi<e_{\rm back}$. Put $X$ at one head, a distinct eligible near arm at each other head and $Y$ at the common destination. This fits the sites even when all other original comparison pairs are kept. Use this fixed posting in both slots for every $T$. It realizes (1) exactly.

For arbitrary $A^0,y$ in (5) consider the permutations interchanging $X$ with the dedicated near piece at one of these sites, including the unchanged placement. In these numerical tables the column scores are $z_i=y_i(v_i(X)-v_i(Y))$ on the head audiences. Their magnitudes are at most $1/K_t$ and on nonpendants at most $e_{\rm in}$. Some magnitude is at least $\chi/3$ by (5), necessarily on a protected pendant. Replacing $X$ by $Y$ at its original site for comparison only gives a common background. The error in a whole matching relative to adding $z$ at the selected head is at most $4\eta$ since $c_i y_i\le1$.

These are precisely the hypotheses of [the protected-edge proof](../compiler/progress.md#remaining-cases-and-composition) with $g_0=\chi/4$, $e_{\rm in}<g_0/100$ and error $4\eta\le\Lambda$. Some permutation thus splits, lowers rank, removes at least $\lfloor d_j/1000\rfloor$ true edges or retains at most $K^{-1/2}$ of the certificates. All such alternatives satisfy $S(A)\le k(t_h+2/K_t+8\eta)$ by (5). This proves the funding implication for **every** admissible baseline, without assuming any particular choice of child grants. The fictitious replacement by $Y$ is never offered for payment.

### Numerical sizes, graph charges and queries

All the displayed support estimates obey $k(S+\kappa)\le1/4$ by $k\le N$, $t_h\le N^{-40}$ and $\sigma\le N^{-81}$. At $s=0$, $k\beta\le k\sigma^{46}\le\xi=\sigma^{23}/4$. In the witnesses using $s=23$ and $s=68$, $b\le\eta$ permits $N^{12}b\le\chi$. At $s=68$, $a\ge\sigma^{66}$, $e=\sigma^{72}$ and $\mu=8\sigma^{100}$. In particular all the nominal-to-true comparisons have room for the required strict inequalities. The smallest second-site tolerance is $\sigma^{137}$, so even $\beta/(2k)>\kappa$. No dynamic calculation needs an observed gap as an input tolerance.

For clarity, at dense levels take the absolute size cutoff large enough that the singletons lost in the packing are fewer than $d_j/8$. [The packing proof](../../manuscript/sections/app6.tex#L210-L228) retains at least one cycle per nine remaining terminals, and the orientation average keeps at least half. With the displayed number of terminals, every genuine dense cycle-packing batch above has at least $d_j/100$ removals or a split. Every enclosed batch has all $m$ or a split and they are public. For genuine terminal size above the cutoff, $|G|\le500K^2/1024^H$ with $H$ now denoting schedule depth. Hence $m\ge |G|/(500K)$ and $\Delta\ge |G|/K$. The same count yields at least $|G|/(50000K)$ removals or a split. This gives $K\log_2(|G|/|G'|)/L\ge 1/(50000L)$ and $w_{H+1}\le1/L$. A funded terminal signed exchange gives a factor-two certificate decrease, also sufficient. For bounded $k\ge2$ any one promised removal is enough. All the witnesses meet the stated score condition, which also handles the $k$-edge price event. The [path proof](../two-child/schedule.md#counting-retained-payments) sums this very expression, so choosing a different successful permutation is harmless.

All arm readings, probe readings and per-slot debit marks cost $O(km)$ individual Robertson–Webb queries. There are $O(m)$ public pieces, irrespective of the number of local backups. Each mark uses one actual incoming valuation and its slot representative. Publish the physical arm endpoints to every active real measure. Debit marks themselves stay local to the incoming valuation and slot representative. At an incoming-private label all its incoming readers use the same valuation. A posted list has $O(m)$ site terms per valuation even with repetition. The new raw transfer check adds at most one list per incoming valuation per layout, and the conversion check adds one list of $O(k)$ terms per layout. Earlier grants and private recuts use the [same frozen-reader accounting](../compiler/queries.md#query-accounting). The possible permutations introduce no cuts, new rate regions or new boundaries to be read. Only the actual selected payment and a bounded number of selected witnesses require the usual additional readings. Public pieces in either layout retain their measured ends. Plateaus require the recorded endpoint, never a newly assumed mark at the same value.

The comparison and projection computations can be much larger than exponential. They make no oracle queries and only decide numerical statements over the recorded constants. The local costs fit $O((j+2)^r K^2/1024^{j-1})$ for the same fixed audience exponent $r$, before charging recursive children. Every failed test and abandoned layout has this allowance separately inside the existing four-child tree. The [attempted-work sum](../compiler/queries.md#summing-the-attempts) and the score charge therefore give the same conditional cubic bound.

## 5. Last-use accounting

Against the compiler pass, the following is a proposed R1 reading. It counts the former constructive proofs even though execution does not require constructing their examples.

| Change | Old charges | New or surviving charges |
|---|---|---|
| Sites determined before bases without splitting blocks, packing angles or matching heads | Retire `A.bits`, `A.angle`, `A.heads` | Charge `A.design` for the quantified site search and `P.linear` for the finite decision method. Keep `A.panel`, `P.panel`, `P.bits`, `P.pack`, `P.heads`. |
| One posting and realization, then one family of physical permutations | Retire `A.fees`, `A.orient`, `A.move` | Charge `A.post` for valuation-indexed debit names and their matching realizations, `A.permute` for the physical alternatives at both payments and `P.design` for showing actual backgrounds satisfy the two numerical implications. Keep `A.best`, `P.front`, `P.repost`, `P.orient`, `P.topup`, `P.head`. |
| Same actions at every stock profile | Retire `B.comparable`, `B.equal`, `B.fixed`, `B.mate`, `B.heads` | The radius is a minimum, all arms use actual marks, all profiles run the two probe checks and the same reserve demand, and every funded or calibrated payment offers all site permutations. Keep `B.funded`, `B.price`, the null exits and every division test. |

This retires eleven items and adds five, **six proposed points**. Drop the compiler pass's extensions to `A.fees` and `B.mate` when forming a combined record. Retain `I.nominate` for the uniform modeled-lead guarantee in (3) and `P.nominate` for its use on passing cycles. Keep `A.probe`, `P.probe`, `I.debit`, `I.host`, `I.signal`, `P.reserve`, `P.signal`, `P.sharedcount`, the original pricing and support obligations, and the cost of signed candidates. Nothing here retires a proof of graph progress. Neither the physical withdrawal change nor any new private-price rule is counted in these six points.

A stricter reading can charge a separate promise for (1), a proof for simultaneous positioning in both slots and a separate rule for choosing the numerical accuracy. This would leave three points. Treating the full permutation family as retaining both old alternative-generation rules instead of charging one new one loses a further point. The main practical cost is solving quantified linear systems repeatedly. Replacing their decision method with a case dispatcher would bring the corresponding protocol rules and branches back.
