# One growing list of readers and one separating statistic

**Result.** A failed physical moment supplies both a new reader and a direction in which to move a single statistic. The listed means remain separated through every retry on the same residue. This replaces [partition refinement and prefix extraction](../../manuscript/sections/app5.tex#L342-L361) and [the projection of the complete prefix history](../../manuscript/sections/app5.tex#L668-L697). The same rule works with a restart on a common reserve or the earlier prescribed-child construction.

There is also a sharp bound for a separate rounding problem. For valuation rank at most $r\le k^\alpha$, any fixed $0<\alpha<1$, all the planned label values can be preserved simultaneously in $O_\alpha(k^2r)$ individual queries under the rate and precision assumptions below. A matching lower bound for $r\ge2$ holds even for one proposed minority agent. This explains why unconstrained rank still presents a difficulty for using that stronger interface in every physical division.

## State on one physical piece

Normalize positive rows on the current $U$ as $\mu_i=v_i/v_i(U)$. Keep these units even on a cleanup subset. Exclude null rows and use the existing all-null rule if necessary. Start with one positive reader on the list and $Q=1/2$ everywhere. Never clear the list or reset $Q$ on a retry on this $U$. When an actual grant pass changes the unspent piece to a new common reserve, start a new list and statistic there.

Use the [compiler scales](../../manuscript/sections/app5.tex#L650-L666) $P_0=L_0(k+2)$, $L_0\ge1000$, $\Lambda=P_0^{-D_0}$, $\eta=\gamma\Lambda^{10}$, $\delta=\Lambda^5\eta$. Here $\gamma$ is the uniform reserve fraction, $D_0>10$ satisfies the other precision constraints, and all positive accuracies are bounded below by fixed inverse powers. The same-population option $\gamma=\Lambda^{15}/P_0^3$ works. Hold these values fixed throughout attempts on one $U$. Set

$$
 M=8(k+1),\quad e_o=\frac{\eta}{4M^2},\quad
 e_f=\frac{\delta}{4M^2},\quad d=\frac{\eta}{P_0^9}.
$$

Thus $e_f/e_o\le1/(100k^2)$ and $e_o/(20k^2)\ge d>\Lambda\eta$. In the earlier notation $d=\eta/P_0^{a_0+7}$ one can take $a_0=2$ here. No prefix gap is required.

## Trial and test

Use the [uniform batches with one continuation color](../two-child/division.md#audit-of-common-rounding). Ask for the moments to accuracy $e_f/4$ in **every listed row**. Test every positive row on these same moments at the ordinary threshold $e_o$. On success accept the batch. On failure update $Q$, append the first failed reader in fixed order, and retry just the failed batch subject to budget and high-rank stops. A listed reader cannot fail. Normalizing temporarily on a smaller remainder for private rounding only strengthens the resulting bound in $U$ units. A reader null on that remainder has zero moments there.

More precisely, for an assignment of a batch and a continuation, the current rates are the original pending rates divided by their sum. Use equal rates in case of a zero denominator. The continuation rate $p$ is the sum for all future colors. For a pending future color its current conditional rate is $p$ times its conditional rate on the next remainder, including at zero denominators. Preserve the assigned colors' masses directly. For the continuation use weights given by a basis of the future conditional rates. Choose a maximum absolute minor on independent atom rows as in [the basis argument](../../manuscript/sections/app5.tex#L283-L291). Every coefficient in that basis has magnitude at most one. There are at most $M$ terms, and in fact the span dimension of the original rates plus one suffices by common division and one indicator of the zero set.

Each accepted batch therefore changes any remaining target by at most $M e_o$ in every positive row and by at most $M e_f/4$ for each already listed reader. With fewer than $M$ colors even including the offers and cleanup, each final error is at most $\eta$ in every positive row and $\delta$ in every row listed **at the start of the attempt**. A reader appended during an attempt may have received only ordinary accuracy on earlier batches. That reader need only meet the ordinary guarantee until the next full retry.

For any failed test let $C'$ be the current remainder, $Y$ the actual set tested for an assigned or continuation color, $p$ that color's current rate and $g$ its test weight in $[0,1]$. Take the signed step function on the original piece

$$
 F=\mathbf1_{C'}g(\mathbf1_Y-p)
$$

with value zero outside $C'$. Its mean in each row is exactly that test's signed error. It also covers a failure during cleanup by extending by zero outside the current portion of the unused union. All boundaries of $F$ are already public. No private intermediate bisection inside a constant run is needed. Even when all provisional grants are discarded, the reading on $U$ stays valid.

## Online separation proof

At a failure write $q_i=\int Q\,d\mu_i$ and $f_i=\int F\,d\mu_i$. The appended reader $a$ satisfies $|f_a|>e_o$, whereas $|f_i|\le e_f/4$ in every prior list member. Choose the first $j\in\{0,\ldots,k-1\}$ satisfying

$$
 \left| q_a+\frac{j}{4k^2} f_a-q_i \right|>\frac{e_o}{10k^2}
 \quad\text{for every prior list member }i.
$$

Update $Q\gets Q+jF/(4k^2)$. Compare with the old readers' means **before** moving them. Consecutive possible means of the new reader differ by more than $e_o/(4k^2)$, so any one prior reader forbids at most one choice. There are at most $k-1$ prior readers.

The increment is pointwise bounded by $1/(4k)$ in absolute value. Fewer than $k$ updates keep $Q$ in $[1/4,3/4]$. Once a reader has been listed, all subsequent updates together move that mean by at most $e_f/16$. For any pair, the earlier reader may move as soon as the later one is inserted, and the later reader only needs a drift allowance for subsequent moves. Their distance at every later time is at least

$$
 \frac{e_o}{10k^2}-\frac{e_f}{8}\ge\frac{e_o}{20k^2}\ge d.
$$

No independence between tests is needed. The search and update take no new queries.

## Two consumers of the statistic

**Restart.** On overrun snapshot the current list of $t$ readers and the current $Q$. For a common-reserve restart take a central gap of the snapshot means and let $c$ be its midpoint. At least $\lfloor t/2\rfloor$ designated means on each side are separated from $c$ by at least $d/2$. In the former prescribed-child version take the sublist in the largest positive group, losing at most the number outside that group. The active statistic can keep changing on later failures but the rates of offers in this attempt are determined by the snapshot. All snapshot readers receive the fine guarantee for this whole attempt.

For the common reserve $W$, the rescaling $c_i=\gamma/v_i(W)$ in original unit-total notation is between $1-2\Lambda^{10}$ and $1+2\Lambda^{10}$ by the mass test. Use the two offer families of rates $\Lambda(1\pm(Q-c)/4)$ from the [menu construction](../../manuscript/sections/app5.tex#L704-L744). The best net offer in each family lies between the value of a zero-price offer and the largest raw offer. Both are within $2\delta$ of their scaled intended value for a snapshot reader. The difference of the two best net values is thus within $4\delta$ of $c_i\Lambda(q_i-c)/2$ there. Each separated extreme has the needed lead

$$
 (1-2\Lambda^{10})\Lambda d/4-4\delta>\Lambda^3\eta .
$$

This supplies the signed offer proof. On an actual change to $W$ the new target uses a gap proved in the physical offer holdings. No inheritance of the old $Q$-means on $W$ is assumed.

**High rank.** Stop before another cut when the list size reaches $k^{0.95}$. Use the latest running statistic, including any last rejected test. Take a central gap in the listed means and then a largest subgap after inserting all remaining positive means. Its width is at least $d/(k+1)$ and each side has at least $\lfloor |\mathrm{list}|/2\rfloor$ positive readers. These means are in the physical units of the current restore point. If a uniform fraction $b$ is rounded with errors $\xi$ in its mass and $Q$-moment, each normalized mean moves by at most $2\xi/(b-\xi)$. Thus the same restriction estimate used in [high-rank initialization](../../manuscript/sections/app3.tex#L398-L425) applies.

There is one source assumption to generalize. The [high-rank lemma](../../manuscript/sections/app5.tex#L524-L547) initially requires $O(k)$ breakpoints of $Q$. A failed-moment statistic can have more. Any finite **publicly measured** partition suffices here.

- Direct and private-block rounding start from recorded cells, including all discontinuities. The vertex argument bounds the cells that actually require new bisections by the number of moments, independently of the entering cell count.
- Restricting the statistic to a physical color uses old endpoints and the public boundaries of the new color. Further restrictions can reuse these values.
- The approximate allocator takes an ordered piece whose component values are recorded. No separate price or moment per breakpoint of $Q$ is needed. Its price grid can concatenate components across these seams. Cumulative sums locate a cut component, exact seams use existing endpoints, and a legal plateau cut is retained at its actual position under the [ordered-piece rule](../../manuscript/sections/app5.tex#L8-L20).

Merely knowing the coordinates would not suffice. All active readers' values on the relevant endpoints must be available. The statistic introduces no additional endpoint, and each snapshot adds at most one extra function to the dimension of the offer rates.

## Work and accounting

For a current list length $l<k^{0.95}$, batch width $b=\lceil k^{1/40}\rceil$ and the [private-block lemma](../../manuscript/sections/app5.tex#L315-L333), the cost of a trial is $O(kbl)$ including public readings. For peak length $R$ before the cutoff an attempt has $O(k/b)$ successes and at most $R$ failures, costing $O(k^2R+kbR^2)=O(k^2R)$. A final crossing is charged at its previous length. The list grows monotonically on each fixed $U$ and never exceeds the number of positive readers. Budget doubling and the minority guarantee of the actual successful division remain necessary for the unrestricted compiler.

There is no separate class partition or designated sample, no summation by parts to find a prefix, no logical-atom estimate needed to bound the gap and no final projection of the testing history. However a list, a refinement branch, an update of $Q$, a proof of separation and its use at high rank still matter. Keep the R1 charges of `A.represent`, `B.refine`, `A.stat`, `P.stat`, `A.restart` and `P.restart`. A stricter count could charge a new proof if it treated the earlier projection as free. No additional score is claimed for this substitution alone.

## A sharp bound for rounding at low linear rank

**Theorem.** Fix $0<\alpha<1$. On a recorded ordered piece with $k$ rows, suppose the normalized positive measures span a space of dimension at most $1\le r\le k^\alpha$. Let $O(k)$ nonnegative recorded step rates sum to one and have span dimension $O(\log\log(4k))$. Every active row has endpoint readings on their common recorded partition. For every fixed inverse-polynomial additive accuracy, an assignment realizing every color's planned mass in every row uses $O_\alpha(k^2r)$ individual queries. The constant depends also on the accuracy exponent and the rate bounds. No rank oracle, prior basis or determinant lower bound is needed.

For this standalone procedure use the growing list and uniform batches. Retry only failed batches, with no overrun, menu or high-rank exit. Set $\eta$ to the requested accuracy, take $M\ge k$ a fixed linear upper bound on the number of colors and set $e_o=\eta/(4M^2)$ and $e_f=e_ok^{-5}$. The earlier conditional error calculation still applies. There is no need to compute $Q$. All-null inputs are immediate given the total values.

### Why only a linear number of failures can occur

Let $J$ be the final number of failures and $F_1,\ldots,F_J$ their actual signed tests. Since every failure adds a new reader, $J<k$. Ignore the trivial case $J=0$. For each reader define a column $x_i\in[-1,1]^J$ with coordinates $\int F_j\,d\mu_i$. The vectors span a space of dimension at most $r$ by linearity. These vectors use future tests in the analysis only.

Write $i_j$ for the reader added at failure $j$. Put

$$
 A_j=e_f^2 I+\sum_{h<j} x_{i_h} x_{i_h}^{\mathsf T}.
$$

All earlier readers were listed at failure $j$. In coordinate $j$ they have magnitude at most $e_f/4$, while $|(x_{i_j})_j|>e_o$. For coordinate vector $u_j$, the rank-one determinant formula and Cauchy–Schwarz yield

$$
 \frac{\det A_{j+1}}{\det A_j}
 =1+x_{i_j}^{\mathsf T}A_j^{-1}x_{i_j}
 \ge 1+\frac{(u_j^{\mathsf T}x_{i_j})^2}{u_j^{\mathsf T}A_j u_j}
 \ge 1+\frac{(e_o/e_f)^2}{k+1}.
$$

The added matrix has trace at most $J^2\le k^2$ and rank at most $r$. Hence

$$
 \left(1+\frac{(e_o/e_f)^2}{k+1}\right)^J
 \le \frac{\det A_{J+1}}{\det A_1}
 \le (1+k^2/e_f^2)^r.
$$

The logarithm of the left base is $\Omega(\log k)$ by the finer listed tolerance. The logarithm of the right base is $O(\log k)$ by inverse-polynomial accuracy. Thus $J=O(r)$. Explicitly if $M\le Ck$ and $\eta\ge ck^{-A}$, then

$$
 J\le r\,\frac{\log(1+16C^4 k^{2A+16}/c^2)}
                    {\log(1+k^{10}/(k+1))}.
$$

The same argument works with $e_f/e_o=\Lambda^5$ on a fixed piece in the unrestricted compiler. It also tolerates approximation by a common $r$-dimensional space of measures to error $e_f/4$ against every signed test of absolute value at most one. Use the approximating vectors with $e_o/2$ as the lower bound, $e_f/2$ as the prior-coordinate bound and $4k^2$ as the trace bound.

### Query count

Set $b=\lceil k^{(1-\alpha)/2}\rceil$ and $\ell=\max(1,\lfloor(1-\alpha)\log_2(k)/2\rfloor)$. The list length is $R=O(r)$. The rate span fits $O(b)$, so each batch has $O(bR)$ moments with at most $R$ rows per color. Since $R2^\ell=O(k)$, private-block rounding uses $O(kbR)$ queries per trial including public readings. The number of blocks is bounded since $\ell=\Omega_\alpha(\log k)$ and $e_f$ is inverse polynomial. There are $O(k/b)$ successful batches and $O(r)$ failures. The total is

$$
 O\bigl(kbr(k/b+r)\bigr)=O(k^2r)
$$

since $br=O(k)$. At $\alpha=0.95$ the existing width $k^{1/40}$ and smaller block length $\lfloor\log_2(k)/100\rfloor$ with minimum one work as well. The list may have length $C' k^{0.95}$ for a fixed $C'$ since $R2^\ell=O(k^{0.96})$. The unrestricted compiler retains its own earlier stopping threshold.

Applied to a prepared proper split with minority $s$, this gives the [ordinary physical allocation](../../manuscript/sections/app5.tex#L714-L719) and the required $O(k^2s)$ charge when $r=O(s)$ and $r\le k^\alpha$. Restricting and renormalizing measures on a later common piece cannot increase their linear rank. This does not justify charging $O(k^2r)$ to an unrelated smaller minority.

## Why simply serving all readers cannot pay for a small minority

**Rank-sensitive lower bound.** For each $2\le r\le k$, even with a promise of valuation rank at most $r$ on $U$, a proper split with a singleton minority can require $\Omega(k^2r)$ individual Robertson–Webb queries if the output must realize all $k$ common label targets to sufficiently fine accuracy in every row.

Normalize $U$ to unit length with uniform measure $\mu$. Set $m=\min(r-1,\lfloor k/2\rfloor)$ and partition $U$ into $m$ equal public intervals $J_h$. The $m$ specialized rows have densities

$$
 \frac{d\nu_h}{d\mu}=1-\lambda+\lambda m\,\mathbf1_{J_h},
 \qquad \lambda=1/(2m).
$$

The remaining $p=k-m$ readers initially have measure $\mu$. The specialized rows average to $\mu$, so the starting dimension is at most $m$. Supply all public seams and their values, and even the specialized formulas for free. Every density lies in $[1/2,3/2]$.

Let each label's common target be $a\ge1/(2k)$ and let $0<\xi\le1/(1000km)$. Additional colors are allowed. If all $k$ label sets $Y_j$ attain this accuracy in every row, the specialized and uniform tests imply

$$
 \mu(Y_j\cap J_h)\ge\frac{a-2\xi/\lambda}{m}\ge\frac1{3km}
 \quad\text{for every }h,j.
$$

For one of the $p$ uniform readers form a private grid on $J_h$ from the public seams and all endpoints in that reader's queries, both arguments and replies. With fewer than $k$ cells, some $Y_j$ is never a strict majority in any cell. In each nonempty cell $C$ write $u=\mu(C\cap Y_j)$ and $v=\mu(C\setminus Y_j)$. Decrease this reader's density by $1/4$ on $C\cap Y_j$ and increase it by $u/(4v)$ on the remainder. Since $0\le u\le v$, all new densities lie in $[3/4,5/4]$. All previous endpoint readings and cut replies stay valid. Strict positivity even gives unique cuts. The deterministic output is unchanged, although this reader loses at least $1/(12km)>2\xi$ on $Y_j$. The new instance has dimension at most $m+1\le r$ since only one row changed.

Consequently each of the $p$ uniform readers requires at least $k-1$ own interior endpoints in every $J_h$ on the initial transcript. A standard interval query supplies at most two. Thus the count is at least $pm(k-1)/2=\Omega(k^2r)$, charging any extra private interior readings to the bill. This applies even when arbitrary output boundaries are computed without querying them.

These targets fit the [fractional-plan interface](../../manuscript/sections/app5.tex#L64-L79). Take one singleton, one group of size $k-1$, zero refunds, all comparisons open and $\beta=1/(1000k^2)$. Give each reader old holdings worth $1/k$ on each own-group label and $1/k-5\beta$ on each other label in that reader's $U$ units. Disjoint old hosts with positive constant densities suffice. Each reader holds an exact favorite. Give every label constant rate $(1-\beta)/k$, leaving spare $\beta$. Common balancing adjustments and equal reserve rates preserve common label targets. If the rank promise is required on the whole cake, use $r\ge3$ and $m=\min(r-2,\lfloor k/2\rfloor)$, with all specialized rows in the larger group and one uniform reader as singleton. The second old-holding profile adds at most one further dimension.

**Rank one.** Under an explicit rank-one promise all positive normalized rows coincide. Move the fractions to a vertex preserving all color masses, freezing integral cells. With $O(k)$ colors only $O(k)$ positive fractions remain on fractional cells by [the vertex count](../../manuscript/sections/app5.tex#L235-L250). Realize them exactly by consecutive value cuts in one reader, preserving the support. All other normalized readings follow from the promise. A matching $\Omega(k)$ example uses a uniform initial transcript and $k$ equal targets on one interval. With fewer than $k-1$ interior endpoints jointly, the same cell perturbation applied to all readers identically preserves rank one. In contrast, any procedure also required to succeed on rank two needs $\Omega(k^2)$ queries even on a rank-one transcript by taking $m=1$ above, since one reader alone could vary.

For $2\le r\le k^\alpha$ the lower and upper bounds match in the worst case over the rank class at fixed inverse-polynomial accuracies $\xi\le1/(1000km)$, including $k^{-4}$ for large $k$. The lower bound concerns the full table of moments on a valid compiler entrance. It does not establish reachability from a specific initial state or constrain protocols that use a different physical split, exploit existing margins, or charge actual graph progress.
