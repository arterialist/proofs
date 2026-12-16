# Averaging before and after taking the size of the error

**16 December 2026 · Research draft.** This continues [the all-powers comparison](whole-prime-spectrum-and-counts.md). The input on the zeta function is the [proved RH](https://math.mit.edu/~drew/shortgrh/). The arguments below have not been independently reviewed or formalized.

An error of $+100$ in one place and $-100$ in another has average zero and average size 100. In the prime experiment, making this change can alter even the **exponent**. Here we also ask whether a large exponent might come solely from exceedingly rare observations.

## 1. Statement

Use an accurate list $S$ in the sense of [Theorem B](whole-prime-spectrum-and-counts.md). In particular $1/2<\alpha<1$, $\kappa=1-\alpha$, $\tau=\alpha-1/2$ and
$$
\sum_{p^j\le x}\frac{\mathbf1_{p\in S}-p^{-j\kappa}}j=O(1).
$$
All sums over $p^j$ have $j\ge1$. Let $N(x)$ be the number of surviving positive integers through $x$ and $a$ their density. Write $D(x)=N(x)-2N(x/2)$. For $1\le r<\infty$ set
$$
M_r(X)=\left(\frac1{\log2}\int_X^{2X}|D(x)|^r\frac{dx}{x}\right)^{1/r},
\qquad
d_r=\inf\{c\ge0:M_r(X)=O(X^c)\}.
$$
Use the supremum on $[X,2X]$ for $r=\infty$. The same exponents result for $N(x)-ax$ by the triangle inequality and the telescoping identity $N(x)-ax=-\sum_{j\ge1}2^{-j}D(2^jx)$. In fact all exponents are at most $\alpha<1$ by absolute inclusion-exclusion. The infima are also unchanged if the intervals have dyadic starting points, or if $dx/x$ is replaced by $dx/X$.

**Theorem.** Put $d=d_1$. Then
$$
\boxed{
\frac\alpha2\le d,\qquad d_r=d\quad
\text{for all }1\le r\le\infty\text{ with } 1/r\ge 1/2-d .
}
\tag{1}
$$
Take $1/\infty=0$. In particular the average absolute error, root mean square and fourth-root mean fourth power have the **same exponent**. If $d\ge1/2$, that is also the sharp exponent $d_\infty$. If $d<1/2$, then
$$
d\le d_\infty\le\frac{\alpha}{1+2\alpha-2d}.
\tag{2}
$$
In the matched family in Theorem B, each prescribed exponent $b\in[\alpha/2,\alpha]$ is simultaneously the exponent of **every** such mean and of the sharp count. Yet averaging the signed difference of halves in the shrinking Gaussian windows of Theorem C there gives exponent $\tau<\alpha/2$ for each list.

For each accurate list and every small $\epsilon>0$ there are arbitrarily large $X$ such that at least a constant times $X^{1-\epsilon}$ integers $n$ in $[X,2X]$ have $|D(n)|\ge X^{d-\epsilon}$. Indeed choose dyadic $X$ with $M_1(X)\ge X^{d-\epsilon/8}$. The portion below the threshold costs at most $X^{d-\epsilon}$, and the rest costs at most $M_2(X)$ times the square root of its normalized measure. Use $M_2(X)\ll X^{d+\epsilon/8}$ and constancy on each $[n,n+1)$. This does not imply a fixed positive proportion, or the same result on every interval.

## 2. Vertical growth from an average of absolute values

Keep the notation of [§§1–2 of the frequency note](whole-prime-spectrum-and-counts.md),
$$
Z(s)=\frac{\zeta(s)}{\zeta(s+\kappa)}e^{-L(s)},\qquad
F(s)=\frac{1-2^{1-s}}s Z(s).
$$
Here $L$ is the Mellin transform of the signed discrepancy measure on prime powers. For any $\sigma>d$ one has $\int_1^\infty |D(x)|x^{-\sigma-1}dx<\infty$ by summing dyadic intervals. Similarly with the density-subtracted count. Thus $Z$ is meromorphic with polynomial growth away from the pole at 1 on each fixed strip strictly to the right of $d$, by
$$
Z(s)=\frac{as}{s-1}+s\int_1^\infty (N(x)-ax)x^{-s-1}dx.
$$
The circle-average argument and the prime coefficient test of §2 there apply verbatim with $d$ in place of $\beta(S)$. In particular $d\ge\alpha/2$ and $|L(\sigma+it)|\ll_\sigma\log(2+|t|)$ for every $\sigma>d$, uniformly on compact substrips.

This last bound improves to
$$
|L(\sigma+it)|\ll_\sigma(\log(3+|t|))^{c_\sigma},\qquad c_\sigma<1 .
\tag{3}
$$
For $\sigma<3/2$ use three concentric circles around $2+it$. On the smallest, of radius $1/2$, $L$ is bounded by absolute convergence. On the largest, reaching to $(d+\sigma)/2$, use the preceding logarithmic estimate. The three-circles inequality gives (3) on the intermediate circle of radius $2-\sigma$. Larger $\sigma$ are immediate. This proves subpower growth of both $e^L$ and $e^{-L}$ uniformly on each closed half-plane to the right of $d$.

## 3. Returning to the count

Since $d\ge\alpha/2>\tau$, the denominator $\zeta(s+\kappa)$ has no zeros on $\Re s>d$. Its reciprocal is of subpower growth on each inner half-plane by RH. By reflection and the same subpower estimates for zeta to the right of $1/2$, for every fixed $\sigma>d$,
$$
F(\sigma+it)\ll_{\sigma,\epsilon}
 (1+|t|)^{-1+(1/2-\sigma)_++\epsilon}.
\tag{4}
$$
An arbitrarily narrow strip about $1/2$ is handled by three lines or the usual convexity bound across its edges. The estimates are uniform for the shifts on compact substrips. The pole of $Z$ at 1 has canceled.

For finite $r\ge2$ with $1/r\ge 1/2-d$, (4) implies that $F(\sigma+it)$ belongs to $L^{r/(r-1)}(dt)$ for every $\sigma>d$, taking $\epsilon$ sufficiently small. By the Hausdorff–Young inequality, obtained by interpolation of Plancherel with the $L^1$ to $L^\infty$ bound, its inverse Fourier transform belongs to $L^r$. That inverse is $e^{-\sigma y}D(e^y)$, almost everywhere. For example pair against a smooth compactly supported function of $y$, start on the absolutely convergent line 2 and shift to $\sigma$ using the rapid decay of the test transform. This identifies the distributions and hence the functions. Therefore $M_r(X)\ll_{\sigma,r}X^\sigma$. The case $1\le r<2$ follows from monotonicity of normalized means. Together with $d_r\ge d$ this gives (1) for all finite $r$ in its range.

When $d\ge1/2$, to obtain the endpoint $r=\infty$ use truncated Perron for $Z$ at half-integers $x$, with height $T=x^4$ starting on 2. The bounded coefficients give a truncation error $O((x^2+x\log(2x))/T)$. Shift to $d<\sigma<1$, picking up $ax$. In that strip $Z$ has subpower growth at large heights by (3) and RH. The vertical integral costs $O_\epsilon(x^\sigma T^\epsilon\log(2T))$ and the horizontals cost $O_\epsilon(x^2T^{-1+\epsilon})$. Take $\epsilon$ arbitrarily small and pass from half-integers to real $x$. This proves the endpoint because $\sigma$ can approach $d$.

## 4. The remaining pointwise gap

Suppose $d<1/2$. The series
$$
H(s)=Z(s)/\zeta(s)=\sum_{l\in\mathcal D}\mu(l)l^{-s}
$$
has an analytic continuation of subpower growth on each closed inner half-plane to the right of $d$ by (2) of the frequency note and (3) above. Here $\mathcal D$ consists of the squarefree products of primes of $S$, including 1, and the series initially converges absolutely for $\Re s>\alpha$. The reciprocal zeta at $s+\kappa$ is analytic even at $s=\alpha$.

Apply the twisted Perron estimate (7) and the tail estimate (8) of [§2 of the independent deletion note](random-prime-deletion-exponents.md) with threshold $d$, coefficients $\mathbf1_{l\in\mathcal D}\mu(l)$ and no translation in $s$. In detail,
$$
\sum_{l\le u,\ l\in\mathcal D}\mu(l)l^{-it}
 \ll_\epsilon u^{d+\epsilon}(2+|t|)^\epsilon,
\quad
\sum_{l>Y,\ l\in\mathcal D}\mu(l)l^{-s}
 \ll_\epsilon Y^{d+\epsilon-\Re s}(2+|\Im s|)^\epsilon
$$
in the second estimate for $1/2+\epsilon\le\Re s\le2$ and $\epsilon$ sufficiently small. The first estimate follows by shifting the Perron integral for $H(w+it)$ to $\Re w=d+\epsilon/2$ and using subpower growth with a sufficiently small exponent. Partial summation gives the second. In the first estimate $\epsilon$ may be shrunk by a fixed factor for use in the second.

Split the floor sum for $N(x)$ at $Y$. Replacing the floors up to $Y$ by $x/l$ costs $O_\epsilon(Y^{\alpha+\epsilon})$, by the number of elements of $\mathcal D$. For the remaining floors use Perron at a half-integer cutoff for $\zeta(s)$ times the tail of $H(s)$. Shift to $1/2+\epsilon$, picking up the remaining density term. The same height $T=x^4$ suffices since the coefficients are at most the divisor function. By the last displayed tail estimate and RH the resulting vertical integral costs $O_\epsilon(x^{1/2+O(\epsilon)}Y^{d-1/2})$. Horizontal and truncation errors are negligible as in the cited proof. Balance the two bounds with $Y=x^{1/(1+2\alpha-2d)}$. This gives (2).

For the matched family the lower bound on $b$ in [§5 of the frequency note](whole-prime-spectrum-and-counts.md) used only failure of a logarithmic estimate for $L$ to the left of $b$. The same estimate holds here throughout $\Re s>d$. Consequently $d\ge b$ for that family, while $d\le d_\infty=b$ is already known. This proves equality for every $r$ by monotonicity.
