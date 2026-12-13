# Turning a genuine return into physical children

[Outer algorithm](README.md) · [Trial](trial.md)

The entire procedure stays on the same $k$ people until it can release actual groups. Old bundles and the disjoint ordered residue $U$ are physical. Normalize positive rows by $v_i(U)$ and call the resulting measures $\mu_i$. Null readers hold actual favorites and their matched labels are frozen. Let $p$ be the number of positive readers. Complete immediately if $p=0$. All rates below describe temporary plans. None passes to a child.

## One supported partition

Maintain a matching $M$, a proper partition of its pairs, and nonnegative correction rates $z_j$ with pointwise sum at most $\xi=N^{-10}$, $N=1000k$. Adding $\int z_j\,d\mu_i$ to the normalized fixed value makes every matched label a favorite, with lead at least $4\Lambda^{15}$ against open labels outside its group in positive rows. Dropping the corrections therefore leaves the **same** matching within $\xi$ on the physical holdings. This is the state to which a rejected attempt returns.

Optimize the positive assignment on its open positive labels. Its nonnegative supporting prices $q_j$ have sum at most $k^2t_0$ since the supplied matching was feasible with total shortfall at most $kt_0$. Use price zero on frozen labels. Put $z_j=q_j+\zeta f_j$, $\zeta=\xi/(8k^2)$.

| Entrance | Groups and choice of $f_j$ |
|---|---|
| Mixed nullity | Separate positive and frozen pairs. Give positive labels 1 and frozen labels 0. |
| Graph requiring division | Contract matched pairs. Put an arc from each reader to the holder of each open rival. Use strongly connected components and integer ranks between 0 and $k-1$ decreasing strictly along intercomponent arcs. |
| Measured return | Take a largest consecutive gap in the normalized means of the indicator $D$ and its midpoint $c$. Give high and low holders $1+(D-c)$ and $1-(D-c)$ respectively. |

For constant plans put $D=0$. In the graph case every remaining edge lies in some perfect matching exactly when its endpoints after contraction are in the same strong component, by alternating cycles. Thus a graph requiring division gives a proper partition. In the measured case the gap is at least $\sigma^{325}/(k-1)$. Across it, the added difference is twice $\zeta$ times the distance to the midpoint. In the null case rematching can cost at most $(k+1)t_0$ against a frozen label, leaving at least $\zeta/2$. These are the [entrance estimates](../proposals/compiler/entrances.md). A bounded population can round the group plan directly to the required accuracy using [direct rounding](../manuscript/sections/app5.tex#L231-L250).

## The loop

With $P_0=L_0(k+2)$ for sufficiently large constant $L_0\ge1000$, take $\Lambda=P_0^{-D_0}$ for a fixed $D_0>10$. Require $\Lambda^{15}\le\sigma^{333}$, $20k\Lambda\le1$ and $16k^2\Lambda^{10}\le\min(1/4,N^{-12},\tau/10)$ where $\tau$ is the requested child tolerance, at most $t_0$. Fix once
$$
 \gamma=\Lambda^{15}/P_0^3,\qquad \eta=\gamma\Lambda^{10},\qquad
 \delta=\Lambda^5\eta,\qquad d=\eta/P_0^9,\qquad g=\Lambda^3\eta.
$$
These symbols are independent of the trial parameters. Let $B=\lceil k^{19/20}\rceil$.

```text
Start a residue with one listed positive reader and Q = 1/2
Set budget to 8(s+1), where s is k minus the largest positive group size
Begin an ordinary attempt
Before each split, including retries
    if list length reaches B
        restore physical holdings on this residue and run the ballot exit
    if list length exceeds budget
        discard the current attempt but retain the list and Q
        copy both into a snapshot, double the current list length for the new budget
        begin an offer attempt on this same residue
    try the next scalar split
    on failure append a reader, update Q and retry this split
On ordinary success release the physical children
On offer success commit the awards, replace U by the common reserve
    and start a new residue with the renewed supported partition
```

**Scalar split.** For a recorded part $C$ and rate $f$ on it seek a physical $Y\subseteq C$. Put $M_*=8(k+1)$, $e_o=\eta/(4M_*^2)$ and $e_f=\delta/(4M_*^2)$. Apply [private-block rounding](../manuscript/sections/app5.tex#L315-L333) to two colors to enforce error at most $e_f/4$ in listed rows. Publish the boundaries. Test all positive rows to $e_o$ in the units of the entire current $U$. If a test fails, set $F=\mathbf1_C(\mathbf1_Y-f)$, extended by zero. Add $jF/(4k^2)$ to $Q$ for the first $0\le j<k$ putting the new reader's mean more than $e_o/(10k^2)$ from each previous listed mean before the update.

Each old mean excludes at most one multiplier. Each old row drifts at most $e_f/16$ over all subsequent updates. Thus $1/4\le Q\le3/4$ and listed means stay separated by at least $d$. This uses the tested physical endpoints. The offer snapshot stays fixed across retries. See [online separation](../proposals/compiler/rounding.md#online-separation-proof).

**Base.** For total reserve and offer rate $x$ assign label $j$ the rate
$$
 b_j=z_j+(1-\sum_\ell z_\ell-x)/k .
$$
The common term is nonnegative and cancels from comparisons. In an ordinary attempt take one reserve of rate $\gamma$ per group and set $x$ to their sum. On success each reserve is worth $\gamma\pm\eta$ in every positive row. Internal shortfall is at most $2\eta\le\tau(\gamma-\eta)$. The outside lead is at least $4\Lambda^{15}-2\eta>\gamma+\eta$, enough to close every outside comparison. A frozen reserve can go to a frozen label.

**Offers.** For a snapshot of size $t$ let $c$ bisect a central gap of its $Q_0$ means. Set $x=\gamma+2p\Lambda$. Cut one common reserve $W$ at rate $\gamma$ and $p$ offers of each sign with rates
$$
 f^\pm=\Lambda(1\pm(Q_0-c)/4).
$$
Pause before extracting the bases. Scale each positive row by $\gamma/\mu_i(W)$. Independently maximize the complete assignment of each sign to positive readers. Use subtractive prices with minimum zero in each family. Since each family's actual values have row spread at most $4\eta$, its prices are bounded by $4\eta$. For a snapshot reader the net difference differs from the scaled target difference by at most $4\delta$. In each direction at least $\lfloor t/2\rfloor$ readers therefore have a gap greater than $g$.

Shift all plus prices by the midpoint of a widest interval in $[-g,g]$ containing no net difference in its interior. Each reader takes her preferred assigned offer. Assignments within each family are injective. Every reader beats all chosen offers of the other sign by at least $g/(p+1)$ net, and both witness counts persist. Divide all unused offers together at equal rates across labels during the base pass.

**Realizing the rates.** Split first by the indicator $D$, then within each side by the snapshot rate $Q_0$ if present. On at most four parts evaluate the rates at the corresponding two bits. They sum to one and each is affine in at most one bit. Extract each color in succession at its fraction of the remaining total, skipping zeros, giving the last color the rest. Keep the same list through both stages and the unused offers. With remaining nominal rate $s$, mass error $u$ and split error $v$, extracting rate $a$ gives errors $au/s+v$ and $(1-a/s)u-v$. Thus errors grow at most additively. The [scalar bound](../proposals/physical/scalar.md#error-without-continuation-moments) gives $\eta$ for everyone and $\delta$ for the initial list. For a base the actual unused mass divided by $k$ is a common addition.

**Renewal.** Rematch the positive labels on the actual base and old table in scaled units. Their shortfall before rematching is at most $4\eta$. Let $u_j$ be the resulting supporting prices. Attach each chosen offer to its buyer's new label. Subtract its offer price from $u_j$ and translate the positive-label differences to minimum zero, obtaining $\pi_j\le(4k+6)\eta$. Set $z_j=\pi_j/\gamma$ on $W$, zero on frozen labels. The adjusted lead is the sum of supported base and net offer leads divided by $\gamma$. In particular opposite signs are separated by at least $\Lambda^{13}/(p+1)>4\Lambda^{15}$. Frozen rivals remain protected since the previous $4\Lambda^{15}$ margin loses at most $(2+8k)\eta$ before normalization on $W$. The correction cap holds. This is the only restart changing the physical holdings. See the [rematching argument](../proposals/compiler/common.md#the-true-supported-target-on-the-common-reserve).

## Ballot exit

Take a central listed gap and a largest subgap left by all positive means. This gives two sides with at least $\lfloor B/2\rfloor$ positive readers each and a gap $\Gamma\ge d/(k+1)$. Drop the corrections. The matching has physical shortfall at most $N^{-8}$. Keep these sides and fix
$$
 \alpha=N^{-12},\qquad h=\alpha\Gamma/(100k),\qquad
 \rho=h/N,\qquad \epsilon=\rho\Gamma\tau/(100N^8).
$$

1. In current residue units round rates $1/2,\alpha,\rho,1/2-\alpha-\rho$ into main cake, option stock, tail and pool. Include the $Q$ moments on stock and tail. Error is at most $\epsilon$. Run at least one round.
2. At each positive matched label with open positive readers on both sides, select up to $B$ readers per side in fixed order. If there are $m$ such labels, cut a pair per label from stock at rates $(1\pm(Q-c)/2)/(2m)$, where $c$ bisects the two sides on stock. Use private blocks to give the selected rows accuracy $\alpha\Gamma/(96m)$ in stock units and publish values. With no mixed label send the stock to the pool.
3. Post each pair's row maximum at its label. Allocate the main cake by the [fixed-label market lemma](../manuscript/sections/app5.tex#L363-L523) on the positive graph with these posts. Give the actual holder her preferred arm. Allocate the pool and unused arms from empty holdings on the complete positive graph by the same lemma. Attach awards by reader. Use error at most $\epsilon$ in each call.
4. Close the selected incidences opposing each choice and all remaining positive-to-frozen comparisons. Repeat on the tail if any label is still mixed. Otherwise use the [two-color reserve division](../proposals/two-child/division.md#audit-of-common-rounding) for the two sides and release the children.

**Why this works.** The first market adds at most $\alpha+\epsilon$ to the initial shortfall while the main piece is worth at least $1/2-\epsilon$. This fits the lemma's $3N^{-8}$ allowance after rescaling. Its holder gets the posted value and no rival gains above the post. Every selected opposing reader sees a loss exceeding $h$, covering both errors and the whole tail. The second market supplies a gain of at least $1/(3k)-\epsilon$ by comparison with all $p$ awards, protecting against frozen labels. Surviving shortfall is at most $2\epsilon$ before tail normalization. Each restriction of $Q$ to a rounded uniform color of rate $x$ changes a mean by at most $2\epsilon/(x-\epsilon)$. Summing over at most $1+\lfloor k/B\rfloor$ rounds keeps both sides separated. Every still-mixed label lost $B$ edges in that round. Each final reserve is worth at least $3(\rho-\epsilon)/8$, sufficient for tolerance $\tau$. See the [ballot inequalities](../proposals/compiler/ballots.md#why-the-market-entrance-and-every-exit-work).

The imported allocator forms a bounded-price grid, assigns whole cells from priced stacks, rounds boundary cells and recursively treats a corrected reserve and independent leftovers. Use the [reserve grid correction](../manuscript/sections/app3.tex#L427-L433). Its fixed-exponent cost is $O(k^{2.76}\log(2k))$. Both recursive roles and the original spending branch remain charged.

## Cost

A scalar split with peak list size $R\le B$ costs $O(kR)$ using private blocks of depth $\max(1,\lfloor\log_2(k)/100\rfloor)$ since $R2^\ell=O(k)$. There are $O(k)$ successes and at most $R$ failures per attempt. Successive overrun lengths more than double on the same residue. A successful offer renews a minority of at least $\lfloor t/2\rfloor$, so the next budget exceeds $4t$. A largest frozen group prevents overrun and only positives join the list. Consequently the [sum of peaks](../proposals/compiler/common.md#cost-and-termination) is $O(a)$ for the **actual** number $a$ outside the largest child, including at high rank.

For $e$ new closures, the ballots select $O(e+kB)$ readers in total, charging the final short losing side once per label. The [block bound](../proposals/compiler/ballots.md#charging-individual-queries) costs $O(ke+k^2B)$. The market calls and direct passes together cost $O((1+k/B)k^{2.76}\log(2k))$. Since $a=\Omega(B)$ at this exit, the full cost is $O(k^2a+ke)$. The [outer sum](README.md#why-the-composition-would-be-cubic) needs no debt passed to a child.
