# What is left after the square correction?

**16 December 2026 · Research draft.** This follows the [original numerical experiment](../../certificates/prime-birth/deleted_primes_clock_drift.py). Its input about the ordinary primes is the [proved Riemann hypothesis](https://math.mit.edu/~drew/shortgrh/). The deductions below are for independent review. No originality claim is made.

## 1. Two ways to correct a rule

Fix $1/2<\alpha<1$, $\kappa=1-\alpha$, $\tau=\alpha-1/2$. Start with a target weight $p^{-\kappa}$ for prime $p$. Round the cumulative weights to whole choices with bounded error. The example in the original project rounds down. The choice made at $p$ applies at every one of its powers.

There are two ways to improve the agreement with the target at **all** powers. One can correct the formula for the weight at each prime using powers of $p$ alone. Or one can look at the actual history of earlier prime powers and adjust the next decision accordingly, as in [the whole-prime construction](whole-primes-all-powers.md). This note identifies a difference between these methods.

Measure each appearance at $p^j$ with weight $\log p$. Write
$$
\psi_S(x)=\sum_{p^j\le x,\ p\in S}\log p,\qquad
T_\lambda(x)=\sum_{n\le x} n^{-\lambda}\Lambda(n),\qquad
E_\lambda(x)=T_\lambda(x)-\frac{x^{1-\lambda}}{1-\lambda}\quad(0\le\lambda<1).
$$
Here $\Lambda(n)=\log p$ at $p^j$ and zero otherwise. The target at all powers is $T_\kappa(x)$. Its error $E_\kappa$ has exponent exactly $\tau$, by RH, partial summation and the poles of $-\zeta'/\zeta(s+\kappa)$ on $\Re s=\tau$.

**Result.** The original half-square correction removes the largest drift. A further explicit correction, (6) below, removes **all** the positive real power trends in $\psi_S-T_\kappa$. For every bounded rounding of that formula,
$$
\boxed{\quad
\psi_S(x)-T_\kappa(x)=E_\kappa(\sqrt x)
+O_{\alpha,\epsilon}\big(x^{u+\epsilon}\big),\qquad
u=\max\{\tau/3,\ 1/4-\kappa\}<\tau/2 .
\quad}
\tag{1}
$$
Constants throughout may also depend on the rounding bound and finitely many initial choices. Thus the remaining error has exact exponent $\tau/2$. It contains a second copy of the original weighted fluctuation, evaluated at $\sqrt x$. The frequency in $\log x$ is halved. The history-dependent rule instead gives $\psi_S-T_\kappa=O(\log x)$.

The limitation in (1) is specific to the power expansions considered below. There is no claim that a general formula depending on $p$ cannot access history. A sufficiently elaborate function of $p$ could itself encode an entire list.

## 2. The calculation for a general power expansion

Suppose $q_p\in[0,1]$ and $|\pi_S(x)-\sum_{p\le x}q_p|\le C$, where $\pi_S$ counts the primes of $S$. We allow targets with an expansion
$$
q_p=\sum_{a>0} c_a p^{a-1}\quad\text{in the following sense.}
$$
There is a leading coefficient $c_\alpha=1$. Other exponents lie in $(0,1/2]$. For every $\delta>0$ there are finitely many exponents $a>\delta$, and after their terms are removed the remainder is $O_\delta(p^{-1+\delta})$. The equality denotes the expansion, without requiring an infinite series to converge to $q_p$.

For $t>0$ define the locally finite coefficients
$$
b(t)=\sum_{\substack{a,j,h\\ t=(1-h(1-a))/(jh)}}
 \frac{c_a\mu(h)}{jh},\qquad j,h\ge1 ,
\tag{2}
$$
using the Möbius function $\mu$. For each $\delta>0$ there are only finitely many terms with $t>\delta$ since $t\le a/j$ and $h<1/(1-a)$. The leading coefficient $b(\alpha)$ is 1.

For every $\epsilon>0$ the following expansion holds. One may take any fixed $0<\delta<\epsilon/2$.
$$
\begin{aligned}
\psi_S(x)
={}&\sum_{t>\delta} b(t)\frac{x^t}{t}\\
&+\sum_{\substack{j,h\ge1\\(1/2-h\kappa)/(jh)>\delta}}
 \mu(h) E_{h\kappa}\big(x^{1/(jh)}\big)
+O_\epsilon(x^\epsilon).
\end{aligned}
\tag{3}
$$
The first sum depends on the correction. The second is forced by the leading exponent alone. This separates a list of real trends from rescaled copies of the prime fluctuations. It is an expansion to any specified positive power of precision. There is no passage to an infinite sum of error terms at fixed $x$.

### Proof of (3)

For each $j$, partial summation of the bounded rounding discrepancy up to $x^{1/j}$ against $\log p$ costs $O(\log x/j)$. Summing through $\log_2 x$ costs $O(\log x\log\log(3x))$. Replacing the profile by its terms $a>\delta$ costs $O_\delta(x^\delta\log^2(2x))$ by summation over all integers and powers.

For $\lambda>0$, the exact inversion
$$
\sum_{p\le y}p^{-\lambda}\log p
=\sum_{h\ge1}\mu(h)\,T_{h\lambda}(y^{1/h})
\tag{4}
$$
follows by collecting each $p^k\le y$ with its coefficient $\sum_{h\mid k}\mu(h)$. For fixed $0<\lambda<1$, partial summation under RH gives
$$
E_\lambda(y)=O_\lambda\big((1+y^{1/2-\lambda})\log^3(2y)\big).
\tag{5}
$$
For $\lambda\ge1$ just use $T_\lambda(y)\ll\log^2(2y)$ uniformly.

Apply (4) with $\lambda=1-a$ and $y=x^{1/j}$. The terms with $h(1-a)\ge1$ contribute only powers of logarithms, as do the errors when $h(1-a)\ge1/2$ but $<1$. In the main term for $h(1-a)<1$ the factor is $x^t/(1-h(1-a))=x^t/(jht)$. This gives (2). Only $a=\alpha$ can give $h(1-a)<1/2$. Its remaining terms are exactly the second row of (3). All discarded terms with exponent at most $\delta$ cost $O_\delta(x^\delta\log^C(2x))$ for a fixed $C$, since there are $O(\log^2 x)$ relevant pairs and only finitely many possible $h$ with $h(1-a)<1$. This proves (3).

For the claim on $E_\kappa$, the Mellin transform of $T_\kappa$ is $-\zeta'(s+\kappa)/(s\zeta(s+\kappa))$ initially on $\Re s>\alpha$. Subtract the simple real pole from the main term. A bound $O(x^b)$ with $b<\tau$ would give a holomorphic extension through any point $\tau+i\gamma$ coming from a nontrivial zeta zero, impossible because its multiplicity is positive. This proves exactness.

## 3. The original square correction and the next term

Take $q_p=p^{\alpha-1}-c p^{\alpha/2-1}$ away from finitely many small primes, and use any bounded rounding. At $t=\alpha/2$ the coefficient in (2) is $1/2-c$. In particular
$$
\psi_S(x)-T_\kappa(x)=\frac{1-2c}{\alpha}\,x^{\alpha/2}+o(x^{\alpha/2}).
$$
At $c=1/2$ the next real term comes from the cube ($j=3,h=1$) or the Möbius subtraction of squares in (4) ($j=1,h=2$). Precisely,
$$
\psi_S(x)-T_\kappa(x)\sim
\begin{cases}
x^{\alpha/3}/\alpha,& 1/2<\alpha<3/4,\\
-x^\tau/(6\tau),&\alpha=3/4,\\
-x^\tau/(2\tau),&3/4<\alpha<1.
\end{cases}
$$
At $\alpha=3/4$ both terms are present and $1/3-1/2=-1/6$. The rescaled errors after removal of $T_\kappa$ are smaller by a power in every case. This is a statement about the weighted occurrences of primes and powers. For the difference of halves of the **surviving integer count**, the change in local average at $c=1/2$ was established [separately](equal-prime-counts-different-integer-errors.md). The signs of the two measurements should be distinguished.

## 4. Removing all additional real powers

One choice of profile is
$$
\boxed{\displaystyle
q_p^{\,*}=\frac{1}{p}\sum_{r\ge1}\frac{\mu(r)}r
  (p^{\alpha/r}-1)
-\sum_{\substack{h\ge2\\ 1/h>\kappa}}
 \frac{\mu(h)}h\,p^{1/h-\kappa-1}.}
\tag{6}
$$
Set any finitely many exceptional weights separately so that $0\le q_p^*\le1$. Its leading term is $p^{-\kappa}$, so such exceptions are finite. The first series converges absolutely since $p^{\alpha/r}-1\ll_p 1/r$. The tail after $R$ terms is $O_\alpha(p^{\alpha/(R+1)}\log p/R)$ before division by $p$. This proves the expansion property by choosing $R$ large, then collecting equal exponents. By expanding the exponential, the first series before division by $p$ is
$$
\sum_{l\ge1}\frac{(\alpha\log p)^l}{l!\,\zeta(l+1)}.
$$
This is the familiar [Gram series for the Riemann prime-counting function](https://mathworld.wolfram.com/RiemannPrimeCountingFunction.html) minus 1. The second, finite sum has a different role.

In (2) the terms $a=\alpha/r$ with $h=1$ at $t=\alpha/n$ together give
$$
\frac1n \sum_{r\mid n}\mu(r)=\mathbf1_{n=1}.
$$
The remaining positive real terms with $h\ge2$ can come only from $a=\alpha$. At $t=(1/h-\kappa)/j$ their coefficient is $\mu(h)/(jh)$. The corresponding term in the second sum of (6), with exponent $a=1/h-\kappa$ and first inversion index, cancels it. This argument adds coefficients before deciding whether any coincidences occur, and is valid also at rational $\alpha$.

Consequently only $b(\alpha)=1$ remains. Formula (3) has first fluctuation $E_\kappa(x)$, second $E_\kappa(\sqrt x)$ and every other exponent at most $\max(\tau/3,1/4-\kappa)$. This proves (1). In fact once the leading term is fixed, (2) determines the lower power coefficients that remove all real trends uniquely within the expansion class. The difference of two successful expansions, if nonzero, has a largest exponent, and the first term in (2) at that exponent could not be canceled by any smaller term.

## 5. Why rescaled zero frequencies persist

There is a parallel exact statement in the complex plane, which also explains the limits of this correction. As before let $Z_S(s)$ be the Dirichlet series of the integers surviving deletion of every multiple of every selected prime.

**Claim.** For every bounded rounding and every profile in §2, $Z_S'/Z_S$ extends meromorphically to $\Re s>0$. Apart from the contribution of $\zeta'/\zeta(s)$, the nonreal poles there occur according to the following rule. For each nontrivial zeta zero $\rho=1/2+i\gamma$ of multiplicity $m_\rho$, place a residue
$$
-\frac{\mu(h)}{jh}m_\rho
\quad\text{at}\quad
s=\frac{\rho-h\kappa}{jh},\qquad
j,h\ge1,\quad h\kappa<1/2.
\tag{7}
$$
Add coincident residues, omitting zero totals. The real poles contributed by the profile have residues $b(t)$ from (2). In particular $\Re s=0$ is a natural boundary for meromorphic continuation of the logarithmic derivative. No meromorphic continuation of $Z_S$ through an open piece of that boundary is possible either. This assertion contrasts the power expansions of §2 with the history-dependent rules in [the whole-prime note](whole-primes-all-powers.md), which have no such extra nonreal singularities in $\Re s>0$.

**Proof.** In $\Re s>1$,
$$
\frac{Z_S'}{Z_S}(s)
=\frac{\zeta'}{\zeta}(s)+\int_{1^-}^\infty x^{-s}d\psi_S(x).
$$
Replace $\psi_S$ by its bounded-rounding expansion from the proof of (3), **before** replacing $T_\lambda$ by its main term. For any fixed $\sigma_0>0$ retain the finitely many terms with $(1-h(1-a))/(jh)>\sigma_0/2$, choosing the profile expansion to higher precision. The remaining cumulative error is $O_{\sigma_0}(x^{3\sigma_0/4})$ by the same bounds. Its Mellin integral is therefore analytic on $\Re s>\sigma_0$. The retained terms contribute
$$
-\sum_{a,j,h} c_a\mu(h)\frac{\zeta'}{\zeta}\big(jh s+h(1-a)\big).
$$
This proves the continuation and the residues. The underlying classical Möbius inversion is also used for the [ordinary prime zeta function](https://mathworld.wolfram.com/PrimeZetaFunction.html).

To check there really is accumulation without cancellation, take $j$ along sufficiently large primes and use $h=1$. For $h'\ge2$ with $h'\kappa<1/2$, coincidence of real parts would require the integer $j'h'$ to equal
$$
j\frac{1/2-h'\kappa}{1/2-\kappa}.
$$
There are finitely many fixed ratios, all strictly between zero and one. Irrational ratios never work, and a rational ratio would require its reduced denominator to divide the prime $j$. Thus all these coincidences are avoided for sufficiently large prime $j$. The real part $\tau/j$ also differs from $1/2$. For any fixed real $v$ one can choose zeros with $\gamma/j\to v$ by the Riemann–von Mangoldt count, using conjugates for negative $v$ and a fixed zero for $v=0$. For example every fixed positive relative neighborhood of $jv$ for $v>0$ eventually contains a zero. The nonvanishing residues $-m_\rho/j$ therefore accumulate at every point $iv$ of the boundary. The logarithmic derivative of any meromorphic extension of a branch of $Z_S$ would itself be meromorphic, contradicting this accumulation.

## 6. What the integer average sees after the correction

For $D(x)=N_S(x)-2N_S(x/2)$ take the Gaussian average $A(y)$ in [§6 of the frequency note](whole-prime-spectrum-and-counts.md), with $X=e^y$ and log width $y^{-\nu}$. Its Mellin factor is $F(s)=(1-2^{1-s})Z_S(s)/s$. The following refinements use the same contours as that note and the [earlier drift calculation](equal-prime-counts-different-integer-errors.md).

* For the profile (6) and $0<\nu<2\alpha-1/2$, the average has exact exponent $\tau$. It has excursions of both signs at size $X^\tau(\log X)^{m-1}$ for every multiplicity $m$ of a zeta zero, in the sense of the two unbounded sequences in Theorem C of the frequency note.
* For the original $c=1/2$ profile with $1/2<\alpha<3/4$, put $t=\alpha/3$. If $0<\nu<1$, then
$$
A(y)\sim \frac{K}{\Gamma(-1/3)}X^t(\log X)^{-4/3},\qquad
K=\lim_{s\downarrow t}(s-t)^{-1/3}F(s)<0.
$$
Thus the next drift in this convention is positive.
* For the original $c=1/2$ profile with $3/4\le\alpha<1$ and $0<\nu<2\alpha-1/2$, the exponent is $\tau$ with the same two-sided excursions as in the first case. A weaker real singularity at $\tau$ coexists with the nonreal poles. It does not prescribe a fixed sign.

Here are the analytic details needed to apply those contours. Split the logarithm of $Z_S$ into $\log\zeta(s)$, the prime-weight part and the bounded rounding discrepancy. The latter, integrated against $-\log(1-u^{-s})$, is analytic on $\Re s>0$ and has bound $O_{\sigma_0}((2+|\Im s|)^{1-\sigma_0/\alpha})$ on $\sigma_0\le\Re s\le2$, $0<\sigma_0<\alpha$, by the split at $(2+|\Im s|)^{1/\alpha}$ in the earlier drift calculation.

On any such fixed strip the prime-weight part, up to a bounded analytic remainder, is a finite sum
$$
-\sum_{a,j,h}\frac{c_a\mu(h)}{jh}\log\zeta\big(jhs+h(1-a)\big).
$$
To see this first approximate the profile with remainder $O(p^{-1+\sigma_0/2})$, then expand the Euler logarithm in $j$ and apply $\sum_p p^{-z}=\sum_h \mu(h)\log\zeta(hz)/h$ initially on $\Re z>1$. Discard large $j$ and $h$ by absolute convergence, since $\Re(jhs+h(1-a))\ge jh\sigma_0$ and $\log\zeta(u+it)=O(2^{-u})$ for $u\ge2$. The formula has the branches fixed on the original convergence half-plane.

In the first and third cases take $\sigma_0$ just below $\tau$. Only the $j=h=1$, $a=\alpha$ factor has zeros of its zeta argument in that strip among the shifted factors. Its reciprocal has ordinary poles at $\tau+i\gamma$. The other shifted factors have real parts of their arguments strictly greater than $1/2$, giving polynomial bounds away from their real singularities. Integer real orders are regular zeros here. The only possible nonintegral real order remaining on this strip is at $\tau$ in the third case, equal to $-1/6$ at $\alpha=3/4$ and $-1/2$ above it. Use the right line $\tau+\eta$ for the upper bound in Theorem C and the small rectangle there for each nonreal pole. For the Laplace transform near the real point $\tau$, a cut to the left with order $-d$, $d=1/6$ or $1/2$, adds an integrable contribution bounded in the original $y$-variable by
$$
O\left(e^{\tau y}\int_0^\eta e^{-uy}u^{-d}\,du\right)=O(e^{\tau y}y^{d-1}).
$$
Consequently at $\tau+a$ the transform is $O(1+a^{-d})$ as $a\downarrow0$, which vanishes after multiplication by $a^m$ for $m\ge1$. The two-sign argument is unchanged.

In the second case $\sigma_0$ may be taken just below $t=\alpha/3>\tau$. The only real nonintegral order there is $1/3$ at $t$ and there are no nonreal poles of the shifted factors on the strip. The contour estimate requires $2\nu\lambda/(2-\lambda)<1$ with $\lambda=1-\sigma_0/\alpha$, possible when $\nu<1$. The jump on the real cut gives exactly the gamma coefficient as in [§5 of the earlier drift note](equal-prime-counts-different-integer-errors.md). To see the sign, $Z_S$ has a simple pole of positive residue at 1, a simple zero at $\alpha$ and no other real zeros or poles to the right of $t$. Thus just to the right of $t$ it is positive, and $(1-2^{1-s})/s$ is negative.

[Exact coefficient checks](../../certificates/prime-birth/prime_power_corrections.py) · [Bounded error using the actual history](whole-primes-all-powers.md) · [The raw count and the averaged count](whole-prime-spectrum-and-counts.md)
