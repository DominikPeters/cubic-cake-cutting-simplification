# Teaching exact division through three groups

Start with the [class handouts](lesson.pdf). The first page is a self-contained two-round protocol. The other two pages are a worked exercise and the outline of a more general proof. The two results have separate proofs. Neither uses the high-rank machinery.

**The strongest standalone result here** is complete exact envy-free division for any number of people with at most three supplied valuation types. Members of a type have the same measure up to positive scaling. Group sizes are unrestricted. A direct scan takes $O(k^3)$ individual Robertson–Webb queries for $k$ people, and bisection improves this to $O(k^2\log(2k))$. No step depends on how far apart the measures are.

## A route through the proof

1. **[Two special people](favorites.md).** Everyone else agrees on one way to measure cake. Two rounds and a cut and choose suffice. If the same person gets the trimmed piece twice, change who gets it in the round with the smaller gap. The subtle step is letting the person who gives it up choose their own best whole alternative.
2. **[Two groups of any sizes](groups.md#warm-up-with-two-groups).** The larger group cuts. Each round the smaller group gives the award that lost the most to a different person. Eventually the cutters can tolerate giving the entire remainder to any member of that group.
3. **[Three groups of any sizes](groups.md).** Begin with the [six-person exercise](groups.md#a-six-person-jump-to-try-by-hand). Then let a largest group cut until it can safely ignore one other group. A single such comparison lets the third group cut and the other two choose in a fixed order. The [two piles of scraps](groups.md#try-to-finish-on-the-two-piles) either give a direct finish or create enough of a lead for a new safe comparison.

In the last proof the two groups choosing simultaneously need only agree on a number of pieces. At every later three-group round the order is fixed. There is no recursive three-group call. The algorithm may use a two-group division once. If restricted to the two special people of the first proof, that first proof is much shorter and gives a linear bound.

## How this affects the general protocol

The [previous precision example](../single-trial/visibility.md) becomes easier if some disputed cake can move to other labels. Two results apply in settings with existing holdings. Neither requires that the existing holdings have common values.

| Setting | What works | Further hypothesis |
|---|---|---|
| [The mixed example with a contested pool](pool.md) | Move disputed cake out of view, then switch the smaller gap. Two outside readers who see each other can disagree on the pool. | The specified comparison graph, sizes and one of the stated ways to receive a suffix |
| [Any graph with two exceptional measures on new cake](offers.md) | Alice sets the offers. An ordinary matching leaves two offers free. Ben chooses and a chain of tied moves makes room. | All readers positive on the new cake and an allowed starting matching whose total normalized shortfall is at most $1/(48k)$ |

Both cost $O(k)$ individual queries on the promised inputs with supplied fixed values and recorded seams. The second result uses a [separate preparation](preparation.md) for missing edges and large losses on unused edges. Its preliminary numerical matching may use forbidden edges. The final one provably cannot. On an unrestricted input, a proposed allocation needs the actual comparisons checked. This does not certify agreement of entire measures. A modeled solution still needs its incoming audit and any independent progress condition.

**No R1 change.** The [current candidate](../direct-support/README.md) remains at 53 saved out of 228, or 47 with all six disputed charges. These are separate restricted algorithms. The general fallback remains necessary for the current proof. Adding a special case to the production protocol could itself incur charges. The standalone three-group cost also cannot simply be spent anew inside each recursive call.

## A conditional finish for four groups

With four groups and a fresh cake, a cutter may have **three** groups choosing. The scalar count in the [jump argument](groups.md#when-the-count-jumps) settles a competition between two. Even if that step is solved, one protected comparison between two groups is insufficient to order three choosers. Putting three in an order requires the second to be safe against the first and the third to be safe against both earlier groups. The one-arrow proof obtains just one of these three comparisons.

We can [finish four groups](ordered.md) once those three comparisons are protected. The fourth group cuts while the other three choose in order. Either some trim gives a substantial new lead, or each pile of trimmings is negligible to at least one group. In the latter case each pile can be divided by the three-group theorem. The extra step is a second division on a small part of each pile. People who take part in fewer piles receive more copies in this small division. This supplies a strict advantage in the one direction that is difficult to cover. The conditional bound is again $O(k^2\log(2k))$.

The open issue is now the entrance. Can one group get a lead against both others in a triple, and can another group get a lead against the third, on an arbitrary fresh four-group instance? An alternative would be an order that lets two groups choose jointly without three prior protections.

## Reproduction

Run from the root with Python 3.10 or later, assertions enabled. No packages are needed for the checks.

```sh
for check in proposals/elementary/check_*.py; do python3 -B "$check" || exit 1; done
```

| Exact check | What it exercises |
|---|---|
| [Two rounds](check_favorites.py) | 3,488 runs plus the handout example, both switch directions, plateaus, ties and null rows |
| [Three groups](check_groups.py) | 280 fresh cakes, 281 continuations supplied with one protected comparison, a separate six-piece example and 560 more partial rounds. Across these runs 132 counts jump past equality. |
| [Four groups](check_ordered.py) | 16 applications of the missing-reader lemma with 47 physical splits and 94 exact suballocations. Covers nested and incomparable sets of invitations, plus a pile initially inviting nobody. Nine more physical examples run 54 ordered rounds. |
| [Contested pool](check_pool.py) | 976 instances and 14,288 final favorite comparisons, including a change in the first-round matching |
| [Offers](check_offers.py) | 720 instances, 930 final matchings and 20,831 final comparisons, including temporary forbidden choices |
| [Preparation](check_preparation.py) | 120 exact vector families for the ordering argument and 5,061 sizes for the batch inequalities |

The four-group check tests the final division lemma and a family of ordered continuations separately. In that family the original cutter grid already satisfies the balance test. The checks use synthetic examples and exact arithmetic. They exercise constructions and do not replace the proofs. Run `python3 proposals/elementary/lesson.py` with ReportLab installed to rebuild the handouts.
