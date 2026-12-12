# Three arbitrary buyers need only two rounds of marks

Here is an elementary local rule for [the grouping theorem](groups.md) and [the early certificate](certificate.md). It handles three arbitrary readers on three pieces. It uses at most eight marks, gives each reader a suffix of a different piece without envy, and keeps at least one original piece whole. Hence every reader reaches the minimum value of the three original pieces. There is no requirement that their reported similarities persist after the cuts.

A mark for buyer $i$ on $X$ against an outside award $Z$ retains a suffix of value $v_i(Z)$. It exists when $v_i(X)\ge v_i(Z)$. On equality use the entire piece. On a strict preference cut off a prefix of value $v_i(X)-v_i(Z)$, using the full prefix if the target equals the whole value. Order marks from largest removal to smallest, resolving ties deterministically. A missing mark means that even the whole piece is worse for this buyer than $Z$. Only containment and the value at a mark will be used.

## Seat two buyers

Give the first two buyers distinct favorite whole pieces if possible. Otherwise there is a common unique favorite. Both mark it against their respective favorite of the other two pieces. The buyer making the larger removal gets that suffix. The other gets her favorite alternative in full. The winner is indifferent between her suffix and her best alternative. The other buyer values the winning suffix at most as highly as her own alternative.

There are now two provisional holders, one on $X$ and one on $Y$, and an unused whole piece $Z$. Each holder prefers her award weakly to both other available awards. If the third buyer likes $Z$ at least as much as either provisional award, give her $Z$ and finish.

## Resolve a conflict

Otherwise remember the two provisional suffixes and work again on **the original** $X,Y$. Have all three buyers mark each against $Z$, omitting missing marks. Each piece has at least its provisional holder's mark.

* If the largest removals on $X$ and $Y$ can go to distinct buyers, use those suffixes and give the remaining buyer $Z$. Every buyer sees both suffixes at most at her outside value. Each assigned buyer attains it.
* Otherwise a single buyer $i$ holds both leading marks. On each piece use the leading mark **excluding** $i$, or the whole piece if none exists. If both alternative marks exist, $i$ chooses her preferred one of the resulting suffixes. Give the other suffix to the buyer who marked it, and give $Z$ to the last buyer. Buyer $i$ values each option at least at her outside value by containment. Both other buyers see each option at most at their outside values, and the marker gets equality.
* If $X$ has no alternative mark, only $i$ can be its provisional holder. The third buyer must strictly prefer the provisional suffix of $Y$ to $Z$, since even all of $X$ is worse for her. Her mark on $Y$ therefore removes more than the provisional removal. The leading mark excluding $i$ on $Y$ leaves a subset of that provisional suffix. Buyer $i$ weakly prefers all of $X$ to this subset by the first stage. Give her $X$, the other suffix to its marker, and $Z$ to the last buyer. Everyone except $i$ strictly prefers $Z$ to $X$. The case of no alternative mark on $Y$ is symmetric. The two cases cannot coincide since the two provisional holders are distinct.

Only the final suffixes are retained. Every unused prefix goes to the same collection of trimmings as in the grouping procedure. The early bound in [certificate.md](certificate.md) applies because $Z$ remains whole. All plateau and zero cases use the same argument. A strict value inequality forces the necessary physical order even if some tied marks could be returned at different locations.

[Tests](check_certificate.py) enumerate small preference tables and both extreme legal replies on plateaus. The published certified trimming result in the other note also implies existence for three buyers. This direct proof isolates the much simpler rule needed for this case.
