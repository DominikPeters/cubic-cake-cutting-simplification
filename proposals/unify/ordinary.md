# The same two-copy choice at an ordinary overrun

This is an optional transfer of the [two-copy argument](split.md#the-main-observation) to ordinary attempts. It does not change the high-rank analysis. Replace the offer attempt in [the common compiler](../compiler/common.md#offer-attempt). Keep its snapshot of $t$ readers, midpoint $c$, prepared base $b_j$, reserve $W$, and precision parameters. Write $p$ for the positive population and $\mu_i(U)=1$. Recall

$$
 \gamma=\Lambda^{15}/P_0^3,\quad \eta=\gamma\Lambda^{10},\quad
 \delta=\Lambda^5\eta,\quad d=\eta/P_0^9,\quad g=\Lambda^3\eta.
$$

## One assignment

Each of $2p$ primary labels $\ell$ has two separate arms $M_\ell^\pm$. Round $W$ at rate $\gamma$ and the $4p$ arms at rates

$$
 f_\ell^\pm=\frac{\Lambda}{2}\bigl(1\pm(Q_0-c)/4\bigr)
$$

before any base grant. Their total rate including $W$ is still $x=\gamma+2p\Lambda$. Use [scalar extraction](../physical/scalar.md) with $M=8(k+1)$. In its error sum, replace $3k+1$ by $5k+1$. Even $2+4(5k+1)+k<4M^2$. Thus the ordinary error $\eta$ and the snapshot error $\delta$ still hold for every early color. In scaled units $c_i=\gamma/\mu_i(W)\in[1-2\Lambda^{10},1+2\Lambda^{10}]$, every positive reader values $W$ at $\gamma$.

Run one maximum-weight assignment of the $2p$ copies $(i,\sigma)$ to the primary labels. **Each sign sees all $2p$ labels.** Its score at $\ell$ is $a_{i\sigma\ell}=c_i\mu_i(M_\ell^\sigma)$. Take subtractive supporting prices $q_\ell$ with minimum zero, by negating and translating additive support. Since each row varies by at most $4\eta$, comparison with a zero-price label gives $0\le q_\ell\le4\eta$ on every assigned label. Write $A_i^\sigma=\max_\ell(a_{i\sigma\ell}-q_\ell)$, attained at that copy's assignment.

For each snapshot reader the difference at **every** label is within $4\delta$ of

$$
 c_i\frac{\Lambda}{4}\left(\int_U Q_0\,d\mu_i-c\right).
$$

The same price cancels at each label, so the bound passes to $A_i^+-A_i^-$. At least $\lfloor t/2\rfloor$ differences exceed $g$ and as many are below $-g$, since $(1-2\Lambda^{10})\Lambda d/8-4\delta>g$ for $\Lambda=P_0^{-D_0}$ with $D_0>10$.

Add a common credit $r=h g/(2p)$ to the plus option, $0\le h\le p$ integral. Each row forbids at most one choice by $|A_i^++r-A_i^-|<g/(4p)$. Choose a surviving $h$. **Redeem the best supported option of the two copies** for each buyer, keeping just its assigned arm. Distinct winners use distinct primary labels. Both minorities survive since $r\le g/2$. Charge the winner of label $\ell$ and sign $\sigma$ the subtractive price $q_\ell-r\mathbf1_{\sigma=+}$. Each buyer's net value leads every redeemed arm weakly and every opposite-sign arm by at least $g/(4p)$. These prices have range at most $4\eta+g/2$.

## Return to the common reserve

Splice the $3p$ unused arms $L$ into the ordinary base pass. Continue scalar extraction on each remaining piece at its conditional rates for the pending base and use $1/k$ for every label on $L$. No step tests the ideal rates against the original measure on an arbitrarily selected remainder. The [scalar error calculation](../physical/scalar.md#error-without-continuation-moments) gives each base grant $G_j$ value $\int_U b_j\,d\mu_i+\mu_i(L)/k$ within $\eta$. The common term cancels in comparisons.

Rematch the true old holdings plus $G_j$ on the open positive graph in scaled units. The prepared matching has shortfall at most $4\eta$, so the optimum's shortfalls and nonnegative additive support $u_j$ are at most $4k\eta$. Attach each redeemed arm to its buyer's new label $j$, writing $h_j$ for the arm's subtractive price. Translate $u_j-h_j$ to minimum zero on positive labels, giving $0\le\pi_j\le(4k+6)\eta$. Use zero on frozen labels. With constant corrections $\pi_j/\gamma$ on $W$, every open comparison between positive agents adds the supported base and net arm advantages. The opposite-sign lead in $W$ units is at least

$$
 \frac{g}{4p\gamma}=\frac{\Lambda^{13}}{4p}>4\Lambda^{15}.
$$

Against a frozen rival the arm and correction help. In $U$ units the lead is at least $4\Lambda^{15}-(2+8k)\eta\ge2\Lambda^{15}>4\Lambda^{15}\mu_i(W)$. Null holders keep actual favorites. Thus the same invariant holds on $W$ with zero real promises, $w=1$, and total correction at most $k(4k+6)\Lambda^{10}\le N^{-12}$. Reset the list and statistic and continue the ordinary compiler with all open edges unchanged. No arm prices pass to a child.

All late split failures still update the same list. Public seams allow the same splice, and assignment and credit selection use recorded values. With peak list size $R$, at most $3+4(5k+1)+k$ accepted splits plus $R$ failures at $O(kR)$ queries each cost $O(k^2R)$. Each minority still has at least $\lfloor t/2\rfloor$ agents, preserving the [geometric charge to the actual division](../compiler/common.md#cost-and-termination).
