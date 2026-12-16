# Where the rotations change direction

**17 December 2026 · A geometric reading of an established formula and a proposed measurement scheme.** The arithmetic and spectral formulas in §2 are due to [Masatoshi Suzuki, equations (1.1) and (1.3)](https://arxiv.org/pdf/2206.03682#page=1). The rotation model uses [RH, verified externally](https://math.mit.edu/~drew/shortgrh/). We develop two ways to read out a single number and [a finite test with error bounds](reading-a-thousand-steps-from-zeros.md). No priority or independent review claimed.

## 1. What is being projected?

Start with the [original intuition](../../ORIGINAL_IDEA.md). A step to 7 creates a way to multiply that was unavailable before. A step to 8 adds no new prime, yet a remainder on division by 8 distinguishes possibilities that no combination of earlier remainders could distinguish. A step to 12 does neither.

There is a geometric model that recovers exactly those distinctions. Give each nontrivial zero of the zeta function a circle. The height of the zero sets its rotation speed. The faster the circle turns, the smaller its radius. Start all the circles at the same angle.

Now measure just one quantity. How far has the whole configuration moved from its starting point? Square that distance and divide by two. It has a remarkable property.

**As time runs forward on a logarithmic scale, its slope jumps down at exactly the prime powers.** At $\log 8$ the drop multiplied by $\sqrt8$ is $\log 2$. At $\log 9$ the same rule gives $\log 3$. At $\log 12$ the curve has no corner.

There are two distinct geometric pictures. In [the factorization coordinates](counting-projection-and-tensors.md) we have a direction for each prime. The rotations here are indexed by zeros. Reading their joint motion gives back the primes. Neither picture supplies evidence of additional spatial dimensions in nature. Here a dimension is an independent coordinate in a mathematical description. The phases all depend on a single time and need not vary independently.

## 2. The distance identity

Use each signed ordinate $\gamma$ of a zero $1/2+i\gamma$ with multiplicity. None is zero. Take a real Hilbert space containing one mutually orthogonal plane per occurrence. In these planes set
$$
 v_\gamma(t)=\frac{(\cos\gamma t,\sin\gamma t)}{|\gamma|},\qquad
 F(t)=\tfrac12\|v(t)-v(0)\|^2
 =\sum_\gamma\frac{1-\cos\gamma t}{\gamma^2}.
$$
The classical zero count gives $\sum_\gamma\gamma^{-2}<\infty$. Thus $v(t)$ has fixed finite length and $F(t)$ converges uniformly. It is also a single affine projection,
$$
 F(t)=\|v(0)\|^2-\langle v(0),v(t)\rangle .
$$
The same norm formula holds for a difference of times. The finite sums are smooth. The limiting curve can have corners because the velocities are not square summable.

For $t\ge0$ define the known background
$$
 B(t)=4(e^{t/2}+e^{-t/2}-2)
 +\frac t2\left(\frac{\Gamma'(1/4)}{\Gamma(1/4)}-\log\pi\right)
 +\sum_{j\ge0}\frac{1-e^{-(2j+1/2)t}}{(2j+1/2)^2}.
$$
Suzuki's formula gives
$$
 \Phi(t):=B(t)-F(t)=
 \sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}(t-\log n)_+,\qquad (x)_+=\max(x,0).
 \tag{1}
$$
Here $\Lambda(p^k)=\log p$ for a prime $p$ and $k\ge1$ and it vanishes otherwise. The right side is locally a finite sum. In particular the one-sided derivatives give
$$
 \sqrt n\big(F'(\log n-)-F'(\log n+)\big)=\Lambda(n).
$$
Every term on the left can be specified using only the zeros. There is no termwise differentiation of a conditionally converging derivative at a jump.

The logarithmic coordinate is doing real work. Multiplication of the original numbers becomes addition of times. A prime and its successive powers occur at equally spaced times $\log p,2\log p,3\log p,\ldots$. All positive times other than those carry only the background curvature
$$
 B''(t)=e^{t/2}-\frac{e^{-t/2}}{e^{2t}-1}. \tag{2}
$$
This also follows by differentiating the exponentially convergent series on compact intervals away from zero. Its value exceeds 1 for $t\ge\log 2$, since it is increasing and its value at $\log 2$ is $5/(3\sqrt2)$.

## 3. A dial that visits every transition

There is no need to find a corner by differentiating a measured signal. Turn an external knob $u>0$ and report the time $t\ge0$ maximizing
$$
 F(t)-B(t)+ut .
$$
By (1) this is maximizing a concave piecewise linear function. Define
$$
 A(x)=\sum_{n\le x}\frac{\Lambda(n)}{\sqrt n}.
$$
The sum tends to infinity by the prime number theorem, so the maximum exists. For each prime power $m$ and every
$$
 A(m^-)<u<A(m)
$$
the unique response is $t=\log m$. At a shared endpoint the entire interval between the two neighboring times is optimal. Taking the leftmost answer there fixes a convention. The length of the knob interval for $m$ is exactly $\Lambda(m)/\sqrt m$. Thus sweeping **one** parameter recovers every prime power, in order, with its label. For example a response at $\log8$ occupies an interval of length $\log 2/\sqrt8$.

The readout can also use the original units of information. Starting from the measured $\Phi$, form
$$
 G(t)=e^{t/2}\Phi(t)+\int_0^t e^{v/2}
             \left(\frac{t-v}{4}-1\right)\Phi(v)\,dv.
$$
Twice integrating by parts against the piecewise linear function in (1), using its vanishing near 0, gives
$$
 G(t)=\int_{(0,t]}e^{v/2}(t-v)\,d\Phi'_+(v)
     =\sum_{m\ge2}\Lambda(m)(t-\log m)_+.
$$
The right derivative is now exactly $\psi(e^t)=\log\operatorname{lcm}(1,\ldots,\lfloor e^t\rfloor)$. Maximizing $ut-G(t)$ visits a prime power $p^k$ for an interval of knob values of length **$\log p$**, independently of $k$. In particular
$$
 t(u)=\log\min\{m:\psi(m)\ge u\}
$$
for the leftmost convention. By the RH error estimate, $e^{t(u)}=u+O(\sqrt u\log^2 u)$. This follows by comparing $\psi$ at $u\pm C\sqrt u\log^2 u$ for a sufficiently large fixed $C$. It says how far the time selected by these multiplicative transitions can stray from the ordinary count.

### Visiting only the primes

Remove repeated visits along a single direction with the finite recursion
$$
 P(t)=G(t)-\sum_{2\le k\le t/\log2}kP(t/k).
$$
Set $P(t)=0$ below $\log 2$. The arguments strictly decrease. Direct substitution shows
$$
 P(t)=\sum_p\log p\,(t-\log p)_+.
$$
Indeed $\sum_{k\ge1}kP(t/k)=G(t)$ counts the equally spaced repeats. This computation requires no list of primes to specify the recursion. The dial maximizing $ut-P(t)$ now visits **all and only primes** away from the ties. The projection is linear at the level of the Hilbert-space observation, while subtraction of a known background, removal of repetitions and selection of the maximizing location are extra operations. A generic shadow of a high-dimensional object would not have this property.


## 4. In what sense can we go back?

Give the dial only its regular readings, excluding tie settings. From each open interval record the common response $s$ and the interval length $w$. In the first dial this recovers $\Phi(t)=\sum w(t-s)_+$, with only finitely many entries used at any finite $t$. Then $F=B-\Phi$, and for any $\omega>0$,
$$
  -\omega^2\lim_{T\to\infty}\frac1T\int_0^T F(t)e^{-i\omega t}\,dt
  =\#\{\gamma=\omega\}.
$$
The negative frequencies give the same counts. The calculation follows by averaging each cosine and using the uniformly summable tail. The factor of two from the two signs cancels the half in the cosine. The $G$ dial works by giving each interval's length the factor $e^{-s/2}$ first. The prime-only dial works by restoring the repetitions and doing the same.

This is an exact two-way result with unbounded data. It neither infers the unobserved future from a finite prefix nor determines the absolute orientations of the planes. Even a complete measurement of this kind cannot tell one orthogonal change of coordinates from another.

## 5. Can we avoid subtracting the background?

There is a more limited readout using the raw distance alone. Put $s_0=\log2$. At each $y\ge s_0$ find a maximizer on $s\ge s_0$ of
$$
 Q_y(s)=F(s)-\frac12(s-y)^2 .
$$
Every answer is **the logarithm of a prime power**. Indeed $F$ is bounded so a maximum exists. Between successive prime powers the second derivative of this objective is $B''(s)-1>0$. No interior point can be maximal. The endpoint $\log2$ itself is allowed. The price is that some features disappear completely. A point strictly below the upper concave envelope of $F(s)-s^2/2$ will never win.

Here is one family of losses. At a power $m$ with neighbors $l,r$ the jump in the derivative has magnitude $\Lambda(m)/\sqrt m$. Between them the curvature is at least $\sqrt l-2$. Integrating on the two sides of $\log m$ shows that the difference **right secant minus left secant** is at least
$$
 \frac{\sqrt l-2}{2}\log(r/l)-\frac{\Lambda(m)}{\sqrt m}.
$$
If the difference is positive, adding a linear tilt cannot make the middle point beat both neighbors. Take $m=2^k$ large with $l,r$ the adjacent powers of primes. Since $r-l\ge2$ and $l/m,r/m\to1$ this quantity is positive for large $k$, since $\log(r/l)\ge(r-l)/r$ and $1>\log2$. The ratios follow from the prime number theorem. Consequently all sufficiently large powers of two are skipped by the raw dial. A [stronger argument using recurrences](the-raw-readout.md) shows that even a positive proportion of the primes themselves must be lost. Removing the known curvature in §3 changes which features are accessible.

There is a useful locality guarantee. As [bounded here](reading-a-thousand-steps-from-zeros.md#2-the-test-function), $0\le F\le2\sum_\gamma1/\gamma^2<0.094$. Comparison with the score at $s=y$ gives
$$
 |s-y|<\sqrt{0.188}.
$$
At an isolated tie an arbitrarily small perturbation can change the answer substantially. A statement averaged over the dial settings is stronger. If the frequencies omitted have total signed-list weight $E=\sum_{\rm omitted}\gamma^{-2}$, write $R_T$ and $R$ for the rightmost winners with and without truncation. The omitted terms lie in $[0,2E]$. The [stability inequality](how-far-apart-can-two-near-winners-be.md) gives, for $s_0\le a<b$,
$$
 \int_a^b |R_T(y)-R(y)|^2\,dy
 \le 2E\left(b-a+2\sqrt{0.188}\right).
$$
In particular the long-run mean squared error is at most $2E$, even though the truncated distance is smooth and its winners need not be corners. The same stability inequality works for the first dial of §3 with its own endpoint range, since the omitted part of $F$ is unchanged.

## 6. What the experiment answers

A finite, independently count-checked [test of the spectral readout](reading-a-thousand-steps-from-zeros.md) reconstructs the gains from 2 through 1,024 with an explicit allowance for missing higher frequencies. It uses localized averages instead of estimating a derivative from two very close, noisy samples.

The main insight is that **the object and the way of looking at it are both doing work**. The same rotations support a complete readout and a readout guaranteed to miss infinitely many transitions. The regular spacing of numbers by addition, in contrast with the equal spacing of powers on a logarithmic axis, tells us where to look and how to separate the repeats. That is a direct connection with the starting question.

The representation describes a mathematical signal. To turn it into a physical claim one would need an independently specified system, a measurement rule and a successful prediction on observations not used to choose the model. The identity alone supplies none of those.
