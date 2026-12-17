# From forbidden remainders to waves

**17 December 2026 · Written derivation for review.** We analyze the exact arithmetic weights in [two frequency experiments](what-the-remainder-frequencies-showed.md). The results use the known analytic continuation of the series of pair weights from [Goldston and Suriajaya, Lemma 2.1](https://arxiv.org/pdf/2007.16099#page=4). For the bounds we use [the external RH theorem](https://math.mit.edu/~drew/shortgrh/). We give the reverse implications to identify exactly what these measurements express. No independent proof of RH, novelty or formal verification is claimed.

## 1. From two integers to a signal

Take a gap $h>0$. Consider an integer and a second one $h$ steps ahead. At a prime $p$ how many choices of the first remainder avoid divisibility of both integers? Normally one must avoid two remainders, 0 and $-h$ modulo $p$. If $p$ divides $h$, they coincide. Divide the fraction of allowed choices by $(1-1/p)^2$ and multiply the results for all primes. This gives the pair singular series
$$
 \mathfrak S(h)=
 \begin{cases}
 0 & 2\nmid h,\\
 2C_2\displaystyle\prod_{p\mid h,\,p>2}\frac{p-1}{p-2}&2\mid h,
 \end{cases}
 \qquad C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right).
$$
This counts local restrictions exactly. It does not count consecutive primes or assume that any pair of survivors will be prime.

For a nonnegative sequence $a_n$ let
$$
 K(v)=(1-v)^2(1-4v)\quad (0\le v\le1),\quad K(v)=0\quad(v>1),
 \qquad G(x)=-2\sum_{n\le x} a_n K(n/x).
$$
Each new term starts at zero with zero slope. The integral of the kernel is zero, so the leading contribution from a constant average vanishes. Write $D(s)=\sum a_n n^{-s}$. In these examples, termwise integration for $\Re s>1$ gives
$$
 \int_0^\infty G(x)x^{-s-1}\,dx=-2\,\widehat K(s)D(s),\qquad
 \widehat K(s)=\int_0^1 K(v)v^{s-1}\,dv
 =\frac{6(1-s)}{s(s+1)(s+2)(s+3)}.                                \tag{1}
$$
A pole at $s=\sigma+i\tau$ produces a wave with angular frequency $\tau$ on the log scale and envelope $x^\sigma$. A pole of order greater than one also introduces powers of $\log x$. This description refers to transform poles. Finite Fourier peaks need not agree one for one.

## 2. Removing a possible cancellation

First set $a_n=\mathfrak S(n)$. The Euler factors in the initial half-plane give
$$
 D(s)=\zeta(s)\zeta(1+s) A(s),\qquad
 A(s)=\prod_p\left(1-\left(\frac{p^{-s}-1}{p-1}\right)^2\right).
$$
The product is locally normally convergent for $\Re s>-1/2$. In particular $A(0)=1$ and $A'(0)=0$. A more useful continuation is
$$
 D(s)=\frac{\zeta(s)\zeta(1+s)}{\zeta(2+2s)}H(s),\qquad
 H(s)=\frac{2^{1-s}C_2}{1+2^{-1-s}}
       \prod_{p>2}\frac{1+p^{-s}/(p-2)}{1+p^{-1-s}}.                 \tag{2}
$$
For $\Re s\ge-1+\delta$ each factor in the infinite product differs from one by $O_\delta(p^{-1-\delta})$. This proves convergence and uniform boundedness on fixed strips there.

Now restrict to $5\mid n$, calling the new series $D_5$ and the signal $G_5$. At five replace $1+5^{-s}/3$ in the numerator by $(4/3)5^{-s}$. Equivalently
$$
 D_5(s)=D(s)\frac{4}{1+3\cdot5^s},\qquad
 G(x)=\tfrac14\big(G_5(x)+3G_5(5x)\big).                            \tag{3}
$$
In the product the replacement is literal. The quotient expression alone displays apparent poles at zeros of the removed factor. The dilation identity follows by coefficients or directly from the ratio $\mathfrak S(5n)/\mathfrak S(n)=4/3$ for even $n$ coprime to five.

A numerator $1+p^{-s}/(p-2)$ can vanish only on $\Re s=-\log(p-2)/\log p$. For three this is zero. For primes at least seven it is below $-3/4$ since $p-2>p^{3/4}$ there. Five is the sole obstruction in the intervening open strip. In particular the modified $H_5$ has **no zeros for $-3/4\le\Re s<-1/2$**. The factor at five is removed to make the reverse implication insensitive to a hypothetical off-line zero. On the actual RH line of this transform, $\Re s=-3/4$, the original product also has no cancellation from this source.

## 3. Changing the permitted spacing in the plane

Every sublattice of the integer plane of index $n$ has unique generators in Hermite normal form $(a,0),(b,c)$, with $ac=n$, $a,c>0$ and $0\le b<a$. For a fixed integer $d\ge2$ put a restriction on $c$ alone. It may have no divisor of the form $q^d$ with integer $q>1$. Dividing the number of admitted sublattices by the index gives
$$
 W_d(n)=\sum_{c\mid n,\, c\ d\text{-free}}\frac1c .
$$
The ambient dimension stays two. For $a_n=\zeta(d)W_d(n)$ denote the series by $D_{[d]}$ and the signal by $G_{[d]}$. Summing the geometric progression for each allowed prime exponent yields
$$
 D_{[d]}(s)=\zeta(d)\frac{\zeta(s)\zeta(1+s)}{\zeta(d(1+s))}.        \tag{4}
$$
This makes the difference between prohibiting squares and prohibiting cubes explicit. A nontrivial zeta zero $\rho$ in the denominator now occurs at $s=\rho/d-1$. The [separate experiment that changes the ambient dimension](the-same-zero-in-every-dimension.md) instead has $s=\rho/d$. The two ways of introducing $d$ have different effects on size but agree in frequency.

## 4. Which growth bound is equivalent to RH?

Let $\gamma_E$ be Euler's constant. Define
$$
 C=\gamma_E+\log(2\pi)-1-\tfrac{11}6,\qquad
 C_5=C-\tfrac34\log5,\qquad C_{[d]}=C-\frac{d\zeta'(d)}{\zeta(d)}.
$$
The factor $\widehat K$ vanishes at one and cancels the simple pole there. At zero, $\widehat K(s)=1/s-1-11/6+O(s)$, $\zeta(0)=-1/2$, $\zeta'(0)=-\log(2\pi)/2$ and $\zeta(1+s)=1/s+\gamma_E+O(s)$. Each factor multiplying $\zeta(s)\zeta(1+s)$ takes value one at zero. Its derivative there is respectively 0, $-(3/4)\log5$ or $-d\zeta'(d)/\zeta(d)$. Thus the residue of the inverse integrand at zero is $\log x$ plus the indicated constant. In the plane series the meromorphic continuation also gives a residue $-\zeta(d)/x$ at $-1$, since $D_{[d]}(-1)=-\zeta(d)/12$. This term is smaller than the bound below. We subtract it in the experiments to reduce the transient at small $x$.

**Claim.** Each of the following assertions, taken separately for all $\epsilon>0$ and $x\to\infty$, is equivalent to RH. In the second, any one fixed integer $d\ge2$ suffices.
$$
 \begin{aligned}
 G_5(x)&=\log x+C_5+O_\epsilon(x^{-3/4+\epsilon}),\\
 G_{[d]}(x)&=\log x+C_{[d]}+O_{d,\epsilon}(x^{-1+1/(2d)+\epsilon}).
 \end{aligned}                                                       \tag{5}
$$

For the forward implication, shift the inverse contour from $\Re s=2$ to the real part specified by the exponent in (5), taking $\epsilon$ small. Use $d=2$ for the singular series. The only surviving pole crossed is at zero. RH gives the usual $O_\eta((1+|t|)^{\max(1/2-u,0)+\eta})$ estimate for $\zeta(u+it)$ at large height in fixed strips and the $O_\eta((1+|t|)^\eta)$ estimate for its reciprocal with a fixed positive margin to the right of $1/2$. See [Goldston and Suriajaya, Sections 3–4](https://arxiv.org/pdf/2007.16099#page=7). The numerator pair costs at most $(1+|t|)^{2-1/d+2\eta}$ up to a constant. The reciprocal in the denominator has the required margin and $\widehat K$ decays as $|t|^{-3}$. Choosing $3\eta<1/d$ gives absolute integrability and vanishing horizontal sides. Ordinary inversion applies on the initial line by continuity and absolute integrability. This proves the estimates. It also gives the analogous bound for unrestricted $G$ with $C$ in place of $C_5$, directly or by (3).

Conversely a bound in (5) makes (1), with $1/s^2+C_*/s$ removed, holomorphic to the right of the corresponding exponent with $\epsilon=0$. Indeed the subtracted terms are exactly the integral of the leading approximation over $[1,\infty)$, and $G_*$ vanishes on $(0,1)$. Suppose $\rho$ were a zeta zero with real part greater than $1/2$, of smallest positive height among such zeros. At $s_0=\rho/d-1$ the denominator vanishes. The kernel is finite and nonzero and $\zeta(s_0)$ cannot vanish at a nonreal point in the negative half-plane. If $\zeta(1+s_0)=0$, reflection and conjugation give a zero at $1-\bar\rho/d$ with real part greater than $1/2$ and smaller positive height. This is impossible. In the gap case $H_5$ is nonzero by Section 2. Thus there would be a pole in the asserted holomorphic region. Reflection proves the converse.

Using RH, the same real-part argument shows that *all* nontrivial zeros are visible as poles with their original multiplicities in (2), its restricted version, and (4). These statements concern the weighted local restrictions and exact grid counts. Replacing pair correlations of real primes or products by the weights remains a [separate modeling step](a-prediction-from-the-gaps-between-products.md).

## 5. Exact sums behind the computation

Set $f=y-\lfloor y\rfloor$, $b=f^2-f$. Summing the cubic by the power sums through degree three gives, for $y\ge1$,
$$
 P(y)=-2\sum_{k\le y}K(k/y)
   =1-\frac1y+\frac{(1-2f)b}{y^2}+\frac{2b^2}{y^3}.
$$
For $0<y<1$ take $P(y)=0$. The grid signal is $\zeta(d)\sum_{c\ d\text{-free}}P(x/c)/c$. For the restricted gap case expand the product at $10k$,
$$
 \mathfrak S(10k)=\frac{8C_2}3
 \sum_{\substack{c\mid k,\ c\ \mathrm{squarefree}\\(c,10)=1}}
 \frac1{\prod_{p\mid c}(p-2)}.
$$
Hence $G_5$ is the sum of $P(x/(10c))$ with these divisor weights and constant. For all gaps use $2C_2$, $P(x/(2c))$ and $(c,2)=1$. These formulas minimize subtraction of large quantities. The [numerical checks](what-the-remainder-frequencies-showed.md) include a different implementation using integer moments before cancellation.
