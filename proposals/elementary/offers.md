# Alice sets the offers, Ben chooses last

**Result.** The [two-round rule](favorites.md) still gives a linear-query finish when people start with different values for their existing holdings. The extra step is a maximum weight matching and a sequence of switches between tied choices. This handles sparse comparison graphs as well as a complete one.

## Exact statement

There are $k\ge3$ people, $k$ labels with existing holdings and one available recorded piece $V$. Each person compares a given set of labels and must receive one of them. A perfect matching uses every label once. We may change the matching. Everyone values $V$ positively. Divide each person's entire row by their value of $V$.

* On $V$, all but two people have the same normalized measure $\mu$. Call the exceptions Alice and Ben, with arbitrary normalized measures $a$ and $b$. There is **no** common-measure assumption on existing holdings.
* Each allowed pair has a known fixed value $H_{ij}$ in the normalized row. Subtract the row maximum. Thus all allowed entries are nonpositive and each row has a zero.
* Some allowed matching $M_0$ has total initial shortfall
  $$
    \sum_i -H_{iM_0(i)}\le \frac{1}{48k}.
  $$
  This can be checked numerically. A per-row bound $1/(48k^2)$ suffices. Large deficits on unused edges are allowed.

There is a deterministic protocol using $O(k)$ **individual** Robertson–Webb queries on $V$ that exhausts it and gives everyone an exact favorite on their allowed labels. It handles arbitrary nonnegative nonatomic measures subject to the stated positivity, including zero subintervals and arbitrary legal cut replies. This count assumes that the common measure and the exceptional people are specified, existing values are supplied, and existing seams on $V$ are recorded. The [cost of verification and of use in a trial](preparation.md#nested-use) is separate. The number of arithmetic operations can be larger.

## The matching trick

First suppose there is a separate ordered offer for each label. When an offer gets shorter every reader weakly loses value at that label. What matters for each ordinary reader is the length **in $\mu$** plus that reader's own fixed value. The following instructions use a complete numerical table $G$, constructed below.

1. **Alice marks a tie.** Let her shorten the offer at each label to give her the same total score everywhere, including her fixed value. Denote the resulting lengths in $\mu$ by $q_j$.
2. **Leave two labels free.** Match just the $k-2$ ordinary readers to distinct labels to maximize the sum of their scores $G_{ij}+q_j$. Two offers remain unoccupied.
3. **Shorten the occupied offers.** For each occupied label $j$, find the smallest total loss incurred by moving its holder to a different label, that holder to the next label, and so on until a free label is filled. Shorten $j$ in $\mu$ by that loss. Compute every such loss on the same initial matching, then make the cuts. Leave the two free offers untouched.
4. **Ben chooses any favorite.** If the label is occupied, carry out the corresponding chain of moves. Everyone on the chain is now indifferent to moving. Give Alice the other free offer.
5. **Finish the unassigned cake** with the [two-round rule](favorites.md), attaching each new award to the label its recipient just obtained.

Alice never needs to know what Ben wants. Both initially free offers stay at her target and nothing else increases. Ben's choice only needs one of those two exits. Before the last step everyone already has a favorite. The additional awards themselves are envy-free, so the two sets of inequalities add.

## Why the moves are ties

For a label $j$ occupied by reader $i$, draw an arrow to every other label $\ell$ with gain
$$
 g_{j\ell}=G_{i\ell}+q_\ell-G_{ij}-q_j.
$$
Free labels have no outgoing arrows. Each simple cycle and each simple path ending at a free label has nonpositive total gain, because the reassignment is feasible and the original matching maximized the sum. A walk to a free label gains weakly from deleting any cycle. Thus the maximum gain $d_j$ to a free label is attained by a simple path and is nonpositive. Put $d_j=0$ at the free labels. There is a direct arrow to each free label from every occupied one.

Set $p_j=q_j+d_j$. For each arrow,
$$
 d_j\ge g_{j\ell}+d_\ell,\qquad
 G_{i\ell}+p_\ell-G_{ij}-p_j=g_{j\ell}+d_\ell-d_j\le0 .
$$
Thus the ordinary readers already have favorites at the new lengths. A maximizing path from $j$ has new total gain $d_j+0-d_j=0$. Every term on it is nonpositive, so **each move separately is a tie**. Following it frees Ben's chosen label without lowering anyone's score. If Ben chooses an already free label, the empty path suffices. All of these calculations involve only the original table and Alice's marks.

For example, suppose labels $1,2$ are occupied, $3,4$ are free and the initial ordinary scores are

| Reader | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| At 1 | 10 | 9 | 4 | 4 |
| At 2 | 4 | 10 | 8 | 4 |

The cheapest way out of label 1 is through 2 to 3, at cost $1+2=3$. The cost at 2 is 2. Shortening columns 1 and 2 by 3 and 2 respectively leaves scores $(7,7,4,4)$ and $(1,8,8,4)$. If Ben chooses 1, the first reader moves to 2, the second to 3, and Alice takes 4. The example uses convenient score units and illustrates the matching calculation alone.

## Supplying the offers

Set $L=1/(12k)$. Use
$$
 G_{ij}=\max(H_{ij},-L)
$$
on the allowed graph and $G_{ij}=-L$ on missing edges. Every numerical entry lies in $[-L,0]$. Artificial entries are only for the calculation. We will exclude every one from the answer.

Use [the elementary preparation](preparation.md) to obtain $k$ disjoint ordered lists of pieces, one per label, of $\mu$-value $6L$ each. Every prefix $X$ of any list satisfies
$$
 |a(X)-\mu(X)|,\ |b(X)-\mu(X)|\le L/16. \tag{1}
$$
This property holds *between* marked ends, including on plateaus. The rest of $V$ is still available.

For step 1 Alice requests a prefix worth $3L-G_{Aj}$ at each label $j$. Her request is between $3L$ and $4L$ and fits by (1). Her total in the numerical table is exactly $3L$ everywhere. The actual $\mu$-lengths obey
$$
 3L-L/16\le q_j\le 4L+L/16.
$$
For an occupied $j$ and a free $f$ the direct arrow gives
$$
 p_j=q_j+d_j\ge q_f+G_{if}-G_{ij}\ge q_f-L>0 .
$$
Also $p_j\le q_j$. Thus every requested shortening is feasible. **Cut within Alice's original marked prefix**, retaining her actual endpoint when the length is unchanged. This containment matters when $\mu$ has plateaus. Read the resulting prefixes for Ben and make his choice using his numerical fixed values.

### The artificial edges disappear

Let $X_j$ be the resulting physical prefix. Its value for reader $i$ is $p_j+\Delta_{ij}$, with $\Delta_{ij}=0$ on ordinary rows and $|\Delta_{ij}|\le L/16$ in the other two. Before the final division, step 4 gives a perfect matching $M$ at favorites in the numerical table with these physical grants. Compare to $M_0$ and sum over readers. Both matchings use every $p_j$ once, so
$$
 \sum_i G_{iM(i)}
 \ \ge\ \sum_i G_{iM_0(i)}-4L/16
 \ \ge\ -L/4-L/4=-L/2 .
$$
Every fixed entry is nonpositive. A single chosen entry of $-L$ would violate the inequality. Every chosen entry is therefore allowed and unchanged. Returning to the original table can only lower rival scores. No approximation in (1) is charged to the final envy inequality.

All missing edges are discarded before the increments in step 5. The final division uses the *entire* complement of the physical prefixes, including every unused suffix. If the remaining cake has zero value to some reader, use the null conventions of the two-round rule. The original matching need not survive. An old protected comparison outside the open graph still needs its inherited protection whenever the surrounding protocol requires one.

## Scope of the improvement

This is an exact terminal solver for an arbitrary graph with a sufficiently good starting matching and at most two exceptional measures on new cake. It does not require the special visibility pattern in [the pool example](pool.md). It can use the actual table, with different fixed values even for people who agree on $V$. It also applies on a modeled working slot when the model creates such a majority. That slot's **incoming** audit is still needed. A common representative in one part of a graph does not imply the theorem's hypothesis across the other parts.

The proof of the matching trick itself needs much less. Any actual offers on a complete numerical graph with Alice indifferent, both free offers left intact, feasible shortenings and no artificial entries in the final assignment suffice. Thus those properties can also be checked directly on simpler offers. The construction above guarantees them under the stated assumptions. [Finite checks](check_offers.py) exercise the path and clipping argument on physical prefixes, including cases with distinct old values and missing edges.
