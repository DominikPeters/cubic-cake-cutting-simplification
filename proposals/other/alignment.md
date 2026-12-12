# Compare directly with the spare

There is a simpler way to implement [signed comparisons](../../manuscript/sections/app5.tex#L207-L229) in the two-layout trial. It also handles [numerical calibration values](funding.md). The original procedure aligns the two lists against one another, cancels overlaps and compares the winner with a third interval to ensure the two arms have different hosts. Here every pair has different hosts from the start.

## Rule

Use the modeled reader $m$ for this diagnosis and the incoming reader $v$. The physical terms are intervals of the working slot $W$ in its recorded order, with ordinary multiplicities. A numerical term $\beta C$, if used, has value $\beta c_i$ for reader $i$ and $0\le\beta\le u$. Use the [net whole coefficient](prices.md#why-every-required-comparison-is-short) before expanding a list. For the comparison let $L$ be favorable and $R$ adverse, with
$$
m(L)\ge m(R),\qquad D=v(R)-v(L)>0.
$$

Take the ordinary intact spare $V$ associated with this slot. Put $b=m(V)>0$. In reference units, read the same spare repeatedly from the start. Thus $T_i(x)$, the value to reader $i$ of the first $x$ reference units, is
$$
 T_i(x)=\lfloor x/b\rfloor v_i(V)+v_i(V[0,x\bmod b]).
$$
Here the remainder denotes a prefix by $m$-value, empty at zero. This is an accounting device. No repeated grant is made. Reuse the same mark at equal targets, so $T_i$ is nondecreasing under every legal cut reply.

For each list separately start at zero. For each term advance by its reference mass, recording the corresponding interval of the spare. Split at multiples of $b$, using a matching interior cut on the term if necessary. Use the actual endpoints on both sides. A zero-reference term stays whole against the empty interval. A numerical term splits by its coefficients, with the entire coefficient retained in the reference-null case. Take the largest absolute incoming discrepancy over these pairs, retaining its sign and source. On a violation this always selects a positive magnitude.

## Proof

On either list $A$ the differences between the terms and their spare counterparts sum to $v(A)-T_v(m(A))$. The adverse sum minus the favorable one is
$$
 D+T_v(m(L))-T_v(m(R))\ge D .
$$

Thus with $r$ paired fragments some pair has absolute discrepancy at least $D/r$. This includes overlapping and repeated original terms, since at most one pair is ever used. There is no cancellation or containment step. Every chosen pair has the form
$$
 z_i=v_i(X)-v_i(S)+\alpha c_i,\qquad X\subseteq W,\quad S\subseteq V,\quad z_m=0 ,
$$
where $z_m$ denotes the modeled reader's difference. Ordinary terms have $\alpha=0$. A numerical term uses $X=\varnothing$ and $\alpha\le u$. The excessive-demand check in [the calibration argument](funding.md#excessive-discrepancies-on-the-entrance) uses the two physical intervals or the physical interval and $C$. The selected $S$ can start inside the spare. Both hosts are intact in the opposite trial, and moving an interior interval is allowed by the [host exchange](../../manuscript/sections/app5.tex#L913-L927). Only the winning pair can be moved.

## Costs and uses

The stock tests guarantee $m(W),m(V)\in[F-\delta_{\rm raw},F+\delta_{\rm raw}]$ and $m(C)\le4\delta_{\rm raw}/q$. Thus each term has reference mass less than $2b$. It contributes at most three fragments. Each fragment needs a bounded number of individual queries given the [logical runs and recorded seams](../compiler/queries.md#ordered-intervals-probes-and-plateaus). Use this only on the same worst comparisons per incoming valuation. Only the selected arm endpoints or the indicator of a failed test are published. This preserves the linear charge per tested list, including a discarded attempt.

Take each $D_i$ to be the largest such discrepancy over all its comparisons in both layouts, with the same empty convention as before. Use the selected pair directly for the single signed extension if a diagnosis attains the first reserve. In its choosing reader its absolute difference is already $D_i$. A later attaining reader uses the same pair. The old reserve upper bound with $C_3=2$ still holds, including the old tie rule. The [funded estimates](funding.md#use-the-physical-scores) use the physical parts only. The old two-row rounding on the held piece and all price and movable demands remain.

R1 still charges both the rule and proof of comparing signed lists. No separate point is claimed for dispensing with overlap cancellation and the subsequent selection against a spare. The [test](check_alignment.py) checks telescoping, wraparound, repeated intervals, zero-value fragments and plateau choices.
