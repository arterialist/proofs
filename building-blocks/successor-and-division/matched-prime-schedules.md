# Identical survival density and arbitrarily many identical measurements

**16 December 2026 · Research draft.** This is a strengthening of [the range theorem](equal-prime-counts-different-integer-errors.md). Proof below. No claim of priority, formal verification or independent review.

The short version is that even a very detailed account of how many primes were removed can miss how they line up. At $\alpha=0.8$, two lists can have running totals differing by at most one prime everywhere, and leave the very same percentage of all the integers. One can give an error exponent $0.4$ and the other $0.8$. They can agree on the leading constant of the local average too.

## 1. Statement

Use $q_p,Q,S,N_S,a_S,\beta(S),L_S$ as in the range theorem. In particular
$$
A_p(s)=-\log(1-p^{-s})=\sum_{h\ge1}p^{-hs}/h,\qquad
L_S(s)=\sum_p (\mathbf1_{p\in S}-q_p)A_p(s)\qquad(\Re s>0).
$$
The last series is taken in increasing order of primes. It is analytic in that half-plane for every schedule with $|\#(S\cap[1,x])-Q(x)|<1$ for all $x$. Call these schedules admissible.

**Theorem.** There is a single admissible $S_0$ with $\beta(S_0)=\alpha/2$ having the following property. Prescribe any finite list of points $s_i$ with $\Re s_i>0$, and any nonnegative integers $k_i$. For every $b\in[\alpha/2,\alpha]$ there is an admissible $S$ with
$$
\begin{split}
\beta(S)&=b,\qquad a_S=a_{S_0},\\
L_S^{(k)}(s_i)&=L_{S_0}^{(k)}(s_i) \qquad(0\le k\le k_i).
\end{split}
\tag{1}
$$
An arbitrarily long prescribed initial segment of $S_0$ may be retained. All these schedules have pointwise prime counts differing from one another by at most one. For $b>\alpha/2$ the set of changed primes can be taken to have convergence exponent exactly $b$.

Here a point and its complex conjugate impose redundant constraints. The theorem matches any **finite** number of measurements chosen before the construction. Matching a set of values with an interior accumulation point would force equality by the analytic identity theorem and uniqueness of Dirichlet coefficients.

The survivor series $Z_S$ is multiplied relative to $Z_{S_0}$ by
$$
\exp\big(L_{S_0}(s)-L_S(s)\big),
\tag{2}
$$
analytic and nonzero throughout $\Re s>0$. Thus the two series have the same obstructions to local analytic continuation there. At isolated poles the principal parts can be made identical at any finite selection by taking enough derivatives in (1). The same applies to any finite number of terms of the local expansion at the drift singularity in the range theorem. This demonstrates a limitation of identifying a counting error with just the rightmost singularity. Growth at large imaginary heights matters for an unsmoothed count.

The proof uses the proved RH for the starting schedule, exactly as in [§3 of the range theorem](equal-prime-counts-different-integer-errors.md). Everything after that choice is deterministic.

## 2. Freedom inside almost every large interval

Use the independent boundary directions and cell selections of §3 there. Choose a realization $S_0$ giving $\beta(S_0)=\alpha/2$ and the following further property. For every open interval $I$ with rational endpoints and closure in $(1,2)$, and all sufficiently large dyadic $P$, there are $\gg_I P^\alpha/\log P$ distinct cells with all three of these features.

* All primes whose intervals meet that cell in positive length lie in $P I$.
* The chosen prime $p$ lies wholly inside that cell. There are alternatives $r_-<p<r_+$ also wholly inside, and
$$
c_I P^{1-\alpha}\le |r_\pm-p|\le C_I P^{1-\alpha}\log P .
\tag{3}
$$
* Changing to either alternative leaves every other choice available.

To prove this, the prime number theorem and the profile give $\asymp_I P^\alpha/\log P$ complete cells there. The largest interval mass is $\ll P^{\alpha-1}$. In one cell require the selected interval to be wholly inside the middle third, and allow alternatives wholly inside its first and last eighths. The middle has positive mass bounded below uniformly for large $P$. Conditional on all orientations, the probability of choosing there is bounded below by a positive constant by the selection rule. The gaps in mass require at least $\gg P^{1-\alpha}$ intervening primes, which suffices for the lower bound in (3). For the upper bound, the spans from first to last prime of each cell have disjoint interiors and their lengths sum to at most $P$. Discard at most half the cells by taking $C_I$ large enough. Conditional independence and Chebyshev's inequality give an exceptional probability $O_I(P^{-\alpha}\log P)$ for having fewer than a fixed positive proportion of successes. Sum over dyadic scales and intersect the countably many probability-one events. Wholly contained primes cannot be picked by another cell.

## 3. Measuring small adjustments in comparable units

Adjoin $(1,0)$ to the list of measurements. Equality at this point is equality of log densities. Remove duplicates, keeping the largest specified order at each point. Take real and imaginary parts at one member of each nonreal conjugate pair and just the real value at real points. This gives a real vector space of some finite dimension $d\ge1$.

For a difference $F$ of two partial sums of $L$, denote by $T_P F$ the vector of measurements of
$$
P^\alpha P^s F(s)
$$
at these points and orders. This rescales the real vector of unnormalized measurements by an invertible linear map. The transformation from scale $P$ to $2P$ is fixed, namely the triangular derivative transformation for multiplication by $2^{\alpha+s}$. In particular its norm is bounded independently of $P$.

A change from $p$ to $r$ adds $A_r-A_p$ to $L$. For $p/P$ in an interval as in §2 and $r$ as in (3),
$$
T_P(A_r-A_p)
=(r-p)P^{\alpha-1}\big(v(p/P)+o(1)\big),
\tag{4}
$$
where $v(y)$ is the vector of the prescribed measurements of $-s y^{-s-1}$. Indeed the derivative in $y$ of $P^s A_{P y}(s)$ is $-s y^{-s-1}/(1-(P y)^{-s})$ and converges with every fixed $s$-derivative on the intervals used here. The segment from $p/P$ to $r/P$ shrinks to zero, giving (4) uniformly.

The vectors $v(y)$ for $1<y<2$ span $\mathbb R^d$. A vanishing linear functional would give a real linear dependence between the indicated real and imaginary parts. Expanding those in terms of conjugates and putting $u=\log y$ yields a combination of exponentials $e^{-(1+s_i)u}$ times polynomials of degree at most $k_i$. These functions are linearly independent for distinct exponents. Apply the product of differential operators $(d/du+1+s_j)^{k_j+1}$ over all exponents but one, which kills all the other terms and acts invertibly on polynomials times the remaining exponential. The map from the derivatives at each exponent to the polynomial coefficients is triangular with nonzero diagonal since $s_i\ne0$. This proves the spanning assertion.

Choose $d$ disjoint small rational intervals $I_i$ around points providing a basis. Make them so small that for every unit vector $u$ there is some $i$ and one of the signs such that throughout that interval, switches with that sign give
$$
\langle u,T_P(A_r-A_p)\rangle\le -c_*,\qquad
\|T_P(A_r-A_p)\|\le C_*\log P
\tag{5}
$$
for fixed positive constants. This follows by compactness of the unit sphere, (3), and (4). The upper bound holds in all the chosen intervals. The same sign of $r-p$ is used for a given interval and direction $u$ in (5).

## 4. A common oscillation in both directions

Divide the available cells of each $I_i$ into two groups of comparable size. Use the first for $r_-$ and the second for $r_+$. Consequently all candidate pairs $(p,r)$ now have mutually disjoint primes. For a fixed $b\in(\alpha/2,\alpha]$, define
$$
V_{p,r}(t)=(P/p)^b\cos(t\log p)-(P/r)^b\cos(t\log r).
$$
At every large $P$ there is one common $t\in[P^6,2P^6]$ such that in **each** group a fixed positive proportion have $V_{p,r}(t)\ge c_1>0$.

Here are details of the averaging. Over uniform $t$ in this interval the mean of the group average of $V$ tends to zero. The mean of the group average of $V^2$ is at least $1/4-o(1)$, by integrating the four exponential terms and using $(P/p)^b,(P/r)^b\ge1/2$. Each of the two group averages has variance $O(1/M+P^{-2})$ where $M$ is its group size. The diagonal costs $O(1/M)$. For distinct pairs, a product involving at most four cosines expands into frequencies $\log(a/a')$, with $a,a'\le (2P)^4$. Unless $a=a'$, the frequency has absolute value $\gg P^{-4}$ and its average exponential is $O(P^{-2})$. The zero frequencies split pair by pair by unique factorization, as the pairs are disjoint. This proves the variance claim. Since there are finitely many groups, we may simultaneously require each average of $V^2$ to be at least $1/5$ and each absolute average of $V$ to be at most $1/50$. Now $|V|\le2$ and $V_+=(|V|+V)/2$, so the average of $V_+$ is at least $1/25$. This gives the stated proportion, for example with $c_1=1/100$.

## 5. Making all the equalities exact

Go through **every** dyadic scale $P$ beginning sufficiently far out. Reserve a sparse subsequence $P_j$ with $P_{j+1}\ge P_j^{j+2}$. Use the groups in §4, restricting on these special scales to the pairs with $V_{p,r}(t_j)\ge c_1$ at the common height just found. Every group at every scale still has $\gg P^\alpha/\log P$ choices. Always use a fresh cell.

Let $F$ be the sum of all changes $A_r-A_p$ made so far. Start at zero. In the current scale use the vector $z=T_P F$. At each step when $z\ne0$ choose a switch satisfying (5) with $u=z/\|z\|$. When $z=0$ either direction in any group is allowed. Write $H=C_*\log P$. Then
$$
\|z_{\rm new}\|^2\le \|z\|^2-2c_*\|z\|+H^2.
$$
When $\|z\|\ge R=H^2/c_*$ the norm decreases by at least $c_*/2$, and the ball of radius $R+H$ is invariant, using the triangle inequality below $R$.

First bring $z$ inside that ball. This requires only $O((\log P)^2)$ switches because the change of normalization from the preceding scale has bounded norm. On a special scale make a further
$$
K_j=\left\lfloor P_j^b/(\log P_j)^2\right\rfloor
$$
switches using the same rule. The supply of candidates always suffices even if one group is used for every step. In particular the normalization grows by at most $O((\log P)^2)$ in norm at the end of each scale, and every switch on a special scale contributes positively to the chosen oscillation.

Undoing the triangular normalization shows the residual at each original point and derivative tends to zero, since $P^{-\alpha-\Re s_i}$ beats every fixed power of $\log P$. These residuals at completed dyadic blocks converge to the actual difference of the measurements by local uniform convergence of the $L$ series. All changes were in separate cells and the resulting schedule is admissible. This proves the exact equalities in (1), including the equality of densities from the extra measurement at 1.

## 6. The count still has the prescribed exponent

Changes on ordinary scales have an absolutely convergent prime sum $\sum p^{-\tau}$ for every $\tau>0$. With special scales included, the convergence exponent of the changed primes is $b$, by the sizes of the blocks. Absolute convolution in (2) for $\tau>b$ gives $\beta(S)\le b$, as in §4 of the range theorem.

Choose $\sigma<b$ sufficiently close to $b$ that $\sigma>\alpha/2$ and the bound $V_{p,r}(t_j)\ge c_1$ on every selected special switch remains at least $c_1/2$ with exponent $\sigma$. This is possible uniformly by differentiating the weights in $b$. At height $t_j$, the negative real part of the first powers of that block in $L_S-L_{S_0}$ is at least
$$
\frac{c_1}{2} K_j P_j^{-\sigma}.
$$
All higher powers are bounded absolutely because $2\sigma>\alpha$. The ordinary switches cost $O_\sigma(1)$, and earlier special blocks cost $O(j P_{j-1}^b)$ for large $j$. Later special blocks contribute $O_\sigma((1+t_j) P_{j+1}^{-\sigma})$ by partial summation, since changing just that subset of cells also preserves admissibility. All these bounds are negligible compared with the displayed lower bound for fixed $\sigma<b$.

If $\beta(S)< b$, take $\sigma$ even closer to $b$ so it exceeds $\beta(S)$. By the circle-average lemma (4) in the [range theorem](equal-prime-counts-different-integer-errors.md), both $L_S$ and $L_{S_0}$ must be $O_\sigma(\log P_j)$ there. This contradicts the last lower bound. Hence $\beta(S)=b$. The starting schedule gives the missing endpoint $b=\alpha/2$.

## 7. Interpretation

The count of deleted primes, the density of survivors, the visible singularities, and any preassigned finite list of local derivatives can all agree to the extent specified above. The difference comes from coordinated changes on very large scales that align at very high frequencies. At the same time no schedule in this class can beat the lower endpoint. The argument depends on the one-unit constraint for that lower bound. For completely arbitrary deletions see [the separate lower bound](arbitrary-prime-deletion-floor.md).
