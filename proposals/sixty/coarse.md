# Even a constant upper quota can cost a cubic

Can one replace the approximate allocator by a **coarse** common split, leaving a reserve to fix the prices later? Relaxing the tolerance helps less than one might expect. The following result uses less than the whole-table hypothesis in [the fine-precision obstruction](round.md). The densities here can grow linearly in rank. In the fine-precision obstruction they are bounded by $3/2$.

## Statement

Fix $C\ge1$ and $0<\lambda\le1$. There are $k$ normalized, strictly positive nonatomic valuations. A deterministic procedure must give the $k$ labels disjoint measurable pieces $Y_j$ and specify an ownership bijection. It can leave the rest unallocated. Require only

1. at least $\lambda$ of the interval's length goes to the labels, and
2. every reader values each **other** label at most $C/k$.

For sufficiently large $k$ the worst case uses $\Omega_{C,\lambda}(k^3)$ individual Robertson–Webb queries. The conclusion also holds if the first condition follows from an allocation or residual guarantee in every row. No lower quota or prescribed matching is needed. More generally with valuation rank at most $r$, $2\le r\le k$, the same argument gives $\Omega_{C,\lambda}(k^2 r)$ on profiles of densities in $[1/2,(1+\max(m,8C/\lambda))/2]$, where $m=\min(r-1,\lfloor k/4\rfloor)$. It suffices to require correctness just on this restricted class. For a nonvacuous bounded-query task take $C>1$, where direct fine rounding is available.

## A fragmented common split

Use uniform probability $\mu$ on the unit interval. Make $m$ publicly known equally long blocks $J_h$. For each block introduce two copies of the probability
$$
 \nu_h=(\mu+m\mathbf1_{J_h}\mu)/2.
$$
Give all remaining $k-2m$ readers the uniform valuation initially. Disclose the specialized rows for free. Their average is $\mu$. Even if any one uniform reader changes, this profile has rank at most $m+1$. Public seams can include a refinement of each block into $\lceil k/m\rceil$ equal cells, with their values supplied in every row. There are at most $k+m$ such cells.

Use the deterministic output on this initial profile. The two copies of each specialist cannot both own the same label, so for every $h,j$,
$$
 \mu(J_h\cap Y_j)\le 2C/(mk).
$$
Fix one of the initially uniform readers. Subdivide the public refinement by all the endpoints in **that reader's** query arguments and replies. On a resulting cell $I$ put $\ell_I=\mu(I)\le 1/k$, $z_{Ij}=\mu(I\cap Y_j)$ and $h_I=\sum_j z_{Ij}\le\ell_I$.

## Independent counterfactual for each rival

For a single rival $j$ change this reader inside each cell. Use density $1/2$ plus half of a density in $[0,m]$ of total $\ell_I$ that puts $\min(mz_{Ij},\ell_I)$ on $Y_j\cap I$. This is possible by choosing constants on the intersection and complement. When $0<z_{Ij}<\ell_I$ the density of the latter part before averaging is $(\ell_I-\min(mz_{Ij},\ell_I))/(\ell_I-z_{Ij})\in[0,1]$. Full or empty intersections use constant one. Nothing changes at the recorded endpoints, all old cuts are still correct and positive density ensures uniqueness. The algorithm must return the same allocation and matching. It follows that
$$
 \sum_I \min(mz_{Ij},\ell_I)\le 2C/k
$$
for each rival, using a different possible valuation for each. For the one owned label the same left side is bounded by one.

Each factor in the minimum is at most $2C/k$, so the minimum is at least the product divided by $2C/k$. If there are $M$ cells, summing over all labels gives
$$
 2C+1\ \ge\ \frac{mk}{2C}\sum_I\ell_I h_I
 \ \ge\ \frac{mk}{2C}\sum_I h_I^2
 \ \ge\ \frac{mk\lambda^2}{2C M}.
$$
Consequently $M\ge mk\lambda^2/[2C(2C+1)]$. For $m$ above a constant depending only on $C,\lambda$, subtract the $k+m$ free cells and charge at most two further boundaries per individual query. This costs $\Omega_{C,\lambda}(mk)$ for each of at least $k/2$ readers.

For the finitely many smaller $m$ take $k$ uniform readers with only the two exterior seams free and put $D=8C/\lambda$. Every label has mass at most $C/k$ on the initial profile because some other reader compares it. For a fixed reader and each rival repeat the cell perturbation with $D$ in place of $m$, using only that reader's query endpoints. The new rank is at most two. When $\ell_I>2C/k$ the minimum must be $Dz_{Ij}$ for each rival, since otherwise this cell alone violates the rival bound. The **total** awarded mass in all such cells is at most $2C/D+C/k$, by summing the bounds for all rivals and adding the entire owned label. At least $\lambda/2$ is therefore in cells of length at most $2C/k$ for sufficiently large $k$. Each reader needs at least $\lambda k/(4C)$ cells. This proves the remaining bound since $m$ here is bounded in terms of $C,\lambda$.

## Scope

The general cubic conclusion uses $m=\lfloor k/4\rfloor$, so only the growing-$m$ argument is needed. A market may give a specialist substantially more than $C/k$, and even several copies may legitimately receive large awards. The obstruction is to a uniform cap on all rivals. It does not rule out endogenous entitlements, a small total distribution, or exact envy-free division itself.
