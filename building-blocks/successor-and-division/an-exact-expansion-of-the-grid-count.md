# An exact expansion of the grid count

**17 December 2026 · Derivation for independent review.** This extends [the integer measurement](the-same-zero-in-every-dimension.md) from a test for each individual zero to a formula for the whole signal. It uses established contour estimates and specifies how to sum the terms. There is no assumption that all zeros are simple or that their contributions converge absolutely. The [numerical test](the-waves-predicted-the-misses-too.md) uses only a finite number of numerically isolated simple zeros. No priority claim.

## The question

If two instruments play the same notes, they can still sound different because each note can start at a different point in its cycle and be louder or softer. That is the situation for the grid counts. Knowing which frequencies to look for was too little to explain the [failures of the short Fourier test](what-the-integer-grids-revealed.md). Can we predict the size, phase and smooth background as well?

## 1. Statement

Take an integer $d\ge2$. Let $A_d(n)$ count index $n$ subgroups of $\mathbb Z^d$ free of a common scale. Use $r=d^2$ and write $Q_d(z)=\prod_{j=0}^d(1-2^j z)=\sum_i c_i z^i$. Put
$$
 F_d(X)=\sum_{i=0}^{d+1}c_i\sum_{n\ge1} A_d(n)(1-2^i n/X)_+^r,\quad
 K_d(s)=\frac{r! Q_d(2^{-s})}{\prod_{j=0}^r(s+j)},\quad
 T_d(s)=K_d(s)\frac{\prod_{j=0}^{d-1}\zeta(s-j)}{\zeta(ds)} .
$$
Here $u_+=\max(u,0)$. The original Mellin integral on any line $\Re s>d$ is absolutely convergent and gives $F_d(X)$ by inversion. This follows directly from [the triangular count and beta integral](the-same-zero-in-every-dimension.md#5-the-continuous-transform).

**Proposed identity.** There is a sequence $H_\nu\to\infty$, independent of $X$, for which, throughout
$$
 X\ \ge\ L_d=\frac{2^{d+1}}{d^d},
$$
one has the locally uniform expansion
$$
 \boxed{\displaystyle
 F_d(X)=B_d^-(X)+\lim_{\nu\to\infty}\sum_{|\Im\rho|<H_\nu}
       \operatorname*{Res}_{s=\rho/d}\big(T_d(s)X^s\big).}           \tag{1}
$$
Sum once per distinct nontrivial zero $\rho$, including its conjugate separately. A removable pole has residue zero. $B_d^-(X)$ is the absolutely convergent sum of residues of the same integrand at **negative real** poles, specified in Section 2. For $d=2$ the threshold is 2. For every $d\ge3$ it lies below 1, so the expansion even describes a short interval where the count is identically zero.

The formula with residues follows from contour estimates alone. The [external RH theorem](https://math.mit.edu/~drew/shortgrh/) puts the nonreal terms on a common scale. When $\rho=1/2+i\gamma$ is simple, its term after division by $X^{1/(2d)}$ is
$$
 a_d(\rho)e^{i\gamma\log X/d},\qquad
 a_d(\rho)=K_d(\rho/d)\frac{\prod_{j=0}^{d-1}\zeta(\rho/d-j)}
                                  {d\zeta'(\rho)}.                 \tag{2}
$$
The conjugate adds the complex conjugate of this contribution. An order $h$ pole gives the exponential times a polynomial of degree $h-1$ in $\log X$, obtained by multiplying the Laurent principal part by the exponential series. The [noncancellation argument](the-same-zero-in-every-dimension.md#5-the-continuous-transform) ensures full order under RH.

## 2. The real correction

There is no pole at a positive integer because $Q_d(2^{-s})$ vanishes there for $1\le s\le d$. Its zero at zero removes the kernel pole there. The pole of $\zeta(ds)$ causes no singularity. It remains to inspect negative integers and the trivial denominator zeros.

* In dimension two, at $s=-k$ with $k\ge1$, exactly one numerator zeta has a simple zero. This cancels the simple zero in the denominator. The four simple kernel poles give
$$
 B_2^-(X)=\sum_{k=1}^4(-1)^k\binom4k Q_2(2^k)
 \frac{\zeta'(-k-j)\zeta(-k-1+j)}{2\zeta'(-2k)}X^{-k},
 \qquad j=k\bmod 2\ \text{in each term}.                           \tag{3}
$$
The coefficient of $X^{-1}$ is $-7/2$. Its effect near the start of the experiment is large.
* For $d\ge3$ there is no pole at any negative integer $-k$. At even $k$ there are at least two numerator zeros, enough to remove both a denominator zero and a potential kernel pole. At odd $k$ there are $\lfloor d/2\rfloor$ numerator zeros. Only for even $d$ is there a denominator zero then, and in that case $\lfloor d/2\rfloor\ge2$. The remaining poles are the nonintegral $s=-2n/d$, $n\ge1$. All are simple and
$$
 B_d^-(X)=\sum_{\substack{n\ge1\\d\nmid 2n}}
 K_d(-2n/d)\frac{\prod_{j=0}^{d-1}\zeta(-2n/d-j)}
                    {d\zeta'(-2n)}X^{-2n/d}.                       \tag{4}
$$

## 3. First move the contour to a fixed negative line

Use the good heights estimate of Ramachandra and Sankaranarayanan as stated in [Goldston and Suriajaya, equations (3.6)–(3.7)](https://arxiv.org/pdf/2007.16099#page=7). At heights $H_\nu$ tending to infinity it yields
$$
 \left|\frac1{\zeta(u+iH_\nu)}\right|\ll_{B,\eta}
 H_\nu^{-\max(1/2-u,0)+\eta}\qquad(-B\le u\le B).
$$
The underlying selection only needs the fixed strip $1/2\le u\le2$. Extension to any fixed strip uses the functional equation and absolute convergence to the right. We can therefore use the same sequence as we increase the width of the rectangle.

For a fixed large $A=(2m+1)/d$, use vertical lines $-A,d+1$ and horizontal sides at $\pm H_\nu/d$. On the horizontal sides with $0\le\sigma=\Re s\le d+1$, elementary estimates give a bound $O((1+|\Im s|)^{d(d+1)/2+d\eta})$ for the numerator. Indeed $\zeta(u+it)\ll(1+|t|)^{\max(1-u,0)+\eta}$ uniformly in fixed strips by truncation or convexity and the functional equation. For $-A\le\sigma\le0$ the numerator costs at most $O((1+|\Im s|)^{d^2/2-d\sigma+d\eta})$ by the functional equation and the logarithmic bound at real part one. The reciprocal denominator then supplies exponent $d\sigma-1/2+\eta$. Since the kernel contributes $-d^2-1$ throughout the fixed strip, both horizontal integrals tend to zero, uniformly for $X$ in compact subsets of $(0,\infty)$. The left line is absolutely integrable as detailed next. Taking $\nu\to\infty$ first gives (1) with only the real residues to the right of $-A$ and a remaining vertical integral.

## 4. Why the remaining integral disappears

Apply the functional equation in the form
$$
 \zeta(s)=2^s\pi^{s-1}\sin(\pi s/2)\Gamma(1-s)\zeta(1-s).
$$
In the quotient of zetas all the factors $2^s$ and $\pi^s$ cancel up to a dimension-dependent constant. The right-side zeta factors stay uniformly bounded, including the reciprocal, once $A$ is large. On $s=-A+it$ the denominator sine has magnitude $\cosh(\pi dt/2)$, so the quotient of the $d$ sines by it is bounded. Write $z=-s$. Uniform [Stirling estimates](https://dlmf.nist.gov/5.11) in the closed right half-plane give
$$
 \frac{\prod_{j=0}^{d-1}\Gamma(z+1+j)}{\Gamma(dz+1)}
 =(2\pi)^{(d-1)/2}d^{-dz-1/2}z^{(d^2-1)/2}(1+O_d(1/|z|)).
$$
The rational part of the kernel is $O_d(|z|^{-d^2-1})$ and its polynomial is $O_d(2^{(d+1)A})$. Combining these estimates bounds the integral in absolute value by
$$
 C_d(L_d/X)^A\int_{-\infty}^{\infty}
  (A^2+t^2)^{-(d^2+3)/4}\,dt
 =O_d\left((L_d/X)^A A^{-(d^2+1)/2}\right).
$$
This tends to zero even at equality. At each sufficiently far negative nonintegral pole the identical estimates for the residue apply with $A=2n/d$, replacing the reciprocal sine by its residue of magnitude $2/(\pi d)$. Thus the terms of (4) are bounded by a constant times $(L_d/X)^{2n/d} n^{-(d^2+3)/2}$. This proves absolute convergence and completes the contour argument.

## 5. A relation between dimensions

Write $P_d(w)=K_d(w/d)\prod_{j=0}^{d-1}\zeta(w/d-j)/d$. On using $X=m^d$, the wave from a simple zero in the normalized count has coefficient $P_d(\rho)/\zeta'(\rho)$ and frequency $\Im\rho$ in $\log m$. Therefore in dimensions $d,e$ the complex ratio of corresponding wave amplitudes is
$$
 \frac{a_d(\rho)}{a_e(\rho)}=\frac{P_d(\rho)}{P_e(\rho)} .
$$
The delicate derivative at the zero cancels out. The same ratio holds for the **highest** powers of $\log m$ at a multiple zero, by the substitution $w=ds$ in the residue. The lower polynomial coefficients also use derivatives of the numerator. This gives a precise relation between observations of different dimensions. It makes no assertion about the dimension of physical space.

## 6. What the formula permits

A sufficiently smooth count can be predicted from the zeros together with the real terms. Conversely, the [sparse pole test](the-same-zero-in-every-dimension.md#7-what-survives-and-how-to-read-it) detects every zero and its order from the infinite sequence of exact smoothed integer observations. Neither direction promises stable extraction from a short noisy recording. Equation (1) uses symmetric heights chosen as in Section 3. It supplies no error bound for cutting through an arbitrary list of 100 terms. We measure that error directly in the [finite experiment](the-waves-predicted-the-misses-too.md) and separately check [a much longer range](far-beyond-the-last-grid.md) by inversion on the right.
