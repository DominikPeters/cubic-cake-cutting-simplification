# One additional visible grant can force logarithmic precision

The [adaptive pair construction](adaptive.md#two-readers-with-unrelated-valuations) can make the three offers exact favorites with one transfer. Here is a sharp limit on extending that construction **while keeping its exterior fixed**. Add just one incidence so $r$ sees both $B_X$ labels. Even when the two outsiders agree with one another, the worst-case cost of the remaining repair is
$$
 \Theta\!\left(1+\log(b/\rho)\right)
$$
individual Robertson–Webb queries as the allowed shortfall $\rho$ tends to zero at fixed population. There is no finite uniform bound for $\rho=0$. An [exact linear-query construction](surplus.md) handles the same inputs when other labels may receive part of the pool. The lower bound is confined to the stated repair.

## Freeze the same exterior

Use $a=2$, the entrance offsets and the initial reference grants of [the adaptive construction](adaptive.md#construction). Keep all grants outside the three offers $L_X,B_X^1,B_X^2$ fixed. The available pool $P$ has $\mu$-value $2b$ and the initial $L$ has $\mu$-value $h-\delta_0$.

* Every core reader and both members of $Y$ use $\mu$. The only new edge is $r B_X^2$, at the same fixed offset as $r B_X^1$.
* Both readers in $X$ use one measure $\nu$ on $V$ with $\nu(P)=2b$ and $\nu(L)=0$. Their total is still $F$. Their common restriction outside $P$ can be disclosed for free. There is enough other cake to put the remaining $F-2b$ there. Neither reads any other label.
* Give the entire pool to the two $B_X$ labels. Keep any subset of $L$ at $L_X$ and allow the rest to supplement either ordinary grant. This includes every transfer in the pair construction. Arbitrary disconnected grants, rematching and a decision after all reads are allowed.

The pool is supplied. No particular preliminary grid is assumed, and the positive proof only needs $\nu(P)/2>\varepsilon_0$. We compare the two versions from this same step. The restriction to these three grants, including the direction in which $L$ can move, matters.

Take $P$ to be an interval, rescaled to $[0,1]$ with probability measures $\mu_*= \mu/(2b)$ equal to length and $\nu_*=\nu/(2b)$ of density in $[0,2]$. The latter density is unknown. All bounds are in entrance units unless normalized explicitly.

## Forced bisection

Suppose there is a matching with every shortfall at most $0\le\rho<\min(\varepsilon_0/2,b/100)$. In $X$ each reader sees a $B_X$ grant worth at least $b$ and the light option worth only $\varepsilon_0$. Since $b=h+\varepsilon_0$ and $h>\varepsilon_0$ under the parameter assumptions, both must take $B_X$ grants. Their values of those grants differ by at most $\rho$.

The best remaining option accessible to $r$ is $B_Y^1$ of value $b$. The two $B_X$ grants must each be worth at most $b+\rho$ in $\mu$. Write $A,D$ for their restrictions to $P$. Since $\mu(P)=2b$, each restriction has mass at least $b-\rho$. And $\nu(L)=0$, so
$$
 |\mu(A)-\mu(D)|\le 2\rho,\qquad
 |\nu(A)-\nu(D)|\le\rho. \tag{1}
$$
This inference uses **both** comparisons at $r$. With one, the two outside readers can simply split $P$ equally by $\nu$ and display the smaller half in $\mu$.

## Upper bound

Keep $L$ intact and take $A=[t,t+1/2]$ in the rescaled interval, $D=P\setminus A$. Their $\mu$-values tie. At $t=0,1/2$ the continuous function $\nu_*(A)-1/2$ has opposite signs or is zero. Bisect a sign-changing bracket until its absolute value is at most $\rho/(4b)$, stopping immediately at a zero. Monotonicity of the function is unnecessary. Its Lipschitz constant is at most four by the density bound. This takes $O(1+\log(b/\rho))$ evaluations. Give both ordinary grants to $X$, $L_X$ to $i$ and $B_Y^1$ to $r$ as in the first completion. All core comparisons are exact and the $X$ shortfall is at most $\rho$.

## Lower bound for adaptive cuts

Here are details because exact-consensus impossibility alone would not establish a precision cost. We adapt the [endpoint adversary for fixed shares](../finish/caps.md#an-adaptive-lower-bound-with-two-physical-measures) and allow even a final choice of sets with unqueried boundaries.

Let $e=\rho/(2b)$. A recorded endpoint has coordinates $x$, $y=\nu_*([0,x])$ and offset $D(x)=y-x$. Give the endpoints $0,1/2,1$ for free with offsets $0,h_0,0$, where $h_0=1/128$. At the $s$th new endpoint set $h_s=h_{s-1}/64$. An interval query adds at most two endpoints. When an endpoint has prescribed position, reveal its cumulative value. When a cut prescribes its cumulative value, return its position. For cuts with an unrecorded starting point, insert the start first. Known outside intervals add no information about the interior.

Use the following rules from the [insertion argument](../finish/caps.md#realizing-an-insertion).

* All recorded offsets are multiples of $h_s$. Every new distinct offset is an odd multiple of the unit at its creation. A preexisting offset can be copied only next to its own run.
* Between consecutive different offsets maintain $\Delta x\ge 2|\Delta D|+16h_s$. On equal-offset intervals interpolate with slope one. The total length of these flat intervals is at most $32\sum_{s\ge1} h_s=32h_0/63$.

For completeness, the initial three points satisfy the inequalities. In a flat interval copy the offset. Otherwise, if the prescribed coordinate is within $32h_s$ of an endpoint, copy the nearer offset. The new flat length is at most $32h_s$ and the old slack was at least $16\cdot64h_s$. At greater distances $u,v$ from the two neighbors, the required advances in the prescribed coordinate for an offset increment $z$ are at least $f(z)+16h_s$, with $f(z)=2|z|$ for a position and $f(z)=2|z|+z$ for a cumulative value. Both one-sided slopes have magnitude between one and three. Each neighbor permits an interval of offsets of width at least $32h_s/3$. The cross-end distances between the two intervals are at least $(16\cdot64-32)h_s/3$ by the old slack. Their intersection contains an odd multiple of $h_s$. This is a fresh offset since all earlier ones are multiples of $64h_s$. Interpolate linearly after the queries. The resulting density $w$ lies strictly between $1/2$ and $3/2$.

### Unqueried output boundaries

Let $f=\mathbf1_A-\mathbf1_D$, so $f$ takes values $\pm1$ almost everywhere. Write $\bar f$ for its mean on each open interval between consecutive recorded endpoints, using length. Both
$$
 w_\pm=w\pm(f-\bar f)/4
$$
are valid densities in $[0,2]$. They preserve every recorded answer. In particular all cut endpoints remain legal for both inputs. On a universally correct output (1) must hold for both, giving
$$
 \int (1-\bar f^2)\,dx=\int f(f-\bar f)\,dx\le4e.
$$
Indeed the two integrals of $f$ differ by half the displayed integral and each has absolute value at most $e$. Round $f$ on each interval to the majority sign $g$, breaking ties in favor of $+1$. Then $\int|g-f|=\int(1-|\bar f|)\le4e$. Inequality (1) and $|w-1|\le1/2$ now give
$$
 |\int g\,dx|\le6e,\qquad
 |\int g(w-1)\,dx|\le 2e+e+2e=5e. \tag{2}
$$

### Precision cost

After $R$ insertions the second integral in (2) is an integer multiple of $h_R$, by summing offset increments with the signs of $g$. If $5e<h_R$ it must vanish. Summing by parts gives a linear combination of the interior offsets with coefficients in $\{-2,0,2\}$ after collecting each constant-offset run. The coefficient is the difference of the two signs on its adjacent nonflat intervals. Boundary offsets are zero.

Take the latest distinct interior offset with a nonzero coefficient, if any. In its unit it is odd, all earlier offsets are multiples of 64 and its coefficient is $\pm2$. Reduction modulo 64 is impossible. The initial nonzero offset alone cannot cancel either. Therefore $g$ is constant on **all nonflat intervals**. Its integral in length has magnitude at least $1-64h_0/63$, contradicting the first bound in (2).

Thus $5e\ge h_R$. For $Q$ individual queries, $R\le2Q$, so
$$
 Q\ \ge\ \tfrac12\log_{64}\!\left(\frac{2b h_0}{5\rho}\right)
$$
when $\rho>0$. At zero the contradiction holds for any finite bound. This proof uses actual nonatomic inputs and the same answers on the two perturbed continuations. It does not require outputs to be unions of recorded cells.

The conclusion still obstructs any fixed multiple of an arbitrarily small account as a repair tolerance. It gives no obstruction to changing the **exterior** with the cuts, choosing a different pool before the grants are fixed, or returning another kind of progress. [Finite checks](check_visibility.py) exercise the bisection, both-coordinate insertions, signed offsets and majority rounding.
