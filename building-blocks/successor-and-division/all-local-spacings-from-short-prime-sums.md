# All local spacings from short prime sums

**17 December 2026 · Proposed equivalence for review.** We take [RH](https://math.mit.edu/~drew/shortgrh/) as an input. For every fixed $1/2<b<1$ we give a prime-only test equivalent to the **full GUE conjecture for the local statistics of zeta zeros**. The test uses primes below $R^b$ at observation height $R$. The limiting identity in this test is conjectural. We do not establish it or claim priority. The proof uses the [half-band reconstruction argument](the-half-band-for-point-patterns.md), including its conditional-density input.

## 1. Why this is a bigger question than counting primes

RH puts the nontrivial zeros on a line. It tells us neither the location of each successive point by itself nor, by any general deduction known to us, the predicted statistics of **groups** of points high on that line. If we magnify the line until the average gap is one, do all local arrangements have the same limiting law as eigenvalues in the bulk of a large random Hermitian matrix with the unitary Gaussian law?

There is a precise way to ask that question using the very first rule about numbers. Count up by one. When a number cannot be built by multiplying smaller whole numbers above one, keep it. Give each such prime $p$ a wave with frequency $\log p$. A factor of $p$ now contributes an extra cycle of phase under multiplication because $\log(pn)=\log p+\log n$. Add the waves and measure how often they reinforce one another.

Here we derive a test involving only primes a little beyond the square root of the height, with a suitable family of weights. For instance at height $R$ the entire test family can use only primes below $R^{0.51}$. It still asks for an asymptotic law as $R$ goes to infinity, including correlations of arbitrarily high order. A short list of frequencies is not the same thing as a short proof.

There is major prior work. [Montgomery](https://public.websites.umich.edu/hlm/paircor1.pdf) studied pairs. [Rudnick and Sarnak](https://www.math.tau.ac.il/~rudnick/papers/RudnickSarnakCRAS1994.pdf) obtained higher correlations on restricted Fourier supports. [Brad Rodgers](https://brad-rodgers.github.io/gueandarith.MMJ.03312024.pdf) proved an arithmetic equivalence for the full GUE conjecture and related it to prime and almost-prime statistics. Our question here is how far a **fixed observation band** can determine the entire limiting law, using a different family of observations.

## 2. Statement of the test

Fix $1/2<b<1$. Use any complex smooth function $w$ compactly supported in $(-b/2,b/2)$. Put
$$
 \phi(u)=\widehat w(u)=\int w(t)e^{-2\pi iut}\,dt,\qquad
 a(s)=\int w(t+s)\overline{w(t)}\,dt .
$$
Thus $a(0)=\int |w|^2$, $\widehat a=|\phi|^2$, and $a$ vanishes outside a compact subset of $(-b,b)$. For $L=\log R$, $R\le x\le2R$ set
$$
 P_R(w,x)=a(0)-\frac2L\Re\sum_{p<R^b}
       \frac{\log p}{\sqrt p}\,a(\log p/L)\,p^{-ix}.                  \tag{1}
$$
The sum is over primes only.

For the intensity-one sine process $\mathcal S$, define
$$
 \mathcal D(w)=\mathbb E\exp\left(-\sum_{u\in\mathcal S}|\phi(u)|^2\right).
$$
This target has a deterministic expression. With $s(u)=\sin(\pi u)/(\pi u)$, $s(0)=1$, and $d(u)=1-e^{-|\phi(u)|^2}$,
$$
 \mathcal D(w)=
 \sum_{k=0}^\infty \frac{(-1)^k}{k!}\int_{\mathbb R^k}
   \prod_{j=1}^k d(u_j)\,\det[s(u_i-u_j)]_{i,j=1}^k\,du_1\cdots du_k . \tag{2}
$$
The term at zero is one. This follows by expanding the product $\prod(1-d)$ and using factorial correlation densities. The determinant is between zero and one by the Gram representation of $s$ on $[-1/2,1/2]$ and Hadamard's inequality. The absolute sum is at most $\exp(\int d)$, justifying the expansion. Equation (2) is a Fredholm determinant.

Take the full GUE conjecture in the form of [Arias de Reyna and Rodgers, Conjecture 1](https://arxiv.org/pdf/2311.13441#page=2). Choose $x$ uniformly from $[R,2R]$ and form
$$
 \xi_{R,x}=\sum_{\gamma>0}\delta_{(x-\gamma)L/(2\pi)} .               \tag{3}
$$
The sign convention is reversed relative to that paper, which makes no difference since the limiting law is reflection invariant. For each fixed $k\ge1$ and each continuous compactly supported test of $k$ real arguments, the conjecture says that the expected sum over ordered tuples of **distinct indices** converges to the integral against the determinant in (2). Multiplicities in the original list are retained.

**Claim.** For any one fixed $b$ in the stated range the following are equivalent.

1. The full GUE conjecture holds.
2. For every $w$ above we have
$$
 \boxed{\qquad\lim_{R\to\infty}\frac1R\int_R^{2R} e^{-P_R(w,x)}\,dx
       =\mathcal D(w).\qquad}                                       \tag{4}
$$

A [one-bit observation version](all-local-spacings-from-one-bit-observations.md) uses a single random direction to look at the rotating frequencies, without giving the reader a table of prime or zero locations.

## 3. Why the test only needs primes

For clarity we derive the smoothed explicit formula with the normalization used here. Define
$$
 V_R(w,x)=\int|\phi|^2\,d\xi_{R,x}.
$$
The signed-ordinate sum adding the negative ordinates differs from $V_R$ by $o(1/L)$ uniformly, by rapid decay and the classical zero count. The [distance function](the-primes-in-one-random-projection.md#2-the-object-and-the-unknown-direction) satisfies in the sense of distributions
$$
 F''(v)=\sum_\gamma e^{i\gamma v}
       =B''(v)-\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}
                 (\delta_{\log n}+\delta_{-\log n})(v).                \tag{5}
$$
The first sum is signed and includes multiplicities. The second identity uses [Suzuki's screw-function formula](https://arxiv.org/pdf/2206.03682), with the background extended evenly before differentiating. Here $\Lambda(p^k)=\log p$ for every $k\ge1$ and is zero otherwise. At the origin $B''$ is a distribution. Pair (5) with $L^{-1}e^{-ixv}a(v/L)$. The left side gives precisely the signed-ordinate sum, by the definition of $\phi$.

The background contributes $a(0)+O_w(1/L)$ uniformly on $[R,2R]$. For details, on $v>0$ the ordinary derivative away from zero is
$$
 B''(v)=e^{v/2}-\frac{e^{-v/2}}{e^{2v}-1}.
$$
Subtract $\tfrac12 |v|\log(1/|v|)$ near zero with a smooth cutoff. The remainder has locally bounded second derivative on either side, with at most a point mass at zero because its one-sided first derivatives have finite limits. The singular term on $[-1,1]$ acts on a test $\psi$ by
$$
 \int_0^1 \frac{2\psi(0)-\psi(v)-\psi(-v)}{2v}\,dv
$$
up to a constant multiple of $\psi(0)$ and bounded terms from the cutoff. This follows by two integrations by parts off $(-\epsilon,\epsilon)$ and passage to the limit. With $\psi(v)=e^{-ixv}a(v/L)$ the integral is $a(0)\log x+O_w(1)$, using $\int_0^1 (1-\cos(xv))\,dv/v=\log x+O(1)$. The distant smooth terms before division by $L$ contribute $O_w(1+R^{b/2}/x)$ by one integration by parts on the growing exponential and absolute integration on the decaying term. Finally $\log x=L+O(1)$. Thus
$$
 V_R(w,x)=a(0)-\frac2L\Re\sum_{2\le n<R^b}
    \frac{\Lambda(n)}{\sqrt n}a(\log n/L)n^{-ix}+O_w(1/L).           \tag{6}
$$

To pass from (6) to (1), let $E_R$ be the terms of powers $p^k$ with $k\ge2$, including the factor $2/L$. They satisfy
$$
 \sup_{R\le x\le2R}|E_R|\ll_w1,\qquad
 \frac1R\int_R^{2R}|E_R|^2\,dx\ll_w L^{-2}.
$$
For the first bound use $\sum_{p\le Y}(\log p)/p\ll\log(2Y)$ and convergence for higher powers. For the second use $\sum_{p,k\ge2}(\log p)^2/p^k<\infty$ with $p$ prime and $k\ge2$. In detail, in the mean square of a polynomial of length $N=\lfloor R^b\rfloor$ the off-diagonal kernel is bounded by $2N/(R|m-n|)$. The absolute row sums are $O(N\log(2N)/R)=o(1)$. Hence the mean square is bounded by a constant times the sum of squared coefficients. Since $V_R\ge0$, $P_R$ is bounded below uniformly in $R$ for each $w$. The exponential is Lipschitz on that lower-bounded range. Consequently
$$
 \frac1R\int_R^{2R}\big|e^{-P_R(w,x)}-e^{-V_R(w,x)}\big|\,dx
   =O_w(1/L).                                                       \tag{7}
$$
This removal of higher powers works for these averages. In the [individual prime-delay calculation](the-primes-in-one-random-projection.md) the higher powers remain directly visible.

## 4. Passing to random local patterns

We record the compactness facts used here. The laws of $\xi_{R,x}$ are tight in the vague topology on locally finite counting measures. The expected count on any fixed compact interval is bounded by integrating first in $x$ and using $N(Y)\ll Y\log(2Y)$. More precisely, the expectation on $[j,j+1]$ is $O(1+\log(2+|j|))$ uniformly in $R\ge3$. Each ordinate occupies $x$-length at most $2\pi/L$ and only ordinates up to $2R+2\pi(1+|j|)/L$ matter. In a displaced interval of length $R+O(1)$ the unit-interval estimate $N(t+1)-N(t)\ll \log(2+t)$ gives the stated bound. Thus
$$
 \sup_R \mathbb E\int_{|u|>M}(1+|u|)^{-3}\,d\xi_{R,x}(u)\to0.
$$
All subsequential limits are tempered counting measures almost surely and admit the same expected tail bounds, by compact approximation. In particular evaluating the Laplace functional at any nonnegative Schwartz function is continuous under this convergence of laws with these tail bounds.

We may use interchangeably convergence in law to the sine process and the formulation of GUE in Section 2. For this particular scaling, [Fujii's moment estimate as given in Arias de Reyna and Rodgers, Corollary 35](https://arxiv.org/pdf/2311.13441#page=27) gives uniform bounds of every fixed order for counts in each compact interval. To apply the stated estimate on one side of $x$ to intervals on both sides, shift the averaging interval by $O(1/L)$, with a negligible boundary by the classical unit-interval count. Hence vague convergence in distribution gives convergence of all compactly supported factorial correlations by uniform integrability. The tuple statistic is continuous on counting measures for continuous compactly supported tests by inclusion-exclusion over coincidences of **indices**, including in a limit with coincident locations. Conversely, under correlation convergence, every subsequential limit has the factorial moment measures of the sine process. These determine the law, since on each compact set the determinant bound one makes the factorial expansion of its Laplace functional absolutely convergent. These arguments also explain the need for moment control when considering the converse.

Under GUE we now have (4) by applying convergence of the laws to $|\phi|^2$ and using (7). The remaining issue is whether the limited family of functions in (4) is enough to go back.

## 5. Recovering a joint law from the scalar tests

Let $\xi$ be any subsequential limit of (3), assuming (4). For every permitted $w$ it has the same Laplace reading at $|\widehat w|^2$ as the sine process by (7). We claim the random variables
$$
 Q_X(w)=\int|\widehat w|^2\,dX
$$
have **the same joint law** for $X=\xi$ and $X=\mathcal S$, over any finite list of windows.

We give a factorization argument to avoid assuming that knowing each marginal determines a joint law. Fix smooth windows $w_1,\ldots,w_k$ and $\lambda_j\ge0$. For a small mesh $\delta$ choose a smooth approximate identity $g_\delta$ of integral one supported in $[-\sqrt\delta,\sqrt\delta]$, by dilating a fixed bump. Approximate each window by
$$
 w_{j,\delta}(t)=\delta\sum_n w_j(n\delta)g_\delta(t-n\delta).
$$
The approximants converge with every derivative and have supports in a common compact subinterval of $(-b/2,b/2)$. Indeed the mesh quadrature error for a fixed derivative of order $r$ is $O_{r,m}(\delta^m(\sqrt\delta)^{-r-m})$ by Poisson summation and $m$ integrations by parts on the bump product, for any $m>r+1$. The convolution with the approximate identity itself converges.

Their Fourier transforms are $\widehat g_\delta(u)$ times Laurent polynomials in $e^{-2\pi i\delta u}$ with exponents in a common interval of integers $[l,r]$ from the nonzero samples. The weighted sum of their squared moduli is
$$
 |\widehat g_\delta(u)|^2\,P(e^{-2\pi i\delta u})
$$
for a nonnegative trigonometric polynomial $P$ of degree at most $r-l$. A nonnegative trigonometric polynomial of degree $d$ on the circle is $|B|^2$ there for a polynomial of degree at most $d$ by Fejér–Riesz factorization. One can see this by multiplying by $z^d$ for the actual degree, pairing reciprocal-conjugate roots off the circle and taking half the even multiplicity of each root on it, then fixing the positive scalar. The zero polynomial is immediate.

Multiply $B$ by the unimodular monomial $z^l$. This keeps every exponent in the original interval. We have exhibited a smooth window $W_\delta$, made of translates of $g_\delta$ in the permitted interval, such that
$$
 |\widehat W_\delta|^2=\sum_j\lambda_j|\widehat w_{j,\delta}|^2 .
$$
The right side converges in Schwartz space to $\sum_j\lambda_j|\widehat w_j|^2$. For almost every configuration of either law the integrals converge by temperedness. Bounded convergence of the exponentials gives equality of all joint Laplace transforms. This proves the claim.

## 6. From joint law to equality of patterns

Choose a countable dense set of smooth compactly supported windows, dense on each member of a compact exhaustion with the smooth test topology. For a tempered counting measure $X$, $Q_X$ is continuous in that topology. Couple $\xi$ and $\mathcal S$ with equal values of this entire countable family almost surely. This is possible by the equality of joint laws, taking the common sequence and sampling each conditional law given that sequence. The spaces of locally finite counting measures and countable sequences are standard Borel. Continuity then gives equality for **all** permitted windows on the same event.

Polarization now gives equality of the integrals of $\widehat w\,\overline{\widehat v}$ for all pairs of windows. These are the Fourier transforms of $w*\widetilde v$, where $\widetilde v(t)=\overline{v(-t)}$. The linear span of such convolutions is dense in $C_c^\infty((-b,b))$. In detail, for $t_0$ in this difference interval choose $a_0,b_0$ in $(-b/2,b/2)$ with $a_0-b_0=t_0$. For a test supported near $t_0$ translate it by $b_0$ to obtain a window near $a_0$, and let $v$ approach a unit point mass at $b_0$ by smooth bumps. The convolutions approximate the original test. A finite partition of unity handles the general case. Thus the two configurations agree throughout the band in the sense of [equation (1) of the reconstruction note](the-half-band-for-point-patterns.md#1-the-question-and-the-two-answers).

As $b>1/2$, almost every sine configuration is uniquely determined among tempered counting measures by that band. Hence $\xi=\mathcal S$ in the coupling. Every subsequential limit has the sine law, proving GUE and the converse in Section 2.

## 7. A check on the scope of the claim

The restriction $\log p/\log R<b$ applies to **each input frequency**. Taking an exponential of the sum mixes arbitrarily many of them. In a product of $k$ such inputs the total frequency budget can be of order $kb$. The existing restricted-support theorems do not supply (4) just because $b<1$.

The first two moments illustrate the distinction. For the centered prime polynomial $a(0)-P_R(w,x)$ the mean tends to zero and the variance tends to
$$
 2\int_0^b s|a(s)|^2\,ds .
$$
The diagonal gives this by partial summation from the prime number theorem. The difference-frequency off-diagonal is negligible by the row bound in Section 3. The sum-frequency kernel is $O(1/R)$ since $pq\ge4$, and the sum of absolute coefficients is $O_w(R^{b/2}/L)$ by partial summation. This matches the variance $\int\min(1,|s|)|a(s)|^2\,ds$ from the two-point sine density by Plancherel. Matching the variance alone does not determine the required Laplace law.

The boundary $1/2$ is sharp for the [individual configuration reconstruction](the-half-band-for-point-patterns.md) away from equality. We have not shown that (4) would fail to characterize a **stationary law** at or below it. We have also not supplied a stable finite inversion. What (4) buys is a precise target involving a restricted range of ordinary primes, while the proposed implication covers arbitrarily large fixed groups of consecutive gaps by [the equivalences for GUE](https://arxiv.org/pdf/2311.13441#page=3).
