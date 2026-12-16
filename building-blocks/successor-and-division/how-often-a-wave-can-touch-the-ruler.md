# How often a wave can touch the ruler

**17 December 2026 · Proposed probability estimates for review.** This is the continuous model for a question raised by the [readout that misses primes](the-raw-readout.md). It can also be studied independently. The derivation below has not been independently checked. We make no claim of priority.

## 1. What is being counted?

Lay a straight ruler above a curve, tilt it and lower it until it touches. Repeat at every angle. Much of the curve can stay hidden. If the curve is rough in a particular way, can we predict how many boxes of width $r$ along the horizontal axis contain something the ruler can touch?

In the model here a roughness parameter $H$ lies strictly between 0 and 1. It specifies how the **slope** fluctuates. On a horizontal interval of length $r$, a typical change of slope is of size $r^H$. Our proposed estimates say that, per unit length, the expected number of occupied boxes is between fixed positive multiples of $r^{-H}$. This statement has no extra factor growing like a power of a logarithm.

There is a physical interpretation. The construction is the variational solution of a one-dimensional equation for wave steepening. A gap of length $d$ on the original line means that a whole interval of initial positions has merged at one location. The expected number of such gaps longer than $r$ per unit of original length is also comparable to $r^{-H}$. This gives an integrated prediction for the distribution of shock sizes.

The dimension $H$ for fractional Brownian initial velocity is the subject of [Molchan's paper, including the work of Sinai and Handa](https://arxiv.org/pdf/1611.02521#page=3). We ask for constant-factor probability, moment and gap-count estimates. We also give a separate argument about how long a path stays below a fixed level. The two-sided **integrated** and one-sided **unintegrated** events below are different from the one-sided integrated persistence problem.

## 2. Statements

Take standard two-sided fractional Brownian motion $B$ pinned at 0, with
$$
 \mathbb E B(x)B(y)=\tfrac12(|x|^{2H}+|y|^{2H}-|x-y|^{2H}),\qquad
 I(x)=\int_0^x B(v)\,dv.
$$
Let $D$ be the allowed interval and $F$ the score. For each tilt $t\in\mathbb R$ let $R(t)$ be the rightmost maximizer of $F(x)+tx$ on $D$. A **contact** is any point maximizing for at least one tilt, ties included. Write $S$ for the set of contacts and set
$$
 A_r=\{S\cap[-r,r]\ne\varnothing\},\quad
 M_r=\operatorname{Leb}\{t:R(t)\in[-r,r]\}.
$$
Consider two settings,
$$
 (D,F)=(\mathbb R,I-x^2/2)\quad\text{or}\quad([-1,1],I).
$$
All estimates below are for small $r>0$. The notation $\asymp$ allows positive constants depending on $H$, the fixed model, and on $q$ in a moment estimate, independent of $r$.

**Claim A.** In both settings,
$$
 \Pr(A_r)\asymp r^{1-H},\qquad
 \mathbb E M_r^q\asymp r^{1-H+Hq}\quad(0<q<\infty). \tag{1}
$$
The upper bound for $\Pr(A_r)$ remains true if a point within $r^{1+H}$ of the best score at its tilt suffices. In the whole-line case $S$ is stationary and almost surely has length zero. If $\rho$ counts expected complementary intervals by length per unit horizontal length, then
$$
 \rho((r,\infty))\asymp r^{-H}. \tag{2}
$$
The same power describes the expected number of mesh intervals of length $r$ meeting $S$ in a unit interval.

**Claim B.** The following probabilities are comparable to the indicated power, as $T\to\infty$,
$$
 \Pr\left(\sup_{0\le x\le T}B(x)\le1\right)\asymp T^{-(1-H)},
 \qquad
 \Pr\left(\sup_{|x|\le T} I(x)\le1\right)\asymp T^{-(1-H)}. \tag{3}
$$
The first estimate has a stronger predecessor for $H<1/2$ in [Mönch, Theorem B](https://arxiv.org/pdf/2607.21374#page=5). The logarithmic exponents trace back to Molchan. A [separate argument on logarithmic time](how-fast-persistence-settles.md) addresses limiting constants and rates.

The main difficulty is that a path selected **because it has a contact** need not have typical fluctuations. We will bound the fluctuations under that selection. Simply discarding a Gaussian tail of probability $r^2$ without conditioning tends to introduce powers of $\log(1/r)$.

## 3. First moments

The Gaussian process has continuous paths, stationary increments, and $B(cx)$ has the law of $c^H B(x)$ for $c>0$. On the whole line $B(x)=o(|x|)$ almost surely. For example maximal moments on $[-L,L]$ scale as $L^{Hq}$ for every fixed positive order $q$, by the usual Gaussian supremum bound or the dyadic chaining argument of §7 without conditioning. Apply this estimate on dyadic ranges. Hence $I(x)=o(x^2)$ and every maximum exists. On bounded tilt ranges the positions stay bounded. At an interior contact the derivative gives $t=-F'(x)$, so on a compact interior interval all relevant tilts are bounded. Contacts are relatively closed there by passage to a subsequence. All events below can be tested on compact sets of positions and tilts and by projection or countable approximation. The rightmost convention has no effect on tilt length since distinct extreme choices give a jump of the monotone maximizer and there are at most countably many jumps.

**Whole line.** Shifting the horizontal origin to $a$ replaces $B(x)$ by $B(a+x)-B(a)$ and changes the score, apart from this replacement, by an affine function. Thus $S$ and the random measure
$$
 M(J)=\operatorname{Leb}\{t:R(t)\in J\}
$$
are stationary in the horizontal variable. In particular $\mathbb E M(J)$ is a fixed multiple of length. It is locally finite since an interior winner satisfies $t=x-B(x)$. The multiple is 1. For detail, put $T(x)=\sup\{t:R(t)\le x\}$. For $|x|$ large the winning location satisfies $R(t)/t\to1$ as $|t|\to\infty$, by $t=R(t)-B(R(t))$ and boundedness of the tilts associated to bounded locations. Thus $T(x)/x\to1$ as $x\to+\infty$. Almost surely
$$
 M((0,x])=T(x)-T(0).
$$
The normalized mass is bounded by $1+2\sup_{[0,x]}|B|/x$, uniformly integrable for $x\ge1$. This proves the assertion, so $\mathbb E M_r=2r$.

**Finite interval.** We show $\mathbb E M_r\asymp r$. Write $M_D(J)$ for the same measure with $F=I$ on the specified interval. Decreasing the allowed interval while keeping $J$ cannot decrease this measure since existing contacts remain optimal, apart from irrelevant tie settings. For $|a|\le1/4$ and $r\le1/8$ put $J_a=a+[-r,r]$. By stationary increments and the affine change of score,
$$
 \mathbb E M_{[-2,2]}(J_a)
 \le\mathbb E M_{a+[-1,1]}(J_a)=\mathbb E M_r
 \le\mathbb E M_{[-1/2,1/2]}(J_a).
$$
Integrate over $a$. The outer integrals are bounded below on the left by $2r\,\mathbb E M_{[-2,2]}([-1/8,1/8])$ and above on the right by $2r\,\mathbb E M_{[-1/2,1/2]}([-3/8,3/8])$. The upper constant is finite by the slope bound. The lower one is positive because $B$ has positive probability of being uniformly close to $-x$ on $[-2,2]$. On such a path a fixed interval of tilts has all winners in $[-1/8,1/8]$. To see the positive probability, the centered continuous Gaussian law gives positive mass to any sup-norm ball about zero. This follows by covering the separable path space by countably many smaller balls and subtracting two independent samples in the same ball. Translation by a smooth compactly supported function equal to $-x$ on this range preserves positivity by §4.

**An endpoint version.** For the first probability of (3) also use $D=[0,1]$, $F=B$, with the sole tilt $t=0$. Here $A_r$ means the maximum is attained in $[0,r]$ and we use the gain
$$
 M_r=\max_{[0,1]} B-\max_{[r,1]} B.
$$
Stationary increments and scaling give
$\mathbb E M_r=(1-(1-r)^H)\mathbb E\max_{[0,1]}B\asymp r$.
This setting has the same first-moment input as the other two.

## 4. Gaussian translations that act at a chosen scale

We give details to specify the cost of changing a path. Realize $B(x)=W(b_x)$ in a real Gaussian Hilbert space, where $W(w)$ is centered Gaussian, linear in $w$ in mean square, with covariance given by the Hilbert inner product. One explicit choice on two copies of $L^2(0,\infty)$ is
$$
 b_x(\xi)=c_H\,\xi^{-H-1/2}(\cos(x\xi)-1,\sin(x\xi)).
$$
Take $c_H$ so $\|b_1\|=1$. The defining integral converges at both ends and rotation and dilation give $\|b_x-b_y\|=|x-y|^H$, verifying the covariance. A deterministic shift by $w$ adds $\langle b_x,w\rangle$ to $B(x)$. For an event $E$ in Gaussian coordinates the probability of its translate is
$$
 \Pr(E+w)=\mathbb E[{\bf1}_{E}\exp(-W(w)-\|w\|^2/2)]. \tag{4}
$$
One can condition on the orthogonal complement of $w$ and translate a single normal variable. In particular no translation invariance of the probability law is being assumed.

Every smooth function $g$ vanishing at zero with smooth compactly supported derivative can be added to $B$. The squared norm required is bounded by a constant times
$$
 \int_{\mathbb R}|\widehat {g'}(\xi)|^2 |\xi|^{2H-1}\,d\xi .
$$
Use Fourier inversion of $g'$ and integrate from 0 to $x$. This inserts $(e^{ix\xi}-1)/(i\xi)$, whose real and imaginary parts fit the two coordinates above. The integral is finite even when $g$ has distinct limits at the two ends. The rescaled shift $r^H g(x/r)$ costs the same norm.

Let $d=1$ for $F=I$ with or without the parabola and $d=0$ for the endpoint version. Denote the induced change of $F$ by $L_w(x)$, so $L_w$ is the integral of the shift of $B$ when $d=1$. Fix
$$
 \max(0,2H-1)<\beta<H .
$$
We need directions $v_r$ of uniformly bounded norm with the following properties for absolute-in-$r$ constants $c,C>0$,
$$
 \begin{aligned}
 L_{v_r}(x)&=0&&(|x|\le r),\\
 L_{v_r}(x)&\le-c\,r^{H+d}(|x|/r)^{\beta+d}&&(|x|\ge2r,\ x\in D),\\
 |L_{v_r}(x)|&\le C\,r^{H+d}(1+|x|/r)^{\beta+d}&&(\text{all }x).
 \end{aligned} \tag{5}
$$
Choose a smooth odd function $g$ zero on $[-1,1]$, increasing from 0 to 1 on $[1,3/2]$, then constant. Add to $B$ the function
$$
 -r^H\sum_{j\ge0}2^{j\beta} g\!\left(\frac{x}{2^j r}\right).
$$
The norms of the terms are $O(2^{j(\beta-H)})$, summable. On $x\ge2r$ the sum before the sign and scale is comparable to $(x/r)^\beta$ by a geometric series. Its integral has the corresponding additional factor of length. For the integrated model this works on both sides by oddness. For the endpoint model only $x\ge0$ is required in the second line of (5).

Fix once and for all large constants $C_0,C_1$. Call a direction $w$ admissible at $r$ when
$$
 \|w\|\le C_0,\qquad
 |L_w(x)|\le C_1 r^{H+d}(1+|x|/r)^{\beta+d}.
 \tag{6}
$$
Use constants large enough to include $v_r,v_{r/2}$ and their negatives. They can also include the signed unit directions
$$
 \pm\frac{b_x-b_y}{|x-y|^H},\qquad |x|,|y|\le r,\quad x\ne y .
$$
Indeed at $|u|\le2r$ use Cauchy–Schwarz. At $|u|>2r$ use the covariance formula. For $2H\le1$ differences of $|u-x|^{2H}$ are bounded by $|x-y|^{2H}$. For $2H>1$ the bound is $C|u|^{2H-1}|x-y|$. The term from $|x|^{2H}-|y|^{2H}$ satisfies the corresponding estimate with $r$ in place of $|u|$. After division by $|x-y|^H$ and integration if needed, these give (6).

## 5. Controlling a rare selection without a logarithmic loss

Let $E_r$ be the event of a position within distance $r$ of zero and within $r^{H+d}$ of optimal score for at least one allowed tilt. For the endpoint model use only tilt zero. These events increase with $r$. Put $p(r)=\Pr(E_r)$. For a temporary cutoff $0<r_0<1$ define the finite number
$$
 U=\max\left(1,\sup_{r\ge r_0}r^{H-1}p(r)\right).
$$
We claim that for every admissible $w$ at $r\ge r_0$ and $t\ge1$,
$$
 \Pr(E_r,\ W(w)>t)\le C U r^{1-H}e^{-c t^2}. \tag{7}
$$
All constants are independent of the cutoff. The factor $U$ will be absorbed in §6.

Choose a large fixed $K>2$ and put $R=Kr$. For $x$ with $|x|\le r$ and $|y|\ge2R$, (5)–(6) give
$$
 L_{-w+a v_R}(x)-L_{-w+a v_R}(y)\ge0,
 \qquad a=C_2 K^{\beta-H}.
$$
In detail, the loss from $w$ is at most a constant times $r^{H-\beta}|y|^{\beta+d}$ and the gain from $a v_R$ is at least $caR^{H-\beta}|y|^{\beta+d}$. Choose $C_2$ large enough, then $K$ large enough that $0<a<1/4$. Keep both fixed.

A translation by any positive multiple of $-w+a v_R$ sends $E_r$ into $E_{2R}$. Use the original witnessing tilt and position. All positions outside the larger interval are still beaten up to the original tolerance. If the new optimum is inside the larger interval, it witnesses the new event itself. Otherwise the original position remains good enough. In particular this argument requires no stability of a chosen maximizing tilt.

Split $\{E_r,\ W(w)>t\}$ according as $W(v_R)\le t/(2a)$ or $W(v_R)>t/(2a)$. In the first part translate by $f=\eta t(-w+a v_R)$. There $W(f)\le-\eta t^2/2$, while $\|f\|^2\le C\eta^2 t^2$. Fix $\eta>0$ small. Equation (4) and the inclusion just proved bound the probability of this first part by $e^{-c_1t^2}p(2R)$. The second part lies in $E_{2R}$ even without translating. Hence
$$
 \Pr(E_r,W(w)>t)
 \le e^{-c_1t^2}p(2Kr)+\Pr(E_{2Kr},W(v_{Kr})>t/(2a)). \tag{8}
$$
The new direction is admissible at $2Kr$. Iterate. The terminal term tends to zero by the ordinary normal tail and the uniform norm bound, since $1/(2a)>2$. The sum is at most
$$
 U r^{1-H}\sum_{j\ge0}(2K)^{(j+1)(1-H)}
       \exp\!\left(-c_1 t^2(2a)^{-2j}\right).
$$
For $t\ge1$ the sum is $O(e^{-c t^2})$. This proves (7). The essential point is that the compensating perturbation acts over a **larger** interval, where a smaller Gaussian coefficient suffices. The threshold in the exceptional event therefore grows at every iteration.

## 6. Using the first moment

By (5), a translation by $L v_r$, for a large fixed positive $L$, sends $E_r$ into
$$
 \{M_{2r}\ge c_3 r^H\}. \tag{9}
$$
For the integrated problem let $x$ and $t$ be witnesses. At $|y|\ge2r$ the added advantage over $y$ is at least $cLr^{H+1}(|y|/r)^{1+\beta}$. It absorbs both the original tolerance and the cost $r^H |y-x|$ of changing the tilt by at most $r^H$. All these new tilts have every winner in $[-2r,2r]$. In the endpoint problem the added advantage over $y\ge2r$ absorbs the tolerance and leaves at least $r^H$ gain over the outer maximum. This proves (9).

Take $r$ sufficiently small that §3 applies to $2r$. On $E_r\cap\{W(v_r)\le D_0\}$ the density factor in (4) for this shift has a positive lower bound depending only on $D_0$ and the fixed constants. By (9), Markov's inequality and §3 this gives
$$
 \Pr(E_r,W(v_r)\le D_0)\le C(D_0) r^{1-H}.
$$
Use (7) on the remaining event. Choose a fixed $D_0$ so large that its bound is at most $U r^{1-H}/2$. On the other, larger scales the ratio $p(r)/r^{1-H}$ has a fixed bound since $p(r)\le1$. Taking the supremum yields $U\le C'+U/2$, uniformly in $r_0$. Sending $r_0$ to zero proves
$$
 \Pr(E_r)\ll r^{1-H},\qquad
 \Pr(E_r,|W(w)|>t)\ll r^{1-H}e^{-c t^2}\quad(t\ge1) \tag{10}
$$
for every admissible direction, using both signs.

## 7. Recovering the lower bounds

The increment directions in (6) allow a local supremum estimate
$$
 \Pr\left(E_r,\ \sup_{|x|\le r}|B(x)|>C t r^H\right)
 \ll r^{1-H}e^{-c' t^2}\qquad(t\ge1). \tag{11}
$$
Use dyadic grids on $[-r,r]$ starting with $0,\pm r$, joining each new point to a neighboring coarser point. At level $j$ there are $O(2^j)$ edges of length at most $2^{-j}r$. Test the normalized increments against $t\sqrt{j+1}$ times a large constant using (10). The sum of failure probabilities is bounded as in (11), and $\sum_{j\ge0}2^{-jH}\sqrt{j+1}$ converges. Use continuity for the supremum. The same reasoning without $E_r$ uses ordinary Gaussian tails.

On its support $M_r$ is bounded by $2\sup_{|x|\le r}|B(x)|+2r$ in the integrated problems, by the derivative at a contact. For the endpoint variant use $M_r\le2\sup_{[0,r]}|B|$. Each is zero off $A_r\subseteq E_r$. Integrating (11) gives the upper moment bound in (1). Conversely $\mathbb E M_r\gg r$ and the bound on $\Pr(A_r)$ imply that
$$
 \mathbb E[M_r{\bf1}_{M_r\ge c_4 r^H}]\gg r
$$
for some fixed $c_4>0$. Cauchy–Schwarz and the second-moment upper bound now give
$\Pr(M_r\ge c_4r^H)\gg r^{1-H}$. This proves all the lower bounds in (1), including orders below one.

For (3) work on the finite domains. The event $F(x)\le r^{H+d}$ for all $x\in D$ puts the origin within tolerance at tilt zero, so has probability $O(r^{1-H})$. Conversely take actual contacts in $[-r,r]$ and impose $\sup_{|x|\le r}|B(x)|\le C r^H$ and $W(v_r)\le C$. By the lower bound just proved and (10)–(11), the event still has probability $\gg r^{1-H}$ for fixed large $C$.

In the endpoint case the maximum is already at most $C r^H$. In the integrated case an interior contact $x$ gives a supporting line
$$
 I(y)\le I(x)+B(x)(y-x)\le C' r^{1+H}+C' r^H |y|.
$$
Translate by a large fixed multiple of $v_r$. By (5) this forces $I(y)\le C'' r^{1+H}$ throughout $[-1,1]$, and (4) costs a fixed factor on the restricted event. This proves matching constant-factor bounds for small levels after a fixed rescaling of $r$. Apply self-similarity with $r=1/T$ to obtain (3).

## 8. Gaps and shocks

In the whole-line setting $S$ has zero length almost surely by stationarity and (1), since any fixed location has probability zero of being a contact. It is closed and unbounded in both directions. The complement is a countable disjoint union of bounded open intervals. If an interval $(a,b)$ is a component, the response jumps from $a$ to $b$ at one tilt by monotonicity and closedness. Conversely a jump with exactly two winners gives such a gap.

There are almost surely no triple ties at any tilt. Take three ordered disjoint compact intervals with rational endpoints and positive gaps. Choose smooth perturbations of $B$ supported strictly inside the two gaps, avoiding zero and with integral one in their own gap. They are allowable by §4. Their integrals change the two successive differences of the tilted interval maxima independently, by constants linear in the two perturbation coefficients. The additive constants from the integration origin cancel in these differences. Condition on the orthogonal complement of the two directions. The coefficients have a nonsingular two-dimensional Gaussian density. The required pair for simultaneous equality lies on a locally Lipschitz curve parametrized by the tilt, since the slopes of all positions in each fixed interval are bounded. Such a curve has plane measure zero. Take a countable union of these choices. The same argument with two intervals proves uniqueness at any fixed tilt almost surely.

Let $\rho(E)$ be the expected number of gaps with left endpoint in $[0,1)$ and length in $E$. This measure is locally finite away from zero by disjointness, and stationarity gives intensity $dx\,\rho(dl)$ in left endpoint and length. Integrating the portion of each gap within distance $r$ of its endpoints yields
$$
 \Pr(A_r)=\int\min(2r,l)\,\rho(dl),\qquad
 \int l\,\rho(dl)=1.
$$
This follows also by integrating over a unit observation interval and using Tonelli. Thus $\rho((2r,\infty))\le\Pr(A_r)/(2r)$. For a fixed sufficiently large $K$ the lower bound at $Kr$ minus the upper bound at $r$ gives
$$
 c r^{1-H}\le\Pr(A_{Kr})-\Pr(A_r)\le2(K-1)r\,\rho((2r,\infty)).
$$
This proves (2). Counting occupied mesh cells by expectation and stationarity gives the claimed box estimate directly from (1).

For the inviscid Burgers equation with initial velocity $-B(x)$, minimizing $-I(x)+(x-y)^2/2$ gives the initial locations at observation point $y$ at unit time. At a shock two locations are tied and the gap is the length of the initial interval between them. For the variational interpretation see [Molchan, §1](https://arxiv.org/pdf/1611.02521#page=2) and [Valageas, §2](https://arxiv.org/pdf/0810.4332#page=3) in the Brownian case. Equation (2) counts by **initial** length. A statement for a fixed observation location would require a separate sampling argument.

A final check is available at $H=1/2$. The two halves of integrated Brownian motion are independent after reflecting one side with the sign from the integral. Consequently the two-sided exponent $1/2$ in (3) corresponds to the familiar one-sided integrated Brownian exponent $1/4$. This factorization does not extend to general $H$.
