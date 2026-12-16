# Counting two halves and the Riemann hypothesis

**16 December 2026. Written equivalence, with a proof below.** The criterion uses the statistic already sampled in the [fractional deletion experiment](../../certificates/prime-birth/fractional_deletion_clock.py). The Riemann hypothesis (RH) is a proved input. See [Sutherland’s checks of the Alpöge–Claude proof](https://math.mit.edu/~drew/shortgrh/) and [the separate OpenAI verification](https://math.mit.edu/~drew/erh/). The argument uses the classical zeta functional equation and Mellin–Plancherel. There is no claim of priority, independent proof of RH, or Lean verification.

## A test using only finite arithmetic

Choose an integer $m\ge2$. A prime $p$ survives with probability $1-p^{-1/m}$. Keep an integer when every one of its distinct primes survives. Independence gives the following weight, expected count and difference of counts:
$$
a=1-\frac1m,\qquad
w_m(n)=\prod_{p\mid n}(1-p^{-1/m}),\qquad G_m(x)=\sum_{1\le n\le x}w_m(n),
\qquad W_m(x)=G_m(x)-2G_m(x/2).
$$
The empty product is one. The difference counts the second half of $(0,x]$ minus the first, with weights. For example $w_m(8)=w_m(2)$ because deciding to keep $2$ decides the fate of all its powers.

**Theorem 1.** RH is equivalent to the following collection of finite inequalities. For every integer $m\ge2$ and every integer $N\ge1$,
$$
\boxed{\quad
\sum_{j=1}^N\big(j^{-a}-(j+1)^{-a}\big)\,W_m(j)^2 < 1.
\quad} \tag{1}
$$
One is the smallest uniform constant. By RH the infinite sum has the value (3), strictly below one. The converse explains why a hypothetical off-line zero would force divergence for **every sufficiently large** $m$. Each summand in (1) is algebraic.

There is a probability interpretation. Independently choose a cutoff $J$ with $\Pr(J\ge j)=j^{-a}$. Then the full expression is the expected square of the imbalance of the *averaged* counts at $J$. Squaring the imbalance of a random surviving set before averaging gives a different quantity, considered in the [random deletion note](random-prime-deletion-exponents.md).

### Why this measures prime births

Write $\kappa=1/m$. For each fixed $n>1$, as $\kappa\downarrow0$,
$$
\prod_{p\mid n}(1-p^{-\kappa})=\kappa\Lambda(n)+O_n(\kappa^2).
$$
Only one distinct prime can contribute in first order. Consequently for fixed $x\ge2$,
$$
W_m(x)=-1+\frac{\psi(x)-2\psi(x/2)}m+O_x(m^{-2}).
$$
The main term of the prime count cancels. The coefficient is also the difference between the growth of the logarithm of the least common multiple in the two halves. These are exactly the transitions in the [original idea](../../ORIGINAL_IDEA.md).

This derivative alone is insufficient. The expansion is for fixed $x$. Interchanging the small parameter and arbitrarily large cutoffs would discard the difficulty. There is also an exact formula using division alone,
$$
W_m(x)=\sum_{d\le x}\frac{\mu(d)}{d^{1/m}}\,
\mathbf 1_{\lfloor x/d\rfloor\ {\rm odd}}.
$$
Indeed $w_m(n)=\sum_{d\mid n}\mu(d)d^{-1/m}$. The difference between the two counts of multiples of $d$ is zero or one according to the parity of $\lfloor x/d\rfloor$.

## The exact energy

The calculation works for any $0<a<1$ with $\kappa=1-a$ in place of $1/m$. Suppress $m$ in the notation. For $\Re s>1$,
$$
\mathcal M W(s):=\int_0^\infty W(x)x^{-s-1}\,dx
=\frac{1-2^{1-s}}s\,\frac{\zeta(s)}{\zeta(s+\kappa)}=:F(s).
\tag{2}
$$
Indeed $\sum w(n)n^{-s}=\zeta(s)/\zeta(s+\kappa)$. The factor $1-2^{1-s}$ removes the pole at one. Write $c=a/2$ and note $c+\kappa=1-c$.

**Theorem 2.** The energy
$$
E(a)=a\int_0^\infty W(x)^2 x^{-1-a}\,dx
$$
is finite if and only if $\zeta(s)/\zeta(s+\kappa)$ has no pole in $\Re s>c$ other than the pole at one. Zeros and poles here and below are counted after removing cancellations. When finite, it equals
$$
\begin{aligned}
E(a)&=a\int_0^\infty
 \left(\frac{\sin(2\pi x)-2\sin(\pi x)}{\pi}\right)^2
 \frac{dx}{x^{1+a}}\\
&=\frac{\pi^{a-1}}{4\Gamma(a)\sin(\pi a/2)}
 \big(4^a+4\cdot2^a+4-4\cdot3^a\big).
\end{aligned} \tag{3}
$$
The step function $W$ vanishes for $x<1$ and is constant on each $[j,j+1)$. Thus the integral exactly equals the infinite sum associated with (1).

**Proof of necessity.** Finite energy implies absolute convergence and holomorphy of the transform of $W$ in $\Re s>c$ by Cauchy–Schwarz. By (2) this rules out poles of $F$ there. A zero of $\zeta(s+\kappa)$ in the region has $\Re s<1$, so the factor $1-2^{1-s}$ cannot hide it. At the boundary the numerator and denominator of the zeta quotient have matching zero orders by the functional equation and conjugation.

**Sufficiency and passage to the boundary.** For clarity, here are details of the analytic continuation step. Simply substituting a continued transform on the boundary without controlling poles would give the same answer even in a divergent case.

Put
$$
\xi(s)=\tfrac12s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s),\qquad
Q(s)=\xi(s)/\xi(s+\kappa).
$$
Under the pole condition $Q$ is holomorphic on $\Re s\ge c$ after filling removable singularities, and $|Q(c+it)|=1$. We claim $|Q|\le1$ there. On the far right vertical line $\Re s=b$ the Euler product and the uniform gamma ratio estimate give $|Q(s)|\ll |s|^{-\kappa/2}$ for $b\ge 3$, so the modulus is at most one for $b$ sufficiently large.

Here is one justification of the intervening strip estimate. The completed function $\xi$ is entire of order one. By its canonical product there are heights $T\to\infty$ with $|\log|\xi(s+\kappa)||=O_b(T^3)$ for $c\le\Re s\le b$ and $\Im s=\pm T$. Indeed in $[L,L+1]$ avoid intervals of radius $L^{-3}$ around the ordinates of zeros of modulus at most $4L$. There are $O(L\log L)$ such zeros. For each of these zeros $\rho$, the logarithm of $|1-(s+\kappa)/\rho|$ is bounded in absolute value by $O_b(\log L)$ and the canonical exponential costs $O_b(L)$ per zero. The remaining factors cost $O_b(L^2\sum_\rho|\rho|^{-2})$. The same upper estimate for $\xi(s)$ follows by order one. Apply the maximum principle on those rectangles to $Q(s)\exp(-\delta s^4)$, for fixed $\delta>0$. The horizontal sides tend to zero and the vertical sides have modulus at most $\exp(O_b(\delta))$ because $\Re s^4$ is bounded below on each fixed vertical line. Send $\delta$ to zero. This proves the claim.

Converting back by Stirling's formula gives
$$
F(\sigma+it)\ll_{a,b}(1+|t|)^{-1+\kappa/2}
\qquad(c\le\sigma\le b).
$$
The square is integrable since $\kappa<1$. By Mellin–Plancherel on $\Re s=b$, $F$ inverts to $W$. To move that line to $c$, pair the inversion with a smooth test function of compact support in $(0,\infty)$ against $dx/x$. Its transform decays rapidly throughout the strip. Cauchy's theorem moves the pairing, and $L^2$ inversion on the new line identifies its inverse with $W$ almost everywhere. This proves finiteness as well as the identity
$$
E(a)=\frac{a}{2\pi}\int_{\mathbb R}|F(c+it)|^2\,dt.
$$

**Evaluation.** In $\zeta(s)=\chi(s)\zeta(1-s)$ use
$\chi(s)=2(2\pi)^{s-1}\Gamma(1-s)\sin(\pi s/2)$. On $\Re s=c$, the numbers $1-s$ and $s+\kappa$ are conjugate. Thus the zeta quotient has modulus $|\chi(s)|$ almost everywhere on that line. By integrating by parts,
$$
\int_0^\infty\frac{\sin(2\pi x)}{\pi}\,x^{-s-1}\,dx=\frac{\chi(s)}s
\qquad(0<\Re s<1).
$$
The same scaling factor $1-2^{1-s}$ now gives the first formula in (3). For the second, expand the square and use
$$
\int_0^\infty(1-\cos bx)x^{-1-a}\,dx
=\frac{\pi |b|^a}{2\Gamma(1+a)\sin(\pi a/2)}.
$$
This last formula follows by inserting $x^{-1-a}=\int_0^\infty t^a e^{-tx}dt/\Gamma(1+a)$ and integrating first in $x$. This completes the proof.

## Why the number one is sharp

Let $I(a)$ be the sine integral in (3) **without** its prefactor $a$. Its value at $a=1$ by continuity is one. At $a=1/2$ it is $(6+4\sqrt2-4\sqrt3)/(\sqrt2\,\pi)<3/2$. Hölder's inequality applied to the integral gives, for $1/2\le a<1$,
$$
a I(a)\le a I(1/2)^{2(1-a)} I(1)^{2a-1}
\le a(3/2)^{2(1-a)}<1,
$$
using $\log a\le a-1$ and $2\log(3/2)<1$. The limit as $a\uparrow1$ is one.

By RH every nontrivial denominator zero satisfies $\Re s=1/2-\kappa<c$, so (3) applies. Conversely, fix any zero $\rho$ of $\zeta$ with $\Re\rho>1/2$. Then $\Re(\rho-1/m)>c$ for every sufficiently large $m$. Also $\zeta(\rho-1/m)\ne0$ for every sufficiently large $m$ by isolation of the zero. Hence (2) has a pole there. Theorem 2 forces divergence. Reflection deals with zeros on the other side. This proves Theorem 1, including sharpness. One may use **any** unbounded subsequence of the integers $m$.

For one fixed parameter alone, shifted zeros can in principle cancel. The proof makes no assumption about simplicity, shared ordinates or independence of zero heights.

## Meaning and sources

In the convergent case the arithmetical signal and a difference of two sine waves have exactly the same energies after **any** finite linear combination of dilations, since a dilation multiplies both transforms by the same factor. Their phases can differ. The right half-plane decides whether this identity really holds for the counts built from the beginning at $1$. This is the information lost by checking the boundary modulus alone.

The [NIST functional equation](https://dlmf.nist.gov/25.4), [Mellin inversion and Parseval formulas](https://dlmf.nist.gov/1.14) and [classical zeta-zero facts](https://dlmf.nist.gov/25.10) provide the analytic background. The use of ratios of shifted completed zeta functions as inner functions is classical in this setting. See [Suzuki, *A canonical system of differential equations arising from the Riemann zeta-function*](https://arxiv.org/abs/1204.1827). The point of the formulation here is that the finite statistic is already present in the integer experiment.

## Reproducible checks

Run `python3 certificates/prime-birth/two_halves_energy.py` from the repository root. Exact integer roots give rational enclosures for the first 128 terms at each of seven values of $m$. Every such interval has width below $10^{-10}$ and upper endpoint below one. The million-term comparison uses floating point.

| $m$ | Through 128 | Through 1,000,000 | Infinite value |
|---:|---:|---:|---:|
| 2 | 0.481971 | 0.531038 | 0.532160 |
| 3 | 0.622820 | 0.660569 | 0.662160 |
| 4 | 0.701255 | 0.733358 | 0.736035 |
| 5 | 0.751893 | 0.779839 | 0.783509 |
| 10 | 0.863331 | 0.880416 | 0.886149 |
| 20 | 0.925254 | 0.936432 | 0.941597 |
| 50 | 0.964789 | 0.973320 | 0.976274 |

Convergence to the last column cannot be concluded from these tests.

[Finite arithmetic check](../../certificates/prime-birth/two_halves_energy.py) · [A sharp theorem for whole-prime deletions](random-prime-deletion-exponents.md)
