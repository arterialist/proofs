# The same prime-power signal can come with different integer errors

**16 December 2026 · Research draft.** This joins [the whole-prime construction](whole-primes-all-powers.md) to [the earlier range theorem](equal-prime-counts-different-integer-errors.md) and [the matching argument](matched-prime-schedules.md). It uses the proved RH and integer abc as specified in the construction. These deductions remain for independent review. No priority claim is made.

## 1. The statement in terms of ordinary counts

Fix $1/2<\alpha<1$, $\kappa=1-\alpha$, $\tau=\alpha-1/2$. Each list $S$ contains **ordinary** primes. Compare its repeated appearances with the common fractional target
$$
\Pi_S(x)=\sum_{p^j\le x,\ p\in S}\frac1j,\qquad
V(x)=\sum_{p^j\le x}\frac{p^{-j\kappa}}j,\qquad j\ge1 .
$$
Call a list accurate here if $\Pi_S(x)-V(x)=O(1)$ for all $x\ge1$. Constants may depend on the list. Count integers through $x$ surviving the deletion of every multiple of primes in $S$. Use the notation
$$
N_S(x),\qquad a_S=\prod_{p\in S}(1-1/p),\qquad
\beta(S)=\inf\{b\ge0:N_S(x)-a_Sx=O(x^b)\}.
$$

**Theorem B.** Every accurate list satisfies $\alpha/2\le\beta(S)\le\alpha$. There is a family of accurate lists $S_b$, one for each $b\in[\alpha/2,\alpha]$, realizing $\beta(S_b)=b$, with the following simultaneous agreements.

1. The exact limiting density $a_{S_b}$ is the same for all $b$. The lists can share any requested length of initial segment of the starting list.
2. Their running counts of **primes** differ by at most one at every cutoff. The running counts of **powers** satisfy
$$
\limsup_{x\to\infty}|\Pi_{S_b}(x)-\Pi_{S_{b'}}(x)|=1 \qquad (b\ne b').
\tag{1}
$$
Given any $\epsilon>0$, the family can be chosen to keep every such difference at most $1+\epsilon$ for all $x$.
3. Their survivor Dirichlet series have identical zeros and poles with identical multiplicities in $\Re s>0$. Before constructing the family, one may prescribe finitely many of the poles at which even the entire principal parts must agree. More generally the analytic logarithms $L_b$ in (2) below can be made to have equal values and derivatives up to any preassigned finite orders at any preassigned finite collection of points in that half-plane.

Consequently the exponent of $|N_{S_b}(x)-N_{S_{b'}}(x)|$ is exactly $\max(b,b')$ for $b\ne b'$. This last comparison requires **no subtraction of a predicted main term**. The density cancels, and an exponent strictly below the larger one would imply such an exponent for the larger error by the triangle inequality. The theorem concerns existence. No specific $\beta$ is assigned to the elementary greedy schedules of the preceding note.

For example take $\alpha=0.8$. All these lists recover the ordinary weighted prime fluctuations to smaller than square-root error after reweighting. In their surviving integers one list can have exponent $0.4$ and another $0.8$, with exactly equal limiting densities. The smoothed counts in §6 have yet another exponent, $0.3$, for **every** accurate list.

### Why all the poles agree

For an accurate list put $D_0(x)=\Pi_S(x)-V(x)$ and $L(s)=\int_{1^-}^\infty x^{-s}dD_0(x)$. The [previous proof](whole-primes-all-powers.md) gives
$$
Z_S(s)=\sum_{n\ {\rm surviving}}n^{-s}
=\frac{\zeta(s)}{\zeta(s+\kappa)}\exp(-L(s)),\qquad
L(s)=s\int_1^\infty D_0(x)x^{-s-1}dx.
\tag{2}
$$
Here the series notation is initially for $\Re s>1$, the right side for $\Re s>0$. The exponential is analytic without zeros. In addition to the pole at 1 the poles are exactly $\tau+i\gamma$ as $1/2+i\gamma$ runs over nontrivial zeta zeros, preserving multiplicities. The zeros are at $\alpha$ and the nontrivial zeta zeros. This uses the [proved RH](https://math.mit.edu/~drew/shortgrh/).

## 2. Upper and lower bounds for all accurate lists

We have $\pi_S(x)\sim x^\alpha/(\alpha\log x)$ as in (3) of the previous note. In particular the prime convergence exponent is $\alpha$, the density is positive, and inclusion-exclusion gives $\beta(S)\le\alpha$. Indeed for any $\sigma\in(\alpha,1)$ the reciprocal $\sigma$-powers of squarefree products of primes of $S$ have finite sum. Replacing floors by their arguments up to $x$ and bounding the density tail each cost $O_\sigma(x^\sigma)$.

For every fixed $\sigma>\beta(S)$,
$$
L(\sigma+it)=O_{\sigma,S}(\log(2+|t|)).
\tag{3}
$$
This is the circle-average lemma of [§2 of the range theorem](equal-prime-counts-different-integer-errors.md) applied to the simpler factorization (2). For clarity, the count bound continues $Z_S$ with polynomial growth in closed substrips of $\Re s>\beta(S)$ at high imaginary part. On a circle centered at $2+it$ with left edge strictly between $\beta(S)$ and $\sigma<2$, take real logarithms of (2). The positive log parts of $Z_S$ and both zetas are $O(\log(2+|t|))$. The average negative log part of the numerator zeta satisfies the same bound by the mean inequality and its lower bound at the center. This controls the mean of $(-\Re L)_+$. The center value is bounded, so the mean of $|\Re L|$ is controlled too. Schwarz's integral formula gives (3) at $\sigma+it$. For $\sigma\ge2$ use absolute convergence.

If $\beta(S)<\sigma<\alpha/2$, use a Schwartz probability density $\phi$ with Fourier transform supported in $[-1/4,1/4]$ for the kernel $e^{-it\xi}$. Under $\phi(t/Y)dt/Y$ the functions $p^{-it}$ for $p\le Y$ are orthonormal and orthogonal to every other integer frequency, since $|\log(n/p)|\ge1/(2Y)$ for $n\ne p$. Truncations of the integral defining $L$ are bounded by $O_\sigma(1+|t|)$ by partial summation. Pair term by term and use Bessel's inequality to obtain
$$
\sum_{p\le Y}|\mathbf1_{p\in S}-p^{-\kappa}|^2 p^{-2\sigma}
\le\int_{\mathbb R}|L(\sigma+it)|^2\phi(t/Y)\frac{dt}{Y}
\ll_\sigma \log^2(2Y).
$$
But the primes of $S$ in $(Y/2,Y]$ alone contribute $\gg Y^{\alpha-2\sigma}/\log Y$. This proves the lower bound.

## 3. From a near-optimal ordinary list to a list accurate at all powers

Start with a list $S_*$ from [§3 of the range theorem](equal-prime-counts-different-integer-errors.md) for $q_p=p^{-\kappa}$. Require the full-measure flexibility property of [§2 of the matching argument](matched-prime-schedules.md). Thus
$$
Q(x)=\sum_{p\le x}p^{-\kappa},\qquad
|\pi_{S_*}(x)-Q(x)|<1,\qquad \beta(S_*)=\alpha/2.
$$
This uses RH. We will change primes of convergence exponent at most $\alpha/2$. Changes on a set of prime convergence exponent at most $v$ preserve any upper exponent at least $v$ in the sense of infima. Indeed the Euler product ratio and its inverse have coefficients absolutely summable against $n^{-\sigma}$ for every $\sigma>v$. Convolve the counts $N(x)-2N(x/2)$ in either direction and use the telescoping identity in [the independent deletion proof](random-prime-deletion-exponents.md).

Build a list $S_\circ$ by adjustments to $S_*$. Write the required correction to the prime count as
$$
B(x)=V(x)-Q(x)-\sum_{j\ge2}\frac{\pi_{S_\circ}(x^{1/j})}{j},\qquad
C(x)=\pi_{S_\circ}(x)-\pi_{S_*}(x).
$$
Then
$$
\Pi_{S_\circ}(x)-V(x)=\pi_{S_*}(x)-Q(x)+C(x)-B(x).
\tag{4}
$$
Begin with the base choices up to a sufficiently large $X_0$. Continue on consecutive intervals $(X,X+H]$ with $H=\sqrt X\log^2 X/8$ and the next $X$ equal to the previous $X+H$. The function $B$ on each interval depends only on the choices up to its start, since all relevant bases are at most $\sqrt{X+H}<X$.

At the start of the interval change the planned count by
$$
l=\min(4,\lfloor|C(X)-B(X)|\rfloor)
$$
whole steps towards $B(X)$. Implement this by adding or dropping $l$ primes relative to $S_*$ somewhere in the interval. Take the changes at mutual distances at least $X^{\kappa/2}$ and at least that far from the endpoints. This is always possible for large $X_0$. The count of base selections in the interval is $\gg X^{1/2-\kappa}\log X$ by the prime supply estimate and tracking of $Q$. An interval of length $O(X^{\kappa/2})$ contains at most two of those selections since the target change is $o(1)$. Nonselections are more numerous, and excluding finitely many such subintervals still leaves enough of them.

On each of these intervals the total variation of $B$ is at most
$$
3/2+1/3+1/4+o(1)=25/12+o(1).
\tag{5}
$$
Indeed the positive target contribution of higher powers is $o(1)$ as in [§4 of the previous note](whole-primes-all-powers.md). Bases of the selected squares lie in a span of length $O(\log^2 X)$ around $\sqrt X$, which contains at most two base selections and at most one added prime by the spacing imposed on additions, also across adjacent intervals. The other repeated powers cost at most $1/3+1/4$ by that same abc estimate. Adjusting the initial cutoff makes (5) less than 3.

The distance to the current target at completed intervals therefore obeys
$$
|C(X+H)-B(X+H)|\le |C(X)-B(X)|-l+{\rm Var}_{(X,X+H]} B.
$$
While the distance is at least 4 it decreases by at least 1 per interval. Once smaller than 4 it stays smaller than 4. Within each interval the change of $C$ moves towards $B(X)$ without overshoot, so the difference is bounded there too. This proves accuracy by (4).

Moreover the displayed recursion bounds the number of changes through any completed interval by a constant plus the total variation of $B$ to that point. With at most four edits per interval, the preliminary bound is $\pi_{S_\circ}(x)\ll x^\alpha+\sqrt x\ll x^\alpha$. Thus
$$
{\rm Var}_{[1,x]}B
\ll 1+\sum_{2\le j\le\log_2 x}\frac1j
\left(\sum_{p\le x^{1/j}}p^{-j\kappa}+\pi_{S_\circ}(x^{1/j})\right)
\ll_\epsilon x^{\alpha/2+\epsilon}.
$$
For the first sum use $p^{-j\kappa}\le p^{-\kappa}$. The same order holds at a partial interval by the cap on edits. This proves the claimed bound on their convergence exponent. The convolution observation and §2 now give $\beta(S_\circ)=\alpha/2$.

The flexibility property in every fixed rational subinterval of a large dyadic block survives. At least a constant times $P^\alpha/\log P$ original cells have an interior selected prime with unused alternatives on either side at distances between $cP^{1-\alpha}$ and $C P^{1-\alpha}\log P$. Discard the cells touching edited primes. Each edit costs at most two cells and their total is $O_\epsilon(P^{\alpha/2+\epsilon})$. We may use all the remaining flexible cells for switches with the same endpoints as in the matching argument.

## 4. Matching while preserving the accuracy of all powers

Here are the changes needed in [§§3–6 of the matching argument](matched-prime-schedules.md). We include details because a correction at **every** dyadic scale would not by itself guarantee (1).

For a switch from the selected prime $p$ to $r$ in the same flexible cell, the change in (5) of the preceding note, namely the analytic function $L$, is
$$
A_r(s)-A_p(s),\qquad A_p(s)=-\log(1-p^{-s}).
$$
Include the point 1 in the specified measurements for equality of densities. In addition require
$$
\sum_{\rm switches}(\log\log r-\log\log p)=0 .
\tag{6}
$$
This last condition controls the effect of switches made long ago on the weighted power count.

For clarity, the matching construction uses a real vector of measurements of the partial sum $F(s)$ of analytic changes, by taking derivatives and splitting complex values into real components. At scale $P$ measure $P^{\alpha+s}F(s)$ instead. Append the new scalar coordinate in (6) multiplied by $P^\alpha\log P$. In these units a switch from $p$ to $r$ gives
$$
(r-p)P^{\alpha-1}\big(v(p/P)+o(1)\big)
$$
with the old vector of evaluations of $-s y^{-s-1}$ and their derivatives, and one extra component $1/y$ at $y=p/P$. The latter follows by the derivative of $\log\log(Py)$. It is linearly independent of the others since all old points have positive real part. The same exponential-polynomial independence proof applies.

As a result there are a fixed number of disjoint rational subintervals of $(1,2)$ with groups of switches of each sign in each scaled interval. Each group has $\gg P^\alpha/\log P$ available switches. Given any residual vector $z\ne0$ a switch can be chosen with norm at most $C\log P$ and projection on the direction $z/\|z\|$ at most $-c$, for constants $C,c>0$. For $z=0$ use any switch. This reduces the norm by at least $c/2$ outside a ball of radius $O((\log P)^2)$, and the ball with its radius enlarged by $C\log P$ is invariant, by the square-norm calculation in the matching proof.

Choose $R>1$ close enough to 1 that
$$
(\alpha+M)(1-1/R)<\alpha/2 ,
$$
where $M$ is the largest real part among all the specified points including 1. Take $R$ with no positive integral power rational, excluding only countably many choices. Use only the scales
$$
P_i=2^{\lfloor R^i\rfloor}\qquad(i\ge i_0).
$$
Take $i_0$ large. Between consecutive scales the norm of the change of units is at most
$$
O\big((P_{i+1}/P_i)^{\alpha+M}(1+\log P_{i+1})^{C'}\big),
$$
by the triangular derivative rule. Therefore at the next scale $P=P_{i+1}$ at most $O(P^\xi)$ switches restore the residual to the invariant ball, for some **fixed** $\xi<\alpha/2$. Indeed take $\xi$ strictly between the left and right sides of the inequality choosing $R$. Undoing the normalizations at the ends of the scales proves exact equality for the specified coordinates, including (6). The series in (6) converges absolutely since each switch there is $O(P^{-\alpha})$ and on the largest blocks we use at most $O(P^\alpha/\log^2 P)$ of them. In all the analytic coordinates the individual switch contributions on compact sets in $\Re s>0$ are $O(P^{-\alpha-\sigma_0}\log^C P)$ for a fixed $\sigma_0>0$, giving the same convergence.

To obtain $b>\alpha/2$, designate a subsequence $U_j$ of these scales so sparse that $U_{j+1}\ge U_j^{j+2}$. On each such scale $P=U_j$ use a common $t_j\in[P^6,2P^6]$ and restrict all groups to switches satisfying
$$
(P/p)^b\cos(t_j\log p)-(P/r)^b\cos(t_j\log r)\ge 1/100 .
$$
The elementary second-moment calculation in [§4 of the matching proof](matched-prime-schedules.md) gives a fixed positive proportion in **every** group at this same height. It uses distinct prime pairs and the fact that products of four primes at most $2P$ are integers at most $(2P)^4$. After restoring the residual make a further $\lfloor P^b/\log^2 P\rfloor$ switches on these scales, keeping the residual inside the invariant ball. This never exhausts any group. The other scales use only the $O(P^\xi)$ restorative switches.

This proves the equalities of the measurements, with the adequacy of the new lists checked just below. At a pole of order $m$, match derivatives through order $m-1$ for equality of the principal part. On all scales each flexible cell has the same single selected prime or a replacement wholly inside it, giving a difference of at most one in running prime counts between any two lists. This includes $S_\circ$ as the list at the lower endpoint.

## 5. What happens to the high powers and the sharp counts

Write $f(y)=\pi_{S_b}(y)-\pi_{S_{b'}}(y)$. Then $|f|\le1$ and it vanishes outside the blocks $[P_i,2P_i]$. The corresponding difference of the power counts is
$$
\sum_{m\ge1}\frac{f(x^{1/m})}{m}.
\tag{7}
$$
For each fixed block, its contribution tends to the integral of $f(u)/(u\log u)$ over the block. Indeed write $w=\log x$ and use the Riemann sum with step $1/w$ for $f(e^{1/v})/v$ where $v=m/w$. For a switch $p\to r$ this integral is $\log\log p-\log\log r$. By (6) the limits of the fixed-block contributions sum to zero.

Here are the uniform tail estimates needed for the limit superior. Write $\ell_i=\log P_i$. The sum of $1/m$ for indices meeting one block is at most
$$
\frac{\log 2}{\ell_i}+\frac{\ell_i+\log 2}{w},
\tag{8}
$$
by integral comparison on $[w/(\ell_i+\log2),w/\ell_i]$. In particular (7) is bounded uniformly since $\ell_i$ grow geometrically and a nonempty block has $\ell_i\le w$. This proves accuracy of the new lists.

For fixed $K$, at most one of $1\le m\le K$ can meet a block for all sufficiently large $w$, and indeed for **all** $w$ if $i_0$ is large enough depending on $K$. Otherwise $m\ell_i$ and $m'\ell_{i'}$ would differ by at most $2K\log2$ with $i-i'$ bounded. Along a contrary sequence with $i,i'\to\infty$, passing to a subsequence gives $mR^{i-i'}=m'$, impossible for distinct indices by the choice of $R$. For $m>K$, a contributing block must have $\ell_i\le w/K$. On the blocks with $i\ge J$, sum (8) to get
$$
O_R(1/\ell_J+1/K).
$$
This proves the uniform $1+\epsilon$ assertion by taking $K$ and then $i_0$ large. For the limit superior bound combine the fixed-block limits for $i<J$ with this estimate and the at-most-one contribution of $m\le K$. Let $J,K$ tend to infinity and apply (6). If the two lists differ in infinitely many primes, there are arbitrarily large $x$ with $|f(x)|=1$. At these $x$ the same estimates give (7) equal to $f(x)+o(1)$, proving equality in (1).

Finally, the changed primes have convergence exponent at most $b$, so the absolute convolution observation of §3 gives $\beta(S_b)\le b$. For the reverse inequality use (3). Choose $\sigma<b$ close enough to $b$ that $\sigma>\alpha/2$ and the designated switches still give at least $1/200$ with exponent $\sigma$, uniformly by differentiation of the normalized weights. At $s=\sigma+it_j$, their first powers at $U_j$ contribute
$$
\gg U_j^{b-\sigma}/\log^2 U_j
$$
to the negative real part of $L_b-L_\circ$. Higher powers converge absolutely since $2\sigma>\alpha$. The restorative blocks off the designated subsequence have absolutely summable first powers too because $\xi<\alpha/2$. Earlier designated blocks cost $O(j U_{j-1}^{b})$. The later ones cost $O_\sigma((1+t_j)U_{j+1}^{-\sigma})$ by partial summation of their prime-count difference, bounded by one. All are negligible relative to the displayed contribution for fixed $\sigma<b$. Since (3) holds for $L_\circ$, it cannot hold for $L_b$ at any such $\sigma$. Thus $\beta(S_b)=b$. Different exponents preclude just finitely many changes, completing the proof of (1) and Theorem B.

## 6. A narrow average has a different, fixed exponent

Here is a consequence for every accurate list, with no need to choose among the family in Theorem B. Write
$$
D(x)=N_S(x)-2N_S(x/2),\qquad
F(s)=\frac{1-2^{1-s}}{s}Z_S(s).
$$
The factor cancels the pole at 1 and has no zeros in $0<\Re s<1$. For $y\ge1$ and $0<\nu<2\alpha-1/2$ use a Gaussian of log width $w=y^{-\nu}$,
$$
A(y)=\frac{1}{\sqrt{2\pi}w}\int_{\mathbb R}D(e^{y+u})e^{-u^2/(2w^2)}\,du .
$$

**Theorem C.** For every $\epsilon>0$,
$$
A(y)=O_\epsilon(e^{(\tau+\epsilon)y}).
\tag{9}
$$
For **each** nontrivial zeta zero of multiplicity $m$, $A(y)$ takes both signs at size at least a positive constant times $e^{\tau y}y^{m-1}$ along unbounded sequences. In particular the exponent of the smoothed count in $X=e^y$ is exactly $\tau=\alpha-1/2$, strictly smaller than $\alpha/2$ even though the relative width tends to zero.

### Upper bound

For $0<\sigma_0<\alpha$ and $\sigma_0\le\Re s\le2$ one has
$$
L(s)\ll_{\sigma_0}(2+|\Im s|)^{1-\sigma_0/\alpha}.
\tag{10}
$$
Split the integral in (2) in its Stieltjes form at $Y=(2+|\Im s|)^{1/\alpha}$. The initial absolute mass up to $u$ is $O(u^\alpha)$ by accuracy and the size of $V$, and partial summation bounds the tail by $O_{\sigma_0}((1+|s|)Y^{-\sigma_0})$.

Mellin inversion on the absolutely convergent line gives
$$
A(y)=\frac1{2\pi i}\int_{\Re s=2}e^{ys+s^2y^{-2\nu}/2} F(s)\,ds.
\tag{11}
$$
One can obtain this directly by summing the Gaussian averages of individual step functions. Shift to $\Re s=\tau+\epsilon$ for sufficiently small fixed $\epsilon>0$. There are no poles crossed. On this line and to its right up to 2, away from bounded heights, the zeta factors have polynomial growth by RH and the [analytic estimates in §2 here](random-prime-deletion-exponents.md). For the reciprocal this uses the fixed positive distance from the critical line. For $\lambda=1-(\tau+\epsilon)/\alpha$ the remaining growth at height $t$ is bounded by a constant times
$$
\exp(C|t|^\lambda-y^{-2\nu}t^2/2)
\le\exp\big(O(y^{2\nu\lambda/(2-\lambda)})-y^{-2\nu}t^2/4\big).
$$
Horizontal integrals vanish. The exponent $2\nu\lambda/(2-\lambda)$ is less than 1 since $1-\tau/\alpha=1/(2\alpha)$. Thus the shifted integral costs $e^{(\tau+\epsilon)y+o(y)}$. Halving $\epsilon$ proves (9).

### Local recovery of a pole with a varying width

We give details to avoid any hypothesis on spacing or simplicity of the zeros. For $\Re z>\tau$ define
$$
G(z)=\int_1^\infty A(y)e^{-zy}dy .
$$
At $z_0=\tau+i\omega$ with $F$ analytic, $G(z_0+a)$ stays bounded as real $a\downarrow0$. At a pole of order $m$ of $F$, with leading Laurent coefficient $c_m$ at $z_0$, we have
$$
\lim_{a\downarrow0}a^m G(z_0+a)=c_m.
\tag{12}
$$
To see this, take a small rectangle about $z_0$ with vertical sides $\tau\pm\eta$ and horizontal sides $\omega\pm d$, contained in $\Re s>0$ with no other poles of $F$ in or on it. Start (11) on $\Re s=\tau+\eta$, taking $\eta>0$ small. Deform just the part inside the rectangle to the other three sides, including the residue if there is one. The new left segment has a bounded contribution to $G(z_0+a)$ by the fixed gap $\eta$. A pole contributes to $A(y)$ the residue at $s=z_0$ of $F(s)e^{ys+s^2y^{-2\nu}/2}$. After removal of $e^{yz_0}$ it is
$$
c_m y^{m-1}/(m-1)!+o(y^{m-1})
$$
by differentiation, since $\nu>0$. Its contribution to the limit in (12) is $c_m$.

It remains to justify that the horizontal pieces and the two infinite vertical tails stay bounded in this Laplace transform. Initially take $\Re z>\tau+\eta$, with $|\Im z-\omega|<d/4$, and integrate first in $y$. Absolute convergence follows from the upper-bound estimate. On the top and upper tail rotate the ray of $y$-integration to $y=1+v e^{i\theta}$, $v\ge0$, with $0<\theta<\pi/4$ small enough that $2\nu\theta<\pi/3$. On the bottom and lower tail use the negative angle. For each fixed $s$ this is legitimate by decay at infinity in the intervening sector and analyticity for $\Re y>0$. Take $\eta$ small relative to $d\sin\theta$. On those rays
$$
\Re((s-z)y)\le C-c(1+|\Im s|)v
$$
for $\Re z$ near $\tau$ or to the right, and the stated imaginary parts, with constants depending on the rectangle. Also
$$
\Re(s^2 y^{-2\nu}/2)\le C-c'|\Im s|^2(1+v)^{-2\nu}.
$$
For $0\le v\le1$ this gives Gaussian decay in $|\Im s|$, and for $v\ge1$ the linear exponent gives exponential decay there. These bounds dominate (10) in the exponential and the polynomial growth of the zeta factors on the fixed right tails. The rotated integrals are therefore analytic and bounded near $z_0$, agreeing by continuation with the original contributions. This proves (12) and the bounded case. Branches of $y^{-2\nu}$ throughout use the right half-plane.

### Both signs

At the real point $\tau$ the function $F$ is analytic. Choose a pole $z_0=\tau+i\gamma$ of order $m$. If eventually $A(y)\le c e^{\tau y}y^{m-1}$, the nonnegative difference on the tail has Fourier coefficient at $\gamma$ bounded in absolute value by its integral against $e^{-(\tau+a)y}$. Multiply by $a^m$ and let $a\downarrow0$. The contribution of the trial upper bound at frequency $\gamma\ne0$ vanishes, since the integral of $e^{-(a+i\gamma)y}y^{m-1}$ stays bounded. By (12) and the real-point bound we obtain $|c_m|\le c(m-1)!$. The same argument applies to $-A$. Each $c<|c_m|/(m-1)!$ therefore gives the two unbounded sequences claimed.

## 7. A frequency test with a finite cutoff

A different average can isolate any one frequency with exponentially small error in log time. This statement does not require the varying-width argument above. Fix a real test frequency $\omega$ and $z=\tau+i\omega$. With $v=1/16$ put
$$
B_\omega(Y)=\frac{1}{\sqrt{2\pi vY}}\int_{-Y/2}^{Y/2}
D(e^{Y+u})\,e^{-z(Y+u)}e^{-u^2/(2vY)}\,du .
\tag{13}
$$
Only the integer data through $e^{3Y/2}$ are needed. At every fixed $\omega$ the following alternatives hold for some $c>0$ depending on $\omega$ and the list.

* If $1/2+i\omega$ is not a zero, $B_\omega(Y)=O(e^{-cY})$.
* At a zero of multiplicity $m$, $B_\omega(Y)$ is a polynomial in $Y$ of degree exactly $m-1$, up to $O(e^{-cY})$. Its leading coefficient is $c_m/(m-1)!$ using the Laurent coefficient of $F$ at $z$.

Indeed extending the integral to all $u$ costs $O(e^{-cY})$ by $|D(x)|\le 2x$ for $x\ge1$ and zero below 1. In the right tail the exponent using this bound is at most $(1-\tau)(Y+u)-8u^2/Y$, decreasing from at most $-Y/2$ at $u=Y/2$ with derivative at most $-7$. The negative tail has a stronger bound. Mellin inversion of the full integral gives
$$
\frac1{2\pi i}\int_{\Re s=2}
 F(s)\exp\big(Y[(s-z)+v(s-z)^2/2]\big)\,ds.
$$
Shift first to the right edge $\tau+\eta$ of a rectangle as in §6. Then deform the finite section to its other three edges. Choose $\eta$ sufficiently small that $\eta+v\eta^2/2<vd^2/4$. The real part of the exponent divided by $Y$ is
$$
(\Re s-\tau)+\tfrac v2(\Re s-\tau)^2-\tfrac v2(\Im s-\omega)^2,
$$
strictly negative on the resulting contour. The tails have Gaussian decay, dominating (10), and all finite pieces are away from the poles. The residue at $z$, if present, is a polynomial of the asserted degree by differentiating the exponential at $s=z$. This is a local deformation. No sum over inverse derivatives of zeta and no bound on distances between faraway zeros is required.

A finite experiment cannot establish simplicity for infinitely many zeros. The distinction here is that the sharp error exponent can vary even while the behavior of any finite set of the frequency tests (13) is held fixed up to exponentially small errors. The nearby [single and paired prime-step test](prime-steps-and-their-products.md) addresses multiplicities in a different way.
