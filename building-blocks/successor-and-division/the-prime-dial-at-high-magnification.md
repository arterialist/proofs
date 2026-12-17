# The prime dial at high magnification

**17 December 2026 · Conditional transfer, proposed proof for review.** Use [RH, checked externally](https://math.mit.edu/~drew/shortgrh/), and also the following separate hypothesis.

**LI.** The positive ordinates $\gamma_j$ of the nontrivial zeta zeros, listed with multiplicity, are linearly independent over the rationals. In particular this assumes simplicity. We have no proof of LI. For the role of this assumption in Gaussian limits for counts in several short intervals see [Sun-Kai Leung](https://arxiv.org/abs/2401.04000). Here we study a continuous integrated profile and a nonlinear measurement of it. The results below are not consequences of RH alone.

For visibility alone, [independent groups](when-almost-every-prime-is-invisible.md) or [a small weighted count of four-term relations](what-four-frequencies-can-tell-us.md) suffice. Neither condition has been verified. The Brownian approximation in this note still uses LI.

## 1. Two different questions about seeing a prime

The [distance signal](where-the-rotations-change-direction.md) has a corner at the logarithm of every prime power. A quadratic penalty selects some of them. Under LI we obtain two seemingly opposite conclusions for the raw dial.

* Sample a prime with weight proportional to $\log p/p$. The probability it can **ever** be selected tends to zero.
* Sample the knob position uniformly on a very long interval. The probability that it selects **a prime** tends to one.

The dial spends most of its time on a thin selection from the available list. What decides the selection is the shape of the curve near the corner and the penalty imposed by the observation. This matters for the original idea of a projection. The projection can encode all the prime directions even when a later summary of that projection shows very few of them.

There is also a bridge to a wave equation. On smaller logarithmic windows, with an appropriately scaled penalty and a random starting point, we obtain the same limiting rule for which positions are visible as for a one-dimensional flow with Brownian initial velocity. The [corresponding squarefree model](division-and-the-formation-of-shocks.md) has a different roughness parameter and does not need LI.

## 2. A complete list of phases from a long observation

Set
$$
 F(t)=2\sum_{j\ge1}\frac{1-\cos(\gamma_j t)}{\gamma_j^2}.
$$
Sample $s$ uniformly in $[0,T]$. Under LI, as $T\to\infty$ the translated path $F(s+\cdot)$ converges in distribution to
$$
 F_\Theta(u)=2\sum_{j\ge1}\frac{1-\cos(\Theta_j+\gamma_j u)}{\gamma_j^2},
$$
where the $\Theta_j$ are independent uniform angles. Indeed every nonconstant trigonometric monomial in any finite list of phases averages to zero by LI and integration of one exponential. Use uniform density of trigonometric polynomials on the finite torus, then the absolutely uniform tail estimate $4\sum_{j>m}\gamma_j^{-2}$. The map from the product of the circles to the translated function is continuous even in the uniform norm on the real line. Sampling $s=k\log p$ with weight $\log p/p$ for any fixed positive integer $k$ gives the same conclusion by [weighted partial summation](the-raw-readout.md#3-from-a-time-average-to-a-count-of-primes).

The random phase limit has a continuous derivative
$$
 V(u)=2\sum_{j\ge1}\frac{\sin(\Theta_j+\gamma_j u)}{\gamma_j}.
$$
Here the series initially defines a mean-square limit at each point. Its increments have exactly the variance
$$
 \mathbb E[(V(u+v)-V(u))^2]
 =4\sum_{j\ge1}\frac{1-\cos(\gamma_j v)}{\gamma_j^2}=2F(v).
 \tag{1}
$$
The factor 2 in this last equality is important. Each increment is a sum of independent centered sine waves with deterministic amplitudes. Its fourth moment is at most three times the square of its variance by direct expansion. These estimates also yield all fixed higher absolute moment bounds by the exponential moment bound for centered bounded independent summands, since each squared amplitude is twice its variance.

For $0<v<\log2$, the arithmetic sum of hinges is empty. Thus $F(v)$ is exactly the background $B(v)$ of [Suzuki's formula](https://arxiv.org/pdf/2206.03682#page=1). At small $v$,
$$
 2F(v)=v\left(\log(1/v)+1-\gamma_{\rm E}-\log(2\pi)\right)
                 +\tfrac74v^2+O(v^3). \tag{2}
$$
For detail, the series part of $B'(v)$ is
$\tfrac12\sum_{j\ge0} z^{j+1/4}/(j+1/4)$ for $z=e^{-2v}$. Subtract $\tfrac12\sum_{j\ge0}z^{j+1}/(j+1)$. The difference tends to $(-\gamma_{\rm E}-\Gamma'(1/4)/\Gamma(1/4))/2$ by the digamma series. For example the different leading powers contribute $O((1-z)|\log(1-z)|)$, while the difference of reciprocal factors is absolutely summable. This identifies the constant of integration. Now $B''(v)=-1/(2v)+7/4+O(v)$ by expansion of $e^{v/2}-e^{-v/2}/(e^{2v}-1)$. Integrating gives (2).

The fourth moment estimate and (2) give a continuous version of $V$ by the continuity criterion. Integrating the mean-square series on compact intervals recovers $F_\Theta(u)-F_\Theta(0)$, first at each fixed $u$ and then simultaneously by continuity. This proves the derivative assertion. It does not differentiate the original deterministic series at an arithmetic corner. A typical random phase vector can have more regularity than the particular orbit used to approximate its distribution.

## 3. A local Brownian limit

Write $\ell_h=\log(1/h)$ and take $0<h<e^{-1}$. Then on compact intervals,
$$
 Z_h(u)=\frac{V(hu)-V(0)}{\sqrt{h\ell_h}}
     \Longrightarrow B_{1/2}(u)\qquad(h\downarrow0), \tag{3}
$$
where $B_{1/2}$ is two-sided standard Brownian motion. To see this, (1)–(2) give $\mathbb E|Z_h(u)-Z_h(v)|^2\to |u-v|$. Polarization identifies every limiting covariance. A single summand of any fixed finite linear combination is bounded by $C h/\sqrt{h\ell_h}$ by the Lipschitz bound of sine, uniformly in the frequency. Thus the independent-array central limit theorem applies. One may truncate each row at a deterministic index making the omitted variance at the finitely many locations less than $h$ and use the finite-array version. For tightness use the fourth moment bound,
$$
 \mathbb E|Z_h(u)-Z_h(v)|^4
 \ll |u-v|^2(1+|\log |u-v||)^2\ll |u-v|^{3/2}
$$
for $0<|u-v|\le1$ and small $h$, uniformly in $u$. This proves (3).

We can center the original observation without taking its derivative. For a translated distance $A(u)$ put
$$
 D_h A=\frac{A(h^2)-A(0)}{h^2},\qquad
 J_h(A,u)=\frac{A(hu)-A(0)-hu D_h A}{h^{3/2}\sqrt{\ell_h}} .
$$
With $A=F_\Theta$ the centering error relative to $V(0)$ divided by $\sqrt{h\ell_h}$ is $O(\sqrt h)$ in root mean square, by averaging (1) on $[0,h^2]$. Thus $J_h(F_\Theta,\cdot)$ converges on compact intervals to $I_{1/2}(u)=\int_0^u B_{1/2}(v)\,dv$. For each fixed $h$ the map $A\mapsto J_h(A,\cdot)$ is continuous on compact sets containing the arguments used. Applying §2 first gives this same integrated law for the original translations in the order
$$
 T\to\infty\quad\text{first},\qquad h\downarrow0\quad\text{second}. \tag{4}
$$
There is no quantitative equivalence here for arbitrary simultaneous choices $h=h(T)$.

## 4. Applying the ruler

For each $h$ let $\mathcal S_h$ consist of positions on the logarithmic axis $x\ge\log 2$ maximizing
$$
 F(x)-\tfrac12\beta_h x^2+tx\quad\text{for at least one }t\in\mathbb R,
 \qquad \beta_h=\sqrt{\ell_h/h}.
$$
On the far part of the axis these positions are necessarily logarithms of prime powers. Indeed between successive powers the curvature $B''(x)-\beta_h$ is strictly positive once $x$ is large for fixed $h$. Any bounded initial region has vanishing sampling weight as $T\to\infty$. No assertion about the corners alone is needed in that region.

With $A(u)=F(s+u)$, the change $x=s+hu$ takes the profile, up to an affine function and a positive vertical scale, to
$$
 J_h(A,u)-u^2/2.
$$
An affine function only changes the tilt labels. Thus the set of all winners in these coordinates is exactly $(\mathcal S_h-s)/h$, with the appropriate lower endpoint of the domain. At fixed $h$ this endpoint tends to $-\infty$ in probability. Allowing a time parameter $\tau>0$ amounts to using $\beta_h/\tau$ and $-u^2/(2\tau)$.

### Localization of winners

We supply the tail argument for the unbounded maximization. Under the phase law and for $|v|\ge1$,
$$
 \mathbb E|Z_h(v)|^2\ll |v|
$$
uniformly in small $h$. For $h|v|$ small use (2) and $\log(1/(h|v|))\le\ell_h$. Otherwise use $F\le0.094$ and $1/h\ll |v|$. For $|v|\le1$ the variance is bounded. Integration, including the centering correction of §3, gives
$$
 \mathbb E\sup_{|u|\le2R}|J_h(F_\Theta,u)|\ll R^{3/2},\qquad R\ge1 .
$$
For a bounded tilt range, a winning location with $R\le|u|\le2R$ for large $R$ would require this supremum to exceed a constant times $R^2$. Markov and dyadic summation give a tail of order $R^{-1/2}$. At fixed $h$ all the translated functions are uniformly bounded before centering. After centering and rescaling they are bounded by $C_h(1+|u|)$, so only finitely many shells need be considered to rule out a winner at bounded tilt. Apply §2 to the finite union of closed shell tests and then the phase-law tail bound. This transfers the estimate in the order (4). The limiting integrated Brownian problem has the same tail bound.

### Contact statistics

Use the [compact transfer argument](division-and-the-formation-of-shocks.md#5-transferring-an-entire-set-of-contacts). Compact height convergence, localization, almost sure uniqueness at each rational tilt and absence of triple ties in the **limiting Brownian** problem suffice. For clarity about the two limits, given any sequence $h_j\downarrow0$ one may take $T_j$ sufficiently large at each fixed $h_j$ to approximate the phase-law compact height distribution in a metric for weak convergence to within $1/j$ on $[-j,j]$. One may also impose the finitely many tail upper bounds for integer tilt and radius choices up to $j$ within $1/j$, and send the left endpoint beyond $-j$ with probability at least $1-1/j$. If a claimed iterated bound failed, choose those $T_j$ on a failing subsequence. Ordinary convergence and localization then give a contradiction. This uses no assertion of uniqueness in every intermediate phase model.

In particular for every fixed $r>0$,
$$
 \lim_{h\downarrow0}\limsup_{T\to\infty}
 \left|\frac1T\operatorname{Leb}\left\{s\in[0,T]:
       \operatorname{dist}(s,\mathcal S_h)\le rh/2\right\}
                 -P_{1/2}(r/2)\right|=0 . \tag{5}
$$
Here $P_{1/2}$ is the Brownian contact probability of [the size law](a-size-law-for-merged-waves.md). At any finite list of fixed local tilts of the centered profile the same argument gives joint weak convergence of the rightmost winning locations in the stated order. The selected location determines the flow velocity in the Hopf–Lax sense explained in [the arithmetic model](division-and-the-formation-of-shocks.md#7-what-this-tells-us-about-waves).

Take the gaps between consecutive contacts **after** the bounded initial part, in units of $h$, with left endpoints through $T$, and define $B_{T,h}(r)$ and $N_{T,h}(r)$ using the sums of [the division comparison](division-and-the-formation-of-shocks.md#6-a-deterministic-ratio-prediction), normalized by $h/T$. For fixed $h$ endpoints cost $o(1)$ in the covered fraction as $T\to\infty$. Thus (5) gives convergence of $B_{T,h}(r)$ to $P_{1/2}(r/2)/r$ in the same iterated-limsup sense. The secant squeeze and absence of an atom of gaps of fixed length in that comparison yield $N_{T,h}(r)\to\rho_{1/2}((r,\infty))$ in this sense too.

For the Brownian law the exact intensity [from Valageas](https://arxiv.org/pdf/0810.4332#page=30) gives
$$
 n(r)=\sqrt{\frac2{\pi r}}e^{-r/2}-\operatorname{erfc}\sqrt{r/2},
 \qquad b(r)=n(r)+\frac{\operatorname{erf}\sqrt{r/2}}r
$$
as the limiting gap and box statistics. This gives ratios $N(r)/B(r)\to1/2$ and $B(r/16)/B(r)\to4$ when $r$ is then sent down to zero. The exact formulas also show the difference at fixed resolution.

## 5. How can most primes be hidden if the dial usually shows a prime?

This time keep the curvature **fixed**, as in the raw readout with $\beta=1$. More generally use a fixed $\beta>0$ and arbitrary tilt. A necessary condition for the position $s$ to win is
$$
 F(s+v)+F(s-v)-2F(s)\le\beta v^2
$$
for all sufficiently small $v$ with comparison positions in the allowed domain. For $s\ge\log2+1$ we can use every $0\le v\le h<1$.

Sample $s=k\log p$ with weights $\log p/p$, for any fixed $k\ge1$. The bounded initial range costs vanishing weight. For every fixed $h$ the test over $[0,h]$ is closed in the uniform topology. Section 2 therefore bounds the upper limiting weighted fraction of winners by the probability of passing that test under the phase law. Rescale $v=hu$ and divide by $h^{3/2}\sqrt{\ell_h}$. The left side becomes $J_h(F_\Theta,u)+J_h(F_\Theta,-u)$ since the centering cancels. The right side tends uniformly to zero. By §3 and the closed-set upper bound, sending $h$ down to zero leaves at most
$$
 \Pr\left\{\int_0^u (B_{1/2}(v)-B_{1/2}(-v))\,dv\le0
                        \quad(0\le u\le1)\right\}=0 .
$$
Indeed the integrand is $\sqrt2$ times ordinary Brownian motion on the positive side. By scaling the probability is the same on every shorter interval starting at 0. The event of holding on some such interval depends only on the Brownian germ at zero, so has probability zero or one. For a direct proof it is independent of increments outside every neighborhood of zero and hence of the whole path by continuity. At any fixed positive endpoint the integral has a symmetric nondegenerate normal distribution, giving an upper bound $1/2$ on the common probability. Thus it must be zero.

We have proved under LI, for visibility at this fixed curvature,
$$
 \lim_{X\to\infty}\frac1{\log X}
  \sum_{\substack{p\le X\\ k\log p\ {\rm visible}}}\frac{\log p}{p}=0 .
 \tag{6}
$$
This is a statement about logarithmic sampling. It is not a natural-density estimate up to every cutoff.

Return to $\beta=1$. The raw dial has only prime-power readings. The total length of knob settings selecting a particular $p^k>2$ is at most $\log p/p^{k/2}$ by the one-sided slope test. Powers of order three and up have bounded total length. By (6) with $k=2$ and bounded displacement from the knob, the squares have length $o(Y)$ on $\log2\le y\le Y$. It follows that the fraction of knob positions returning primes tends to one. A vanishing weighted fraction of primes is responsible for almost all the readings.

## 6. A correction at finite resolution

Replacing the slope process in (3) by Brownian motion discards an explicit finite-scale effect. In the independent-phase model its variance function at displacement $u$ is **exactly**
$$
 v_h(u)=\frac{2F(h|u|)}{h\ell_h}
 =|u|\left(1+\frac{\log(1/|u|)+1-\gamma_{\rm E}-\log(2\pi)}{\ell_h}\right)
       +O\!\left(\frac{h u^2}{\ell_h}\right)
$$
on any fixed compact interval for small $h$. At $u=0$ use the continuous value zero. Shrinking the displacement by a factor of 16 introduces $\log 16$ in this correction. Keeping the exact variance while approximating the phases by a Gaussian law is a more precise test than replacing both at once. The explicit background suffices whenever $h|u|<\log2$.

There is a useful error bound for any single linear combination under the independent-phase law. For
$$
 X=\sum_i c_i Z_h(u_i),\qquad A=\sum_i|c_i u_i|,\qquad
 \sigma^2=\operatorname{Var}(X),
$$
one has for every real $t$,
$$
 \left|\mathbb E e^{itX}-e^{-t^2\sigma^2/2}\right|
 \le \frac38\, t^4 A^2\frac{h}{\ell_h}\,\sigma^2 . \tag{7}
$$
Each frequency contributes a centered sinusoid with amplitude at most $2A\sqrt{h/\ell_h}$, so its variance $s_j^2$ is at most $2A^2 h/\ell_h$. Its fourth moment is $3s_j^4/2$, compared to $3s_j^4$ for a matched Gaussian. Taylor expansion through degree three and symmetry bound the difference of the two characteristic functions by $3t^4s_j^4/16$. Telescope the products, sum the variances and pass through the mean-square limit. For instance at $h=2^{-10}$ with $X=Z_h(1)$ and $t=1$ the right side is below $0.00005$. This bound on a Fourier average is not an error bar on any one realization or a box count.

### A uniform comparison for a sweep

A similar comparison works for entire paths when the horizontal range is bounded. Let $G_h$ be centered Gaussian with the covariance of $Z_h$, anchored at zero. It exists by replacing sine and cosine coefficients by independent centered Gaussians of matching variance. For any fixed $R>0$ there is a coupling on $[-R,R]$ such that
$$
 \mathbb E\|Z_h-G_h\|_\infty\ll_R h^{1/16}\sqrt{\log(1/h)} . \tag{8}
$$
This deliberately loose rate uses no unproved approximation of the variance by a Brownian one.

Here are the details. Sample the two processes at $d\asymp_R h^{-1/8}$ equally spaced points. For any test with Lipschitz constant one in the sup norm, convolve it with a centered normal of covariance $\delta^2{\rm Id}$, $\delta=h^{1/16}$. The error in each expected test is $O(\delta\sqrt{\log(2d)})$ by the expected maximum of $d$ absolute normals. The smoothed third derivative in any Euclidean unit direction has magnitude $O(\delta^{-2})$. Condition on the perpendicular normal coordinates, differentiate the one-dimensional convolution twice after taking one bounded weak derivative of the Lipschitz test. This bound is dimension-free.

Replace the independent frequency vectors one at a time by their Gaussian matches, expanding the smoothed test through degree two about the remaining sum. Each original vector has Euclidean norm $O_R(\sqrt{dh/\ell_h})$. The sum of their expected squared Euclidean norms is $O_R(d)$. Each matched Gaussian has third absolute norm moment at most a constant times its second moment to the power $3/2$, by the Gaussian fourth moment and Cauchy–Schwarz. The total replacement cost is therefore
$$
 O_R(\delta^{-2}d^{3/2}\sqrt{h/\ell_h}).
$$
The argument first applies to finite sums and then passes to the limit in first moment. By the dual description of the first Wasserstein distance this bounds the coupling cost for the discrete grids, after adding the smoothing errors.

For the interpolation error, increments at mesh size $s\le1$ have sub-Gaussian tails with scale $C\sqrt{s(1+\log(1/s)/\ell_h)}$ by (1)–(2) and the bounded-summand exponential moment bound. This holds for the matched Gaussian too. At dyadic refinement level $j$ after the first grid there are $O_R(2^jd)$ increments of length $O_R(2^{-j}/d)$. Their expected absolute maximum costs at most the corresponding scale times $O_R(\sqrt{\log(2d)+j})$. Sum over levels. Since $\log d=O(\ell_h)$ the result is $O_R(d^{-1/2}\sqrt{\log(2d)})$. Using piecewise linear interpolation and the triangle inequality for the transportation distance proves (8), since continuous paths on a compact interval form a separable complete metric space.

Finally integrate each coupled process from zero, subtract the same quadratic, and restrict positions to $[-R,R]$. The range of the score difference is at most $2R\|Z_h-G_h\|_\infty$. By [the sweep stability bound](how-far-apart-can-two-near-winners-be.md#6-comparing-two-instruments), the expected integral of squared discrepancies in their rightmost winning positions over **any** interval of tilts is at most $4R^2$ times the bound in (8). A secant instead of tangent centering adds an $O_R(\sqrt h)$ error by §3. No such bound on the exact number of tiny jumps follows just from this comparison.

The [test on a separate prime range](measuring-the-next-prime-range.md) compares the two approximations with the arithmetic signal. The observation at a specific finite height is still outside the order of limits of this argument.
