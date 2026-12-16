# How fast persistence settles

**17 December 2026 · Proposed probability theorem and proof for scrutiny.** The question here comes from the [rough wave in the contact problem](how-often-a-wave-can-touch-the-ruler.md). The argument is separate from the arithmetic. It uses Gaussian conditioning and the decay of correlations in logarithmic time. No independent review, formal verification or priority claim is implied.

## 1. The prediction

Watch a fluctuating signal starting at zero. Call it a success if it stays below 1 until time $T$. How does the success probability change if we have to wait twice as long?

For standard fractional Brownian motion with roughness parameter $0<H<1$, the familiar exponent is $1-H$. A logarithmic exponent alone permits extra factors such as powers of $\log T$ and does not ensure that a doubling ratio settles down. In the models below we obtain a positive limiting coefficient with a power bound on the relative remainder. The predicted doubling ratio for the first two is $2^{-(1-H)}$.

Use two-sided fractional Brownian motion $B$ with the covariance in [the companion note](how-often-a-wave-can-touch-the-ruler.md#2-statements) and $I(x)=\int_0^x B(u)\,du$. Our proposed conclusions are
$$
 \begin{aligned}
 \Pr\{\max_{0\le x\le T} B(x)\le1\}
   &=C_1 T^{-(1-H)}(1+O(T^{-\eta})),\\
 \Pr\{\max_{|x|\le T} I(x)\le1\}
   &=C_2 T^{-(1-H)}(1+O(T^{-\eta})),\\
 \Pr\{\max_{0\le x\le T} I(x)\le1\}
   &=C_3 T^{-\theta_I(H)}(1+O(T^{-\eta})).
 \end{aligned} \tag{1}
$$
All displayed constants, including $\eta$ and $\theta_I(H)$, are strictly positive and finite. They may depend on $H$. There is no uniform estimate near 0 or 1. This does **not** evaluate the exponent in the last line or settle its proposed value $H(1-H)$.

The first exponent was established by Molchan. See [Mönch, introduction and Theorem B](https://arxiv.org/pdf/2607.21374#page=2) for the history and a 2026 preprint giving a limiting constant and its representation for $0<H<1/2$. For the second see [Molchan's two-sided argument](https://arxiv.org/pdf/1611.02521#page=4). For the distinct third question see [Aurzada and Kilian](https://arxiv.org/abs/2007.01254). Our use of the first two exponents can instead be based entirely on [the constant-factor estimates in the companion note](how-often-a-wave-can-touch-the-ruler.md#2-statements).

The main step here is a bound on dependence between two separated stretches of a Gaussian path **after imposing an upper limit on every intermediate observation**. Ordinary decorrelation of the unconditioned path would not suffice for a rare event. We give the proof for a class of stationary processes. The time variable $s$ in the next sections is logarithmic.

## 2. A stationary estimate

Let $Y(s)$ be a real, centered, stationary Gaussian process with continuous paths in a fixed finite number of components. Assume its spectral matrix in a fixed real orthonormal basis is diagonal, with entries $f_j(\omega)$. In the original basis the covariance is the inverse Fourier transform of this matrix, using $e^{i\omega s}d\omega/(2\pi)$. Assume the following.

* All $f_j$ are positive on the real line. For some $b>1$ they are bounded above and below there by positive multiples of $(1+|\omega|)^{-b}$.
* They are holomorphic in a strip $|\Im\omega|<a_0$, with the same polynomial upper bound in a narrower closed strip of positive width, using $|\Re\omega|$ there.

In particular, uniformly for small real $\alpha$,
$$
 |f_j(\omega+i\alpha)-f_j(\omega)|\le C|\alpha| f_j(\omega)
 \quad(\omega\in\mathbb R). \tag{2}
$$
Use Cauchy's derivative estimate on discs of fixed small radius and the lower bound. The barriers and inequalities on the process will always be componentwise in the **original** coordinates.

Define
$$
 q(t)=\Pr\{Y(s)\le0,\ 0\le s\le t\},\qquad
 p(t)=\Pr\{Y(s)\le e^{-\kappa s},\ -\infty<s\le t\}
$$
for any fixed $\kappa>0$, with the same upper limit on every component. We claim there are positive constants $c_q,c_p,\theta,\delta$ such that
$$
 q(t)=c_q e^{-\theta t}(1+O(e^{-\delta t})),\qquad
 p(t)=c_p e^{-\theta t}(1+O(e^{-\delta t})).
 \tag{3}
$$

### The size of the probabilities

First,
$$
 e^{-C(t+1)}\le q(t)\le C'e^{-c t}. \tag{4}
$$
For the lower bound the centered Gaussian path has positive probability of remaining in a unit sup-norm ball on one unit of time, by the small-ball argument in the companion note. The [Gaussian correlation inequality of Royen](https://arxiv.org/abs/1512.08776) for symmetric convex events gives a lower bound $e^{-C(t+1)}$ on the corresponding whole-interval probability. Use finite grids and then continuous paths.

Translating downwards by 1 on the interval costs a squared Gaussian shift norm $O(t+1)$. Indeed take a smooth scalar plateau equal to 1 on the interval, zero beyond a unit enlargement, with uniformly bounded derivatives of each fixed order. The spectral lower bound gives a squared cost at most a constant times its squared Fourier norm weighted by $(1+|\omega|)^b$, hence $O(t+1)$ by Plancherel applied to enough integer derivatives. To see the cost formula directly, in the Gaussian spectral representation divide each desired Fourier component by $\sqrt{f_j}$, using the fixed basis change. The resulting vector is square integrable and its inner products with the evaluation vectors give the prescribed shift. This also works on any finite sample by restriction. For the symmetric event, the exponential of the centered linear term in the Gaussian density ratio has conditional mean at least one by symmetry. The deterministic cost therefore yields the first bound in (4).

For the upper bound keep only one standardized component and sample at sufficiently large fixed spacings. Contour shift gives exponential covariance decay. The off-diagonal absolute row sums can thus be made less than $1/4$. All eigenvalues of the sampled covariance are in $[3/4,5/4]$. Bounding the density by a multiple of the isotropic Gaussian density with variance $5/4$ gives orthant probability at most $(\sqrt{5/3}/2)^n$ for $n$ sample times. This proves (4).

### A small change in the upper limit

For any componentwise nonnegative upper limits on an interval of length $t$, possibly imposed on just a subset, let $P$ be the resulting probability. Raising some or all limits by at most $\epsilon\in(0,1/2)$ gives probability $P'$ with
$$
 1\le P'/P\le\exp(C\epsilon(t+1)). \tag{5}
$$
A uniform translation increasing every limit by $\epsilon$ dominates the change, with squared shift norm $O(\epsilon^2(t+1))$. For a shift of norm $v$, Hölder applied to the Gaussian density factor with exponent $m>1$ bounds the new probability by $P^{1-1/m}\exp((m-1)v^2/2)$. Choose $m=1/\epsilon$ and use $P\ge q(t)$ and (4). All constants are independent of the resolution of observation.

## 3. Exponential weights on arbitrary finite samples

Let $C$ temporarily denote the covariance matrix of any finite list of distinct time and component pairs $(t_i,j_i)$. It is positive definite. Indeed a vector of zero variance would give an exponential sum vanishing in every component at every real frequency by positivity, forcing all coefficients to vanish. For $\alpha>0$ sufficiently small put $E=\operatorname{diag}(e^{\alpha t_i})$. We have the estimates
$$
 \begin{aligned}
 \|C^{-1/2}(ECE^{-1}-C)C^{-1/2}\|_{\rm op}&\le C_0\alpha,\\
 \Re\big[v^* E C^{-1}E^{-1}v\big]&\ge \tfrac12 v^* C^{-1}v .
 \end{aligned} \tag{6}
$$
Uniformity as the grid grows or becomes ill-conditioned is essential.

Indeed $ECE^{-1}$ has the same integral representation as $C$ with the spectral matrix evaluated at $\omega+i\alpha$. Shift the contour in each individual covariance entry. The polynomial bound with exponent greater than one justifies the shift. For test vectors $v,w$, use their vector-valued exponential sums in the bilinear form, resolve in the fixed orthonormal basis, and apply (2) and Cauchy–Schwarz. This bounds the difference by $C_0\alpha(v^*Cv)^{1/2}(w^*Cw)^{1/2}$. Invert the matrix $C^{-1/2}ECE^{-1}C^{-1/2}$, which is within $1/4$ of the identity for small enough $\alpha$. Its inverse is $C^{1/2}EC^{-1}E^{-1}C^{1/2}$. The inverse differs from the identity by at most $1/3$ in operator norm. This proves the second assertion, allowing a little slack.

## 4. Dependence across an interval with constraints

Suppose that componentwise upper limits have been imposed at some of the sampled coordinates. Write $\mu$ for the resulting conditional law. If $f$ uses only coordinates at or after $b_0$ and $g$ only coordinates at or before $a_0<b_0$, then
$$
 \left|\operatorname{Cov}_\mu(f,g)\right|
 \le K e^{-\alpha(b_0-a_0)}
         \operatorname{Lip}_\infty(f)\operatorname{Lip}_\infty(g). \tag{7}
$$
Here the Lipschitz constants use the supremum norm of the coordinates, and the functions can be taken bounded. The estimate holds regardless of how many other samples are constrained.

We give details of the weighted covariance argument. It is a form of the Helffer–Sjöstrand representation with exponential conjugation. For related methods see [Bauerschmidt and Bodineau, Appendix on the representation](https://d-nb.info/1202686133/34#page=34) and [an application of the Combes–Thomas argument](https://arxiv.org/pdf/2611.17174#page=58). The relative matrix estimate (6) is what permits dense time grids here.

First replace the constraints by smooth convex penalties on the individual coordinates. Thus $d\mu$ is proportional to $e^{-V(x)}dx$, where
$$
 V(x)=\tfrac12 x^T C^{-1}x+\sum_i V_i(x_i),\qquad
 V''=C^{-1}+D(x),\quad D(x)\ \text{diagonal and nonnegative}.
$$
Take the penalties nonnegative with bounded derivatives of orders two and higher at each fixed approximation. Take smooth bounded tests with bounded derivatives. Write $\mathcal L=-\Delta+\nabla V\cdot\nabla$ for the nonnegative weighted Laplacian on $L^2(\mu)$ and $P_s$ for the semigroup with generator $-\mathcal L$. For finite $T$ put
$$
 u_T=\int_0^T P_s(g-\mu g)\,ds,\quad w_T=\nabla u_T.
$$
Differentiating $\mathcal L u_T=g-P_Tg$ gives
$$
 (\mathcal L+C^{-1}+D)w_T=\nabla g-\nabla P_Tg, \tag{8}
$$
where $\mathcal L$ acts componentwise. These identities also follow directly from the diffusion with drift $-\nabla V$ and noise coefficient $\sqrt2$. The drift is globally Lipschitz and its derivative is bounded above as a quadratic form by $-\lambda\,{\rm Id}$ with $\lambda=\lambda_{\min}(C^{-1})>0$. Differentiating the flow in its initial position gives a Jacobian of norm at most $e^{-\lambda s}$, so $\nabla P_Tg$ tends uniformly to zero at each fixed grid. Coupling to a stationary start with the same noise gives $P_Tg\to\mu g$ in $L^2(\mu)$. Smooth bounded higher drift derivatives give the finite-time differentiations above by the ordinary variational equations. Gaussian tails justify integration by parts, or one can first insert spatial cutoffs and let their radii increase.

Multiply (8) by $E$ and take the $L^2(\mu)$ inner product with $Ew_T$. The scalar operator and $D$ commute with $E$ and contribute nonnegative forms. By (6),
$$
 \tfrac12\|C^{-1/2}Ew_T\|_2^2
 \le\|C^{-1/2}Ew_T\|_2\,\|C^{1/2}E(\nabla g-\nabla P_Tg)\|_2 .
$$
On the other hand
$\int f(g-P_Tg)\,d\mu=\int\nabla f\cdot w_T\,d\mu$
by integration by parts. Let $T$ tend to infinity **before** changing the grid. Cauchy–Schwarz bounds the covariance by
$$
 2\|C^{1/2}E^{-1}\nabla f\|_2\ \|C^{1/2}E\nabla g\|_2 .
$$
Every covariance entry is bounded by the largest component variance, and the sum of the absolute partial derivatives of a smooth test is at most its sup-norm Lipschitz constant. Using the two separated supports proves (7).

Smooth the tests within their own coordinates to remove differentiability requirements. To impose a hard upper limit at $b$, take a fixed smooth convex function zero on $(-\infty,b]$, strictly positive above $b$, with nonnegative smooth second derivative supported in $[b,b+1]$ and positive on its interior. Multiply by a constant tending to infinity. Dominated convergence gives the conditional law. These limits preserve (7) since its bound is independent of the penalties. For continuous-path limits on compact time intervals, impose the constraints on increasing finite grids dense in each interval. Supremum tests with continuous barriers converge as well. Include any interval endpoints explicitly, merging duplicate samples. For a positive-probability conditioning event, dominated convergence again preserves the estimate.

### Bound for the actual events

Let $L,M,R$ be the events of satisfying continuous componentwise nonnegative upper limits on three consecutive intervals, with middle length $s\ge1$ and total length at most $4s$. Then
$$
 \big|\Pr(L\cap R\mid M)-\Pr(L\mid M)\Pr(R\mid M)\big|
 \le K'e^{-c s}. \tag{9}
$$
Approximate each outside indicator from above by a function that is 1 when the maximum excess over its limits is nonpositive and decreases linearly to 0 at excess $\epsilon$. Both Lipschitz constants are at most $1/\epsilon$. Conditional on $M$, each mean approximation error is at most $\exp(C\epsilon(4s+1))-1$ by (5) applied to the joint event with $M$. Division by $\Pr(M)$ is harmless here because the unrelaxed joint probability is at most $\Pr(M)$. The same bound controls either factor in the product of tests. Now take $\epsilon=e^{-\alpha s/3}$ for large $s$ and apply (7). This gives (9), enlarging the constant at bounded $s$.

## 5. From conditional bounds to a limiting constant

For the flat limit zero put $r_t(h)=q(t+h)/q(t)$ for $0\le h\le1$. With middle length $t$ and outside lengths $u,h\in[0,1]$, stationarity and (9) give
$$
 r_t(u)\,|r_{t+u}(h)-r_t(h)|\le C e^{-ct}. \tag{10}
$$
There is no need to suppose positive correlation of the two sides.

The numbers $r_n(1)$ at integer $n$ are bounded away from zero for all large $n$. Indeed (4) ensures $r_n(1)\ge b_0$ infinitely often for some $b_0>0$, since otherwise their product would decay too fast. Start at such an $n$ so large that $\sum_{j\ge n} 2Ce^{-cj}/b_0<b_0/2$. Equation (10) with $u=h=1$ proves inductively that all subsequent ratios exceed $b_0/2$. Hence all $r_n(u)$ with $u\le1$ have the same lower bound. Applying (10) first with $u=1$ and then with arbitrary $u$ proves
$$
 r_t(h)=r(h)+O(e^{-ct})\quad\text{uniformly on }[0,1].
$$
The limit is positive, nonincreasing and multiplicative under addition when the sum is at most 1, so $r(h)=e^{-\theta h}$. Equation (4) gives $0<\theta<\infty$. Summing the exponentially small errors in $\log r_n(1)+\theta$ shows $\log q(n)+\theta n$ converges to a finite limit with exponentially small remainder. The uniform bound for fractional increments gives the first part of (3) on the full real axis.

## 6. The moving limit and the remote past

For large $t$ take $m=C_1\log(t+2)$ so large that
$$
 \Pr\{\text{any failure of }Y(s)\le e^{-\kappa s}
                           \text{ at }s<-m\}\le e^{-t^2}.
$$
Indeed each unit block has a Gaussian tail for its supremum and the required levels increase exponentially. For completeness, the spectral upper bound gives increment variances $O(|u|^{2\nu})$ on a unit interval for every $0<\nu<\min(1,(b-1)/2)$. Use $\min(4,\omega^2u^2)$ in the spectral integral. The dyadic chaining argument of [the companion note, §7](how-often-a-wave-can-touch-the-ruler.md#7-recovering-the-lower-bounds), including the value at the start, gives the stated tail. In particular
$$
 p(t)\ge q(t+m)-e^{-t^2}\gg e^{-\theta t}(t+2)^{-C_2}.
 \tag{11}
$$

Fix a small $a\in(0,1/2)$ and use the three intervals
$$
 [-m,at],\qquad [at,t],\qquad [t,t+h],\qquad 0\le h\le1 .
$$
Their total length is at most four times the middle length for all large $t$. Call the corresponding moving-limit events $L,M,R$. By (5) the middle probability differs from $q((1-a)t)$ by a relative $O(t e^{-\kappa at})$, and the same comparison holds for $M\cap R$ with the extra length $h$. Thus (11) implies
$$
 \Pr(L\mid M)\ge p(t)/\Pr(M)
 \gg e^{-\theta at}(t+2)^{-C_2}.
$$
After dividing (9) by this last probability, its error is still exponentially small if $a$ is chosen so that $c(1-a)>\theta a$. Consequently
$$
 \frac{p(t+h)}{p(t)}
 =\Pr(R\mid L\cap M)+O(e^{-t^2/2})
 =\Pr(R\mid M)+O(e^{-c't})
 =e^{-\theta h}+O(e^{-c''t})
$$
for some $c',c''>0$. The first comparison uses the same cutoff $m$ in both probabilities and (11). All estimates are uniform for $0\le h\le1$. Summing log ratios and then using fractional increments exactly as for $q$ proves the second assertion of (3). Both limiting constants are positive because the log corrections form convergent series.

## 7. Checking the spectra

For a self-similar input $X(x)$ of degree $\kappa$ use the one-component or two-component stationary process
$$
 Y_+(s)=e^{-\kappa s} X(e^s),\qquad
 Y_-(s)=e^{-\kappa s} X(-e^s).
$$
This is the Lamperti transformation. For $X=B$ we have $\kappa=H$. In the [Fourier construction of $B$](how-often-a-wave-can-touch-the-ruler.md#4-gaussian-translations-that-act-at-a-chosen-scale), changing the frequency variable to its logarithm and taking the orthogonal sum and difference of the two components gives independent moving averages of white noise with kernels proportional to
$$
 k_c(v)=(\cos(e^v)-1)e^{-Hv},\qquad
 k_s(v)=\sin(e^v)e^{-Hv}.
$$
Indeed the change $\xi=e^w$ in an isonormal integral inserts the square root $e^{w/2}$ of the Jacobian. The resulting kernels are evaluated at $s+w$, and reversing the white-noise coordinate puts these in ordinary convolution form.

Both kernels are integrable. Writing $z=-H-i\omega$, their Fourier transforms are $\Gamma(z)\cos(\pi z/2)$ and $\Gamma(z)\sin(\pi z/2)$. Substitute $r=e^v$, integrate by parts once and use the [standard sine and cosine integrals](https://dlmf.nist.gov/5.9#E6) at $z+1$, where $0<\Re(z+1)<1$. Hence the two scalar spectra are proportional to
$$
 \Gamma(-H+i\omega)\Gamma(-H-i\omega)
      \big(\cosh(\pi\omega)\pm\cos(\pi H)\big).
 \tag{12}
$$
Each is positive on the real axis. Both are holomorphic in $|\Im\omega|<\min(H,1-H)$. Stirling's estimate on any strictly narrower strip gives the polynomial upper bound with $b=1+2H$, since the exponential decay of the two gamma factors cancels the growth of the hyperbolic cosine. On the real axis the same estimate and positivity on compact intervals give the lower bound. For one sign alone use the average of the two spectra.

For $X=I$, $\kappa=1+H$. With the superscript indicating the input, direct integration gives
$$
 Y_\pm^I(s)=\pm\int_0^\infty
                 e^{-(1+H)v}Y_\pm^B(s-v)\,dv.
$$
The sign change is a fixed orthogonal transformation, and both spectra in (12) acquire the same factor $((1+H)^2+\omega^2)^{-1}$. They satisfy §2 with $b=3+2H$. Again a single component has the average spectrum.

Finally, requiring $X(x)\le1$ on the chosen side or sides out to $T$ is precisely the moving limit in §2 for $s\le\log T$. The origin itself is harmless. Equation (3) supplies the constant and power remainder in all three cases of (1). Comparing with (3) of [the contact argument](how-often-a-wave-can-touch-the-ruler.md#2-statements) identifies the first two exponents. The last is the flat-limit rate for the one-component integrated spectrum. This completes the proposed proof.

## 8. Checks and scope

At $H=1/2$ the first probability is $2\Phi_{\rm normal}(1/\sqrt T)-1$ by reflection. Its leading constant is $\sqrt{2/\pi}$ and relative error is $O(1/T)$. For the two-sided integral the positive and negative time paths are independent in this case. Squaring the one-sided integral probability must therefore give the two-sided one, so $\theta_I(1/2)=1/4$ and $C_2=C_3^2$.

The argument does not produce a useful numerical error bar for a chosen finite horizon. It proves existence of positive rates through several inequalities that can lose substantial factors. The finite matrix bound uses **relative** control of the spectrum in a complex strip. Exponential decay of a covariance function by itself has not been shown sufficient here. The conditioning must be on coordinatewise limits, or on penalties whose Hessians commute with the weights in the argument. Finally none of these probability statements requires RH. The link to arithmetic is through the behavior of specific counting processes under a change of scale.
