# Fold the movable piece into the ordinary discrepancy reserve

**Result.** The genuine dense fine-stock case can use the original cutoff $C$ in both layouts. No second prefix is withdrawn before the trial. A reader's valuation difference between the movable piece and its near mate is already measured. Include it in the same reserve demand as any diagnosed error. On a small held return the reserve is always funded in this case, and one numerical selection among ordinary signed exchanges and movable placements suffices.

This replaces the [extra prefix and its calibrated payment](../../manuscript/sections/app2.tex#L117-L204). The proof uses the transfer, compensation and graph lemmas in the [settlement](settlement.md) and [placement](placement.md) notes. It leaves the selection of nonpendant angles and the protected-edge argument in force.

## Placement and demand

Use this substitution only at a genuine dense entrance in the movable case of [the fine comparison rule](placement.md). Keep the equal, null-cutoff, neutral, angle, enclosed and terminal rules unchanged. Here $c_i=v_i(C)>0$ for every reader. The entrance graph is connected and matching-covered with $k>1$. Each label thus has at least two readers. Incoming classes are singletons, so no incoming-private price error can occur at this launch.

Write $X$ for the **original outlier**, regardless of sign, and $Y$ for its eligible near mate from [the fine rematching](../../manuscript/sections/app2.tex#L69-L78). Let $J$ be the $d$ offered heavy heads. Each has at most $d/2$ pendant readers, where a pendant has just one heavy incidence. On every nonpendant reader of these heads the absolute pair difference is at most $e_{\rm in}c_i$. Some head reader sees a difference greater than $e_{\rm back}c_i$ because there was no neutral mate.

Before cutting bases fix one $h_0\in J$. Put $X$ there and a different eligible public piece $D_h$ at each other head $h$. Keep $Y$ at the common destination. Fix the remaining pair positions and count every position once in the base multiplicities. The $D_h$ are dedicated to the movable swaps, separate from ordinary backup positions, spare hosts, reserve hosts, working slots and payment grants. The [stock surplus](../../manuscript/sections/app2.tex#L70-L78) suffices since $|J|\le m$. Use the same positions in both layouts. All arms here are physically fixed and have zero back error. Use only the ordinary $C$ debit.

For the union of the **entrance** audiences of $J$ put

$$
 x_i=|v_i(X)-v_i(Y)|,
$$

and put $x_i=0$ elsewhere. Let $D_i$ denote the usual maximum diagnosed discrepancy over both stopped layouts, distinct from the pieces $D_h$. Use the first reserve demand

$$
 K_M\max(D_i,x_i)
$$

in the [ordinary reserve routine](../../manuscript/sections/app6.tex#L677-L707). The outlier difference takes the place of the nonsigned price demand in this call. If a signed diagnosis attains the latest mark, do the usual source choice, spare comparison and one extension. If an $x_i$ attains it, choose either source by fixed order and retain the other layout with no extension, as for a [price attainer](../../manuscript/sections/app1.tex#L224-L231). Break ties deterministically. An extension may change the attaining reader.

Each $x_i\le2\delta_{\rm raw}$ by the entrance tests. Impose $2K_M\delta_{\rm raw}\le F/(100k)$, with the original stricter bounds for excessive signed discrepancies. The new demands fit the intact host, and at least one is positive. Monotonicity at the latest mark, also on plateaus, gives

$$
 R_i=v_i(R)\ge K_M\max(D_i,x_i),\qquad
 R_a\le C_3K_M z
$$

for the final attainer $a$, where $z=x_a$ for the nonsigned source and $z$ is the magnitude of the selected arm difference at $a$ for a signed source. The former has equality with $C_3=1$. For the latter the ordinary spare comparison and extension give the second bound and coverage of all signed arm differences in their class. In particular, the two-trial error control is unchanged. No exchange requires the movable pair and a signed arm to be moved together.

## Why a small held piece is always funded

Apply [the compensation and share tests](settlement.md#reserve-and-observable-shares) as usual. A failed transfer uses its own source layout, including that layout's held piece and refunds. The two removed-subpiece hosts and all local backups are still available. The inequalities there use only $D_i\le R_i/K_M$ and the stock and transfer bounds. Any restoration leaves the original $C$. Thus the source switch, division, null handling and significant grant pass need no change.

On successful compensation let $E_i$ be the held value, $s_i$ its effective value after earlier refunds, $U_i=s_i+c_i+R_i$ and $B_i=E_i+c_i+R_i$. On the small held route the [ordinary bounds](settlement.md#small-held-piece) give $s_i/U_i\le2\lambda_M$, $B_i\le(1+2e_M)U_i$ and variation at most $\omega$ in $R_i/U_i$. If the trigger failed, $z<\chi_M c_a$ would imply

$$
 \frac{R_i}{U_i}\le C_3K_M\chi_M+\omega\le2C_3K_M\chi_M,\qquad
 \frac{c_i}{U_i}\ge\frac12,\qquad
 \frac{x_i}{c_i}\le4C_3\chi_M.
$$

Take $4C_3\chi_M<e_{\rm back}$. The observed head difference contradicts this bound. The reserve is nonempty and the trigger must pass, even when a signed arm wins. Consequently

$$
 \frac{z}{B_a}\ge
 \frac{1-2\lambda_M}{(1+2e_M)(\chi_M^{-1}+C_3K_M)}
 \ge \chi_M/3.
$$

This proof uses only the ordinary share screen. It adds no comparison of individual share ratios to the protocol.

## One payment on the compensated account

Drop the old refunds, retaining the physical held piece as unspent. Save the actual compensated table, matching and entire raw account $B=E\sqcup C\sqcup R$ before any move. The [funded fallback bound](settlement.md#sufficient-precision-and-costs) gives row shortfall at most $t_h$ in $B_i$ units, with $h=0$ here.

Use a single loss threshold

$$
 g_0=\chi_M/4,\qquad
 \Lambda=\frac{g_0}{1600(k+1)\cdot10^6(k+1)^4}.
$$

Evaluate all the following actual alternatives on the frozen entrance graph in $B_i$ units.

- Leave the compensated positions unchanged.
- If a signed pair was selected, install it in both orders between the fixed minimum-range pivot and each other eligible heavy label of the selected class using the ordinary intact hosts and backup swaps.
- For each $h\in J\setminus\{h_0\}$ interchange $X$ at $h_0$ with $D_h$ at $h$. Keep $Y$ fixed.

Pay only the winner by the [local selector](schedule.md), prioritizing a split. The two proofs of progress use different comparison tables, but the selector compares successor graphs on the same entrance. The unchanged layout is both the actual signed base and the position $h_0$ for the movable piece.

For the movable proof alone replace $X$ by the value of $Y$ at $h_0$ to define the common numerical weights $a(M)$. Put $y_i=(v_i(X)-v_i(Y))/B_i$ on the offered audiences. For every offered $h$, including $h_0$, the physical weights satisfy

$$
 |a_h(M)-a(M)-y_{M[h]}|\le2\eta.
$$

Indeed $|v_i(D_h)-v_i(Y)|\le\eta c_i$ and $c_i\le B_i$ at both changed labels. The common numerical table is never an alternative. Every $|y_i|\le1/K_M$ by the reserve inequality. If the nonsigned source won, $|y_a|\ge\chi_M/3>g_0$, and every nonpendant has magnitude at most $e_{\rm in}<g_0/100$. The attainer is therefore protected. These are exactly the hypotheses of the [movable graph argument](placement.md#the-movable-piece). Its proof remains valid at the smaller common $\Lambda$, with $2\eta\le\Lambda$. If the signed source won instead, its normalized range is at least $\chi_M/3$ since the representative has score zero. The [signed progress proof](placement.md) applies with lower bound $g_0$. In either case the offered family contains a sufficient graph event.

All choices are affordable, including those outside the family furnishing the bound. A movable swap changes any entry by at most $1/K_M+2\eta$. A signed swap changes any entry by at most $1/K_M+20\eta$ by the covered arm difference and whole-host errors. The old matching therefore has shortfall at most $t_h+2/K_M+40\eta$ in every candidate. By the [price bound](../../manuscript/sections/app5.tex#L49-L52), even after raising the marked entries by $\Lambda/k$, total support is at most $k^3(t_h+2/K_M+40\eta+\Lambda/k)<1/4$. A successful payment gives the ordinary new guard and accuracy. On failure undo the candidate moves and use the saved assignment and failed-grant indicator on the same $B$. The payment is never executed on a fictitious replacement by $Y$.

## Precision and charges

Follow the [settlement precision order](settlement.md#sufficient-precision-and-costs) through $e_{\rm back}$. Choose the movable parameters **before** $e_{\rm in}$. They need no fine-angle nomination bound.

1. Use $e_M\le\epsilon$, $\lambda_M=\rho e_M$, $P/K_M\le\epsilon\lambda_M$, where $P$ bounds the signed lists and $\rho$ is the density floor. Increase $K_M$ if needed so $1/K_M\le N^{-30}$. These can reuse the fixed-placement settings.
2. Choose $\chi_M>0$ with $C_3K_M\chi_M\le1/100$, $4C_3P\chi_M\le\epsilon$ and $4C_3\chi_M<e_{\rm back}$. Choose $\omega\le\min(\lambda_M,K_M\chi_M)$ and the settlement grant tolerance at most $\epsilon\lambda_M/4$. Compute $g_0,\Lambda$ above.
3. Choose $e_{\rm in}<g_0/100$ and any stricter angle requirements. Then set the angle tolerances and their own multiplier. Finally impose $20k\eta\le\Lambda$ to cover whole-matching errors and tighten the raw checks as above. All choices can use fixed powers of $N$. There is no dependence from the movable multiplier back to the inner angle threshold.

All $x_i$ and every candidate table use the public stock readings and the reconstructed entrance table. The demand uses the same one mark per row, with the usual single signed extension only when applicable. No new layout, all-row pass, host or region is required. The selector executes one physical payment. The charge fits the existing genuine launch allowance including rejected trials.

**R1.** Retire `A.topup` for its sole use. Extend `A.reserve`, `P.reserve`, `I.signal`, `P.signal` and the common selector `A.best`. Keep `P.topup` since bounding movement and preserving a protected witness are still necessary. Keep `A.move`, `B.heads`, `P.head` and all the ordinary signed and nonsigned handling. The existing nonsigned route and its source choice apply unchanged, while the no-trigger contradiction is the existing calibrated estimate applied to one more demand. This gives **one further rule saved** under that accounting. A separate charge for this compatibility argument would offset the point.
