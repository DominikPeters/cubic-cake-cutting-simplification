# A price difference that survives a successful payment

Here is a two-call execution starting with empty holdings. The ordinary [attachment using fresh cake alone](attach.md) fails, and cutting directly on open comparisons hides all the losses. The [priced attachment](prices.md) retains $k-1$ of them. The example has a singleton price class, so the general class-size bound does not decide it.

## First call

Use the [diagonal example](attach.md#a-reachable-test-for-the-second-call) with $k\ge4$. Recall $h=\lfloor k/2\rfloor+1$, $\Delta=t^{80}$, $\rho=t^{60}$, $\lambda=t^8$, $\eta=t^{70}$. Each trim has length $L=2\lambda\Delta/\rho$. Pay in label order with reader 1 as reference. The final tail has length $\tau=kL\eta/40$. Keep the first call's masses, marks and trim readings. Change the **payment readings** as follows.

Let $x=t/100$. In every row other than 1, increase the value of the first payment by $\tau x$ and decrease each later payment by $\tau x/(k-1)$. Do not change the tail. The error in units of all trims is at most $(\eta/40)x$, within the permitted $t(\eta/40)/10$. The diagonal guard still holds since $\Delta\gg\tau$. All off-diagonal entries remain open.

**Realization.** In coordinates along the concatenated trims the interior boundary after payment $b$ lies at
$$
 bL+\Delta\big(b/k-\mathbf1_{b\ge h}\big)-b\tau/k .
$$
This follows by summing the first $b$ payments, whose common part is $L-(k-1)\Delta/k-\tau/k$ with an extra $\Delta$ at each label other than $h$. Every such boundary is internal to a trim. For $b<h$ it is strictly between the start of the next trim and distance $\Delta$ from that start. The earlier cumulative marks on that side are at the start or at distance $\Delta$. For $b\ge h$ it is less than $\Delta$ before the end of trim $b$, far from the earlier cumulative marks. All ruler and spare marks of positive size lie well beyond the trim in their respective grants.

Move mass $\tau x(k-b)/(k-1)$ from just right to just left of each of these boundaries. For example use adjacent intervals each of length $\Delta/(10k)$, well inside the trim and avoiding all earlier marks. The density changes have magnitude less than one. The net changes are the required differences of consecutive transfers. They preserve all earlier answers, since the densities were one and each change integrates to zero locally. The reference row is unchanged. The tail still has a free interior.

In tail units let $\kappa=kx/(k-1)$. Every reader other than 1 now favors label 1 over every other open label by $\kappa$. Reader 1 sees all labels except 1 tied. Thus the actual old table on $G=K_{k,k}$ minus the diagonal has
$$
 p_1=0,\qquad p_j=\kappa\quad(j\ne1),\qquad s_{ij}=0\quad(ij\in G).
$$
Indeed these prices make every open comparison tight. Every edge occurs in a perfect matching, so every support must have all edges tight. Connectivity and minimum zero fix the prices. There is no early payment from old slacks.

## Second call

Give the tail a new normalized profile. Use equal geometric cells as before, now with $\Delta'=t^{160}$ in place of $\Delta$. Use density one on the **first and last** $1/(10k)$ of each cell. Adjust just the middle density to give the prescribed totals. All densities are positive. Scaling this profile into the tail completes a fixed nonatomic input.

Consider either equal sizes or the prices above, so the nominal sizes are
$$
 a_j=1/k\quad\text{or}\quad a_j=1/k+p_j-\bar p .
$$
Both sets of nominal boundaries and all voter marks are in the uniform neighborhoods. In fact each boundary displacement from its geometric position has magnitude at most $\kappa$, and each voter requests a further displacement of $0$ or $\pm\Delta'$. The same median count applies to both partitions. Hence in each case
$$
 v_i(P_j)=a_j+\Delta'(\mathbf1_{j=h}-\mathbf1_{j=i}).
$$
For the complete temporary problems the deficits, rulers and trims are just those of the diagonal example with $\Delta'$. Use tolerance $t$ in both. For the unpriced problem the calculation also holds at $t_*=t^2$. In both cases $3\Delta'/t_*^{60}$ fits inside the uniform neighborhoods. The payment succeeds exactly on the small uniform trims. All temporary diagonal losses are guarded and all off-diagonal entries tie **including the temporary old scores**.

- **Ignore old prices.** Each pair of paid fresh grants differs by at most $\Delta'$ in any row. The new tail has value $u=2k t_*^8(\Delta'/t_*^{60})t_*^{70}/40$. Even after any permutation, every reader other than 1 needs label 1 since $\kappa-\Delta'>tu$. No admissible matching exists for those grants.
- **Keep the priced grants fixed and optimize only on open comparisons.** After adding the actual old holdings the row-specific negative term vanishes on every open edge. The hot column still prevents a matching of favorites, and a common price cancels the premium with zero open slacks. Equal trims do not change this.
- **Use prices and move the grants.** Choose the optimal temporary matching giving label $j$ to reader $j-1$ cyclically. Fix label 1. Send $2,3,\ldots,k$ cyclically to $3,4,\ldots,k,2$. Prices agree on every move. Each holder sees the destination, including the holder of label $k$ since $k\ge4$. Each observer $j\ne1$ also sees the destination of its own loss. This closes exactly $k-1$ new comparisons.

Run `python3 proposals/flat/check_prices.py` for [rational checks](check_prices.py) of the transfers, both sets of median marks, the payment results and the permutation. The example rules out these particular unadjusted allocations. It does not require every choice of first payment to have such an obstruction.
