# The half-band for point patterns

**17 December 2026 · Proposed reconstruction theorem for review.** We give an exact-data uniqueness argument and a construction in the opposite direction. We use the conditional-density theorem for the sine process. This is a draft mathematical deduction, with no assertion of priority, machine verification or numerical stability. The application to [the full GUE conjecture for zeta zeros](all-local-spacings-from-short-prime-sums.md) is a separate step.

## 1. The question and the two answers

You have a pattern of points on a line, with one point per unit length on average. A device tells you how much of every sufficiently slow wave occurs in it. Can a different pattern give **exactly** the same answers?

We use cycles per unit length, so $\widehat f(u)=\int f(t)e^{-2\pi iut}\,dt$. Say two tempered counting measures agree in the band $(-b,b)$ when
$$
 \int f\,dX=\int f\,dY
 \qquad\big(f\text{ Schwartz},\ \widehat f\in C_c^\infty((-b,b))\big). \tag{1}
$$
A counting measure has nonnegative integer multiplicities and is locally finite. The data in (1) include phases. Knowing just the absolute values of Fourier coefficients is a different problem.

Let $X$ have the intensity-one sine process law. This is the stationary random set with correlation densities
$$
 \det\!\left[\frac{\sin\pi(t_i-t_j)}{\pi(t_i-t_j)}\right]_{i,j=1}^m,
 \quad m=1,2,\ldots,
$$
with diagonal entries one. It is the local point process in the interior of the spectrum of large Gaussian unitary random matrices.

**Reconstruction claim.** For almost every such $X$ the following two statements hold.

* For **every $b>1/2$**, any tempered counting measure $Y$ satisfying (1) must equal $X$.
* For **every $0<b<1/2$**, there are continuum many different simple counting measures $Y$ satisfying (1). The points can move by amounts tending rapidly to zero at infinity.

We leave the equality case $b=1/2$ out of the claim. The second result concerns competitors for an individual realization. It does not construct a different stationary law with the same data in distribution. The first permits competitors with repetitions. Without the integer restriction the product argument would not apply.

For comparison, [Lagarias and Rodgers](https://arxiv.org/abs/1907.03391) study matching correlation measures on band-limited tests. In (1) the observations are linear statistics of a **realized configuration**. Even equality in law of those observations includes products in which the same point can be used several times, with frequencies adding at that point. One must account for that difference.

## 2. Two elementary estimates for the random set

We work on a probability-one event. Fix $\theta=3/4$. For either half-line let $N_\pm(t)$ count the points of $X$ between zero and $\pm t$, omitting zero. Then
$$
 N_\pm(t)=t+O_X((1+t)^\theta).                                      \tag{2}
$$
Indeed the variance of the number in an interval of length $t$ is $O(\log(2+t))$. From the first two correlation densities it equals
$$
 t-\int_{-t}^t (t-|s|) \left(\frac{\sin\pi s}{\pi s}\right)^2 ds .
$$
The integral over the whole line of the squared sinc is one. Splitting the tails gives the bound. Chebyshev and summability at integer $t$, then monotonicity, prove (2). The process is simple, and there is almost surely no point at zero.

We also use, **only for the counterexamples**, separation by an inverse power of position. With a random $d>0$, the disks centered at $u\in X$ of radii
$$
 r_u=d(1+|u|)^{-3}                                                   \tag{3}
$$
can be taken disjoint, with $d\le1/10$. Indeed the two-point density is at most one. The expected number of pairs with one point in $[n,n+1]$ and the other within $10(1+|n|)^{-3}$ is summable in $n\in\mathbb Z$. Shrink $d$ for the finitely many exceptional locations.

Suppose $Y$ satisfies (1) with any $b>0$. Then $Y$ also satisfies (2). To see this choose a nonnegative Schwartz function $p$ of integral one whose Fourier transform is compactly supported in the band, with $p$ bounded below on $[-1,1]$. Use a rescaled squared Fourier transform of a smooth bump with nonzero integral. By (1), $p*Y=p*X$, so each $Y([j,j+1])$ is $O_X((1+|j|)^\theta)$ by (2). For either measure the error of replacing the indicator of $[0,t]$ by its convolution with $p$ is bounded in integral by $O((1+t)^\theta)$. The pointwise error is bounded by a constant times $(1+|x|)^{-4}+(1+|x-t|)^{-4}$. Sum over unit intervals. The smoothed counts agree, proving the assertion on both sides of zero.

## 3. The entire functions associated to the point sets

For any counting measure $D$ satisfying (2) use the symmetric product
$$
 F_D(z)=z^{D(\{0\})}
      \lim_{M\to\infty}\prod_{0<|u|\le M,\ u\in D}(1-z/u) .
$$
The factors repeat according to multiplicity. The difference $N_+(t)-N_-(t)=O((1+t)^\theta)$ gives convergence of the symmetric sum of reciprocals by partial summation. The squared reciprocals are summable, so the product converges uniformly on compact sets and its only zeros are the prescribed points. It is real on the real axis.

For $z=x+iy$, $r=2+|z|$, we have
$$
\begin{array}{rl}
 \log|F_D(z)| &=\pi|y|+O_D(r^\theta\log r),\qquad |y|\ge1,\\
 \log|F_D(z)| &\le\pi|y|+O_D(r^\theta\log r),\qquad\text{all }z .
\end{array}                                                        \tag{4}
$$
Here are the estimates. The symmetric integral of $\log|1-z/t|$ against Lebesgue measure is $\pi|y|$. For $y\ne0$ this follows by differentiating in $x$ and $y$ with symmetric cutoffs. The $x$ derivative tends to zero, the $y$ derivative to $\pi\operatorname{sign} y$, and the normalization at $x=0$ follows by scaling or integrating in $y$ from zero. To compare with $D$ omit the possible factor at zero and integrate by parts on the two half-lines. The error in the counting primitive is $O(|t|)$ near zero and $O_D((1+|t|)^\theta)$ elsewhere. The absolute derivative of the log kernel is bounded by $|z|/(|t|\,|t-z|)$. On $|t|\le |z|/2$ and $|t|\ge 2|z|$ the resulting integrals are $O_D(r^\theta)$ for $|y|\ge1$. In the intervening range the integral of $1/|t-z|$ is $O(\log r)$. The omitted power of $z$ adds $O_D(\log r)$. For $|y|<1$ the modulus is bounded above by the modulus at $x+i$, factor by factor. This proves (4).

For the simple set $X$ we need one lower bound, on the complement of the open disks (3). There the first line of (4) holds also when $|y|<1$. Compare with $x+i$. For the $O_X(r^\theta)$ points within two of $x$, each log ratio costs at most $O_X(\log r)$ by (3). More distant points together cost $O_X(r^\theta)$ by summing $C/|x-u|^2$ with the unit-interval bound from (2).

## 4. A common band forces exponentially close products

Write $F=F_X$, $G=F_Y$, $\sigma=X-Y$. For any $0<a<b$, agreement in the band implies the existence of $\lambda\ne0$ such that
$$
 F(iy)/G(iy)=\lambda+O_a(e^{-2\pi a y})\qquad(y\to+\infty).           \tag{5}
$$
To check this, put $D(z)=F'(z)/F(z)-G'(z)/G(z)$. At $iy$ the symmetric sum of $(iy-u)^{-1}$ against $\sigma$ tends to zero by partial summation with (2), with bound $O(y^{\theta-1})$ for $y\ge1$. Its derivative in $z$ is the negative integral of $f_y(u)=(iy-u)^{-2}$. This kernel has Fourier transform supported on one half-line, of modulus $4\pi^2|\xi|e^{-2\pi y|\xi|}$ there, by the elementary Laplace integral.

Choose a real even Schwartz function $p$ with smooth Fourier transform supported in $(-b,b)$, equal to one on $[-a',a']$ where $a<a'<b$. Since $p*\sigma=0$, the integral of $p*f_y$ against $\sigma$ vanishes. Fubini is justified by the quadratic tail of $f_y$ and the linear growth of total counts. The Fourier transform of $f_y-p*f_y$ is Schwartz, with every fixed Schwartz seminorm $O_a(e^{-2\pi a y})$ by the extra margin $a'-a$. Thus $D'(iy)$ has that bound. Integrate from infinity, using $D(iy)\to0$, and then integrate once more for a continuous branch of the log ratio on the ray. Its finite limit exponentiates to a nonzero $\lambda$, proving (5).

Suppose now $b>1/2$. Take $1/2<a<b$. From (4)–(5) the entire function
$$
 H=F-\lambda G
$$
is of exponential type and **decays exponentially on the positive imaginary axis**. More precisely $|H(iy)|\le C e^{-\eta y}$ for some $\eta>0$ and $y\ge0$. It obeys the global upper bound in (4).

If $\lambda$ is real then $H$ decays exponentially also on the negative imaginary axis and must vanish identically. Here and below we use this elementary uniqueness principle. An entire function of exponential type decaying exponentially on both imaginary rays becomes, after rotation, an $L^2$ entire function of exponential type decaying exponentially on the real line. Its Fourier transform has compact support by the Paley–Wiener theorem and also extends holomorphically to a strip by absolute convergence. It is therefore zero. In the real case, equality of the zero sets with multiplicities follows.

## 5. Why the exceptional complex case has probability zero

When $\lambda$ is not real, writing $H^*(z)=\overline{H(\bar z)}$ gives
$$
 F=\frac{\bar\lambda H-\lambda H^*}{\bar\lambda-\lambda}
   =U+V .                                                           \tag{6}
$$
Here both $U$ and $V$ have the upper bound in (4), $U$ is exponentially small on the positive imaginary ray and $V$ on the negative one. Such a decomposition, if it exists, is unique. Subtract two decompositions and use the two-ray uniqueness principle. Uniqueness still holds after multiplication of either decomposition by any polynomial. We will rule out the **existence** of such a splitting for almost every $X$, independently of $Y$.

First, neither component of a splitting can vanish at every point of $X$ unless that component is identically zero. We prove this for $U$. On the upper half-plane the Phragmén–Lindelöf principle in each quadrant yields
$$
 \log |U(x+iy)|\le C_\varepsilon+\varepsilon |x|-\eta' y
 \quad(y\ge0)
$$
for some $0<\eta'<\pi$, all $\varepsilon>0$. Indeed multiply by the exponential whose real log is $-\varepsilon |x|+\eta' y$ in the given quadrant and use the bounds on its two boundary rays, choosing $\eta'$ smaller than the decay exponent. The functions have order at most one, strictly below two. On the lower half-plane (4) gives $\log |U|\le\pi|y|+o(|z|)$ at infinity. For
$$
 U_0(z)=U(z)e^{-i(\pi+\eta')z/2}
$$
the bounds together give
$$
 \log|U_0(z)|\le C'_\varepsilon+
          \tfrac12(\pi-\eta')|\Im z|+\varepsilon |z| .
$$
If nonzero, remove any zero at the origin. The circular mean at radius $R$ is at most $((\pi-\eta')/\pi+\varepsilon)R+O_\varepsilon(1)$. But vanishing at all points of $X$ would require at least $2R+o(R)$ by Jensen's formula and (2), integrating the disk count divided by radius. This is impossible. Reflect the argument for $V$.

Next we use a specific property of the sine law. For a bounded interval, conditional on the configuration outside, the number inside is determined and the locations inside have a joint density. In particular a lone point has a non-atomic conditional distribution. See [Bufetov, Theorems 1.1 and 1.4](https://arxiv.org/pdf/1605.01400), and [Kuijlaars and Miña-Díaz, equation (1.2)](https://arxiv.org/pdf/1703.02349#page=2) for the sine process. Only the non-atomic statement with one point is needed.

Let $E$ be the event that the product admits a splitting of the stated kind. It is measurable up to completion. For detail, use the compact-open topology for entire functions. Bounds by $m\exp(\pi|\Im z|+m(2+|z|)^\theta\log(2+|z|))$ and $m\exp(-y/m)$ on the appropriate ray, for fixed integer $m$, define closed locally bounded families, hence compact by the normal family theorem. Sums of the two compact families are compact. Take the union over $m$ and use measurability of the product from its finite cutoffs.

Fix an interval with rational endpoints. For almost every realization in $E$ with just one point $t$ in that interval, there is another admissible location $s\ne t,0$ such that the configuration with $t$ replaced by $s$ also belongs to $E$. Indeed for almost every such realization the conditional probability of the event given the exterior is positive, and the conditional distribution is non-atomic. We can impose the regularity conditions of Section 2 in this event. Intersect these probability-one statements over all rational intervals. Every point of a simple locally finite configuration can be isolated in one of them.

Write $\widetilde F=\widetilde U+\widetilde V$ for the product after the move. By the product definition there is a nonzero scalar $c$ with
$$
 (z-t)\widetilde F(z)=c(z-s)F(z).
$$
The two splittings of this entire function must agree component by component by uniqueness. Evaluate the identity for the upper components at $t$ to get $U(t)=0$. The same holds for $V$. This works at **every** point of almost every $X$ in $E$. The first part of this section then forces $U=V=0$, whereas $F$ is nonzero. Hence $E$ has probability zero. This excludes the complex case of (6), proving uniqueness for all $b>1/2$ on one event.

The conditional-density input cannot just be omitted. For example all translates of the integer lattice agree in every open band $(-b,b)$ with $b\le1$ by Poisson summation, yet moving a single point while keeping the rest fixed is not allowed by the random-translate law.

## 6. Invisible changes below the boundary

Now let $0<b<1/2$. There is room for a nonzero entire function $Q$, real on the real line, satisfying
$$
 |Q(z)|\le C\exp\big(\alpha|\Im z|-c|z|^\beta\big),
 \qquad 0<\alpha<\pi-2\pi b,\quad \theta<\beta<1.                    \tag{7}
$$
For example, set $a_j=d_0 j^{-1/\beta}$ with $\sum a_j=\alpha$ and use
$$
 Q(z)=\prod_{j=1}^\infty \frac{\sin(a_j z)}{a_j z}.
$$
This converges locally uniformly, with $Q(0)=1$. Each factor is bounded by $e^{a_j|\Im z|}\min(1,1/(a_j|z|))$. For the first $\lfloor (d_0|z|/2)^\beta\rfloor$ factors the minimum is at most $1/2$, giving (7).

Outside the disks (3), Section 3 gives
$$
 |Q(z)/F(z)|\le C_X
  \exp\big(-(\pi-\alpha)|\Im z|-c'|z|^\beta\big) .                   \tag{8}
$$
For every sufficiently small real $\varepsilon\ne0$, Rouché's theorem on each disk shows that $F+\varepsilon Q$ has one simple zero there. It has none outside. By complex conjugation each zero is real. Write $Y_\varepsilon$ for this point set. Using smaller radii $(1+|u|)^{-M}$ for any fixed $M>3$ preserves the lower bound with a constant depending on $M$ at large $|u|$. Thus at infinity the displacements decrease faster than any fixed inverse power. The sets are distinct as $\varepsilon$ varies. Otherwise $Q$ would vanish on all of $X$, impossible by Jensen's formula and (7).

For clarity we verify exact equality of the measured data. For a test $f$ from (1) integrate
$$
 f(z)\left(\frac{(F+\varepsilon Q)'(z)}{F(z)+\varepsilon Q(z)}
          -\frac{F'(z)}{F(z)}\right)
$$
around growing rectangles. The term in parentheses is the derivative of $\log(1+\varepsilon Q/F)$ off the disks. Choose the sides at real parts in $[n,n+1]$ and $[-n-1,-n]$ outside the projections of the disks with radii doubled. This is possible for large $n$ by (2)–(3), since the total excluded length there is $O_X(n^{\theta-3})$. The horizontal edges have imaginary parts $\pm n$. On the vertical sides a Cauchy estimate on circles of radius $c_X(1+n)^{-3}$ preserves (8) with a polynomial factor, and on horizontal edges use circles of fixed small radius. Fourier inversion gives $|f(z)|\le C_f e^{2\pi b|\Im z|}$. Since $\pi-\alpha>2\pi b$, the contour integrals tend to zero. By residues and absolute convergence on the real point sets this proves
$$
 \int f\,dY_\varepsilon=\int f\,dX .
$$
This completes both directions of the reconstruction claim. It gives no error tolerance for a finite record.

## 7. How this enters the arithmetic problem

The width is measured **after the mean spacing is rescaled to one**. For zeros near height $R$ the rescaling is by $\log R/(2\pi)$. In the explicit formula the corresponding arithmetic frequencies are $\log n/\log R$. Therefore a band ending just above half uses numbers through a little beyond $\sqrt R$. The [next note](all-local-spacings-from-short-prime-sums.md) explains which joint statistics of those numbers would suffice to characterize the entire local spacing law. Merely listing primes up to that point supplies no proof of the necessary statistics.
