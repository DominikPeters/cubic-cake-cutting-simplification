# Removing the heavy-rank computation

This is a separate experiment against physical 44. The [combined version](settlement.md) still computes rank and uses the full retained score.

The [physical proposal](../physical/physical.json) can stop computing heavy-incidence ranks on candidate graphs. Give the actual unchanged layout a small positive bonus. Give extra weight only to large outlier differences on the offered movable heads. The proof still counts rank losses. A repeated example below explains why trying to remove that charge from the current accounting is harder.

## Selector

Keep the [physical candidates](../two-child/placement.md#3-one-numerical-selector), [movable stock](../two-child/movable.md#one-payment-on-the-compensated-account) and [arbitrary signed pivot](../compiler/progress.md). For each candidate use the same strict assignment-loss threshold and retain priority for a disconnected successor. Otherwise take the maximum of

$$
 T = U + w_j\left(m+\frac{b}{10000}\right),\qquad
 U=\frac{w_j p}{d_j}+\frac1L\log_2\frac{C(G)}{C(G')}.
$$

Use the [schedule notation](../two-child/schedule.md#counting-retained-payments). For a [bounded direct terminal](../two-child/leaves.md) use $K=k$ and $w_j=d_j=1$. Public deletions $p$ are relative to the incoming classes. Set $b=1$ on the actual unchanged alternative and zero elsewhere. Label it once even if both families use it. This is the physical position $h_0$ on a movable call. Never offer the fictitious common table in which $X$ has the value of $Y$.

Reuse the [fine-angle test](../two-child/placement.md#2-precision-nonneutral-cases-and-stock) in incoming units. Evaluate it on the readers before filtering to nonpendants. For the chosen movable pair $X,Y$ give incidence $(i,h)$ at any offered head $h\in J$ a unit weight exactly when $|v_i(X)-v_i(Y)|>e_{\rm in} c_i$. This is the same strict predicate used to detect eligible angles. The value $c_i$ can be zero. Sum these weights over **all** incidences removed by the candidate to get $m$, including for signed candidates present on this call. The weights are zero outside those heads and on calls without the movable stock. All values are recorded before selection. Integer weights keep the exact comparisons by clearing rational denominators and comparing integer powers. Keep the existing deterministic order for remaining ties.

Execute only the winning actual payment. A failed payment restores the same saved account and incurs no graph credit. Splits, other payment types, launches without a candidate family, null exits, abandoned work, small populations and all grant and verification steps are unchanged. No new queries, precision choices or matching experiments are required.

## Why it works

For a connected winner we prove either a heavy-rank loss or $U\ge w_j/10000$. Every weighted incidence belongs to a pendant since the chosen heads have no eligible nonpendant angle for this pair. Writing $y_i=(v_i(X)-v_i(Y))/B_i$ and $g_0=\chi_M/4$, every unweighted reader at an offered head has $|y_i|\le e_{\rm in}<g_0/100$ by $0\le c_i\le B_i$ and $B_i>0$ at funding, even when the signed source wins. Losing such a pendant's only heavy incidence decreases the individual rank. Suppose the winner has no rank loss and $U<w_j/10000$. Then its $m=0$. The actual unchanged alternative scores at least $w_j/10000$, whereas any other possible winner with $m=0$ and $U<w_j/10000$ would score less. Hence the unchanged alternative wins. Consequently

$$
 T< w_j/5000 \text{ on every candidate},\qquad
 m=0 \text{ on every candidate},\qquad
 G_0 \text{ has no rank loss}.
$$

At a dense level this excludes $\lfloor d_j/1000\rfloor$ public deletions and retention of at most $K^{-1/2}$ of the certificates at the usual large cutoff. The following checks exhaust the sources of a funded family.

* **Dense signed, including signed funding on a movable call.** In the [flat proof](../compiler/progress.md#at-least-one-eligible-label-has-range-below-r), the only use of rank is for the unchanged successor $G_0$. A common pivot reader in the two signed successors follows from the public loss bounds at a nonconstant pivot. Color connectivity is then needed only in $G_0$. The [wide proof](../compiler/progress.md#all-eligible-labels-have-range-at-least-r) uses the public loss and certificate bounds alone. Hence the hypotheses just obtained contradict both cases.
* **Movable funding.** In the [head argument](../two-child/placement.md#the-movable-piece) require the narrow subgraphs to include every weighted incidence. All survive in every candidate, so the same requirement holds in intersections carrying a common certificate. The shared count gives a narrow head. Its majority contains a nonpendant since at most $d/2$ are pendants there. Every weighted reader there has magnitude at most $e_{\rm in}+\Delta$, and every unweighted reader has magnitude at most $e_{\rm in}$. Thus one may take the original $u=e_{\rm in}+\Delta$ for **every original reader** of that head. The extreme with magnitude at least $g_0$ is weighted and survives, and a common nonpendant survives by the public bound. The last comparison still gives $g_0-e_{\rm in}-k\Lambda-2u-4\rho>k\Lambda$. This contradicts survival.
* **Terminal signed.** The [two orders](../compiler/progress.md#remaining-cases-and-composition) give an alternative with at most half the certificates. In a large phase its $U\ge1/L\ge w_{H+1}$ contradicts the assumed maximum. In a bounded direct terminal a strict certificate decrease deletes an edge. All labels are public at a genuine connected matching-covered entrance with more than one row, hence $U\ge1$. A singleton generates no signed demand. This proof does not require rank at the last level.

The [phase count](../two-child/schedule.md#counting-retained-payments) therefore applies to the winner with the same public, rank and certificate credits, changing only the absolute lower bound. The proof never charges $b$ or $m$ to the phase. The cost stays $O(n^3)$ under the retained physical lemmas.

## R1 audit

The actual change removes the computation of rank differences at both uses of `A.rank`, dense signed exchange and pendant placement. `A.heads` continues to distinguish pendants in the stock step. `P.rank` remains at both uses. The same angle predicate now weights public deletions, and the preference for the actual base modifies `A.best`. A permissive reading grants one point. If reusing the angle weights counts as a new method or as a restricted recognition of pendant rank loss, that gain disappears. I would record **zero firm new points**. An independent proof charge for the bonus comparison would make it worse.

Separately, the old `A.best` already uses one maximum across the following cases.

| Existing branch | Uses in R1 | Distinct commitment after evaluating the score |
|---|---|---|
| `B.rank` | Dense signed exchange and pendant placement | None. Both use the same maximum, payment and restoration. |
| `B.terminal` | Funded terminal exchange | None. There is no runtime half-certificate test. |

Under [R1 rule 2](../../rubric/README.md#counting-rules), these are candidates for a **retrospective** two-point reclassification of physical 44. The [original change notes](../two-child/placement.md#r1-comparison-with-the-experimental-manuscript) conservatively retained them. Keep `B.split`, `P.rank`, `P.last`, `A.cert` and the distinct progress proofs either way. This assessment gives no incremental protocol credit.

## A barrier to simply dropping the rank charge

Repeat the [single shortcut example](../../manuscript/sections/app6.tex#L157-L197) at disjoint pairs of a common complete core. Set $K=k=5r$. At each of the $r$ distinct core row and label pairs $(u,j)$ add four new rows and four new labels and the path

$$
 u,b_1,x_1,b_2,x_2,b_3,x_3,b_4,x_4,j
$$

together with shortcut $x_2j$. All gadgets use distinct new vertices. The number of edges stays between $r^2+9r$ and $r^2+10r$. At large $r$ this lies between $500A_2$ and $500A_1$, hence the genuine depth is two throughout. The core alone exceeds the $100d_2$ selection threshold. Every $b_i$ has a reader outside the selected component. Only the core labels are private. Every subset of shortcuts gives a connected matching-covered graph by extending core matchings diagonally in all gadgets, or activating any one path or shortcut and matching the remaining core.

At each step choose a fresh gadget. Give its $x_2$ signed score $g$ and every other row zero. Set the base entry at its shortcut to $-2g$, all others zero, with zero installation error. Every ordered exchange of two private labels and the base mark just that shortcut. The corresponding entry stays at most $-g$, and the graph without that shortcut is matching-covered. The deleted edge is public for the genuine entrance. It isolates exactly that $x_2$ in the heavy graph.

Every [sparse certificate](../../manuscript/sections/app5.tex#L185-L201) contains all the path edges incident to degree-two labels. It also contains $x_4j$ by degree two at $x_4$. Erase the targeted shortcut and reroute any matching that used it through $x_2b_3,x_3b_4,x_4j$. The displaced diagonal edges still extend via a matching through $x_2b_2$. Connectivity is preserved along the path. A resulting certificate has at most three preimages according as the shortcut was absent, unused or used by the marked matching. The used case reverses the indicated fixed rerouting. Consequently at least a third of the certificates survive at every step.

Over $r$ consecutive local steps the required leaf weights total $r/2$. In contrast the entire public, certificate and two edge charges sum to at most

$$
 \frac{r}{2d_2}+\frac{r\log_2 3}{L}+\frac rK
 +\frac K L\log_2\frac{r^2+10r}{r^2+9r}=o(K).
$$

Thus even aggregate charging by the other terms cannot replace the rank term in this local proof, including with all ordered private pairs available. These are successive legal graph and table instances of the exchange lemma. No assertion is made that the physical protocol can realize all those tables in succession. A history-sensitive restriction on physical tables could evade this obstruction.

[check_potential.py](check_potential.py) enumerates all certificates for two gadgets, including designated matchings, and verifies the rerouting map, all possible signed coefficients and the original inventory uses. It also tests the bonus inequality at representative boundary values including ties. This finite instance tests the combinatorics only. The asymptotic depth and degree inequalities above concern large $r$.
