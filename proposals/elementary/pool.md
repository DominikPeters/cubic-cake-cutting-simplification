# Two special readers, three options and one swap

**Result.** In the [mixed example](../single-trial/adaptive.md#scope) with two readers in $X$, let the connecting reader see **both** ordinary $X$ grants. We can make every assigned label an exact favorite in $O(k)$ individual Robertson–Webb queries. Neither $X$ reader needs to value the light grant at zero. They can have unrelated preferences on the entire spare. Two other readers can have arbitrary preferences on the original pool, even if they compare against each other. In fact every core reader except the connecting reader can differ there if at most one $Y$ reader does.

Here is the idea. **Trim once where the conflict occurs. Swap what remains into a label the conflicting exterior readers cannot see.** This frees the same amount of cake in the common measure on which all the exterior readers agree. A second round then uses the [two-reader switching argument](favorites.md). We never have to divide the original leftover equally for two different measures.

## Setting

Use the following local fixed table from [the spare allocation](../single-trial/repricing.md#one-ordinary-pass). Call the free spare $V$. Everyone values it at $F$. All values below are in entrance units. Take $k\ge 8$, $0<\tau<\delta<e<F/(2k)$, with $\delta=\delta_0$ and $e=\varepsilon_0$ in the earlier notes.

* There are $k-4$ core readers and $k-6$ heavy labels. All core readers see all heavy labels. In addition $r$ sees $L_X,L_Y,B_X^1,B_X^2,B_Y^1$, $i$ sees $L_X,L_Y$, $j$ sees $L_Y$, and $i'$ sees $L_X$. These four names are distinct.
* For $Z=X,Y$ the two members of $Z$ see just $L_Z,B_Z^1,B_Z^2$. Both have fixed advantage $e$ at $L_Z$. The core reader $i$ has fixed offsets $\delta$ at $L_X$ and $-\delta+\tau$ at $L_Y$. All other offsets vanish after subtracting row constants.
* The two $X$ readers, Alice and Ben, have arbitrary measures on $V$. Call the other $k-2$ readers the exterior. Reader $r$ uses $\mu$. All measures are nonnegative and nonatomic. Take
  $$
    h=(F-4e+\delta)/k,\qquad b=h+e.
  $$
  In particular $h>e$, $2h>b$, and $b>F/k$.
* Take a supplied pool $P\subset V$ of $\mu$-value $2b$. The exterior uses $\mu$ on $V\setminus P$. On $P$, allow either **any** core readers other than $r$ and at most one member of $Y$ to differ from $\mu$, or **both** members of $Y$ and no core reader. All other exterior readers use $\mu$ there too. No restrictions on how Alice and Ben value $P$ are needed. If the exterior agrees everywhere, choose any such pool.

The theorem uses the same fixed offsets, with the original pool and surrounding grants available for repartition. In an application one can try the actual construction and verify every required final comparison without assuming an oracle for equality of measures. A fixed pairing of labels to readers is not required in the two groups. We use only favorite matchings on the given incidences.

## First round

Cut the following nominal grants in $\mu$. The sum is $F$.

| Label | Grant size |
|---|---:|
| Each heavy label | $h$ |
| $L_X$ | $h-\delta$ |
| $L_Y$ | $h$ |
| Each of $B_X^1,B_X^2,B_Y^1,B_Y^2$ | $b$ |

Begin with the two $B_X$ grants from the two equal halves of $P$. The others come from $V\setminus P$. We need at least one of the ordinary $B_X$ grants to be worth at least $e$ to at least one of Alice and Ben. If this condition fails use the [preliminary exchange below](#when-both-ordinary-grants-are-too-small). This same preparation can be done earlier, before cutting the grants outside $P$.

Alice and Ben compare their three options, adding $e$ to the value at $L_X$.

1. If they can take distinct favorites, assign them those labels. No cake is left.
2. Otherwise they have the same strict favorite $J$. For each of them let $u$ be the **score** of their best other option. Mark on $J$ a prefix of value $u-c_J$, where $c_J=e$ for $L_X$ and zero otherwise. Ignore negative targets, and use the empty prefix for zero. If $J$ is ordinary both targets fit. If $J=L_X$, our preparation ensures at least one fits.
3. Keep the **longer** marked prefix $T_1$ at $J$ and set aside the suffix $D$. Give the reader whose mark was selected a best other option. Give $T_1$ to the other reader. Both readers still weakly prefer $J$ to either other option, including a reader whose target was negative. The marker has a tie.

These assignments are tentative. If the [switch](#second-round-and-final-assignment) changes a choice, use the actual best other option of the reader making that choice. Complete the first assignment as follows.

| Choices of Alice and Ben | Remaining assignments |
|---|---|
| Both $B_X$ labels | $i$ takes $L_X$, $r$ takes $B_Y^1$, the two $Y$ readers take $L_Y,B_Y^2$ |
| $L_X$ and one $B_X$ label | $r$ takes the unused $B_X$ label, $j$ takes $L_Y$, the two $Y$ readers take $B_Y^1,B_Y^2$ |

All remaining core readers take heavy labels. In the first row $L_X$ is intact. In the second the unused $B_X$ grant is intact, since $J$ always goes to Alice or Ben. At nominal sizes every exterior reader sees a favorite. In particular $i$ sees $h$ at a heavy label, $h$ at an intact $L_X$, and strictly less at $L_Y$. Reader $r$ gets $b$. Each $Y$ option scores $b$. A trim only lowers a rival for the exterior. The next step ensures that the nominal sizes indeed give these comparisons, even for the permitted disagreements on $P$.

## Move the suffix out of the disputed pool

If $D$ already lies outside $P$, use it as $R_1$ for round two. Otherwise exchange $D$ with a piece of $\mu$-value $\mu(D)$ from a receiving label or labels as follows. Keep $D$ at those labels and use the removed cake from $V\setminus P$ as $R_1$. Thus
$$
 \mu(R_1)=\mu(D)\le b.
$$
Only the connecting reader and $X$ see the $B_X$ grants. Reader $r$ uses $\mu$. The grant at $L_X$ comes from outside $P$. It remains to justify the receiving labels.

* **At most one exceptional $Y$ reader.** Use $B_Y^2$, which no core reader sees. The original grant has size $b$. If a member of $Y$ uses a different measure $v$ on $P$, its score at this label changes by $v(D)-\mu(D)$. If this is nonnegative, give it $B_Y^2$. Otherwise give it the other available $Y$ label in the table. The other member of $Y$ is indifferent. This works under either completion.
* **Both members of $Y$ exceptional.** Use two heavy grants of total size $2h>b$. No member of $Y$ sees either. For example, take a prefix of the two consecutive grants and split $D$ at the corresponding $\mu$-boundary. The core sees the same nominal masses.

The general interface is useful. If all readers that can react differently are blind to the receiving labels, capacity and the reference values suffice. With a single exceptional observer at one receiving label, the sign test also needs a favorite matching assigning that observer the improved label or allowing it to avoid the worsened one. Merely counting the observers would not ensure this. Here both assignments exist explicitly.

### When both ordinary grants are too small

If both readers value both initial $B_X$ halves below $e$, park one entire half by the same exchange at the receiving labels. The other half stays at $B_X^1$. Choose a new $B_X^2$ of $\mu$-size $b$ from $V\setminus P$ that Alice values above $e$. To see that this is possible, divide $V\setminus P$ into $k-2$ equal $\mu$-cells. Each has size $(F-2b)/(k-2)<b$. Alice's favorite cell is worth more than $(F-2e)/(k-2)>e$. Extend that cell to size $b$ in the cyclic order. There is enough cake since $F-2b>b$.

Cut the remaining nominal common grants from what is left outside $P$, subtracting the parked mass at the receiving labels. This is equivalent to choosing the exchanged common cake first. The retained old half scores below $e$ for both readers and so can never be the common strict favorite. A first trim is therefore already on $V\setminus P$. **There is at most one exchange in total.**

## Second round and final assignment

If no physical cake remains, stop. Otherwise $R_1\subseteq V\setminus P$ and every exterior reader agrees there. Use [one ordinary round](favorites.md#one-round) with $k$ equal $\mu$-grants, Alice and Ben as the two choosers, and no offsets in this round. If they can take distinct favorites, assign them those pieces and give the other whole pieces to the exterior. Otherwise use the longer of the two marks at the second favorite's value, exactly as above. Write $T_2$ for the trimmed award and $R_2$ for its remaining suffix. The exterior gets whole pieces.

Only if $R_2$ is nonempty do we need the switch. If the two trimmed awards went to different readers, keep the choices. Otherwise suppose Alice got both and Ben took a whole alternative in both. For each round $t=1,2$ compute
$$
 d_t=\text{Alice's score at }T_t-\text{her best whole alternative score}.
$$
Include $e$ at $L_X$ in the first round only. In round two compare all $k$ pieces. Both gaps are nonnegative. In the round with smaller gap give Ben the trimmed award and let Alice take **her own** best whole alternative. Ben remains at a favorite. Alice trails Ben by the smaller gap in that round but leads by at least the larger gap in the other round. If Ben got both trims initially, interchange their roles.

Now fix the first-round matching using the table, including the $Y$ choice after any exchange. **The second-round awards follow their readers.** Put Alice's and Ben's second awards at their final labels, and assign all the other second-round whole pieces to the remaining labels in any order. When $R_2$ is nonempty, Alice cuts it in two equal parts in her measure and Ben chooses. This final cut and choice gives no mutual envy.

### Why label changes are safe

* **Alice and Ben.** In round one, each weakly prefers their own score to the score of the remaining option held by an exterior reader, even after a switch. In round two each weakly prefers their own award to every exterior award. The only possible deficit in either round is relative to the other special reader, and this was covered by the gap comparison. Their three labels are the same in the final comparisons across all rounds.
* **Exterior.** Let $p=\mu(R_1)/k$. Every exterior label gains exactly $p$ in every exterior measure in round two. A special reader's label has first-round reference deficit $\mu(D)$ if it received $T_1$ and second-round deficit $\mu(R_2)$ if it received $T_2$. When final cake has to be divided, each special reader has one of these deficits and
  $$
   \mu(D)=\mu(R_1)\ge\mu(R_2).
  $$
  Thus even the entire final cake could fit either deficit. An exterior reader comparing a special label uses $\mu$ on the added cake. At $L_X$ the original grant was common as well. At a $B_X$ label the only exterior comparison is by $r$. Consequently neither special label exceeds its nominal reference cap plus $p$ for any exterior reader who sees it. The exceptional $Y$ comparison at $B_Y^2$ is between exterior labels, so the common increment preserves it.

The proof also covers zero values. Equal reference cuts on a piece of zero reference mass may use empty shares and one whole remainder. The measurements of the two choosers still use the actual pieces. All prefix arguments need only monotonicity and the attaining reader's equality. If a remainder is physically empty, no later cut is needed. A nonempty reference-null remainder cannot be ignored.

## Queries and limits

There are a bounded number of passes of $O(k)$ cuts and evaluations by $\mu$, Alice and Ben, plus a bounded number of special cuts, comparisons and whole-grant changes. The proof on the promised family only needs one further exterior valuation for the sign test. A check on unrestricted data uses the actual incidence audiences as in the [spare test](../single-trial/repricing.md#one-ordinary-pass). A failed check is not a measured division by itself.

Use [ordinary block order](../compiler/queries.md#the-one-level-rule) in both grant passes. The provisional grid for the preliminary exchange is internal to two readers. The selected cell extended cyclically has a bounded number of ends. In round two only the two special awards and at most two displaced whole grants need permutations. The first matching uses only the displayed special labels and leaves all heavy grants at their named sites. Changes of heavy **holders** need no grant permutation. Publish the exceptional ends for the pool, the exchange, the trims, the final cut and the displaced pieces. These are $O(1)$ extra endpoints on top of the ordinary passes for a single supplied interval or a bounded number of recorded runs. No extra cut precision depends on the smaller reserve. Under the sparse exposure rules the extra work fits the parent launch budget.

This supplies an exact base on the free spare, leaving the two signed hosts and account untouched for the [actual signed payment](../single-trial/repricing.md#signed-progress-on-the-new-base). It does not settle the general mixed case. In particular the proof uses the visibility of the $X$ labels, common exterior valuations off $P$, and one of the explicit ways of absorbing a disputed suffix. [Exact tests](check_pool.py) exercise the physical cuts and all final comparisons.
