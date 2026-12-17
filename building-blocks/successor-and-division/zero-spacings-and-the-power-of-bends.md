# Zero spacings and the power of bends

**17 December 2026 · Proposed equivalences for review.** We use [RH](https://math.mit.edu/~drew/shortgrh/) and [Suzuki's arithmetic formula](https://arxiv.org/pdf/2206.03682). We derive a restricted range of a fluctuation prediction, and give both implications between the **full family** and a precise form of Montgomery's pair correlation conjecture. The argument leaves the conjecture itself open. No priority claim.

## 1. An experiment with a change of regime

Consider the [single random projection](the-primes-in-one-random-projection.md) of a circle for each positive zeta zero. Record the bends of its path. At high resolution the trace has a dip in correlation at each delay $\log p$, followed by smaller dips at multiples of that delay. The small ones come from repeated divisions by the same prime.

How does the total power in these correlations grow with the length of the recording? In the answer below the time unit is $L=\log(1/h)$ for resolution $h$. Up to one unit, the prime-power features are mostly separate. Beyond one, exponentially many integer locations can share one resolution cell. At two units, a cell at the far end can contain about $1/h$ integers. The issue becomes **how fluctuations from many nearby primes combine**.

An exact prediction for this growth is equivalent to the conjectured distribution of all pairs of zeta zeros at the mean-spacing scale. This includes pairs with other zeros in between. It does not specify all the spacings between consecutive zeros. For a version readable from a single time series of signs, see [the reflection experiment](reflecting-a-one-bit-recording.md) and its [sparse acquisition rule](how-many-bits-to-test-zero-statistics.md).

## 2. The precise statements

Count occurrences, including multiplicities. For $R=1/h>1$, $L=\log R$, define
$$
 u_{\gamma,\gamma'}=\frac{L}{2\pi}(\gamma-\gamma'),\qquad
 H(u)=\left(\frac{\sin\pi u}{\pi u}\right)^2,\qquad
 \tau(u)=(1-|u|)_+ .
$$
Take continuous values at removable singularities. In the Fourier convention with $2\pi$ in the exponential, $\widehat\tau=H$. Write **PC** for vague convergence on the real line, that is, convergence against every continuous function of compact support,
$$
 \nu_R=\frac{2\pi}{RL}\sum_{0<\gamma,\gamma'\le R}\delta_{u_{\gamma,\gamma'}}
 \ \longrightarrow\
 \nu=\delta_0+(1-H(u))\,du .                                      \tag{1}
$$
The atom counts the diagonal. The conjecture includes the assertion that excess multiplicities there have vanishing density. See [Montgomery](https://public.websites.umich.edu/hlm/paircor1.pdf) and [Goldston, Lee, Schettler and Suriajaya](https://arxiv.org/pdf/2503.15449). We use (1) throughout. We make no assertion about the stronger pointwise form-factor conjecture.

Let $Z$ be the Gaussian projection, and let $Y_h$ be its bend
$$
 Y_h(t)=(Z(t+2h)-2Z(t+h)+Z(t))/h .
$$
Define, with $K=\tau*\tau$ and $g(x)=(2\sin(x/2)/x)^4$,
$$
 q_h(v)=\frac{\mathbb E[Y_h(t)Y_h(t+v)]}{hL}
       =\frac hL \sum_{\gamma} g(h\gamma)e^{i\gamma v},
 \qquad \kappa_h=q_h(0)\longrightarrow\kappa=K(0)=2/3 .              \tag{2}
$$
Here the sum includes both signs of the ordinates. The equality follows by taking second differences in the defining Fourier series. Set $T=cL$, $c>0$ fixed, and for any real function $f$ write
$$
 \mathcal J_h(f,c)=\frac1h\int_{\mathbb R}
    \tau(v/T)\,[10 f(v)+3 f(v+h)]^2\,dv .
$$
The coefficients are chosen so a certain smoothing can be undone at **every** frequency. Section 6 gives the check. Our constants and predicted curve are
$$
\begin{split}
 A&=\int_{\mathbb R}[10K(x)+3K(x+1)]^2\,dx
   =109\,\frac{151}{315}+60\,\frac{397}{1680}=\frac{83701}{1260},\\
 \mathcal V(c)&=1+\int_{-c}^c (1-|s|/c)\min(|s|,1)\,ds
  =\begin{cases}1+c^2/3&0<c\le1,\\ c+1/(3c)&c\ge1.\end{cases}
\end{split}                                                       \tag{3}
$$

**Claim.** For every fixed $0<c\le1$ we have
$$
 \mathcal J_h(q_h,c)=A\mathcal V(c)+O_c(1/L) .                       \tag{4}
$$
Moreover,
$$
 \boxed{\quad\text{PC}\quad\Longleftrightarrow\quad
   \lim_{h\downarrow0}\mathcal J_h(q_h,c)=A\mathcal V(c)
   \quad\text{for every fixed }c>0.\quad}                           \tag{5}
$$
One can measure the left side of the limit as a variance. For two independent copies $Y_h^1,Y_h^2$, the random variable
$$
 \frac1{\sqrt{Th}}\int_0^T
   \frac{Y_h^1(t)}{\sqrt{hL}}\,
   \frac{10Y_h^2(t)+3Y_h^2(t+h)}{\sqrt{hL}}\,dt
$$
has mean zero and variance $\mathcal J_h(q_h,c)+O_c(h/T)$. Indeed the variance integrand is $q_h(v)[109q_h(v)+30q_h(v+h)+30q_h(v-h)]$. Evenness and moving the triangle weight by $h$ give the stated error by the local bounds below. The one-bit version needs only one direction.

## 3. What the arithmetic gives directly

For each fixed $D>0$ we need
$$
 \int_{-DL}^{DL} q_h(v)^2\,dv\ll_D h,\qquad
 \sup_{|v|\le DL}|q_h'(v)|\ll_D 1/h,\qquad
 \int_{-DL}^{DL} q_h'(v)^2\,dv\ll_D 1/h.                             \tag{6}
$$
We will also use the operator norm of convolution by $q_h$ restricted to any interval of length $DL$,
$$
 \|\mathcal Q\|_{\rm op}\ll_D \sqrt h/L .                            \tag{7}
$$
The same estimates for the squared sum of $q_h$ and operator norm hold on any grid of step $\delta\le h$ with measure $\delta$ per site. In the squared sum one may translate the grid arbitrarily.

First work locally, $|v|\le L+O(h)$. On $|v|\le 4h$, the [origin expansion](the-primes-in-one-random-projection.md#3-the-shape-of-each-feature) is $q_h(v)=K(v/h)+O(1/L)$. The global uniform first derivative bound follows by absolute values in (2) and the classical zero count $N(t)\ll t\log(2t)$ for $t\ge2$. On $v>2h$ the same arithmetic identity gives
$$
 q_h(v)=\frac hL\int K(u)B''(v+hu)\,du
       -\frac1L\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}K((v-\log n)/h),
 \qquad B''(v)=e^{v/2}-\frac{e^{-v/2}}{e^{2v}-1}.                    \tag{8}
$$
On $4h\le v\le L+O(h)$ the smooth part is $O((h/L)(v^{-1}+e^{v/2}))$, with squared integral $O(h/L^2)$. To differentiate the convolution, put the derivative on $K$, costing $O(1/h)$ in this estimate. For the discrete part, each summand occupies a length $4h$, and at most a bounded number overlap. Use the prime number theorem with its classical error and partial summation to get
$$
 \sum_{n\le e^u}\frac{\Lambda(n)^2}{n}=\tfrac12 u^2+O(1+u),\qquad
 \sum_{n\le e^u}\frac{\Lambda(n)}{\sqrt n}\ll e^{u/2}\qquad (u\ge0). \tag{9}
$$
For the first formula one can replace $\Lambda(n)^2$ by $\Lambda(n)\log n$ at a bounded cost in the sum, by convergence over higher powers. The bound $\psi(x)=x+O(\sqrt x\log^2(2x))$ suffices for the remaining integral. Thus the squared and absolute integrals of $q_h$ on this segment are $O(h)$ and $O(\sqrt h/L)$ respectively. Differentiating costs at most $O(1/h)$ in the norm bounds. The same estimates by counting at most $1+4h/\delta$ sites per feature apply to grid sums with measure $\delta$. These arguments also cover $2h<|v|<4h$ via the estimates at the origin.

For longer intervals, the square of a covariance is positive definite. Its average with the triangle of width $L$ is maximal at translation zero, by the same Gram matrix argument as in [the shift bound](concentration-for-even-gaussian-readings.md#2-a-shift-bound-that-avoids-long-range-estimates). A translated interval of length $L$ lies in the middle half of some such triangle. This proves the first part of (6) by covering, also on a grid using the discrete triangle of width $\lfloor L/\delta\rfloor$ sites. For the derivative squared bound use the same argument on $-h^2 q_h''$, also a covariance by (2). Its local squared integral is $O(h)$, by using $K''$ on the outer range and absolute convergence at the origin. Integration by parts and Cauchy–Schwarz now give $\int |q_h'|^2\ll_D 1/h$, including the boundary terms. Finally, on intervals of length at most $L$, absolute row sums give (7). Split a longer interval into $O_D(1)$ segments and apply the variance inequality for a sum of that many random variables. This proves (7) in both settings.

To prove (4), on $|v|\le 3h$ the contribution is $A+O(1/L)$. On the rest the smooth term and its cross terms cost $O(1/L)$ by (6), (8) and Cauchy–Schwarz. Near a boundary of this division where an argument may have size between $2h$ and $4h$, use the origin expansion and the support of $K$. Away from the origin, features from two distinct $n$ cannot overlap unless $\log n\ge L-O(1)$. In such a final interval of bounded width the entire squared contribution is $O(1/L)$ by (9) and bounded overlap. The two signs of the delays give equal integrals of the squared shape. Replacing the triangle by its value at the center of each feature costs $O(h/T)$ in total, including at the endpoints. This leaves
$$
 \frac{2A}{L^2}\sum_{\log n\le T}
   (1-\log n/T)\frac{\Lambda(n)^2}{n}
  =\frac{2A}{L^2 T}\int_0^T(\tfrac12 u^2+O(1+u))\,du
  =A c^2/3+O_c(1/L).
$$
This is the separate-prime range of the curve.

## 4. From differences of zeros to a weighted sum

We give details to distinguish smoothing in height from smoothing in spacing. For $x\ge0$ set
$$
 W(x)=g(x)^2(109+60\cos x),\qquad
 \mu_R^c=\frac{2\pi}{RL}\sum_{\gamma,\gamma'>0}
      H(c u_{\gamma,\gamma'})\,\delta_{\gamma/R}.
$$
The second ordinate in this definition has **no cutoff**. The needed comparison is
$$
 \mathcal J_h(q_h,c)=\frac c\pi \int W(x)\,d\mu_R^c(x)+o_c(1),
 \qquad \int_0^\infty W(x)\,dx=\pi A.                               \tag{10}
$$
The second identity is Plancherel since $\int K(v)e^{-ixv}\,dv=g(x)$.

Here are uniform bounds justifying this and the limits below. Omitting the shift and using (2), (6) at $R=Y$, $c=1$ gives
$$
 \frac{1}{Y\log Y}\sum_{\gamma,\gamma'}
   g(\gamma/Y)g(\gamma'/Y)
   H((\gamma-\gamma')\log Y/(2\pi))\ll 1 .
$$
All weights are nonnegative. Thus for $Y\ge 2$ there are $O(Y\log(2Y))$ ordered pairs in $(0,Y]$ at distance at most $1/\log(2Y)$. For bounded $Y$ use a larger constant. Partition into bins of that length. The sum of squared bin counts is bounded by the same estimate. The product sum for any fixed bin offset is at most the sum of squares. Consequently every translated unit interval of $u$ contains at most
$$
 C Y\log(2Y)\big(1+\log(2Y)/L\big)                                  \tag{11}
$$
pairs with both ordinates in $(0,Y]$. Using symmetric bins gives the same bound for signed ordinates of height at most $Y$.

For $\gamma\le Y$ positive and $\gamma'>2Y$, the weight $H$ is $\ll_c 1/(L\gamma')^2$. The zero count and partial summation bound this part of the **unnormalized** sum by $O_c(\log^2(2Y)/L^2)$. The same estimate works for a negative second ordinate of absolute value above $2Y$. For both ordinates of absolute value at most $2Y$, sum (11) using $H(cu)\ll_c (1+|u|)^{-2}$. Taking $Y=aR$ proves
$$
 \mu_R^c([0,a])\ll_c a(1+\log_+ a)^2\qquad(R\ge 3,\ a>0) .            \tag{12}
$$
When $aR<2$ there is no ordinate in the interval. For each fixed $a>0$ the upper limit is bounded by $C_c a$ with a common constant for all $a$, since $\log(2aR)/L\to1$. For fixed $a$ and $B\ge1$, the part with $|u|>B$ has upper limit $\ll_c a/B$. These estimates hold also for the signed sums. In particular $\nu_R$ is uniformly bounded on every translate of a unit interval.

Expand the square defining $\mathcal J_h(q_h,c)$ as a product with the complex conjugate. The kernel of the integral is $T H(cu)$, giving
$$
 \frac{ch}{L}\sum_{\gamma,\gamma'} g(h\gamma)g(h\gamma')
 (10+3e^{ih\gamma})(10+3e^{-ih\gamma'})\,H(cu_{\gamma,\gamma'}).
$$
On $0<|h\gamma|\le a$, $|u|\le B$ the two ordinates have the same sign for $R$ sufficiently large. The second scaled ordinate can be replaced by the first with $o(1)$ total error by uniform continuity and (11). The omitted spacing tails vanish by first taking $R$ large, then $B$ large. Large first heights give a uniformly small error as $a\to\infty$ by $g(x)\ll(1+|x|)^{-4}$ and (12) on dyadic intervals. Combining the two equal sign contributions proves (10).

For fixed $a>0$, the same bounds give
$$
 \mu_R^c([0,a])=a\int H(cu)\,d\nu_{aR}(u)+o(1).                       \tag{13}
$$
For bounded $u$, crossing the height $aR$ requires both ordinates in an interval of length $O_{a,B}(1/L)$ about that height. The classical bound $N(t+1)-N(t)\ll\log(2+t)$ gives only $O_{a,B}(L^2)$ such pairs. Replacing $\log R$ by $\log(aR)$ in the normalization and in $u$ costs $o(1)$ on bounded $u$. The tail estimates finish the comparison.

## 5. The forward implication

Under (1) the unit-interval bound lets us pass to the limit in (13). Hence $\mu_R^c$ converges vaguely to $\int H(cu)\,d\nu(u)$ times Lebesgue measure. Equation (12) controls the tails of $W$. Plancherel or Fourier inversion gives
$$
 c\int H(cu)\,d\nu(u)
 =c+1-\int_{\mathbb R}\tau(s/c)\tau(s)\,ds=\mathcal V(c).
$$
Now (10) yields the proposed limit.

## 6. Why the two weights work

We need the Mellin transform of $W$ to have no zero on $\operatorname{Re}s=1$. Write
$$
 x^8 W(x)=b_0+2\sum_{j=1}^{5} b_j\cos(jx).
$$
The Laurent coefficients of $(2-2\cos x)^4$ at $j=0,\ldots,4$ are $70,-56,28,-8,1$ with symmetric negative indices. Multiplying by $109+60\cos x$ gives
$$
 (j^7 b_j)_{j=1}^5
   =(-3164,\ 144896,\ -4374,\ -2146304,\ 2343750).
$$
The last magnitude exceeds the sum of the other four by $45012$. In $0<\operatorname{Re}s<8$ we have, by continuation at removable singularities,
$$
 \int_0^\infty x^{s-1} W(x)\,dx
   =2\Gamma(s-8)\cos(\pi(s-8)/2)\sum_{j=1}^5 b_j j^{8-s}.             \tag{14}
$$
Indeed for $7<\operatorname{Re}s<8$ integrate by parts once on the full polynomial, which vanishes to eighth order at zero. The remaining sine integrals give (14) in their usual strip. The integral on the left is holomorphic on the entire stated strip, so the identity continues. On $\operatorname{Re}s=1$ the sum cannot vanish by the strict inequality above. The gamma pole and cosine zero at $s=1$ cancel with a nonzero limit. The [exact arithmetic check](../../certificates/prime-birth/verify_pair_weights.py) includes the coefficients and the two polynomial integrals in (3). We do not assume that the unshifted filter has any Mellin zeros.

## 7. Undoing both smoothings

Suppose the limit in (5) holds for every fixed $c>0$. Fix $c$. Every sequence $R\to\infty$ has a subsequence along which $\mu_R^c$ converges vaguely on $[0,\infty)$ by (12). Its limit $\mu$ satisfies $\mu([0,a])\le C_c a$ for all $a>0$ by taking slightly larger open intervals. In particular it has no atom at zero. For every fixed $r>0$, (10) along the **same subsequence** with $R$ replaced by $rR$ gives
$$
 \int_0^\infty W(x/r)\,d\mu(x)
     = r\,\frac{\mathcal V(c)}c\int_0^\infty W(x)\,dx .               \tag{15}
$$
Indeed changing the logarithm in $H$ by the constant $\log r$ costs $o(1)$ by the bounded-$u$ and tail argument of (13). Changing the height in $W$ is exactly the dilation in (15). The normalization contributes $1/r+o(1)$.

Set $k(t)=e^t W(e^t)$ and define a signed measure on the real line by
$$
 d\eta(t)=e^{-t}\,d(\log_*\mu)(t)-(\mathcal V(c)/c)\,dt .
$$
Its total variation is uniformly bounded on unit intervals. With $\check k(t)=k(-t)$, equation (15) says $\check k*\eta=0$. The function $k$ has exponential tails at both ends, so its Fourier transform is smooth, and by (14) never zero on the real axis. Here is the distribution argument in detail. Convolution of a Schwartz test function with $k$ or $\check k$ is Schwartz because all absolute moments of $k$ are finite. Pairing against $\eta$ is permissible by absolute convergence. Taking Fourier transforms gives $\widehat{\check k}\,\widehat\eta=0$ on smooth compactly supported tests. Dividing each such test by $\widehat{\check k}$ proves $\widehat\eta=0$, whence $\eta=0$. Therefore **every** limit $\mu$ equals $(\mathcal V(c)/c)\,dx$.

It follows by (13) with $a=1$ that $\int H(cu)\,d\nu_R(u)\to\mathcal V(c)/c$. Take any vague subsequential limit $\nu'$ of $\nu_R$, possible by (11). It is even, uniformly bounded on translates of unit intervals, and
$$
 \int c^2 H(cu)\,d(\nu'-\nu)(u)=0\qquad(c>0).
$$
This identity extends evenly through zero. The separate integrals are $O(|c|)$ there by the unit-interval bound. The second derivative in $c$ of $c^2 H(cu)$ is $2\cos(2\pi cu)$, including $u=0$. Differentiate as distributions, first testing in $c$ against a smooth compactly supported function. Integration by parts gives a rapidly decaying cosine transform, and before integration the factor $c^2H(cu)$ gives an integrable tail in $u$. Thus the Fourier transform of the even measure $\nu'-\nu$ vanishes. All subsequential limits are $\nu$, proving (1).

The normalization, the two distinct dilations and the diagonal in (1) are needed here. An agreement at a few values of $c$ would not imply the result.
