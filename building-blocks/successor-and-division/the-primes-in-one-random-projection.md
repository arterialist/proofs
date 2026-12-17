# The primes in one random projection

**17 December 2026 · Proposed pathwise and sample-complexity results for review.** We use [RH as a theorem](https://math.mit.edu/~drew/shortgrh/) and [Masatoshi Suzuki's screw-function identity](https://arxiv.org/pdf/2206.03682#page=1). The random projection, recovery argument and experiments here are separate deductions. We make no claim of priority or independent verification.

## 1. One line of data

Imagine one circle for each positive height at which the zeta function vanishes. Faster circles are smaller. Instead of seeing the circles or even knowing their total distance from the start, sit at **one randomly chosen angle in the whole space** and record how the combined motion looks from there. The angle is never given to the reader of the record.

The prime numbers survive in this view. To find them, look for two short stretches that repeatedly **bend in opposite directions** when separated by just the right time. The first special separation is $\log 2$. The next ones are $\log 3$, $\log 4$ and $\log 5$. There is no such effect at $\log 6$. At $\log 7$ it returns. Taking the logarithm makes the powers of each prime line up at equal spacings.

Here is what is precise about that story.

* In the infinite model, almost every random view defined below lets us recover all the prime powers, with their weights, from one trace as we refine the sampling grid.
* There is a finite observation bound. About $M\log M$ samples, up to a constant factor, suffice with high probability to identify the primes through $M$. Even a [single bit per second difference](one-bit-per-bend.md) is enough under the stated conditions.
* The [simulation with 100,000 frequencies](what-one-projection-recovered.md) has both successes and errors. It also shows why knowing that powers repeat is useful. No claim about a literal extra dimension of the universe follows.

The structure is in the zeta frequencies. This is a representation and an inverse problem. It is a very expensive way to list primes.

## 2. The object and the unknown direction

Use a real Hilbert space with one orthogonal plane per positive zeta ordinate $\gamma$, including one copy per occurrence. Set
$$
 v_\gamma(t)=\frac{\sqrt2}{\gamma}(\cos\gamma t,\sin\gamma t),
 \qquad w_\gamma=\frac1\gamma(A_\gamma,B_\gamma),
$$
where all $A_\gamma,B_\gamma$ are independent standard real Gaussians. The classical zero count gives $\sum_{\gamma>0}\gamma^{-2}<\infty$. In particular $\mathbb E\|w\|^2<\infty$, so this is a genuine Hilbert-space vector almost surely. The observed scalar is
$$
 Z(t)=\langle w,v(t)\rangle
  =\sqrt2\sum_{\gamma>0}\frac{A_\gamma\cos(\gamma t)+B_\gamma\sin(\gamma t)}{\gamma^2}.
$$
This converges absolutely and uniformly almost surely, by taking expectations of the sum of absolute coefficient bounds. We choose $w$ **once**. There is no uniform probability distribution on an infinite-dimensional unit sphere with all orthogonal directions equivalent. Our choice explicitly reduces the weights of faster coordinates. The [one-bit method](one-bit-per-bend.md) is unchanged if $w$ is normalized to length one.

Let
$$
 F(t)=\tfrac12\|v(t)-v(0)\|^2
     =2\sum_{\gamma>0}\frac{1-\cos\gamma t}{\gamma^2}.
$$
The use of positive frequencies with radius $\sqrt 2/\gamma$ is equivalent for this distance to the earlier [signed-frequency representation](where-the-rotations-change-direction.md). By Suzuki's identity, for $t\ge0$,
$$
 F(t)=B(t)-\sum_{n\ge2}a_n(t-\log n)_+,\qquad
 a_n=\frac{\Lambda(n)}{\sqrt n}. \tag{1}
$$
Here $\Lambda(p^k)=\log p$ for $p$ prime, $k\ge1$, and is zero otherwise. Extend $F$ evenly. The [background formula](where-the-rotations-change-direction.md#2-the-distance-identity) gives, on $t>0$,
$$
 B''(t)=e^{t/2}-\frac{e^{-t/2}}{e^{2t}-1}.
$$
In particular $B''(t)=-1/(2t)+O(1)$ at zero, so
$$
 F(t)=\tfrac12 |t|\log(1/|t|)+O(|t|)\qquad(t\to0). \tag{2}
$$

The mean-square derivative $X=Z'$ exists by summability of $\gamma^{-2}$, and has stationary covariance
$$
 \mathbb E X(s)X(t)=2\sum_{\gamma>0}\gamma^{-2}-F(t-s).
$$
It has a continuous version. Indeed (2) bounds its increment variance by $C_\epsilon|t-s|^{1-\epsilon}$ locally, so Gaussian moments of sufficiently high order give continuity by the Kolmogorov criterion. Integrating that version gives $Z(t)-Z(0)$ in mean square by integrating finite truncations. Equality almost surely at rational times, then continuity, proves that $Z$ is almost surely continuously differentiable. We will **not** require an oracle for the derivative.

## 3. The shape of each feature

At spacing $h>0$ use
$$
 Y_h(t)=\frac{Z(t+2h)-2Z(t+h)+Z(t)}h
       =\frac1h\int_0^h(X(t+h+u)-X(t+u))\,du.
$$
Write $C_h(v)=\mathbb E[Y_h(t)Y_h(t+v)]$, $\tau(x)=(1-|x|)_+$ and $K=\tau*\tau$. The explicit form is
$$
 K(x)=
 \begin{cases}
 2/3-x^2+|x|^3/2& |x|\le1,\\
 (2-|x|)^3/6&1\le |x|\le2,\\
 0&|x|>2 .
 \end{cases}
$$
If $\Delta_h^2F(v)=F(v+h)+F(v-h)-2F(v)$, direct calculation gives
$$
 C_h(v)=\int_{-1}^1\tau(u)\,\Delta_h^2F(v+hu)\,du . \tag{3}
$$
For $v>2h$, insert (1). Each hinge contributes a triangle before averaging and the convolution of two triangles afterward. Thus
$$
 \boxed{\ \frac{C_h(v)}h
   =h\int_{-2}^2 K(u) B''(v+hu)\,du
     -\sum_{n\ge2}a_n K((v-\log n)/h).\ } \tag{4}
$$
The minus sign is essential. The dip in the correlation is the signal. At the origin use (2)–(3) to obtain
$$
 V_h=C_h(0)=h\left(\tfrac23 L+O(1)\right),\qquad L=\log(1/h).
$$
The leading term at general fixed $v/h=x$ is $hL K(x)$, uniformly for bounded $x$. This follows by isolating $\tfrac12h|x|L$ in (2) at the scaled arguments. The [one-bit note](one-bit-per-bend.md) calculates the constant term of $V_h/h$.

## 4. One trace estimates many lags

Take $J$ equally spaced starts at $0,h,\ldots,(J-1)h$. Define
$$
 D_h(k)=\frac1{Jh}\sum_{i=0}^{J-1}Y_h(ih)Y_h((i+k)h),
 \qquad \mathbb E D_h(k)=C_h(kh)/h .
$$
We will use $J=\lfloor T/h\rfloor$ with either $T=1$ or $T=L$. The following two estimates hold as $h\downarrow0$. For every $b>0$ the probability of failure is $O_b(h^b)$, simultaneously over $0\le k\le 2L/h$,
$$
 \max_k |D_h(k)-C_h(kh)/h|
 \le
 \begin{cases}
 C_b\sqrt h\, L^{3/2}&T=1,\\
 C_b\sqrt h\, L&T=L .
 \end{cases} \tag{5}
$$
All correlations here come from one projection. Segments can overlap.

### The local covariance bounds

Let $\Sigma$ be the covariance matrix of $J$ consecutive $Y_h$ samples. We claim
$$
 \sum_{|j|<J}|C_h(jh)|^2\ll h^2 L^2,\quad
 \|\Sigma\|_{\rm F}^2\ll J h^2 L^2,\quad
 \|\Sigma\|_{\rm op}\ll
 \begin{cases}
 hL&T=1,\\
 \sqrt h&T=L.
 \end{cases}\tag{6}
$$
The estimates also hold with a fixed number of extra samples. For $|j|\le3$ use $|C_h|\le V_h$. For $j\ge4$ the background in (4) contributes at most $C(h/j+h^2 e^{jh/2})$ to $|C_h(jh)|$. Its squared sum is $O(h^2+h^3e^T)=O(h^2)$. Its absolute sum is $O(hL+h e^{T/2})$.

The discrete contribution at $jh$ involves only integers with $|\log n-jh|\le2h$. Since $e^T\le1/h$, there are at most an absolute constant number of such integers, and each $n$ contributes at no more than five indices. The squared sum is at most
$$
 C h^2\sum_{n\le e^{T+O(h)}}\frac{\Lambda(n)^2}n\ll h^2 L^2 .
$$
For the last bound use $\Lambda(n)\le\log n$ and partial summation with $\sum_{n\le x}\Lambda(n)\ll x$. Similarly the absolute sum is at most $C h e^{T/2}$. Summing squares over rows gives the Frobenius estimate. The absolute row sums give the operator norm. These bounds are on **one** segment. The other segment can lie far away.

### From covariances to concentration

Stack the two segments in the sum defining $D_h(k)$. Their joint Gaussian covariance $\Gamma$ has operator norm at most $2\|\Sigma\|_{\rm op}$ by the variance inequality for a sum. Its squared Frobenius norm is $O(Jh^2L^2)$ by the [shift bound](concentration-for-even-gaussian-readings.md#2-a-shift-bound-that-avoids-long-range-estimates) applied to the cross-rows. These estimates hold also for $k=0$ or other cases of repeated coordinates.

Represent the vector as $\Gamma^{1/2}G$ with $G$ a standard real Gaussian. The unnormalized sum is a quadratic form with matrix $A=\Gamma^{1/2}P\Gamma^{1/2}$ where $P$ exchanges the two blocks and divides by two. Its operator and Frobenius norms are bounded by the corresponding norms of $\Gamma$ times $\|P\|_{\rm op}$, using $2xy\le x^2+y^2$ in the eigenbasis of $\Gamma$ for the second assertion. For every $p\ge2$,
$$
 \|G^TAG-\operatorname{tr} A\|_{L^p}
    \ll\sqrt p\,\|A\|_{\rm F}+p\|A\|_{\rm op}.
$$
For example, diagonalize $A$. Each independent centered term $\lambda(G_i^2-1)$ has log moment generating function $-u\lambda-\tfrac12\log(1-2u\lambda)\ll u^2\lambda^2$ for $|u|\le1/(4\|A\|_{\rm op})$. Optimizing the exponential bound within this range and integrating both tails gives the inequality. It also follows from the two Gaussian gradient estimates in [the auxiliary proof](concentration-for-even-gaussian-readings.md#step-3-apply-gaussian-integration-twice).

Divide by $Jh$. Taking $p=(b+4)L$ for small $h$ gives the stated sizes in (5) for each $k$. Markov at $e$ times the moment bound and a union bound over the $O(L/h)$ lags prove (5).

### Precision of the projection

Both conclusions in (5), with new constants, survive deterministic errors bounded by $C h^2$ in **each sample of $Z$**. Indeed the error per $Y_h$ is at most $4Ch$. The mean of $Y_h^2$ on each of the shifted segments is $O(h L)$ with the same high-probability guarantee, by the $k=0$ argument at each origin. Cauchy–Schwarz bounds the resulting error of $D_h(k)$ by $O_C(\sqrt{hL}+h)$. Also $\sup_t|Z(t)|<\infty$ almost surely, so along a fixed typical path the bit depth per scalar sample required for this accuracy is $O(\log(1/h))$. A bounded additive drift with bounded second derivative has the same harmless second-difference order. Affine drifts cancel exactly.

## 5. Reading every positive separation on one path

For $v>0$ let $k$ be a nearest integer to $v/h$ and set
$$
 W_h(v)=-D_h(k)/K(k-v/h).
$$
The denominator is at least $23/48$ for these offsets. Take $T=1$, $h=2^{-j}$ with $j\to\infty$. With probability one, **simultaneously for every real $v>0$**,
$$
 \boxed{\quad
 \lim_{j\to\infty}W_{2^{-j}}(v)
 =
 \begin{cases}
 \Lambda(n)/\sqrt n&v=\log n,\ n\ge2,\\
 0&\text{otherwise}.
 \end{cases}\quad} \tag{7}
$$
Indeed (5) holds eventually on one event of probability one by summability. For each fixed $v>0$ the smooth contribution in (4) tends to zero. Only one possible integer logarithm can lie in the shrinking support eventually, and the division by $K$ cancels its precise placement on the grid if it equals $v$. All deterministic statements now apply to every $v$ on the **same** event. The convergence is pointwise on that event. It cannot be uniform on neighborhoods containing an isolated jump of the limit.

There is also a way to locate the special delays without supplying the list of candidate logarithms. On a compact interval bounded away from zero, the background is $O(h)$. Keep the grid delays where $-D_h(k)>h^{1/4}$. Eventually every nonzero feature strictly inside the interval is hit, and every hit lies within $2h$ of one. This follows from the uniform bound (5), the positive height at a nearest grid point and the finite number of possible features in a slightly larger interval. Extend the search a few steps beyond the endpoints if an endpoint matters. This identifies the locations to an error tending to zero. It is distinct from the finite integer classification below.

## 6. How many samples to read all primes through a limit?

Fix $b>0$. For sufficiently large $M$, take $h=1/(A M)$ with a sufficiently large **fixed** $A=A(b)$ and take $T=L$. Observe through time $T+\log M+3h$. Use
$$
 R_n=\frac{\sqrt n}{\log n}W_h(\log n),\qquad 2\le n\le M .
$$
Then with probability at least $1-O_b(M^{-b})$,
$$
 \boxed{\quad \max_{2\le n\le M}
       \left|R_n-\frac{\Lambda(n)}{\log n}\right|<\frac14 .\quad} \tag{8}
$$
To see this, take $A\ge6$ so that the grid placement error and support radius together are smaller than the separation $\log(1+1/M)$ from a different integer logarithm. Use (4) and (5) to bound the error by
$$
 C_b\frac{\sqrt n}{\log n}\left(\sqrt h L+h\sqrt n\right).
$$
The maximum of $\sqrt n/\log n$ on $2\le n\le M$ is $O(\sqrt M/\log M)$, and $L/\log M\to1$ at fixed $A$. The resulting upper bound has limit superior at most $C'_b/\sqrt A$, proving (8). With $b>1$, summability gives eventual success on a single random path used at every integer $M$ as well.

The target in (8) is 1 for primes, $1/k$ at $p^k$, and zero otherwise. Thus a threshold of $3/4$ identifies all primes. Multiplying the primes by themselves gives the higher powers if desired. The count of scalar samples is $O_b(M\log M)$. This is a sample bound, not a complexity improvement over arithmetic methods. It neither guarantees that the concrete grid in the simulation is adequate nor accounts for generating the input signal.

The extra role of RH is exact here. It supplies a common real rotation model with the arithmetic covariance (1). The probability argument itself applies to a broader class of stationary signals with comparable covariance corners and local bounds. It cannot make a signal with arbitrary frequencies contain the primes. See the [negative control](what-one-projection-recovered.md) and the [one-bit version](one-bit-per-bend.md).
