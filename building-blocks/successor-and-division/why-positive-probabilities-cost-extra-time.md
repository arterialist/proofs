# Why positive probabilities cost extra time

**17 December 2026 · Proposed asymptotic theorem for review.** We give a short route via the [externally checked Riemann hypothesis](https://math.mit.edu/~drew/shortgrh/) and a second route in §6 that dispenses with it for the qualitative result. It is separate from a proof of RH. A short analytic argument gives a strict inequality. An optional interval calculation gives a very small explicit improvement. No priority, formal verification or independent review is claimed.

## 1. Statement

A common random integer delay must be uniform modulo every $k\le D$. Let $S(D)$ be the shortest possible span of its support. The [clock and polynomial correspondence](the-shortest-fair-random-delay.md) gives the following equivalent formulation. Write
$$
 P_D(z)=\prod_{k=2}^D\Phi_k(z),\qquad m_D=\deg P_D=\sum_{k=2}^D\varphi(k).
$$
Here $\Phi_k$ is the $k$th cyclotomic polynomial. Then $S(D)$ is the least degree of a nonzero polynomial with **nonnegative real coefficients** divisible by $P_D$. With signed coefficients the minimum is $m_D$. Our proposed result is
$$
 \boxed{\qquad \liminf_{D\to\infty}\frac{S(D)-m_D}{D^2}>0.\qquad}\tag{1}
$$

There is a difference between finding a negative coefficient in one example and proving (1). We have to rule out *every* multiplier of sufficiently small proportional degree, including multipliers with very large, negative or nonintegral coefficients. The argument has two parts. The zeta zeros force an exponential drop at a fixed scaled radius. Positivity then stops a low-degree polynomial from repairing the drop.

In particular $P_D$ has a negative coefficient for **every sufficiently large** $D$. The threshold is not estimated. This also concerns the sine coefficients in a [question about consecutive cyclotomic polynomials](https://math.stackexchange.com/questions/1665576/any-formul%C3%A6-for-products-of-consecutive-cyclotomic-polynomials). The existing answer there uses the Mertens function to discuss a failure of unimodality. For $D\ge2$, $(z-1)P_D$ is anti-reciprocal of even degree and the sine coefficients in that question are its upper-half coefficients. If these were all nonnegative, its lower-half coefficients would all be nonpositive. Negating their successive partial sums gives the lower half of $P_D$, and symmetry would make all of $P_D$ nonnegative. Thus the proposed eventual conclusion also rules out that positivity for every sufficiently large index. A finite instance needs no asymptotic argument.

## 2. A limit on a shrinking circle

Let $M(x)=\sum_{j\le x}\mu(j)$. We use the classical consequence of RH,
$M(x)=O_\epsilon(x^{1/2+\epsilon})$ for every $\epsilon>0$. For the explicit variant in §5 we give the much weaker power estimate it needs directly.

Factoring $1-z^n$ and using Möbius inversion gives, for $|z|<1$,
$$
 P_D(z)=\frac{1}{1-z}\prod_{j=1}^D (1-z^j)^{M(D/j)}.\tag{2}
$$
The factor for the first cyclotomic order in this inversion is $1-z$. All the factors are positive on the positive real radius.

For $a>0$ define
$$
 F(a)=\int_0^1 M(1/x)\log(1-e^{-ax})\,dx,\qquad
 H(a)=\int_0^1 |M(1/x)|\big(-\log(1-e^{-ax})\big)\,dx .
$$
For fixed $a$, (2) gives
$$
 \frac1D\log P_D(e^{-a/D})\longrightarrow F(a),\qquad
 \liminf_{D\to\infty}\frac1D\min_{|z|=e^{-a/D}}\log|P_D(z)|\ \ge -H(a). \tag{3}
$$
For the second inequality use $|\log|1-z^j||\le-\log(1-|z|^j)$ and $|1-z|\le2$. Each convergence needed is an ordinary Riemann sum away from zero. Near zero a bound $|M(y)|\ll y^\alpha$ with any fixed $\alpha<1$ gives an integrable majorant $C_a x^{-\alpha}(1+|\log x|)$ also controlling the right-endpoint sums by monotonicity. The separate $1/(1-z)$ term costs at most $O_a(\log D)$ in the real log and at most $\log 2$ for the lower bound. Dominated convergence gives $H(a)\to0$ as $a\to\infty$.

## 3. A sign change forced by one zero

For $0<\Re s<1/2$ the Mellin transform is
$$
 \int_0^\infty a^{s-1}F(a)\,da
   =K(s):=-\frac{\Gamma(s)\zeta(s+1)}{(1-s)\zeta(1-s)}. \tag{4}
$$
Indeed expanding the logarithm and integrating first in $a$ gives the factor $-\Gamma(s)\zeta(s+1)$ and the remaining integral is
$$
 \int_0^1 M(1/x)x^{-s}\,dx
  =\int_1^\infty M(t)t^{s-2}\,dt
  =\frac1{(1-s)\zeta(1-s)} .
$$
Absolute integrability of the double integral follows by using $H$ and the RH bound with $\epsilon<1/2-\Re s$. The last identity holds first for $\Re s<0$ by absolute convergence of the reciprocal zeta series, then by analytic continuation of the integral. The apparent singularity at $s=0$ in the reciprocal zeta factor is removable.

Take any zero $\rho=1/2+i\gamma$ with $\gamma\ne0$. If $F$ were eventually of one sign, the absolute integrals $\int_0^\infty a^{\sigma-1}|F(a)|\,da$ would stay bounded as $\sigma$ increases to $1/2$. In fact $K(\sigma)$ has a finite limit, since $\zeta(1/2)\ne0$ by the alternating series, and the contribution from an initial bounded interval stays bounded by the estimate $F(a)=O(1+|\log a|)$ at zero. But $K(\sigma-i\gamma)$ is bounded by those absolute integrals and must blow up, since (4) has a pole at $1-\rho$. Neither gamma nor $\zeta(2-\rho)$ vanishes. This contradiction does not require a simple zero.

In particular there exists a fixed $a>0$ with $F(a)<0$. We need only one. By §2 choose a fixed $b>a$ so large that $H(b)<-F(a)$.

## 4. Every positive multiple pays for the drop

Write a candidate as $Q=P_D R$ where $Q$ is nonzero with nonnegative real coefficients. Let $s_D=\deg R$, $r=e^{-a/D}$ and $u=e^{-b/D}<r$. On $|z|=u$ we have
$$
 |R(z)|\le\frac{Q(r)}{\min_{|w|=u}|P_D(w)|}.
$$
This follows from $|Q(z)|\le Q(u)\le Q(r)$. The maximum modulus principle applied to $z^{s_D}R(1/z)$ gives
$$
 \frac{Q(r)}{P_D(r)}=|R(r)|\le (r/u)^{s_D}\max_{|z|=u}|R(z)|.
$$
Cancel the strictly positive $Q(r)$, take logs, divide by $D$ and use (3). Uniformly over choices of multiplier we obtain
$$
 \boxed{\quad \liminf_{D\to\infty}\frac{S(D)-m_D}{D^2}
       \ \ge\ \frac{-H(b)-F(a)}{b-a}>0.\quad}\tag{5}
$$
This proves the qualitative claim, with no numerical zero-spacing test, independence assumption or restriction on the signs of $R$.

The argument applies to any sequence of real polynomials with positive real values at the chosen radii, no zeros on the inner circle, and a strict separation as in (3). The arithmetic in this instance is what forces that separation.

## 5. An optional explicit lower bound

The following estimates make the separation concrete. Their constants are deliberately loose. They give a positive number so small that it is **not a practical estimate of the loss**. This section uses the external RH result, standard complex analysis and the [finite interval check](../../certificates/prime-birth/check_delay_gap.py).

### A global power bound with constants

For $4/5\le\sigma\le17/16$ we first establish
$$
 |1/\zeta(\sigma+it)|\le10^{10}\max(1,|t|)^{7/4} . \tag{6}
$$
Let $h(z)=(z-1)\zeta(z)/(z+1)$, filling in the pole. In the open disk centered at $17/16+it$ of radius $9/16$, $h$ is analytic and zero-free by RH. The elementary integral formula $\zeta(z)=z/(z-1)-z\int_1^\infty\{u\}u^{-1-z}\,du$ gives
$|h(z)|\le1+2|z|\le8\max(1,|t|)=A$. At the center, $|h|\ge1/(33\cdot17)$ using the absolutely convergent reciprocal zeta series and $\zeta(17/16)\le17$. Apply the disk Harnack inequality to $\log(A/|h|)$. At distance at most $21/80$ the factor is at most $(45+21)/(45-21)=11/4$. Since $|1/\zeta|\le1/|h|$, we obtain (6) from $561^{11/4}8^{7/4}<10^{10}$.

For $x\ge1$ let
$$
 U(x)=\frac12\sum_{n\le x}\mu(n)(x-n)^2
     =\frac1{2\pi i}\int_{\Re s=17/16}\frac{x^{s+2}}{s(s+1)(s+2)\zeta(s)}\,ds .
$$
The integral follows by Mellin inversion of the quadratic cutoff, whose transform is $1/(s(s+1)(s+2))$ on the unit interval. Shift to $\Re s=4/5$ using (6), with horizontal integrals tending to zero. The denominator outside the zeta factor is at least $(4/5)\max(1,|t|)^3$. Integrating $\max(1,|t|)^{-5/4}$ gives 10 over the whole real line. Thus $|U(x)|\le10^{11}x^{14/5}$.

Put $v=x^{14/15}$. The second forward difference of $U$ divided by $v^2$ is the average of $M(x+y+z)$ on $[0,v]^2$, since $U''=M$ almost everywhere and $U'$ is locally absolutely continuous. It differs from $M(x)$ by at most $2v+1$. As $x+2v\le3x$ this gives
$$
 |M(x)|\le10^{14}x^{14/15},\qquad
 H(b)\le10^{14}\Gamma(1/15)\zeta(16/15)b^{-1/15}.
$$
For the last bound extend the scaled positive integral to infinity. The factors $\Gamma(1/15)$ and $\zeta(16/15)$ are each at most 16, by splitting the gamma integral at one and using the integral test for zeta. In particular $H(10^{600})<3\cdot10^{-24}$.

### Locating a negative value of the limiting function

We evaluate $F(a)$ at $a=10^{22}$. This is a **fixed argument of a limiting integral**, without any computation on a clock of that size. Mellin inversion on $\Re s=1/5$ is justified by (4), (6), continuity and the exponential gamma bound below. Move the segment $|\Im s|\le200$ to $\Re s=3/2$. The poles crossed are at $1$ and $1-\rho$ for the zeros in the rectangle. The finite check verifies 79 positive ordinates, their simplicity and that no others occur in this range. Shifting to the right subtracts the residues. The result is
$$
 F(a)=\frac{2\zeta(2)}{a}
 -2\Re\sum_{0<\Im\rho<200}
     \frac{\Gamma(1-\rho)\zeta(2-\rho)a^{\rho-1}}{\rho\,\zeta'(\rho)}
 +E .
$$

Here are absolute bounds on $E$ including the $1/(2\pi)$ integration factor.

* On the strip $1/5\le\sigma\le3/2$ one has
  $|\Gamma(\sigma+it)|\le2^\sigma\Gamma(\sigma)e^{-\pi|t|/3}\le21 e^{-|t|}$, by rotating the gamma integral through angle $\pm\pi/3$ and bounding it separately before and after one. Also $|\zeta(1+s)|\le6$. On the original vertical tails use (6) at $1-s$ and $|1-s|\ge|t|$. With $T=200$ the omitted integrals are bounded by $10^{10}\cdot100 T^2 e^{-T}$ since $\int_T^\infty t^2e^{-t}\,dt=(T^2+2T+2)e^{-T}$.
* At height $T$ the check encloses $\zeta(u+iT)$ for $-1/2\le u\le4/5$ on 333 overlapping or touching intervals and bounds its modulus below by 2. Conjugation supplies the other side. The two horizontal integrals together are bounded by $1000e^{-T}$.
* On the new vertical line the functional equation gives
  $$
  K(s)=-\frac{(2\pi)^s\zeta(s+1)}{2(1-s)\cos(\pi s/2)\zeta(s)} .
  $$
  Use $|\cos(\pi s/2)|\ge e^{\pi |t|/2}/2$, $|1-s|\ge1/2$, $\zeta(3/2)\le3$ and $\zeta(5/2)\le2$. Even integrating over the entire line costs less than $1000 a^{-3/2}$.

Their sum is below $2\cdot10^{-30}$. The [Arb calculation](https://python-flint.readthedocs.io/en/latest/acb.html) at 160 bits gives the following rounded values. The program tests the inequality with the intervals, not these rounded entries.

| Term | Contribution to $F(10^{22})$ |
| --- | ---: |
| Real pole | $+3.28986813\cdot10^{-22}$ |
| First conjugate pair | $-5.40682683\cdot10^{-22}$ |
| Other 78 pairs combined | $+6.11908998\cdot10^{-27}$ |

Consequently $F(10^{22})<-2\cdot10^{-22}$. Inserting these two radii into (5) gives the explicit, highly conservative estimate
$$
 \liminf_{D\to\infty}\frac{S(D)-m_D}{D^2}>10^{-622}.
$$
The calculation uses no simplicity statement beyond the finite list. To repeat it use Python and python-flint 0.9.0 with assertions enabled.

~~~sh
python3 certificates/prime-birth/check_delay_gap.py
~~~

An independent check of the contour bounds and a much more useful quantitative lower estimate would be valuable. The [constructive upper bound](building-a-short-random-delay.md) comes from different methods. Neither argument establishes that $S(D)/D^2$ converges.

## 6. What actually needs RH?

We first found (1) using the estimate from RH in §3. The qualitative result can in fact be separated from RH. The following variant uses only the [classical unconditional decay of the Möbius sum](https://arxiv.org/abs/2208.06141), for which $M(x)\ll x/(1+\log x)^5$ suffices, and the existence of a nontrivial zero. This distinction matters for interpreting what has been unlocked by RH.

Under this estimate the integrable majorant at zero in §2 can be replaced by $C_a/[x(1+|\log x|)^4]$. It is monotone sufficiently near zero, so the same Riemann sums and limits follow. The Mellin transform over $(0,\infty)$ in §3 is no longer available directly. Instead let
$$
 G(s)=\int_1^\infty a^{s-1}F(a)\,da,\qquad
 J(s)=\int_0^1 a^{s-1}\int_0^1 M(1/x)
     \log\!\left(\frac{1-e^{-ax}}{ax}\right)\,dx\,da .
$$
Here $G$ converges absolutely for $\Re s<0$ by the bound $H(1)$ and $J$ is analytic for $\Re s>-1$ by the $O(ax)$ logarithm. For $\Re s<0$ we still have
$$
 A(s)=\int_0^1 M(1/x)x^{-s}\,dx
     =1/((1-s)\zeta(1-s)).
$$
Taking the left-hand limit and derivative at zero using integrable majorants gives $\int M(1/x)\,dx=0$ and $\int M(1/x)\log x\,dx=1$ on $(0,1)$ since $A(s)=-s+O(s^2)$.

For each fixed $x>0$, split the Mellin integral of $\log(1-e^{-ax})$ at $a=1$. Below one, subtract $\log a+\log x$, whose transform on that interval is $-1/s^2+(\log x)/s$. The identity for the integral above one then continues to $-1<\Re s<0$ before integration in $x$. All the separated terms there are integrable against $M(1/x)$ by the logarithmic decay bound. The result is
$$
 G(s)=K(s)-1/s-J(s),\qquad -1<\Re s<0.
$$
The expression on the right is meromorphic on $\Re s>-1$ and analytic along the real interval $(-1,1)$, since the residue of $K$ at zero is one and zeta has no real zeros in $(0,1)$. It has a pole at $s=1-\rho$ for a nontrivial zero $\rho$.

If $F$ were eventually of one sign, remove a bounded initial interval and if necessary negate the integral. This changes continuation only by an entire term and possibly a sign. A Mellin integral of a nonnegative function on $[A,\infty)$, $A\ge1$, cannot have a finite real boundary of convergence where it continues analytically. Indeed expand about a real point just to the left of that boundary, close enough for the Taylor disk to reach past it. The coefficients are integrals with factors $(\log a)^j/j!$. At a real point inside that disk past the boundary, monotone convergence of the nonnegative series implies convergence of the original integral, a contradiction. The possible boundary here is at least zero and no larger than $\Re(1-\rho)<1$ because of the nonreal pole. Analyticity along this whole real interval rules it out.

Thus the sign change and (5) follow without RH. The effective estimate in §5 as given still uses RH. The [weight law for the fair deterministic sample counts](when-fair-observation-counts-are-primes.md#what-rh-tells-us) is an equivalence with RH, a stronger logical connection.
