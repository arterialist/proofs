# What the two counting experiments measure

**16 December 2026. Deductions from RH.** The Riemann hypothesis (RH) is a proved input. See [Sutherland’s checks of the Alpöge–Claude proof](https://math.mit.edu/~drew/shortgrh/) and [the separate OpenAI verification](https://math.mit.edu/~drew/erh/). In the model of the [deletion theorem](random-prime-deletion-exponents.md), fix $0<\alpha<1$, $\kappa=1-\alpha$, $c=\alpha/2$ and independent deletion probabilities $q_p=p^{-\kappa}$. Use $D(x)=N(x)-2N(x/2)$ for the random imbalance and $W(x)=\mathbb E D(x)$ for its deterministic mean. The [original code](../../certificates/prime-birth/deleted_primes_clock_noise.py) uses $D(2x)-W(2x)$. All expectations and variances below are over the prime choices. Multiplicative averages over $x$ are explicitly indicated.

The main conclusions are as follows.

* For $1/2<\alpha<1$, the root-mean-square exponent of $W$ on dyadic intervals is $\alpha-1/2$, in the precise limsup sense of (1). This explains the [fractional experiment](../../certificates/prime-birth/fractional_deletion_clock.py). An upper bound with that exponent at **every single point** is stronger.
* The mean is pointwise smaller by a positive power than $x^{\alpha/2}$, for every $0<\alpha<1$. The power saving proved here is deliberately small.
* The variance of the random imbalance is asymptotic to $V_\alpha x^\alpha$ with $0<V_\alpha<\infty$. In particular the leading standard deviation has **no** factor $1/\sqrt{\log x}$. Primes in the final half alone would give that smaller scale. The full covariance in (5) includes the contribution of products.

## 1. The deterministic root-mean-square exponent

For $1/2<\alpha<1$, put $b=\alpha-1/2$. Then
$$
\limsup_{j\to\infty}
\frac{\log\left(\int_{2^j}^{2^{j+1}} |W(x)|^2\,dx/x\right)^{1/2}}{j\log 2}
=b . \tag{1}
$$
Indeed the [Mellin transform](two-halves-and-the-riemann-hypothesis.md) is
$$
F(s)=\frac{1-2^{1-s}}{s}\frac{\zeta(s)}{\zeta(s+\kappa)}.
$$
By RH, for $b<\sigma<1/2$, on $\sigma\le\Re s\le 2$ at large height it is
$O_{\varepsilon,\sigma}((1+|\Im s|)^{-1/2-\sigma+\varepsilon})$. Use the subpower estimates to the right of $1/2$, reflection on the left, and the three-lines estimate in an arbitrarily narrow strip about $1/2$. The denominator stays a fixed positive distance to the right of $1/2$. There are no poles in this strip, including at one. Mellin–Plancherel and the smooth-test shift in the two-halves proof give $\int W^2 x^{-1-2\sigma}dx<\infty$ for every such $\sigma$. This proves the upper bound.

A smaller limsup would give absolute convergence of the Mellin integral in a half-plane strictly containing the line $\Re s=b$, by Cauchy–Schwarz on dyadic intervals. Yet for any nontrivial zeta zero $\rho$ there is a pole of $F$ at $\rho-\kappa$ on that line. The numerator does not vanish there by RH. This proves (1). The argument also applies to $G(x)-x/\zeta(1+\kappa)$ with the usual subtraction of the pole at one.

## 2. A power saving at individual cutoffs

For later use we prove
$$
W(x)\ll_\alpha x^{c-\eta},\qquad
\eta=\min(\alpha,1-\alpha)/2000,\qquad x\ge 1. \tag{2}
$$
We include the details to avoid assuming that (1) is pointwise. The same bound holds for $G(x)-x/\zeta(1+\kappa)$.

Work at a half-integer $x$, which suffices for the latter error. Repeat the split in [§2 of the deletion theorem](random-prime-deletion-exponents.md) with two cutoffs instead of one. For $d\le x^{0.499}$ absolute values give $O(x^{0.499\alpha})$. For $d>x^{0.501}$ the tail Perron argument gives $O_\varepsilon(x^{1/2+\varepsilon}x^{-0.501\kappa})$. In the middle it remains to bound
$$
\sum_{d\in I}\mu(d)d^{-\kappa}\{x/d\}
$$
for dyadic intervals $I\subset (L,2L]$ with $x^{0.499}/2\le L\le x^{0.501}$. Partial summation removes $d^{-\kappa}$ at cost $O(L^{-\kappa})$ provided the estimates hold for subintervals.

### Reciprocal exponential sums

Write $e(y)=\exp(2\pi i y)$ and let $1\le h\le H=\lfloor L^{1/200}\rfloor$. Put $F_0=h x/L$, so for sufficiently large $x$,
$L^{0.99}\le F_0\le L^{1.01}$.
Uniformly on the indicated intervals,
$$
\sum_{d\in I}\mu(d)e(hx/d)\ll_\varepsilon L^{0.975+\varepsilon}. \tag{3}
$$

Here is an elementary bilinear proof. Let $U=L^{1/8}$, $M=\mu\mathbf1_{[1,U]}$, and use Dirichlet convolution and the constant function $\mathbf1$. Since $\mathbf1*\mu$ is the convolution unit,
$$
\mu=2M-M*M*\mathbf1+(\mu-M)*(\mu-M)*\mathbf1.
$$
The first term vanishes on $I$. In the second, fix the product $r\le U^2$ of the two short variables. The remaining variable has scale $T=L/r$. The second derivative of $hx/(rt)$ is comparable to $F_0/T^2$. The [van der Corput second derivative estimate](https://people.math.harvard.edu/~elkies/M229.19/vdc.pdf) bounds the sum by $O(\sqrt{F_0}+T/\sqrt{F_0})$. Summing over $r$ with divisor-function weights gives $O_\varepsilon(L^{0.755+\varepsilon})$.

For the last term group the second and third variables. Dyadically decompose into
$$
S=\sum_{m\asymp M_1} a_m\sum_{\substack{n\asymp N_1\\mn\in I}}
 b_n e(hx/(mn)),\qquad
M_1N_1\asymp L,\quad M_1\ge N_1\gg L^{1/8},
$$
interchanging variables as needed. Coefficients are bounded by $O_\varepsilon(L^\varepsilon)$ by the divisor bound. Cauchy–Schwarz in $m$ removes $a_m$. Apply the differencing inequality to the inner sum with $J=\lfloor L^{1/20}\rfloor$. More explicitly, pad the sequence in $n$ by zero, sum its $J$ translates, and apply Cauchy–Schwarz in $(m,n)$ before expanding the square of the translated sum. The diagonal costs $O_\varepsilon((M_1N_1)^2 L^\varepsilon/J)$. For shift $1\le r<J$ and fixed $n$ the available $m$ form an interval, with phase
$$
\frac{hx}{m}\left(\frac1{n+r}-\frac1n\right).
$$
Its second derivative in $m$ has size comparable to $(F_0r/N_1)/M_1^2$. The second derivative estimate yields
$$
\frac{|S|^2}{(M_1N_1)^2}\ll_\varepsilon L^\varepsilon\left[
 J^{-1}+\frac{\sqrt{F_0J/N_1}}{M_1}+
 \sqrt{N_1/F_0}\right].
$$
In this inequality the $m$ sum is taken **before** absolute values for each $(n,r)$. Since $N_1\ll L^{1/2}$ the last two terms are $O(L^{-0.22}+L^{-0.245})$. Taking square roots and absorbing the dyadic logarithms proves (3).

### Returning to the floors

Use the Fourier approximation
$$
\{u\}=\tfrac12-\sum_{1\le |h|\le H}\frac{e(hu)}{2\pi i h}
 +O\!\left(\min\{1,(H\|u\|)^{-1}\}\right),
$$
with error one allowed at integers. This follows by summing the geometric progression in the tail, and the uniform boundedness of the partial sine series (split at $1/\|u\|$). The constant term is bounded by the RH estimate for the summatory Möbius function from (7) of the deletion note. The oscillatory terms use (3).

For $0<\Delta\le1$, the number of $d\in I$ with $\|x/d\|\le\Delta$ is $O_\varepsilon((1+L\Delta)x^\varepsilon)$. Each such $d$ divides a positive integer within $2L\Delta$ of $x$. Grouping the Fourier error dyadically gives $O_\varepsilon((1+L/H)x^\varepsilon\log(2H))$. Thus the entire middle range is bounded, up to $x^\varepsilon$, by the maximum of $L^{\alpha-1/200}$ there. If $\alpha\ge1/200$, its exponent in $x$ is at most $0.501(\alpha-0.005)\le c-0.0015$. If $\alpha<1/200$, use the smaller endpoint and get at most $0.499(\alpha-0.005)$. These bounds and the two outer ranges give (2) with room to absorb logarithms.

## 3. The full random second moment

Write $q=p^{-\kappa}$ in a prime factor and define
$$
C(s,t)=\prod_p(1-q p^{-s-t})
\left(1+\frac{q(1-q)p^{-s-t}}{(1-q p^{-s})(1-q p^{-t})}\right)
=\sum_{u,v\ge1}\frac{c_{u,v}}{u^s v^t}. \tag{4}
$$
On $\Re s=\Re t=c$ this double series is absolutely convergent, including after taking absolute values of the power-series coefficients at each prime. Indeed the linear term $q p^{-s-t}$ has size $p^{-1}$ and cancels. The remaining coefficient norm is $O_\alpha(p^{-1-\kappa}+p^{-2})$. On $t=\bar s$ all local factors are positive and the product is bounded above and below by positive constants.

For every fixed $r,l>0$ one has
$$
\boxed{\lim_{X\to\infty}X^{-\alpha}\operatorname{Cov}(D(rX),D(lX))
=\frac1{2\pi}\int_{\mathbb R}r^s l^{\bar s}
 C(s,\bar s)\left|\frac{(1-2^{1-s})\chi(s)}s\right|^2\,dt,\qquad s=c+it.}
\tag{5}
$$
Here $\chi$ is the factor in $\zeta(s)=\chi(s)\zeta(1-s)$. In particular taking $r=l=1$ gives $V_\alpha$ finite and strictly positive. At this scale the individual zeta phases cancel in the second moment.

**Proof.** Use the random coefficients $Y$ of (3) of the deletion note. Their second moments are multiplicative in pairs. For positive $i,j$ the local expectation is $q(1-q)q^{i+j-2}$, and it is zero when just one exponent is positive. Thus their double Dirichlet series is $\zeta(s+t+\kappa)C(s,t)$ where absolutely convergent. Comparing coefficients in the finite convolution for $D$ gives exactly
$$
\mathbb E[D(rX)D(lX)]=
\sum_{u,v}c_{u,v}\sum_{n\ge1}n^{-\kappa}
 W(rX/(nu))W(lX/(nv)).
$$
All terms with either argument below one vanish. For fixed $u,v$, divide the inner sum by $X^\alpha$. It is a Riemann sum with mesh $1/X$, and after changing variables it tends to
$$
\int_0^\infty W(rz/u)W(lz/v)\frac{dz}{z^{1+\alpha}}.
$$
To justify the improper endpoint use (2). In the Riemann variable $n/X$ the singularity at zero is at worst a constant times $(n/X)^{-1+2\eta}$. In fact the entire normalized sum in absolute value is bounded by
$$
\ll_\alpha X^{-2\eta}(rl/(uv))^{c-\eta}
 \sum_{n\le X\min(r/u,l/v)} n^{-1+2\eta}
\ll_\alpha (rl/(uv))^c.
$$
This proves dominated convergence in (4). The product of the means is $o(X^\alpha)$ by (2). Now apply Mellin–Plancherel to the integral. The two transforms are $(r/u)^sF(s)$ and $(l/v)^s F(s)$. On this line $|F(s)|=|(1-2^{1-s})\chi(s)/s|$ by reflection. Summing back (4) proves (5).

### A separate check on the missing logarithm

There is a lower bound of order $X^\alpha$ for the variance even **without** RH. Expand the polynomial $D(X)$ in the independent centred variables $q_p-X_p$, grouping by squarefree support $d$. In the convolution, if $X/2<d\le X$ then only the term $Y(d)$ can have that support and $W(X/d)=1$. Distinct supports are orthogonal. Hence
$$
\operatorname{Var}(D(X))\ge
\sum_{X/2<d\le X}\mu^2(d)d^{-\kappa}\prod_{p\mid d}(1-p^{-\kappa})\gg_\alpha X^\alpha.
$$
For the last bound, $\mu^2(d)\prod_{p\mid d}(1-p^{-\kappa})$ has a positive limiting mean. Impose the factors for $p\le y$ and average the resulting periodic function. The omitted factors change an initial-segment mean by at most $\sum_{p>y}(p^{-2}+p^{-1-\kappa})$. The limiting product has local factors $1-p^{-2}-p^{-\kappa}(p^{-1}-p^{-2})$, strictly positive with summable deviations. This verifies the lower bound and explains why restricting the variance calculation to prime supports alone loses a logarithm.

### Using the formula

The real-variable kernel for (5) before the factor $C$ is obtained by replacing each $W$ by $(\sin(2\pi x)-2\sin(\pi x))/\pi$. For a single sine in each slot,
$$
K_\alpha(r,l)=
\frac{(2\pi)^\alpha}{4\pi\Gamma(1+\alpha)\sin(\pi\alpha/2)}
\left((r+l)^\alpha-|r-l|^\alpha\right).
$$
Apply $f(r)\mapsto f(r)-2f(r/2)$ in each argument and sum against $c_{u,v}$ with arguments $r/u,l/v$. This and (5) give two evaluation routes. The asymptotic does not assert Gaussian fluctuations or independence at different scales.

### Numerical comparison without sampling

For the finite answer group (3) of the deletion note by $d=\operatorname{rad}(n)$, and use orthogonality to get
$$
\operatorname{Var}D(X)=\sum_{\substack{1<d\le X\\d\ \mathrm{squarefree}}}
d^{-\kappa}\prod_{p\mid d}(1-p^{-\kappa})
\left[\sum_{\substack{n\le X\\\operatorname{rad}(n)=d}}
(n/d)^{-\kappa}W(X/n)\right]^2.
$$
This has the cost of grouping $X$ terms, although it sums the variance over all choices. In particular no random seed is needed.

For the limit use a different computation. Put $\sigma=1-c$, $d_p=(1-p^{-\kappa})/(p-p^{-\kappa})$, $w_p=d_p/(1+d_p)$, $w(n)=\prod_{p\mid n}w_p$. Expand the Poisson kernel in the local factor of (4), using $b_p=p^{-\sigma}$. It equals
$$
(1-p^{-1})\left(1+d_p\sum_{j\in\mathbb Z} b_p^{|j|}p^{ijt}\right).
$$
Factoring out the constant terms gives
$$
C(c+it,c-it)=C_0
\sum_{(m,n)=1}\frac{w(mn)}{(mn)^\sigma}(n/m)^{it},
\qquad C_0=\frac1{\zeta(1+\kappa)}\prod_p(1-d_p^2).
$$
The sum for $V_\alpha$ uses the two-argument differenced sine kernel above at $(\sqrt{n/m},\sqrt{m/n})$. Its absolute value is at most $E(\alpha)/\alpha$ by Cauchy–Schwarz. To bound truncation at $mn\le R$, subtract the used coefficient mass from $\prod_p(1+2w_p/(p^\sigma-1))$. For primes above $R$ the latter product has log at most $2R^{-\sigma}/(\sigma(1-R^{-\sigma}))$ by $w_p\le1/p$. The omitted factor in $C_0$ lies in $[1-1/R,1]$ by $d_p\le1/p$.

The following compares the finite value $\operatorname{Var}D(X)/X^\alpha$ with (5). The last column includes the series tail allowance for $R=10^6$ and outward display rounding. It does not include certified floating-point error or any rate for convergence in $X$.

| $\alpha$ | $X=2^{10}$ | $X=2^{20}$ | Limit from (5) |
|---:|---:|---:|---:|
| 0.5 | 0.32784 | 0.34725 | 0.34805–0.34987 |
| 0.6 | 0.27856 | 0.29090 | 0.29069–0.29315 |
| 0.7 | 0.22738 | 0.23355 | 0.23297–0.23585 |
| 0.8 | 0.16795 | 0.16867 | 0.16822–0.17076 |
| 0.9 | 0.09413 | 0.09171 | 0.09163–0.09285 |

Run `python3 certificates/prime-birth/independent_deletion_checks.py --cutoff 1000000`. The small rational test uses every one of the 128 deletion patterns for primes through 18 to verify the finite grouping, mean and variance.

[Reproducible variance checks](../../certificates/prime-birth/independent_deletion_checks.py) · [Two-halves RH criterion](two-halves-and-the-riemann-hypothesis.md)
