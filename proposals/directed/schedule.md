# Arbitrary measured gaps with logarithmically many rounds

This version of the [physical ballots](../compiler/ballots.md) needs only two signs with a measured gap, even if both groups are large. It avoids the [projection](projection.md). It uses one integer per mixed label. The [original partner algorithm](../../manuscript/sections/app5.tex#L593-L603) also took logarithmically many rounds. This is a different proof and scheduling choice. For conceptual simplicity the fixed single ballot in the physical proposal is still competitive.

Write $k$ for total population, $N=1000k$, $b$ for a lower bound on both positive sides, $\Gamma>0$ for the physical gap, and $\tau$ for the child tolerance. Assume inverse-polynomial lower bounds. For the cost claim suppose
$$
 k^{0.76}\log^2(2k)=O(b),\qquad b=O(k^{0.95}).
$$
It is harmless to use a smaller $b$ than the actual minority. Reuse the two pools, main allocation, award attachment and null handling of physical ballots with refund rates zero.

## One integer per mixed label

Initialize $q=b$ independently at every mixed label. A label with an emptied side never reenters. Use a fixed order for every tie.

- Sample up to $q$ open readers on each side. Let $a\le c$ be the two current counts, $z=\min(a,q)$ and $y=\min(c,q)$. Divide each sample as evenly as possible into $g=\lceil z/b\rceil$ groups, putting the larger groups first. Pair groups by position.
- In each group break the larger sample into blocks of at most $b$ readers. For each block make a separate pair of options, testing this block against the **entire** corresponding smaller group. Post the sum of the pairwise maxima at the label, and let its winner choose a favorite separately in each pair.
- Remove the tested readers opposing a choice. If still mixed, **double** $q$ when at least $q/8$ distinct readers were removed at this label in the round. Otherwise **halve** $q$.

A group loses all its smaller sample or all its larger sample, possibly more. A mixed label with $q=b$ either loses at least $q$ or terminates, since it has only one pair and a shorter losing sample exhausts its side. Thus $q$ remains $b$ times a nonnegative integer power of two. When $a\ge q$, both samples have identical group sizes and at least $q$ readers leave.

## The two estimates

**Rounds.** At a halving step $a<q$, so the entire smaller side was sampled. Either at least $y/8$ readers leave or fewer do. In the first case $y=c$ because fewer than $q/8$ left. Thus $a+c$ falls by at least a sixteenth. In the second case every group with a smaller survivor has lost at least $\lfloor y/g\rfloor\ge y/(2g)$ readers. There are fewer than $g/4$ such groups, each of smaller size at most $2a/g$. Thus the new smaller side has size at most $a/2$, even after resorting. At each halving the product $a(a+c)$ falls by a factor at most $15/16$, and it never increases. There are $O(\log k)$ halvings before termination. Each doubling has previous $q\le8k$, so there are at most $\log_2(16k/b)$ more doublings than halvings. Every label finishes in $O(\log k)$ rounds, in parallel.

**Appearances.** At most $y$ pairs occur at a label. The larger readers appear $y$ times and the smaller ones at most $z+y$ times, since a smaller group has size at most $b$ and is repeated at most one plus its paired size divided by $b$. Thus at most $3q$ appearances occur. On a doubling the cost in units of $q$ is at most eight times that round's genuine losses. Over all halvings, the total decrease in $q$ is at most $b$ plus all the increases. The last, possibly wasteful round also costs at most this latter bound in units of $q$. Equivalently, writing $E$ for earlier losses at the label, telescoping gives $\sum q\le 2b+24E$ including the final round. The sum of appearances over all labels is $O(kb+e)$ for $e$ distinct closures.

## Physical verification for either schedule

Use the [same two stocks and tail](../compiler/ballots.md#one-round) for this schedule or [small-side doubling](minority.md). Let $s=\tau^2/(4096k)$. Use
$$
 \alpha=N^{-12},\quad h=\frac{\alpha\Gamma}{100k^2},\quad
 \rho=h/N,\quad \epsilon=\frac{\rho\Gamma s}{100N^8}.
$$
These common choices also work in the small-side version, where they can be relaxed. On each current residue round main, stock, tail and independent pool at rates $1/2,\alpha,\rho,1/2-\alpha-\rho$. Preserve all positive masses and the stock and tail $Q$-moments to $\epsilon$. Every still mixed label loses at least one incidence per round, hence there are at most $k+1$ successive restrictions along any path including the current stock. Each normalization changes a mean by at most $2\epsilon/(\rho-\epsilon)$, so every stock retains gap at least $\Gamma/3$.

There are at most $k^2$ pairs. If there are $m>0$ pairs, round the two rates $(1\pm(Q-c_0)/2)/(2m)$ per pair, with $c_0$ the current stock midpoint. Require mass error at most $\alpha\Gamma/(96m)$ in stock units only at tested readers. Every tested preference has the required sign and a difference at least $\alpha\Gamma/(48m)>h$ in residue units. Publish all boundaries. All options are disjoint, so a post is at most the stock's value. With no pairs the stock joins the independent pool.

Run the first allocation with the posts on the main piece and the second from empty on the independent pool plus the unchosen options. Both have absolute error at most $\epsilon$. The main entrance follows from
$$
 N^{-8}+\alpha+\epsilon\le3N^{-8}(1/2-\epsilon).
$$
A winner attains her entire post. Every rival sees at most the post, and every opposing tested reader loses more than $h$ there. Consequently each designated comparison has a witness margin greater than $h-2\epsilon>2(\rho+\epsilon)$. No matched edge can be lost. Against frozen labels use the unchanged gain from the independent award, at least $1/(3k)-\epsilon$ by summing complete comparisons. This is why the first round runs even with no mixed label. Ties in untested rows need no assumption. All future additions lie in the retained tail, so [the witness argument](../../manuscript/sections/app5.tex#L609-L614) applies, including after a change of matching.

Surviving positive comparisons now have shortfall at most $2\epsilon/(\rho-\epsilon)\le\min(s,N^{-8})$ in tail units. At any such point when a directed cut of the desired size exists one could use [one-direction completion](../physical/directed.md). Full purity guarantees such a cut. At purity use the ordinary two-color split, which preserves at least $3/8$ of the tail in each positive row for its child and avoids a new proportional rule. Frozen nulls can keep their own group. All physical operations use recorded seams and permit every legal mark, including plateaus.

## Budget and interpretation

Each color sees at most $2b$ readers here or $3b$ under small-side doubling. With private block depth $\max(1,\lfloor\log_2 k/100\rfloor)$, the per-appearance cost is $O(k)$ including publication. The number of blocks is bounded because all target precisions are fixed inverse powers and the moment count is polynomial. The direct splits cost $O(k^2\log^2(2k))$ in total. The two markets per round together cost $O(k^{2.76}\log^2(2k))$. Thus the high-rank invocation costs
$$
 O(k^2 b+ke+k^{2.76}\log^2(2k))=O(k^2 b+ke).
$$
The charge uses only real, permanent deletions. The pure groups have at least $b$ readers each. In the [physical compiler](../physical/README.md#how-to-compose-the-physical-version), the old threshold works, and the local estimates also permit a list threshold $\lceil k^{0.76}\rceil\lceil\log_2(2k)\rceil^2$ for sufficiently large $k$, taking $b$ a fixed small fraction of it. On the ordinary side, shortening the list only reduces the private row bound. Successful and failed trials still cost $O(k^2 R)$ per attempt with peak list $R$, and a high stop still supplies minority $\Omega(R)$. The inherited amortization uses that minority and $e$, never the old threshold as an independent subsidy. The original partner schedule could also take advantage of logarithmic rounds. This is **not** a new query exponent for the full protocol.

For a scored integration this per-label counter would have to be charged again. The projection alternative needs its own rule and proof. Neither has a demonstrated net saving over the simple fixed batch.
