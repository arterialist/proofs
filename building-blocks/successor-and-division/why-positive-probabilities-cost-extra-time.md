# Why positive probabilities cost extra time

**17 December 2026 · Proposed asymptotic theorem for review.** This version strengthens the bound in [the first draft](https://github.com/arterialist/proofs/blob/017d2631e2e4cc1ed64c8f3d95e6fe68d112041d/building-blocks/successor-and-division/why-positive-probabilities-cost-extra-time.md). A reflection argument removes the need for a very small inner radius. Both the qualitative theorem and the numerical estimate below are independent of RH. The [scale of the obstruction](what-a-delay-bound-hears-in-the-zeta-zeros.md) has a separate equivalence with RH. No priority, formal verification or independent review is claimed.

## 1. Statement

A common random integer delay must be uniform modulo every $k\le D$. Let $S(D)$ be the shortest possible span of its support. The [clock and polynomial correspondence](the-shortest-fair-random-delay.md) gives the following equivalent formulation. Write
$$
 P_D(z)=\prod_{k=2}^D\Phi_k(z),\qquad m_D=\deg P_D=\sum_{k=2}^D\varphi(k).
$$
Here $\Phi_k$ is the $k$th cyclotomic polynomial. Then $S(D)$ is the least degree of a nonzero polynomial with **nonnegative real coefficients** divisible by $P_D$. With signed coefficients the minimum is $m_D$. Our proposed result is
$$
 \boxed{\qquad \liminf_{D\to\infty}\frac{S(D)-m_D}{D^2}>0.\qquad}\tag{1}
$$

There is a difference between finding a negative coefficient in one example and proving (1). We have to rule out *every* multiplier of sufficiently small proportional degree, including multipliers with very large, negative or nonintegral coefficients. The argument has two parts. The zeta zeros force a rise in a rescaled logarithm between two fixed arguments. Positivity then stops a low-degree polynomial from repairing this increase.

In particular $P_D$ has a negative coefficient for **every sufficiently large** $D$. The threshold is not estimated. This also concerns the sine coefficients in a [question about consecutive cyclotomic polynomials](https://math.stackexchange.com/questions/1665576/any-formul%C3%A6-for-products-of-consecutive-cyclotomic-polynomials). The existing answer there uses the Mertens function to discuss a failure of unimodality. For $D\ge2$, $(z-1)P_D$ is anti-reciprocal of even degree and the sine coefficients in that question are its upper-half coefficients. If these were all nonnegative, its lower-half coefficients would all be nonpositive. Negating their successive partial sums gives the lower half of $P_D$, and symmetry would make all of $P_D$ nonnegative. Thus the proposed eventual conclusion also rules out that positivity for every sufficiently large index. A finite instance needs no asymptotic argument.

## 2. A limit on a shrinking circle

Let $M(x)=\sum_{j\le x}\mu(j)$, with $\mu$ the Möbius function. We use the [classical unconditional decay of the Möbius sum](https://arxiv.org/abs/2208.06141) in the weak form $M(x)\ll x/(1+\log x)^5$.

Factoring $1-z^n$ and using Möbius inversion gives, for $|z|<1$,
$$
 P_D(z)=\frac{1}{1-z}\prod_{j=1}^D (1-z^j)^{M(D/j)}.\tag{2}
$$
The factor for the first cyclotomic order in this inversion is $1-z$. All factors are positive on the positive real radius. For fixed $a>0$ let
$$
 F(a)=\int_0^1 M(1/x)\log(1-e^{-ax})\,dx .
$$
Then
$$
 \frac1D\log P_D(e^{-a/D})\ \longrightarrow\ F(a). \tag{3}
$$
Indeed (2) gives ordinary Riemann sums away from zero. Near zero an integrable majorant is $C_a/[x(1+|\log x|)^4]$, monotone there and thus also controlling the right-endpoint sums. The separate $1/(1-z)$ term costs only $O_a(\log D)$ in the logarithm. By dominated convergence $F(a)\to0$ as $a\to\infty$. It is continuous on the positive axis by the same argument.

## 3. A finite inequality for every nonnegative multiple

Write a candidate as $Q=P_D R$ with $Q$ nonzero and coefficientwise nonnegative, and set $s_D=\deg R$. Let $0<v<r<1$ and $u=\sqrt{rv}$. Consider the following function in $|z|\ge u$ including infinity,
$$
 z^{-s_D}R(z)\,P_D(u^2/z).
$$
It is analytic there. On the boundary $u^2/z=\bar z$, so the modulus is $u^{-s_D}|Q(z)|\le u^{-s_D}Q(u)$. Its value at $r$ is positive. The maximum modulus principle, or the disk principle after inversion, gives
$$
 \frac{Q(r)}{P_D(r)}P_D(v)\le (r/u)^{s_D}Q(u)
                           \le (r/u)^{s_D}Q(r).
$$
Take $r=e^{-a/D}$ and $v=e^{-b/D}$ with $0<a<b$. Cancelling $Q(r)$ proves the finite and limiting estimates
$$
\begin{aligned}
 S(D)-m_D&\ge \frac{2D}{b-a}
    \left(\log P_D(e^{-b/D})-\log P_D(e^{-a/D})\right),\\
 \boxed{\displaystyle
 \liminf_{D\to\infty}\frac{S(D)-m_D}{D^2}}
 &\ \ge\ \boxed{\displaystyle\frac{2(F(b)-F(a))}{b-a}} . \tag{4}
\end{aligned}
$$
This works for any real base polynomial positive at $r$ and $v$. It imposes no sign condition on the multiplier. A single strict rise of $F$ now suffices. Taking $b\downarrow a$ also yields the lower bound $2F'(a)$, using differentiation under the integral on compact positive intervals.

## 4. Why a rise must occur

The following gives an analytic proof without evaluating any individual zero. Alternatively §5 gives a pair of arguments with a certified rise.

Set
$$
 A(s)=\int_0^1 M(1/x)x^{-s}\,dx
 =\int_1^\infty M(t)t^{s-2}\,dt
 =\frac1{(1-s)\zeta(1-s)}\qquad(\Re s<0).
$$
The last identity follows by absolute convergence of the reciprocal zeta series. Taking the left-hand limit and derivative at zero using the logarithmic decay bound gives
$$
 \int_0^1 M(1/x)\,dx=0,\qquad
 \int_0^1 M(1/x)\log x\,dx=1 ,
$$
since $A(s)=-s+O(s^2)$. Hence
$$
 F(a)-1=\int_0^1 M(1/x)\log\!\left(\frac{1-e^{-ax}}{ax}\right)dx=O(a)
 \quad (a\downarrow0).
$$

For $-1<\Re s<0$ we obtain
$$
 \int_0^\infty a^{s-1}(F(a)-1)\,da
   = K(s):=-\frac{\Gamma(s)\zeta(s+1)}{(1-s)\zeta(1-s)}. \tag{5}
$$
Indeed the Mellin transform on this strip of $\log((1-e^{-y})/y)$ is $-\Gamma(s)\zeta(s+1)$. To verify this, first transform $\log(1-e^{-y})$ by expanding the logarithm for $\Re s>0$. Subtract $\log y$ on $(0,1)$ and add back its transform $-1/s^2$. This continues to the stated strip, where $-1/s^2$ is the transform of $-\log y$ on $(1,\infty)$. Interchanging the two absolute integrals in (5) is valid because $|\log((1-e^{-y})/y)|$ is $O(y)$ at zero and $O(1+\log y)$ at infinity, and $\int |M(1/x)|x^{-\Re s}\,dx<\infty$.

Let $G(s)=\int_1^\infty a^{s-1}F(a)\,da$. For $-1<\Re s<0$,
$$
 G(s)=K(s)-1/s-\int_0^1 a^{s-1}(F(a)-1)\,da.
$$
This continues meromorphically to $\Re s>-1$. It is analytic along $(-1,1)$ since $K$ has residue 1 at zero and zeta has no real zeros in $(0,1)$ by the alternating series. It has a pole at $1-\rho$ for every nontrivial zeta zero $\rho$. Neither gamma nor $\zeta(2-\rho)$ vanishes.

If $F$ were eventually of one sign, remove a bounded initial interval and negate if needed. This only adds an entire term and possibly changes the sign. A Mellin integral of a nonnegative function on $[B,\infty)$, $B\ge1$, cannot have a finite real boundary of convergence at which it continues analytically. Indeed choose a real center just to the left of that boundary whose Taylor disk crosses it. The coefficients are integrals with factors $(\log a)^j/j!$. At a real point in the disk past the boundary, monotone convergence of the nonnegative series implies convergence of the original integral, a contradiction.

The possible boundary here is at least zero and no larger than $\Re(1-\rho)<1$ for any one nontrivial zero, because a convergent positive integral gives a holomorphic function to the left of its boundary. Analyticity along this whole real interval rules it out. Thus $F$ takes both signs arbitrarily far out, in particular it rises between some two fixed arguments. This proves (1) by (4).

## 5. A finite quantitative estimate without RH

Use $a=349\cdot10^{17}$ and $b=351\cdot10^{17}$. These are arguments of a limiting integral, not device sizes. Mellin inversion of (5) on $\Re s=-1/2$ is valid by continuity and the exponential decay below. Shift the segment $|\Im s|\le T=200$ to $\Re s=3/2$. The [interval calculation](../../certificates/prime-birth/check_delay_gap.py) checks there are 79 positive ordinates in the rectangle, all simple and on the critical line, with the same number of conjugates. We use **no information** about zeros above height 200.

Shifting to the right subtracts the residues. The residue at zero cancels the 1 subtracted in (5), the residue at 1 gives the first term below, and the remaining poles are at $1-\rho$. For $x=a,b$ we get
$$
 F(x)=\frac{2\zeta(2)}{x}
 -2\Re\sum_{0<\Im\rho<T}
     \frac{\Gamma(1-\rho)\zeta(2-\rho)x^{\rho-1}}{\rho\,\zeta'(\rho)}
 +E(x).
$$
Here are bounds for every part of the error, including the inversion factor $1/(2\pi)$.

* On $-1/2\le\sigma\le3/2$, $s=\sigma+it$, $|t|\ge200$, rotate the gamma integral for $s+1$ through angle $\pm\pi/3$. This gives $|\Gamma(s)|\le 24e^{-|t|}/|t|$, since $2^{\sigma+1}\le6$ and $\Gamma(\sigma+1)\le4$ by splitting at one. For the latter integral use $y^{-1/2}$ below one and $y^2e^{-y}$ above. The elementary formula $\zeta(w)=w/(w-1)-w\int_1^\infty\{v\}v^{-w-1}dv$ gives $|\zeta(1+s)|\le4|t|$. Also $|1-s|\ge |t|$.
* On the original vertical tails $|1/\zeta(1-s)|\le\zeta(3/2)\le3$ by absolute convergence. On the two horizontal sides the program verifies $|\zeta(u+iT)|>1$ for $-1/2\le u\le3/2$ using 512 touching intervals and conjugation. Since $|x^{-s}|\le\sqrt{x}$, the two tails and two horizontal sides together cost less than $1000\sqrt{x}\,e^{-T}$ by the preceding bounds.
* On the new vertical line the functional equation gives
  $$
  K(s)=-\frac{(2\pi)^s\zeta(s+1)}{2(1-s)\cos(\pi s/2)\zeta(s)} .
  $$
  Use $|\cos(\pi s/2)|\ge e^{\pi |t|/2}/2$, $|1-s|\ge1/2$, $\zeta(3/2)\le3$ and $\zeta(5/2)\le2$. Even integrating over the entire line costs less than $1000x^{-3/2}$.

The total error at each argument is below $5\cdot10^{-27}$. The [Arb calculation](https://python-flint.readthedocs.io/en/latest/acb.html) at 160 bits gives these rounded values, in units of $10^{-20}$. The inequalities are tested using the enclosures, without rounding to this table.

| Term | At $a$ | At $b$ |
| --- | ---: | ---: |
| Real pole | 9.42655626 | 9.37284369 |
| First conjugate pair | −0.07683136 | −0.00115832 |
| Other 78 pairs combined | 0.00001059 | 0.00001027 |
| Sum before contour error | 9.34973549 | 9.37169564 |

In particular $F(a)<9.34974\cdot10^{-20}$ and $F(b)>9.37169\cdot10^{-20}$. Substitution in (4) gives
$$
 \boxed{\quad\liminf_{D\to\infty}\frac{S(D)-m_D}{D^2}>2.195\cdot10^{-39}.\quad} \tag{6}
$$
This is a much stronger lower bound than in the first draft, yet still **far too small to predict the extra delay in an instrument**. A useful lower constant and even the existence of a limit remain open in this analysis. The independent [constructive upper bound](building-a-short-random-delay.md) has a different proof.

Use python-flint 0.9.0 with assertions enabled to repeat the finite part.

~~~sh
python3 certificates/prime-birth/check_delay_gap.py
~~~

The [companion note](what-a-delay-bound-hears-in-the-zeta-zeros.md) examines the scale-dependent lower bound in (4). Its decay is equivalent to RH. The existence of a single positive value in (6) is much weaker. This distinction is important in assessing what RH itself contributes.
