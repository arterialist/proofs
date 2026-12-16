# How much error does deleting whole primes force?

**16 December 2026. Written proofs.** The Riemann hypothesis (RH) is a proved input. See [Sutherland’s checks of the Alpöge–Claude proof](https://math.mit.edu/~drew/shortgrh/) and [the separate OpenAI verification](https://math.mit.edu/~drew/erh/). The transfer theorem in §1 needs no zero estimates. Section 2 applies RH. Section 3 gives a converse for a sequence of profiles. This answers the independent-deletion question in the [original idea](../../ORIGINAL_IDEA.md). Arbitrary dependent or deliberately chosen deletion sets are outside the theorem. No formal verification or priority claim is made.

## Main result

Independently remove prime $p$ with probability $q_p=p^{\alpha-1}$, for a fixed $0<\alpha<1$. Delete its multiples too. Write $N(x)$ for the surviving count and $A=\prod_{p\ {\rm removed}}(1-1/p)$ for its density. Let
$$
D(x)=N(x)-2N(x/2),\qquad
\beta=\inf\{b\ge0:N(x)-Ax=O(x^b)\}.
$$
This $D(2x)$ is exactly the statistic sampled in the [original random experiment](../../certificates/prime-birth/deleted_primes_clock_random.py). With probability one,
$$
\boxed{\quad \beta=\frac\alpha2,\qquad
\lim_{j\to\infty}\frac{\log |D(2^j)|}{\log 2^j}=\frac\alpha2.\quad} \tag{1}
$$
The limit concerns dyadic cutoffs. It makes no claim of a pointwise lower bound for all real cutoffs. For $1/2<\alpha<1$ the corresponding Beurling prime and integer exponents are exactly $[\alpha,\alpha/2]$.

The quantitative comparison is with [Broucke, Debruyne and Révész, Theorem 1.3](https://arxiv.org/abs/2309.01567) and [mobius_drift, rStation 116, v4, Theorems 1–3 and §13](https://rstation.ai/problems/riemann_hypothesis/papers/116/v4). The latter preprint develops the centred convolution and all-moments argument, gives equality up to $2/3$ for this profile under RH, and gives larger upper exponents above $2/3$. The point of §2 below is that the large divisors can be treated **together** on a line just to the right of $1/2$. This removes the loss throughout that latter range. The argument does not use the preprint as a black box.

## 1. An exact law for independent rounding

Allow any fixed $q_p\in[0,1]$ with $\sum q_p/p<\infty$. Put $X_p=1$ for a deleted prime and zero otherwise, with independent choices. Define
$$
v_p=q_p(1-q_p),\quad
\lambda=\inf\{u\ge0:\sum_p v_p p^{-u}<\infty\},\qquad
G(x)=\mathbb E N(x)=\sum_{n\le x}\prod_{p\mid n}(1-q_p).
$$
Let $W(x)=G(x)-2G(x/2)$, $\bar A=\prod_p(1-q_p/p)$, and $\delta=\inf\{b\ge0:G(x)-\bar A x=O(x^b)\}$. Then
$$
\boxed{\qquad\beta=\max(\delta,\lambda/2)\quad\text{almost surely}.\qquad} \tag{2}
$$
In particular, it is the exponent of the sum of the Bernoulli **variances** that matters, even if many choices are deterministic.

### Removing the density

Almost surely $\sum X_p/p<\infty$ by expectation, so $A>0$. The finite sieve has the stated product density. The omitted tail changes the count by at most $x\sum_{p>y}X_p/p$, proving $N(x)/x\to A$. The same argument in expectation gives $G(x)/x\to\bar A$. For any function $L$ with $L(x)/x\to a$, set $V(x)=L(x)-2L(x/2)$. Then
$$
L(x)-ax=-\sum_{j=1}^\infty 2^{-j}V(2^j x)
$$
by telescoping. Thus the exponents defined using $D,W$ are respectively $\beta,\delta$. For every $0\le b<1$ the actual $O(x^b)$ bounds are equivalent. All four exponents are at most one.

### The random convolution

Define multiplicative coefficients $Y(1)=1$ and
$$
Y(p^j)=(q_p-X_p)q_p^{j-1}\quad (j\ge1)
$$
with $q_p^0=1$. Comparing the local factors $(1-X_p z)/(1-q_p z)$, or multiplying the finite divisor sums directly, gives
$$
D(x)=\sum_{d\le x}Y(d)W(x/d). \tag{3}
$$
For every $\tau>\lambda/2$, every integer $k\ge1$ and every deterministic finite set of real coefficients satisfying $|c_d|\le B d^{-\tau}$,
$$
\mathbb E\left|\sum_dc_d Y(d)\right|^{2k}\le C_{\tau,k,q} B^{2k}. \tag{4}
$$
Expand the even power and take absolute values **after** expectation. A prime occurring in just one of the $2k$ indices annihilates the term. If it occurs in at least two, its local expectation has modulus at most $\mathbb E|X_p-q_p|^2=v_p$, since the other powers have modulus at most one. Hence the majorant after dividing by $B^{2k}$ is at most
$$
\prod_p\left[1+v_p\sum_{r=2}^{2k}\binom{2k}{r}
 \left(\frac{p^{-\tau}}{1-p^{-\tau}}\right)^r\right]<\infty .
$$
This proves (4). If $\tau>\max(\delta,\lambda/2)$, use (3) with $B\ll x^\tau$. For any $\eta>0$, Markov's inequality with $2k\eta>1$ and Borel–Cantelli give $|D(n)|\le n^{\tau+\eta}$ eventually almost surely. The count difference is constant on $[n,n+1)$. Taking countably many exponents proves the upper bound.

### Independent choices at the very end of the count

Condition on the primes up to $x/2$. A prime in $(x/2,x]$ has just one multiple up to $x$. Thus the conditional distribution of $D(x)$ is a translate of a sum of independent Bernoulli variables, with variance $V(x)=\sum_{x/2<p\le x}v_p$. For any $L\ge0$,
$$
\Pr(|D(x)|\le L)\ll\frac{1+L}{\sqrt{1+V(x)}}. \tag{5}
$$
Indeed each atom is at most the integral over $[-\pi,\pi]$ of the modulus of the characteristic function divided by $2\pi$. Each squared local modulus is $1-4v_p\sin^2(t/2)$, which gives the bound by a Gaussian integral. The estimate is uniform in the translation.

If $\lambda>0$, for each $0<\eta<\lambda/2$ there are infinitely many dyadic $x$ with $V(x)\ge x^{\lambda-\eta}$, by the abscissa defining $\lambda$. For those $x$, (5) with $L=x^{\lambda/2-\eta}$ is summable. This proves $\beta\ge\lambda/2$. For $q_p=p^{\alpha-1}$, the prime number theorem gives $V(x)\asymp x^\alpha/\log x$ at **every** sufficiently large $x$. Hence the dyadic limit inferior is at least $\alpha/2$ without RH.

### A large deterministic mean cannot be concealed almost surely

It remains to treat $\delta>\lambda/2$. Fix $\lambda/2<\tau<\delta$. Take an increasing sequence of integer record times $n$ for $|W(n)|/n^\tau$ tending to infinity. At a record,
$$
|W(n/d)|\le |W(n)|d^{-\tau}\qquad(1\le d\le n)
$$
by taking integer parts. Equations (3) and (4) with $k=1$ yield $\mathbb E D(n)^2\ll |W(n)|^2$. Since $\mathbb E D(n)=W(n)$, Cauchy–Schwarz gives
$\Pr(|D(n)|\ge |W(n)|/2)\ge c_\tau>0$.
The event of infinitely many such large values has probability at least $c_\tau$, by taking unions of tails of the sequence. In particular failure of the $O(x^\tau)$ bound has positive probability.

That failure is a tail event. Deleting a further prime $p$ replaces $D(x)$ by $D(x)-D(x/p)$, since its surviving multiples correspond to the previous survivors up to $x/p$. The inverse transformation is summation over $x/p^j$, $j\ge0$, preserving the bound because $\tau>0$. Changing finitely many decisions therefore has no effect. Kolmogorov's zero–one law makes the probability of failure one. Letting $\tau$ increase to $\delta$ along a sequence completes (2).

## 2. A single split for the deterministic mean

Write $\kappa=1-\alpha$. Let $\Theta$ be the supremum of the real parts of the nontrivial zeros of the Riemann zeta function. It lies in $[1/2,1]$. We first prove
$$
\delta\le\alpha\Theta. \tag{6}
$$
The same proof applies to the summatory coefficients of
$\zeta(s)H(s+\kappa)$
whenever $H(s)=\sum b_d d^{-s}$ is absolutely convergent for $\Re s>1$, $b_d\ll_\varepsilon d^\varepsilon$, and $H$ is holomorphic and of subpower growth in each half-plane $\Re s\ge\Theta+\varepsilon$. In the present application $b_d=\mu(d)$, $H=1/\zeta$.

**The analytic estimates used.** For $\Theta<1$, in every fixed half-plane $\Re s\ge\Theta+\eta$, both $\zeta$ away from its pole and $1/\zeta$ grow more slowly than any positive power of $2+|\Im s|$. To recall the proof, take a holomorphic branch of $\log\zeta$ at large height on the disc centred at $2+it$ extending left to $\Theta+\eta/4$, agreeing with the Euler product at its centre. The elementary polynomial strip bound for $\zeta$ gives an $O(\log |t|)$ upper bound on the real part. Borel–Carathéodory bounds the full logarithm on the disc reaching $\Theta+\eta/2$ by $O_\eta(\log |t|)$. The disc of radius $1/2$ has a bounded logarithm by absolute convergence. Hadamard's three-circles theorem gives $O_\eta((\log |t|)^c)$ for some $c<1$ on the disc reaching $\Theta+\eta$ (take $\eta$ small). Exponentiation gives the estimates, including for the reciprocal. The pole has bounded height and is handled separately.

For any sufficiently small fixed $\eta>0$ we will use the uniform estimate
$$
\sum_{d\le y} b_d d^{-it}\ll_{\eta,H} y^{\Theta+\eta}(2+|t|)^\eta\qquad(y\ge1). \tag{7}
$$
For completeness apply truncated Perron to $H(s+it)$ at $Y=\lfloor y\rfloor+1/2$, initially on $\Re s=2$ with height $T=Y^4$. The truncation error is
$$
\ll \sum_{d\ge1}|b_d|(Y/d)^2
\min\left(1,\frac1{T|\log(Y/d)|}\right)
\ll_\eta \frac{Y^2+Y^{1+\eta}\log(2Y)}{T}.
$$
The half-integer prevents an exceptionally close term. Move to $\Re s=\Theta+\eta/2$ without residues. The vertical integral costs at most
$O_{\eta,\nu}(Y^{\Theta+\eta/2}(2+|t|+T)^\nu\log(2T))$
and the horizontal sides cost $O_{\eta,\nu}(Y^2(2+|t|+T)^\nu/T)$. Take $\nu<\eta/16$. This proves (7) uniformly, including $|t|$ much larger than $y$.

**The split.** The exact mean is
$$
G(x)=\sum_{d\le x}\mu(d)d^{-\kappa}\lfloor x/d\rfloor,\qquad
\bar A=\sum_{d\ge1}\frac{\mu(d)}{d^{1+\kappa}}=\frac1{\zeta(1+\kappa)} .
$$
If $\Theta=1$, replacing each floor by $x/d$ and bounding the tail trivially gives $O(x^\alpha)$ error. Assume $\Theta<1$. Take $x$ a half-integer and split at $Y=x^\Theta$. The contribution of $d\le Y$ to the error is $O_\eta(Y^{\alpha+\eta})$, by absolute values alone.

Keep the rest of the floors **unsplit**. For $\Re s=\sigma\ge\Theta+2\eta$, (7) and partial summation give
$$
H_Y(s)=\sum_{d>Y}b_d d^{-s-\kappa}
\ll_{\eta,H}Y^{\Theta+\eta-\sigma-\kappa}(2+|\Im s|)^\eta
\quad(\sigma\le 2). \tag{8}
$$
Here partial summation is in the **real** exponent $\sigma+\kappa$, since the twist is already in (7). This detail saves a full power of the height.

The large-divisor count is the summatory function of $\zeta(s)H_Y(s)$. Its coefficients have modulus $\le\sum_{d\mid n}|b_d|d^{-\kappa}\ll_{\varepsilon,H}n^\varepsilon$, uniformly in $Y$. Use the same truncated Perron formula, this time with height $x^4$, and shift to $\Theta+2\eta<1$. The residue at one is exactly $x H_Y(1)$, the large-divisor main term, **including the tail $d>x$**. On the new line (8) and the zeta bound give a remaining integral
$$
\ll_{\eta,H} x^{\Theta+2\eta}Y^{-\kappa}(2+x^4)^{2\eta}\log(2x)
\ll_{\eta,H} x^{\Theta+11\eta}Y^{-\kappa}.
$$
The two horizontal sides are $\ll x^{-2+8\eta}$ by (8), and the Perron truncation error is harmless as above. Now $x^\Theta Y^{-\kappa}=Y^\alpha=x^{\alpha\Theta}$. Taking $\eta$ arbitrarily small proves (6), first at half-integers and then for real $x$ by the step function and linear main term.

By RH the split is exactly $Y=\sqrt x$. Combining (6), (2) and (5) proves (1). The [second-moment note](random-prime-deletion-covariance.md) separates the two contributions further, using a power saving near the split.

**Prime count.** With the same profile, the sum of deleted prime weights $\log p$ up to $x$ has mean $\sim x^\alpha/\alpha$ by partial summation and the prime number theorem. Its variance is $O(x^\alpha\log x)$. Chebyshev's inequality on each geometric progression $(1+1/k)^j$ and monotonicity give the same asymptotic almost surely as $k\to\infty$. For $\alpha>1/2$ the higher prime powers contribute $O(\sqrt x\log^2 x)=o(x^\alpha)$, as does the original prime error under RH. The survivor prime-power sum is then $x-x^\alpha/\alpha+o(x^\alpha)$.

## 3. Reading the zeros from the experiments

RH fixes $\Theta=1/2$. It is useful to derive the converse before substituting this value, to see which part of the zero set the experiment measures.

For all $0<\alpha<1$ outside a countable exceptional set of possible shifts the following bounds hold almost surely,
$$
\boxed{\quad
\max\{\alpha/2,\Theta+\alpha-1\}\ \le\ \beta\ \le\ \alpha\Theta .
\quad} \tag{9}
$$
For the lower bound beyond $\alpha/2$ one must take care of possible cancellation. If $\Theta+\alpha-1>\alpha/2$, choose zeros $\rho$ with real parts approaching $\Theta$ from above $1-\alpha/2$. The Mellin transform of $W$ is
$$
(1-2^{1-s})\zeta(s)/(s\zeta(s+1-\alpha)).
$$
A pole at $s=\rho-(1-\alpha)$ forces $\delta\ge\Re s$. However, for **one fixed** $\alpha$, the numerator may vanish there too. The argument proves (9) whenever the shifts from a sequence approaching $\Theta$ are not cancelled. This includes all but a countable set of $\alpha$, by taking the real differences of zero pairs with equal imaginary part.

There is **no exception** to the following limit. Take any fixed sequence $\alpha_j\uparrow1$, and make the choices independently across primes for each profile. The different profiles may use the same underlying independent uniforms. Almost surely
$$
\boxed{\lim_{j\to\infty}\beta_j=\Theta.} \tag{10}
$$
Indeed for **each fixed zero** $\rho$ with real part above $1/2$, isolation of zeros rules out cancellation for all sufficiently small positive shifts. Thus $\liminf\delta_j\ge\Re\rho$ for each such zero. Combine with the always valid lower bound $\alpha_j/2$ for $\beta_j$ and (6), taking a countable intersection of events of probability one. This also handles $\Theta=1$ and the case of no zero to the right of $1/2$.

Consequently RH is equivalent to the assertion that the random integer exponents tend almost surely to $1/2$. Only the supremum of the real parts is recovered here. The [two-halves criterion](two-halves-and-the-riemann-hypothesis.md) avoids random sampling and asymptotic exponent estimation.

## 4. Choosing an intermediate exponent

Fix $1/2<\alpha<1$ and $\alpha/2<b<\alpha$. Take the probabilities
$$
q_p=p^{\alpha-1}-p^{b-1}.
$$
They are in $(0,1)$, the variance exponent is still $\alpha$, and the prime exponent is still $\alpha$ by the proof above. The mean Dirichlet series is now
$$
\frac{\zeta(s)}{\zeta(s+1-\alpha)}\zeta(s+1-b)\,K(s),\qquad
K(s)=\prod_p\left(1+\frac{q_p p^{b-1}p^{-2s}}{1-p^{\alpha-1-s}}\right).
$$
This follows by multiplying local factors. The product for $K$ is absolutely convergent at $\Re s=b$ and a little to its left, since $2b>\alpha+b-1$. It is strictly positive at $b$. The mean series has a genuine pole at $s=b$ because $\zeta$ has no zeros on $(0,1)$ and $0<b<b+1-\alpha<1$. Thus $\delta\ge b$.

Conversely, the original mean imbalance $W_0(t)$ is $O(t^{\alpha/2+\varepsilon})$ by (6). For $0<\varepsilon<b-\alpha/2$ one has
$$
\sum_{n\le x} n^{b-1}|W_0(x/n)|\ll x^b .
$$
Convolving once more with the coefficients of $K$ keeps this bound. This proves $\delta=b$. By (2) the random system has exactly $[\alpha,b]$ almost surely. Together with (1) this supplies the full range $\alpha/2\le b<1/2$ for every $1/2<\alpha<1$ using ordinary primes alone. This is an existence result. It gives no lower bound for a deliberately correlated choice of the deleted set.

## Scope of the comparison

The [2026 preprint on arbitrary sets](https://rstation.ai/problems/riemann_hypothesis/papers/118) and the [work on lost zero multiplicities](https://rstation.ai/problems/riemann_hypothesis/papers/158) address a different lower-bound question. An algorithm can choose the last-block deletions using information about the first half. That invalidates (5). Neither (1) nor (2) rules out a deterministic set beating $\alpha/2$. The [original numerical table](../../ORIGINAL_IDEA.md) also suggests a **pointwise** exponent $\alpha-1/2$ for the deterministic mean. A pole can furnish a lower bound. A matching upper bound does not follow by continuation alone. No such equality is used here.

The estimates use standard complex analysis, [the zeta Euler product](https://dlmf.nist.gov/25.2) and the elementary truncated Perron formula. The latter follows by integrating $u^s/s$ on the vertical segment, with the discarded tails bounded by integration by parts away from $u=1$. In this note both uses have half-integer cutoffs and height the fourth power of the cutoff.

[Exact checks for the transfer and the dyadic split](../../certificates/prime-birth/independent_deletion_checks.py) · [Further covariance calculation](random-prime-deletion-covariance.md)
