# What the fainter half still hides

**17 December 2026 · Derivation for review.** The [bright directions](which-part-of-the-light-is-predictable.md) carry nearly half the power. For a fixed even gap they already give the entire *predicted* leading answer. What remains to prove for that gap is an absolute cancellation in the rest of the light. This is a way to isolate a difficult term. We do not prove that cancellation.

We will also express the experiment entirely using the zeros of the ordinary Riemann zeta function. We take [RH and Dirichlet GRH](https://math.mit.edu/~drew/shortgrh/) as external theorems. Only RH is needed for the passage between zeta waves and the integer signal. The estimates on neighborhoods of many different fractions also use Dirichlet GRH.

## 1. A wave built from zeros

Use the notation $e,A_X,g,I_X$ of the [intensity law](which-part-of-the-light-is-predictable.md#1-the-intensity-law). Let $1\le v\le2$. Include every positive imaginary part $\gamma$ of a nontrivial zeta zero in $[\pi X,10\pi X]$, counted with multiplicity. Define
$$
 Z_X(v)=-\sum_{\pi X\le\gamma\le10\pi X}X^{i\gamma}
       \int_1^2 g(u)u^{-1/2+i\gamma}e(-Xvu)\,du.                      \tag{1}
$$

Then uniformly in the stated interval
$$
 Z_X(v)=A_X(v)+O_g(X^{-5}\log X).                                     \tag{2}
$$

Indeed the smoothed explicit formula with $w(u)=g(u)e(-Xvu)$ gives the same sum over all nontrivial zeros, plus $\sqrt X\,\widehat g(Xv)$ from the pole and the contributions from the trivial zeros. See [the derivation of the character estimate](which-part-of-the-light-is-predictable.md#2-what-happens-near-a-fraction) and [von Mangoldt's formula](https://kskedlaya.org/ant/chap-von-mangoldt.html). Seven integrations by parts bound the pole term by $O_g(X^{1/2-7})$. A trivial zero at $-2j$ gives the integral of $g(u)u^{-1-2j}e(-Xvu)$ times $X^{-2j-1/2}$ in absolute scale. Its size is $O_g((1+j)^7 X^{-2j-1/2-7})$.

For ordinates outside the band the phase $\gamma\log u-2\pi Xvu$ has first derivative bounded below in absolute value by $c(X+|\gamma|)$ for an absolute $c>0$. Each higher derivative is $O_j(X+|\gamma|)$. Six integrations by parts bound each such integral by $O_g((X+|\gamma|)^{-6})$. Summing by the unit-interval zero count proves (2). This estimate is for exact ordinates and exact integration. The error from working with a table of rounded ordinates is a separate issue.

### A simpler expression using just one phase per zero

Put $u_\gamma=\gamma/(2\pi Xv)$, $D=u\,d/du$, and
$$
 \omega_\gamma(v)=\gamma\log\left(\frac{\gamma}{2\pi e v}\right)-\frac{\pi}{4}
$$
where $e$ in the denominator is the base of the natural logarithm. A two-term approximation is
$$
 Z_X(v)= -\frac1{\sqrt{Xv}}\sum_{2\pi Xv\le\gamma\le4\pi Xv}
 e^{i\omega_\gamma(v)}
 \left[g(u_\gamma)+\frac{i}{\gamma}
      \left(\frac{g(u_\gamma)}{24}-\frac{D^2 g(u_\gamma)}{2}\right)\right]
 +O_g(X^{-3/2}\log X).                                              \tag{3}
$$
Keeping only $g(u_\gamma)$ gives error $O_g(X^{-1/2}\log X)$. Either version gives all fixed Fourier coefficients of the intensity with error $o(1)$, by Cauchy–Schwarz and total power $O_g(\log X)$.

Here is a derivation that treats points near the ends of the support too. In each retained integral of (1) put $u=u_\gamma r$ and $y=\operatorname{sign}(r-1)\sqrt{2(r-1-\log r)}$. The phase becomes a constant minus $\gamma y^2/2$. On the needed compact set the inverse is smooth, including at zero, with
$$
 r=1+y+y^2/3+y^3/36+O(y^4).
$$
After extracting $u_\gamma^{1/2}$ the remaining amplitude is $b(y)=g(u_\gamma r)r^{-1/2}r'(y)$. We have $b(0)=g(u_\gamma)$ and $b''(0)/2=D^2g(u_\gamma)/2-g(u_\gamma)/24$. The quadratic oscillatory integral equals
$$
 e^{-i\pi/4}\sqrt{2\pi/\gamma}
 \left(b(0)-\frac{i}{2\gamma}b''(0)+O_g(\gamma^{-2})\right).
$$
For example, insert Fourier inversion for $b$ with angular frequency $\xi$, evaluate the Gaussian integral by a vanishing positive regularization, and expand $\exp(i\xi^2/(2\gamma))$ through the linear term. The remaining cost involves $\int|\xi|^4|\widehat b_{\rm angular}(\xi)|\,d\xi$, uniformly bounded because six derivatives are integrable with a common bound. The support after this change of variable is uniformly compact for $u_\gamma\in[1/4,5]$. The leading terms vanish outside $[1,2]$. Summation gives (3).

Related transforms from zeta zeros to additive prime frequencies occur in work of Fujii and Gonek and in [Banks](https://arxiv.org/pdf/2309.03817#page=9). The phase in (3) is the leading Stirling phase of the functional equation. Here we use a smooth weight and an entire period of the additive frequency together. The integral version (1) is especially accurate in the [finite check](the-brightest-peaks-in-the-data.md).

## 2. A single harmonic of the power

Now take $g$ real with $\int g^2=1$. For a fixed positive integer $h$ form
$$
 L_X(h)=\int_1^2 |Z_X(v)|^2\cos(2\pi hv)\,dv .
$$

By (2) and Fourier orthogonality,
$$
 L_X(h)=\frac1X\sum_n \Lambda(n)\Lambda(n+h)
        g(n/X)g((n+h)/X)+O_g(X^{-5}\log^{3/2}X).                     \tag{4}
$$

There is no factor of two. Each of the positive and negative harmonics contributes half. The phase of the **combined** wave can be discarded, but the individual phases used to build it are essential. Keeping only a local spacing histogram of the zeros would be a different experiment.

For fixed $h$, terms where one entry is a higher prime power cost $O_g(X^{-1/2}\log^3 X)$ by counting bases. Replacing the second $g$ by the first costs $O_{g,h}(X^{-1}\log^2 X)$ by the mean-value theorem. Thus the ordinary prime-pair count with logarithmic weights is recovered after smoothing, with $o(1)$ error. The exact numerical target in the finite test includes higher powers and both copies of $g$ as written in (4).

## 3. A fixed window that loses no asymptotic information

There is no need to assume a family of limiting formulas for different tapers. Take just
$$
 g(u)=c\sin^8(\pi\log_2 u)\quad (1<u<2)
$$
extended by zero and normalized as above. Write $\mathfrak S(h)$ for the pair singular series formed by [counting forbidden remainders](from-forbidden-remainders-to-waves.md#1-from-two-integers-to-a-signal).

For this one window and any fixed positive constant $C$, the limit $L_X(h)\to C$ as real $X\to\infty$ is equivalent to
$$
 \sum_{\substack{p\le x\\p+h\ {\rm prime}}}\log p\,\log(p+h)\sim Cx .   \tag{5}
$$
For $h=2$, $C=\mathfrak S(2)=1.32032363169\ldots$ gives the quantitative twin-prime prediction. The existence of infinitely many such pairs alone would be weaker.

To check equivalence put $a=\log 2$, $k(t)=e^t g(e^t)^2$ and
$$
 d\nu(t)=\sum_{p,\,p+h\ {\rm prime}}\frac{\log p\log(p+h)}{p}
                      \,\delta_{\log p}(dt).
$$
The limit in question is $\int k(t-y)d\nu(t)\to C$ as $y=\log X\to\infty$. The integral of $k$ is one. The transform $\int k(t)e^{-i\xi t}dt$ has no real zeros. Indeed with $s=1-i\xi$, the integral is a nonzero constant times
$$
 \frac{e^{as}-1}{s\prod_{j=1}^8\big(s^2+(2\pi j/a)^2\big)} .
$$
To see this, expand the sixteenth power of the sine into exponentials, or integrate twice by parts repeatedly using the second derivative of each even sine power. The real part of $s$ is one.

If (5) holds, partial summation gives the desired smoothed limit. For the reverse direction, $k$ is bounded below by a positive constant on some interval. Positivity of $\nu$ and boundedness of the smoothed integrals therefore give a uniform bound on its mass on intervals of length one, including the initial compact range. Every sequence of translates $d\nu(y+t)$ with $y\to\infty$ has a vaguely convergent subsequence. The limit $\sigma$ obeys $\int k(t-b)d\sigma(t)=C$ for all real $b$. It is a tempered measure. Taking distributional Fourier transforms after subtracting $C\,dt$ gives zero after multiplication by the Fourier transform of the reflected $k$. This smooth multiplier is nonzero everywhere. Division locally on compactly supported smooth tests proves $\sigma=C\,dt$. Thus all translates converge to this limit.

Integrate $e^t{\bf1}_{t\le0}$ against the translates. The left tail is uniformly negligible by the unit-interval bound and the limiting measure has no atom at zero. The result tends to $C$, exactly (5) divided by $x$. Ordinary partial summation then gives the unweighted pair count $\sim Cx/(\log x)^2$ and conversely. This proof is a positive-measure version of a Wiener Tauberian argument. It requires a limit through **all large scales**. Five sizes or a set of dyadic samples do not suffice.

## 4. Separating the known part from the missing part

Lift the set $\Omega$ from [the half-power calculation](which-part-of-the-light-is-predictable.md#5-half-the-power-and-a-uniform-weak-limit) to the period $[1,2]$. Thus $Q=\lfloor\sqrt X/(\log X)^4\rfloor$ and $B=\log X$ in that calculation. Put
$$
 c_q(h)=\sum_{a\bmod q}^{*}e(ah/q).
$$

The major directions satisfy
$$
 \int_{\Omega}|Z_X(v)|^2\cos(2\pi hv)\,dv
   =\left(\sum_{q\le Q}\frac{\mu(q)^2 c_q(h)}{\varphi(q)^2}\right)
     \int_{-B}^{B}|\widehat g(t)|^2\cos(2\pi ht/X)\,dt+o(1)
   \ \longrightarrow\ \mathfrak S(h).                                \tag{6}
$$
Indeed (2) and the integrated absolute error of the rational approximation permit replacement by the main intensities even before division by the total power. Sum the phases over the reduced residues. Their sine sum vanishes. The factors $c_q(h)$ multiply over coprime moduli by the Chinese remainder theorem. At a prime $p$ the sum is $p-1$ when $p\mid h$ and $-1$ otherwise. The series in (6) therefore converges absolutely for fixed $h>0$ and its product is exactly $\mathfrak S(h)$. The integral tends to one.

For the chosen $g$, the quantitative pair assertion at $h$ with positive $\mathfrak S(h)$ is consequently equivalent to

$$
 \boxed{\displaystyle
 \int_{[1,2]\setminus\Omega}|Z_X(v)|^2\cos(2\pi hv)\,dv=o(1).}           \tag{7}
$$

The remaining intensity has total mass asymptotic to $(\log X)/2$. Its **normalized** fixed harmonics tend to zero already, by the weak uniform limit. That only gives $o(\log X)$ here. The absolute $o(1)$ in (7) is the hard part. Proving even a suitable one-sided lower bound at $h=2$ could imply infinitely many twin primes. None follows here just from the known total mass.

The distinction also clarifies the role of random matrices. [Keating and Smith](https://arxiv.org/abs/1903.07057) investigated a heuristic inversion from a detailed two-point formula. [Lee](https://arxiv.org/abs/2610.32672) obtains fixed-shift pair asymptotics from a quantitative ratios hypothesis. Our expression uses a different statistic that keeps individual phases and a changing frequency band. The simple limiting distribution of nearest-neighbor spacings is not an input. We have no proof that it supplies (7).

## 5. What the finite numbers can and cannot test

Equation (4) can be checked at specific $X$ without any conjecture about pairs. In contrast, even exact knowledge of the brightness asymptotic in [the upper tail](which-part-of-the-light-is-predictable.md#1-the-intensity-law) cannot substitute for a bound on the signed integral in (7). A bounded perturbation to a broad background can leave that tail asymptotic unchanged while contributing a constant to one harmonic. This observation concerns how much the tail summary reports. An arbitrary perturbed background need not be a zeta spectrum.
