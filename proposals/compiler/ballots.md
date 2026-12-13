# One ballot per label and one round for all high-rank entrances

This proposal replaces [the high-rank measured division](../../manuscript/sections/app5.tex#L524-L635) and [its separate refund initialization](../../manuscript/sections/app3.tex#L414-L425). It incorporates the earlier fixed-batch ballot idea. The new simplification is to split the available budget in half. One half funds the fixed-label market. The rest, after two tiny reserves, joins the unused options in the existing market from empty holdings. That second market now has substantial cake for every positive row. This removes the special top-round gain proof for the fixed-label market and the preliminary market before a refunded entrance. Both market calls per ordinary round and the independent allocation contract still matter.

The result assumes the [private-block lemma](../../manuscript/sections/app5.tex#L315-L333), [direct rounding](../../manuscript/sections/app5.tex#L231-L250), [ordinary approximation guarantee](../../manuscript/sections/app5.tex#L368-L377) and the [high-rank stopping rule](../../manuscript/sections/app3.tex#L398-L412) or another stop with the same minority and gap guarantees. Either allocator can be used if it supplies that approximation guarantee. The conclusions below are local to this subroutine.

## Inputs and units

Use $k$ for the original number of agents in the current physical division, $N=1000k$ and $p$ for the number of positive agents. A recorded physical statistic $Q\in[0,1]$ separates positive agents into two nonempty groups with gap $\Gamma>0$ in their normalized physical means. A gap known only on an effective density is insufficient for this argument. A running statistic with more than $O(k)$ jumps is admissible if its entire finite step partition is recorded with public cell values. The two rounding lemmas charge fractional cells after vertex reduction, independently of the incoming cell count. Restriction to a new color uses old seams and publicly measured boundaries.

At each round normalize the current cake $V$ to value one in each positive row. The first round may have $O(H+1)$ named refunds $g_j$ on that cake. Write

$$
w=1-\sum_jg_j\ge r_*>0,\qquad S_i=\int_V w\,dv_i.
$$

Use a fixed supplied lower bound $r_*\le1$ throughout the division, even if later densities are one. The supplied matching after the promised refunds has shortfall at most $N^{-8}S_i$ against every open label, including frozen ones. Null agents hold actual favorites and see no new value. All subsequent rounds have zero refund rates. A plain entrance starts with zero rates as well. These hypotheses are the [unspent allocation conditions](../../manuscript/sections/app5.tex#L616-L634) at a high-rank stop, before physical initialization.

For a requested child tolerance $0<\tau\le1$ use the same scales throughout. All positive lower bounds below are inverse polynomial for the manuscript's inputs.

$$
 B=\lceil k^{19/20}\rceil,\qquad
 \alpha=r_*N^{-12},\qquad h=\frac{\alpha\Gamma}{100k},\qquad
 \rho=\frac{h}{N},\qquad
 \epsilon=\frac{\rho\Gamma\tau}{100N^8}.
$$

Errors in a round are in its current positive-row units. The displayed values are independent of the number of rounds.

## One round

1. Pay the refunds. Reserve a main piece $M$ of rate $w/2$, an option stock $T$ of constant rate $\alpha$ and a tail $R$ of constant rate $\rho$. Send the remaining rate $w/2-\alpha-\rho$ to a pool $U$. Use one direct rounding call with tolerance $\epsilon$ for the mass of each of these colors and every refund label in each positive row. Include the $Q$-moments of $T,R$. All rates are nonnegative. The uniform choices on $T,R$ preserve the physical statistic even at a refunded entrance.
2. A label is mixed when it belongs to the current positive matching and at least one open positive reader on each side compares it. A frozen null label never gets an offer, even if both sides still compare it in the first round. For each mixed label take the first $B$ such readers per side, or all if fewer, in a fixed order. On $T$ make one disjoint pair per mixed label, as below. With no mixed label send $T$ straight to $U$. The first round still runs, even in that case.
3. Post the **maximum** of the two option values at each mixed label in each positive row. Use the fixed-label approximate allocator on $M$ with these posts and the actual refunds, leaving null agents and labels aside. Give each mixed label the option its actual holder prefers. Ties use a fixed rule. The holder attains her post and a rival sees at most the post. This is the unshifted front choice from [delayed placement](../two-child/placement.md#during-the-trial).
4. Allocate $U$ together with all unchosen options from empty holdings on the complete graph of the $p$ positive agents. Attach the awards by agent to the labels won in step 3. Use approximation accuracy at most $\epsilon$ in both market calls. A fixed precision exponent with $k^{-b}\le\epsilon$ suffices, since the two pieces each have value at most one.
5. At every mixed label close the selected incidences on the side opposing the holder's choice. Close all positive-to-null comparisons still open. If a mixed label remains, repeat on $R$, keeping the matching. Otherwise the matched pairs separate into the intended positive groups and the frozen nulls. Divide $R$ into the two child reserves by [the existing two-color rule](../two-child/division.md#audit-of-common-rounding).

### Making a ballot

Let $m\ge1$ count mixed labels. Take $c$ to be the midpoint between the groups' normalized $Q$-means on $T$, using the lowest high mean and highest low mean. For each label $j$ form two colors on $T$ of rates

$$
 f_j^\pm=\frac{1\pm(Q-c)/2}{2m}.
$$

They sum to one across all labels and signs. Round using the private-block lemma with each arm's value constrained in just its selected rows to error at most $\alpha\Gamma/(96m)$. Using that error in units of $T$ suffices. The mass of $T$ is at least $\alpha/2$. Its normalized gap stays at least $\Gamma/3$ as checked below, so the planned difference in a selected row has the prescribed sign and magnitude at least $\alpha\Gamma/(24m)$. The physical difference is at least $\alpha\Gamma/(48m)>h$. All final arm values are publicly known. An unselected reader can be the holder. Whichever arm she chooses, one entire selected side sees the designated loss.

The unchosen arm can have arbitrarily different values in unselected rows. The second allocation in step 4 is essential to this argument.

## Why the market entrance and every exit work

**First market.** For each positive reader, $S_i\ge r_*$,

$$
 v_i(M)\ge S_i/2-\epsilon,\qquad
 v_i(U)\ge S_i/2-\alpha-\rho-\epsilon\ge S_i/3.
$$

The old matching restricts to a bijection of the positive labels. Physical refund errors increase any pairwise shortfall by at most $2\epsilon$. The maximum post increases it by at most $v_i(T)\le\alpha+\epsilon$. Hence

$$
 N^{-8}S_i+2\epsilon+v_i(T)\le 3N^{-8}v_i(M).
$$

This is the usual numerical entrance condition of the approximate allocator. The first market can therefore be used directly on a refunded entrance. Its matching is within $\epsilon$ of every open positive rival's numerical value after the grants. Realizing the chosen arms preserves that bound. A selected reader opposing a choice gains a further $h$ over the corresponding rival.

**Second market.** For each positive row all $p$ awards of this market have value at most that row's own award plus $\epsilon$. Since those awards cover at least $U$, the own award is at least $v_i(U)/p-\epsilon$. This is simple summation on the complete graph from empty holdings. The first market required neither completeness nor such a bound.

For a positive rival the two errors add to at most $2\epsilon$. The selected opposing reader therefore leads her rival by more than $h-2\epsilon>2v_i(R)$. For a frozen null rival the old matched positive label remains a comparison in the first market and only gains, including its actual chosen arm. Its holder can change. The new positive winner's value after the first allocation is at least the original matched label's value after its actual refund minus $\epsilon$, by numerical near-optimality and nonnegative additions. The frozen label receives at most its refund. After the second allocation the lead over it is at least

$$
 S_i/(3k)-N^{-8}S_i-4\epsilon > 2(\rho+\epsilon)\ge 2v_i(R).
$$

This covers the old shortfall, the two refund errors and the two market errors, including when the first round has no mixed label. A null row values all these grants and the whole tail at zero. The separate fixed-label floor proof at [the end of the allocator](../../manuscript/sections/app5.tex#L519-L520) has no remaining use. The gain needed to protect the null comparisons persists as a consequence of the second call.

**Progress and terminal state.** No designated loss can remove a matched incidence. A label staying mixed loses at least $B$ distinct incidences since a smaller losing set would have exhausted its side. Thus there are at most $1+\lfloor k/B\rfloor$ rounds, counting a first round even when the initial graph is pure. Once no mixed label remains, every active label has its matched reader and only readers from that reader's side. A surviving positive comparison has shortfall at most $2\epsilon$, giving at most $2\epsilon/(\rho-\epsilon)\le N^{-8}$ in the next round. The final two-color reserve division gives each side value at least $3(\rho-\epsilon)/8$ in every positive row, hence child shortfall at most $\tau$. Follow [the ordinary witness chain](../../manuscript/sections/app5.tex#L609-L614) for earlier losses. All future grants lie in the tail then retained.

**Gap and precision.** Restricting $Q$ to a rounded uniform color of rate $x$ changes the normalized mean by at most $2\epsilon/(x-\epsilon)$ when its mass and $Q$-moment have errors at most $\epsilon$. Even $k+1$ such restrictions with $x\ge\rho$ perturb a row by less than $\Gamma/8$. Thus every $T$ has gap at least $\Gamma/3$ with exactly the intended sides. The first round uses the same argument, since the initial $Q$ is on physical cake. Positivity on $M,U,T,R$ in every positive row and nullity in every frozen row are preserved. All physical operations use the original ordered-piece and endpoint rules, including tied marks and plateaus. No inverse power depends on a sequence of changing gaps.

## Charging individual queries

Let $e$ count distinct closed incidences in the division. For each mixed label in one round the number of selected readers is at most $2B$. If the losing set is full, charge at most two selected readers per actual deletion. Otherwise that label ceases to be mixed and can be charged $2B$ just once. There are thus $O(e+kB)$ selected readers over all rounds. This argument needs neither a partner list nor a changing partner count.

Each pair has two value moments per selected reader. For $D$ such moments in a round use $\ell=\max(1,\lfloor\log_2(k)/100\rfloor)$ and a constant number of private blocks, since $Dk$ and the reciprocal error are bounded by fixed powers. The per-color row count is at most $2B$, so $O(kD+2BD2^\ell)=O(kD)$ queries suffice including public endpoints. This gives $O(ke+k^2 B)$ over the entire division.

The initial direct pass has $O(k(H+1))$ moments with refunds. Later rounds have $O(k)$ moments. These and the last two-color partition cost $O(k^2(H+1+k/B)\log(2k))$. The two approximate allocations per round use $O((1+k/B) k^{2.76}\log(2k))$ queries at fixed exponents. Altogether

$$
 O\bigl(ke+k^{2.95}+k^{2.81}\log(2k)\bigr)
 =O(ke+k^{2.95}).
$$

The unchanged stop has $\Omega(k^{0.95})$ agents outside the largest child. This pays the same [minority and closure charge](../../manuscript/sections/app3.tex#L434-L457) as before. The power bound uses the original population cutoff, with arbitrarily large fixed constants. No new high-rank claim is made for a smaller minority.

## Scope and counting

- Replace `A.partners` by the fixed initial segment in `A.options`. There is no partner pairing, per-label counter, adaptive ratio or sorted-side update. Replace `P.partners` by the full-batch or final-batch charge above. Conservatively count that charge as `P.ballot`. A stricter reading counts the fixed selection as its own `A.ballot` too.
- Retire `P.floor` for the fixed-label solver. Remove the special gain guarantee from its statement and its uses in the two former initialization cases. Keep `I.floor` for the later protective gain still needed against frozen null labels. The numerical entrance, the utility lower bound, the correction and the complete allocation guarantee survive. Extend `A.moment` to the half-rate main piece, `A.merge` and `P.merge` to the enlarged pool, and `P.options` to the initial entrance inequality. The averaging inequality is implied by complete allocation and ordinary approximation. A stricter reading can charge `P.poolGain` for this argument.
- This gives three proposed retirements and one replacement, a net **two** before any supplementary charges. The full-batch scheduling change can be separated from the half-rate change. With the original partner schedule, choose $h=\alpha\Gamma/(100k^2)$ to cover up to $k^2$ offers and keep the same proof of the two market bounds.
- Keep `A.options`, `P.options` and `R.left`. The allocation from empty holdings remains in use even with the [one-reserve market](../two-child/division.md). The unspent matching, the refund count and the high-rank trigger remain. This change alone earns no credit for eliminating the prescribed split or replacing class refinement.
