# A finite count that distinguishes the location and multiplicity of zeta zeros

**16 December 2026 · Research draft.** The Riemann hypothesis (RH) is a proved input. See [Sutherland’s checks of the Alpöge–Claude proof](https://math.mit.edu/~drew/shortgrh/) and [the separate OpenAI verification](https://math.mit.edu/~drew/erh/). The unresolved question here is whether all nontrivial zeros are simple. This note derives an arithmetic criterion for that question. It uses the [Mellin calculation for the two halves](two-halves-and-the-riemann-hypothesis.md). The multiplicity calculation and the finite-cutoff lower bound are given here. There has been no independent review or formal verification of this deduction.

## 1. The experiment

The [initial idea](../../ORIGINAL_IDEA.md) was to count forward and ask what division can undo. Mark each prime once and apply that mark to every multiple. For $m\ge2$ give an integer $n$ the weight
$$
w_m(n)=\prod_{p\mid n}(1-p^{-1/m}).
$$
This is the probability that all its prime divisors survive independent deletions. The empty product is one. Write
$$
G_m(x)=\sum_{1\le n\le x}w_m(n),\quad
W_m(x)=G_m(x)-2G_m(x/2),\quad
W_\infty(x)=\mathbf1_{x\ge1}-2\mathbf1_{x\ge2}.
$$
The last count retains only 1. Equivalently, $W_m(x)$ sums $\mu(d)d^{-1/m}$ over $d\le x$ for which the quotient $\lfloor x/d\rfloor$ is odd. Here is one finite statistic,
$$
\boxed{
T_m=\sum_{k=1}^m\int_1^{2^k}
\left(x^{-(1-1/m)/2} W_m(x)-x^{-1/2}W_\infty(x)\right)^2
\frac{dx}{x}.}
\tag{1}
$$
The same $m$ is used throughout the sum. This is a sum of squares integrated on successive scales. It uses only integers through $2^m$. Indeed put $a=1-1/m$, $b=1-1/(2m)$ and $J_z(n)=(n^{-z}-(n+1)^{-z})/z$. Then
$$
T_m=\sum_{n=1}^{2^m-1}(m-\lfloor\log_2 n\rfloor)
\left[W_m(n)^2J_a(n)-2W_m(n)W_\infty(n)J_b(n)+J_1(n)\right].
$$
Every summand is algebraic and nonnegative.

Let $\Theta$ be the supremum of the real parts of the nontrivial zeros of $\zeta$. Put
$$
C=\log\frac{27}{4\pi}-\gamma_{\rm E}=0.1875969541\ldots,\qquad
C_*=\left(1-\frac1{2\log 2}\right)C=0.0522743564\ldots,
$$
where $\gamma_{\rm E}$ is Euler's constant.

**Theorem.** The exponential growth rate is
$$
\boxed{\lim_{m\to\infty}\frac{\log T_m}{m\log 2}=2\Theta-1.}
\tag{2}
$$
By RH, $\Theta=1/2$, so the right side of (2) is zero. The sequence has a limit in $[C_*,C)$, and
$$
\boxed{\lim_{m\to\infty} T_m=C_*
\quad\Longleftrightarrow\quad
\text{every nontrivial zero is simple}.}
\tag{3}
$$

Section 2 explains the converse by showing why any hypothetical zero off the line would force exponential growth. A repeated zero on the line changes the limiting constant. The distinction is possible because the horizon grows at the same time as the survival probability decreases. The first derivative of $w_m(n)$ at $1/m=0$ is $\Lambda(n)$ for $n>1$. At a growing horizon that derivative alone loses information.

The [source review](../../reviews/literature/alpoge-openai-arithmetic-2026-12.md) discusses the two proofs of RH. The converse here identifies how the zero locations constrain the finite counts. For context, [M. Suzuki](https://arxiv.org/abs/1204.1827) studies shifted completed zeta ratios and [F. Alderliefste, v3](https://hexagonmath.org/2611.00996v3) studies finite tests of simplicity using spectral compressions. The objective in (1) is a limit of ordinary divisibility counts. It does not certify all zeros through a given height at any single finite $m$. No claim of priority is made.

## 2. Detecting a zero before the cutoff

Set $\kappa=1/m$, $c=(1-\kappa)/2$, $f_\kappa(u)=e^{-cu}W_m(e^u)$ and $f_0(u)=e^{-u/2}W_\infty(e^u)$. Both vanish for $u<0$. Define
$$
B_\kappa(X)^2=\int_1^X |W_m(x)|^2 x^{-2c}\,\frac{dx}{x}.
$$
For any fixed zero $\rho$ with $\beta=\Re\rho>1/2$ and multiplicity $d$, for all sufficiently large $m$,
$$
B_\kappa(2^m)\gg_\rho m^{-d}2^{m(\beta-1/2)-1/2}.
\tag{4}
$$
This is a lower bound for each large $m$ with its prescribed horizon. A divergent integral with an unspecified cutoff would not suffice.

**Proof.** Let $R(x)=\lfloor x\rfloor-2\lfloor x/2\rfloor$. By convolution,
$$
\sum_{n\le x} n^{-\kappa} W_m(x/n)=R(x).
$$
Take $s=\rho-\kappa$, $\sigma=\Re s$ and $\delta=\sigma-c>0$. Since $R$ is bounded, for $X\ge2$,
$$
I(X):=\int_1^X R(x)x^{-s}\frac{dx}{x}
=\frac{1-2^{1-s}}{s}\zeta(s)+O_\rho(X^{-\sigma}).
$$
This follows by integrating first for $\Re s>1$ and continuing into $\Re s>0$. On the other hand,
$$
I(X)=\int_1^X W_m(y)y^{-s}
       \sum_{n\le X/y}n^{-\rho}\frac{dy}{y}.
$$
Partial summation of the floor function gives $\sum_{n\le U} n^{-\rho}=U^{1-\rho}/(1-\rho)+O_\rho(U^{-\beta})$ for $U\ge1$. The missing constant is exactly $\zeta(\rho)=0$. Consequently
$$
I(X)=\frac{X^{1-\rho}}{1-\rho}\int_1^X W_m(y)y^{-(1-\kappa)}\frac{dy}{y}
+O_\rho(X^{-\delta}B_\kappa(X)).
$$
Indeed the remainder is bounded by a constant times $X^{-\beta}B_\kappa(X)(\int_1^X y^{2(c+\kappa)}dy/y)^{1/2}$. Subtract $2^{1-\rho}I(X/2)$. The main integral now covers just $[X/2,X]$, so Cauchy–Schwarz bounds the difference by $O_\rho(X^{-\delta}B_\kappa(X))$ as well. Therefore
$$
\left|(1-2^{1-\rho})\frac{1-2^{1-s}}s\zeta(s)\right|
\ll_\rho X^{-\delta}B_\kappa(X)+X^{-\sigma}.
$$
The left side is $\asymp_\rho\kappa^d$ by the local Taylor series. Taking $X=2^m$ proves (4). Since $\|f_0\|_2=1$, the final integral in (1) alone is at least $(B_\kappa(2^m)-1)^2$. This proves the lower bound in (2) when $\Theta>1/2$ by taking the supremum over fixed zeros.

### Matching upper bound

For $\Theta<1$, fix $\Theta<\sigma<1$. On $\sigma\le\Re s\le2$ at large $|t|=|\Im s|$,
$$
\frac{\zeta'}{\zeta}(s)\ll_\sigma\log(2+|t|).
$$
One verification uses the Hadamard product of $\xi$ and subtracts its logarithmic derivative at $2+it$. The difference is bounded by a constant times $\sum_\rho (1+(t-\Im\rho)^2)^{-1}$, since $\Re s$ stays to the right of all zeros by a fixed amount. This sum is $O(\log(2+|t|))$ by the classical unit-interval zero count. The gamma factor is handled by Stirling and the right endpoint by the absolutely convergent series. The same bound extends to $\Re s=3$.

The Mellin transform of $W_m$ on the initial line $\Re s=2$ is
$$
F_\kappa(s)=\frac{1-2^{1-s}}s\frac{\zeta(s)}{\zeta(s+\kappa)}.
\tag{5}
$$
Integration of the log derivative along the shift makes $F_\kappa(s)\ll_\sigma (1+|t|)^{-1+O_\sigma(\kappa)}$ at large heights, uniformly in the strip. For bounded heights the pole at one is removed and $1/\zeta(s+\kappa)$ is uniformly bounded there. For all sufficiently large $m$ this is an $L^2$ bound uniform in $m$. Shifting against compactly supported smooth tests as in [the energy proof](two-halves-and-the-riemann-hypothesis.md) gives
$$
\int_1^\infty |W_m(x)|^2 x^{-2\sigma}\frac{dx}{x}\ll_\sigma1,\qquad
T_m\ll_\sigma m(1+2^{2m(\sigma-c)}).
$$
Let $\sigma\downarrow\Theta$. If $\Theta=1$, the direct bound $|W_m(x)|\le x$ suffices. When $\Theta=1/2$, the positive limit proved below supplies the remaining lower bound in (2).

## 3. How much changes as the survival probability falls

We now apply RH. The [two-halves energy identity](two-halves-and-the-riemann-hypothesis.md) gives
$$
\|f_\kappa\|_2^2=I(1-\kappa),\qquad
I(a)=\frac{\pi^{a-1}(4^a+4\cdot2^a+4-4\cdot3^a)}
{4\Gamma(1+a)\sin(\pi a/2)}.
$$
As $W_m=1$ on $[1,2)$, put $b=1-\kappa/2$ to obtain
$$
\|f_\kappa-f_0\|_2^2=
 I(1-\kappa)+1-4(1-2^{-b})/b+2F_\kappa(b).
$$
Here the transform at $b$ is justified by Cauchy–Schwarz since $b>c$. We have
$$
I(1)=1,\quad I'(1)=\log\pi-1+\gamma_{\rm E}+4\log2-3\log3,\quad
F_\kappa(b)=\tfrac12\kappa\log 2+O(\kappa^2).
$$
The last formula uses the simple pole at one, approached on opposite sides. Thus
$$
\lim_{\kappa\downarrow0}\kappa^{-1}\|f_\kappa-f_0\|_2^2
=-I'(1)+2\log2-1=C.
\tag{6}
$$
To detect multiplicity we need the distribution of this energy over time, beyond its total.

## 4. Passing from each zero to the scale of the count

Use the Fourier convention $\widehat f(t)=\int f(u)e^{-itu}du$, with measure $dt/(2\pi)$ on the transform side. Write
$$
A(t)=\frac{1-2^{1/2-it}}{1/2+it},\qquad
R(y)=\frac{iy-1/2}{iy+1/2}.
$$
Here $R$ denotes a complex ratio, unrelated to the parity function of §2. Let $\gamma$ run over **distinct signed** zero ordinates, and $d_\gamma$ be the multiplicity at $1/2+i\gamma$. There is no zero at the real point $1/2$. Define the polynomial
$$
P_d(v)=L_{d-1}^{(1)}(v)
=\sum_{j=0}^{d-1}\binom d{j+1}\frac{(-v)^j}{j!}.
$$

**Limit formula.** For every bounded measurable real $g$ on $[0,\infty)$,
$$
\lim_{\kappa\downarrow0}\frac1\kappa\int_0^\infty
g(\kappa u)|f_\kappa(u)-f_0(u)|^2du
=\sum_\gamma |A(\gamma)|^2
\int_0^\infty g(v)e^{-v}P_{d_\gamma}(v)^2dv.
\tag{7}
$$
One can let $\kappa$ vary continuously in the preceding definitions. We only need the sequence $\kappa=1/m$.

**Local calculation.** Write $\xi(s)=H(s)\zeta(s)$ with $H(s)=s(s-1)\pi^{-s/2}\Gamma(s/2)/2$. On $s=c+it$ the transform of $f_\kappa$ is (5), or
$$
A_\kappa(t)Q_\kappa(t),\qquad
A_\kappa(t)=\frac{1-2^{1-s}}s\,\frac{H(s+\kappa)}{H(s)},\qquad
Q_\kappa(t)=\frac{\xi(s)}{\xi(s+\kappa)}.
$$
The transform of $f_0$ is $A$. The functional equation gives $|Q_\kappa(t)|=1$. Uniform Stirling estimates for $0\le\kappa\le1/2$ give
$|\partial_\kappa A_\kappa(t)|\ll(1+|t|)^{-3/4}\log(2+|t|)$.
Therefore replacing $A_\kappa$ by $A$ makes an $O(\kappa)$ error in $L^2$ norm.

Fix a bounded frequency interval with endpoints away from zeros. Near an isolated ordinate $\gamma$ the factorization of $\xi$ at its zero gives
$$
Q_\kappa(t)=R((t-\gamma)/\kappa)^{d_\gamma}\,(1+O_\gamma(\kappa)).
$$
This holds on a sufficiently small fixed neighborhood, by applying the log derivative bound to the nonvanishing analytic factor. Off those neighborhoods in the interval $Q_\kappa=1+O(\kappa)$. In the neighborhood, $A(t)$ can be replaced by $A(\gamma)$ in the product with $R^{d_\gamma}-1$, with pointwise error $O_\gamma(\kappa)$ since $|R(y)^d-1|\le\min(2,d/|y|)$. Each local term extended to the whole real axis has $L^2$ norm $O_\gamma(\kappa)$ outside that neighborhood.

**Controlling all higher frequencies.** By RH the even canonical product for $\xi(1/2+z)$ gives
$$
Q_\kappa(t)=\prod_{\gamma>0}
\left[R((t-\gamma)/\kappa)R((t+\gamma)/\kappa)\right]^{d_\gamma}.
$$
This follows by pairing opposite zeros in the order-one product. The exponential factor of degree at most one is constant by evenness. We give the estimates to avoid assuming either simple zeros or any uniform lower bound on gaps.

On $n\le t\le n+1$, $n\ge3$, paired factors with $\gamma>2(n+1)$ have distance from 1 bounded by $O(\kappa t/\gamma^2)$ before multiplicity. This follows by multiplying the two fractions. Their total cost is $O(\kappa\log n)$. The remaining factors outside $[n-1,n+2]$ cost $O(\kappa\log^2 n)$ by grouping distances into unit intervals. Here we use the standard zero count with multiplicities $O(\log(2+n))$ in a unit interval. All factors are unimodular, so products can be estimated by summing deviations from 1. For the $O(\log n)$ nearby factors use the bound $\min(2,\kappa/|t-\gamma|)$, with repetition for multiplicity. Each squared bound integrates to $O(\kappa)$. Cauchy–Schwarz therefore gives
$$
\int_n^{n+1}|Q_\kappa(t)-1|^2dt\ll
\kappa\log^2 n+\kappa^2\log^4 n.
$$
Since $|A(t)|\ll(1+|t|)^{-1}$, the contribution of $|t|>L$ to the squared norm of $A(Q_\kappa-1)$ divided by $\kappa$ tends to zero uniformly as $L\to\infty$. The negative side follows by conjugation.

Combining these bounds, the normalized $L^2$ distance
$$
\frac1{\sqrt\kappa}
\left\|\widehat f_\kappa-A-
  \sum_{|\gamma|\le L} A(\gamma)
    \big(R((t-\gamma)/\kappa)^{d_\gamma}-1\big)\right\|_2
$$
has upper limit tending to zero as first $\kappa\downarrow0$ and then $L\to\infty$ away from ordinates. The local errors depend on $L$. No interchange of an infinite sum with an uncontrolled small gap is involved.

**Returning to time.** Expand $R(y)^d-1=(1-(1/2+iy)^{-1})^d-1$. Its inverse Fourier transform is
$-\mathbf1_{v\ge0}e^{-v/2}P_d(v)$.
The term belonging to $\gamma$ therefore becomes
$$
-\kappa A(\gamma)e^{i\gamma u}\mathbf1_{u\ge0}e^{-\kappa u/2}P_{d_\gamma}(\kappa u).
$$
For finitely many terms, substitute $v=\kappa u$ in the left side of (7). Distinct ordinates give oscillatory factors $e^{i(\gamma-\gamma')v/\kappa}$ against integrable functions. Their integrals tend to zero by the Riemann–Lebesgue lemma. The diagonal terms give exactly the proposed integrals. Plancherel, (6) and Cauchy–Schwarz dispose of the approximation error for bounded $g$. For $g=1$ the increasing finite diagonal sums have limit $C$, so the series for every bounded $g$ is absolutely convergent. This proves (7).

## 5. Why a multiple zero always increases the answer

Let $V=\log 2$ and $g(v)=(1-v/V)_+$. Up to a null set, the weight of $|f_\kappa-f_0|^2$ in (1) is $(m-\lfloor u/V\rfloor)_+$ for $u\ge0$. This differs from $m g(u/m)$ by at most one. By (6) the induced error is $O(1/m)$. Thus (7) gives the limit of $T_m$.

We now evaluate the contribution of multiplicity $d$. Write $L_j=L_j^{(0)}$ for the ordinary Laguerre polynomial. The identities needed below follow from the generating function
$$
\sum_{n\ge0}L_n^{(a)}(v)z^n=(1-z)^{-1-a}\exp(-vz/(1-z)).
$$
In particular $P_d=\sum_{j<d} L_j$, and
$$
L_{d-1}^{(1)}(w+V)=\sum_{j=0}^{d-1} L_{d-1-j}^{(1)}(w)L_j^{(-1)}(V).
$$
For $a=0,1$, integration of a product of two generating functions against $v^a e^{-v}dv$ gives $(1-zt)^{-1-a}$ in variables $z,t$. Hence orthogonality holds with squared norms 1 for $a=0$ and $n+1$ for $a=1$. In particular
$$
\int_0^\infty e^{-v}P_d(v)^2dv
=\int_0^\infty v e^{-v}P_d(v)^2dv=d,\qquad
\sum_\gamma d_\gamma |A(\gamma)|^2=C .
$$
Applying the translation identity on the tail yields
$$
\int_V^\infty(v-V)e^{-v}P_d(v)^2dv
=e^{-V}\sum_{j=0}^{d-1}(d-j)L_j^{(-1)}(V)^2.
$$
Subtract the untruncated linear weight from the positive part and use $e^{-V}=1/2$. We obtain the exact answer
$$
\boxed{\displaystyle
\lim_m T_m=C_*+\frac1{2\log 2}\sum_\gamma |A(\gamma)|^2
\sum_{j=1}^{d_\gamma-1}(d_\gamma-j)\big[L_j^{(-1)}(\log2)\big]^2.}
\tag{8}
$$
The first correction is strictly positive for $d_\gamma\ge2$, since $L_1^{(-1)}(V)=-V$ and $A(\gamma)\ne0$. The limit is strictly below $C$ since $g(v)<1$ for $v>0$. This proves (2) and (3).

For example, if $M$ is the limit in (8), then the number of excess zeros $\sum_{0<\gamma\le Y}(d_\gamma-1)$ obeys
$$
\sum_{0<\gamma\le Y}(d_\gamma-1)
\le\frac{(Y^2+1/4)(M-C_*)}{(\log2)(\sqrt2-1)^2}.
$$
Use the $j=1$ term at both signed ordinates. A usable numerical upper bound here would require control of the limit, including its remainder. A computed value of $T_m$ cannot simply be substituted for $M$.

## 6. Finite checks and interpretation

The [verification script](../../certificates/prime-birth/two_halves_multiplicities.py) uses a sieve and accumulates the signed jumps of the count. It also checks the Laguerre translation and orthogonality by rational arithmetic through degree 11. For $2\le m\le10$ it separately encloses (1) using integer powers and rational intervals of width below $10^{-18}$. The larger values are floating-point calculations.

| $m$ | Horizon $2^m$ | $T_m$ |
|---:|---:|---:|
| 2 | 4 | 0.043160275 |
| 4 | 16 | 0.058113946 |
| 8 | 256 | 0.059649913 |
| 10 | 1,024 | 0.059106644 |
| 12 | 4,096 | 0.058534674 |
| 22 | 4,194,304 | 0.056600033 |
| 25 | 33,554,432 | 0.056205535 |

The statistic can lie below $C_*$ at finite $m$. A slow approach from above cannot exclude a repeated zero at large height. The experiment has a more direct interpretation in terms of time. Under RH each distinct frequency has a profile on the scale $v=(\log x)/m$. A simple zero contributes an exponential $e^{-v}$, up to the positive frequency weight. A double zero instead contributes $(2-v)^2e^{-v}$. The unweighted integral records multiplicity linearly. The earlier part of the count receives extra weight in (1), and the shift identity forces every repeated zero to increase the resulting limit. This is a way of distinguishing multiplicities with no zero ordinates supplied to the count.

Further background for the [zeta zeros](https://dlmf.nist.gov/25.10), [functional equation](https://dlmf.nist.gov/25.4), [Mellin and Fourier transforms](https://dlmf.nist.gov/1.14) and [Laguerre generating functions](https://dlmf.nist.gov/18.12) is available in the NIST Digital Library of Mathematical Functions. The unit-interval count follows by subtraction in the Riemann–von Mangoldt formula with its classical logarithmic error.

[The two-halves energy proof](two-halves-and-the-riemann-hypothesis.md) · [What happens if entire primes are retained at random](rare-prime-survival-and-rh.md)
