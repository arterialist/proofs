# Measuring overlap with a brightness threshold

**17 December 2026 · Mathematical draft for review.** Suppose several inputs illuminate the same ideal mask. The bright directions can tell us how strongly the inputs overlap. Here are two ways to state this. In one, we retain one bit at each direction but make several exposures. In the other, a single exposure retains the relative amplitudes and phases of different channels at bright locations.

The ideal intensity model is the squared Fourier amplitude for coherent point scatterers, as in [the prime scattering literature](https://arxiv.org/abs/1804.06279). The application below is a proposed readout in that model. It makes no assertion about realizable optics or detector noise.

## 1. Several one-bit exposures

Take real $C^7$ inputs $g_1,\ldots,g_d$ supported in $[1,2]$, with $d$ fixed. Let $S_X$ be the primes in $[X,2X)$, $P=|S_X|$ and $\kappa=X/P$. For each input $f$ record the fraction $r(f)$ of directions $0\le v<1$ where

$$
 \frac{\kappa^2}{X}\left|\sum_{p\in S_X} f(p/X)\exp(-2\pi i pv)\right|^2>\lambda .
$$

By the [tail formula](which-part-of-the-light-is-predictable.md#1-the-intensity-law) when $\sqrt X\log^2 X/\lambda\to0$ and $\lambda/X\to0$, $2\lambda r(f)\to\int f^2$. This also holds for the zero input. It follows by polarization that the symmetric matrix
$$
 G_{ij}=\int g_i(u)g_j(u)\,du
$$
can be read using $d^2$ exposures. For diagonal entries take $\widehat G_{ii}=2\lambda r(g_i)$. For $i<j$ use
$$
 \widehat G_{ij}=\lambda\left[r\left((g_i+g_j)/\sqrt2\right)
                           -r\left((g_i-g_j)/\sqrt2\right)\right].
$$
Every entry converges. These cross terms measure agreement including sign. Two separate power readings of $g_i$ and $g_j$ alone cannot tell the signs apart. Preparing sums and differences requires coherent control. With complex inputs two additional relative phases give the imaginary part by the same identity.

This is a consequence of the geometry of the bright peaks, not a general principle for all masks. It applies when the input changes smoothly across many openings. Features narrowing with $X$ would need a separate uniform estimate.

## 2. How few directions can one read?

Let $Y=\sqrt{X/\lambda}$. Suppose an upper bound $C$ for $\|f\|_1$ is known. Choose $K>C$ and a number $B>0$. Record only the intervals within $B/X$ of a reduced fraction with squarefree denominator $q$ and $\varphi(q)\le KY$. Set every unrecorded bit to zero. For large $X$ the intervals are disjoint by $q\le2\varphi(q)^2$ and $Y^2=o(\sqrt X)$. By the [denominator count](which-part-of-the-light-is-predictable.md#3-counting-denominators-by-how-dim-they-are) their total length is asymptotic to
$$
 (2B/X)\cdot K^2Y^2/2=BK^2/\lambda.
$$
For each fixed $B$ the resulting estimate converges to $\int_{-B}^B|\widehat f(t)|^2dt$. Indeed the proof of the tail formula restricted to these offsets works unchanged. The main terms at larger denominators cannot cross the threshold because $|\widehat f|\le C$. Distinct smaller rational approximations cannot intrude into these intervals for large $X$, since the qualifying points and the selected intervals fit inside their own disjoint neighborhoods of radius $1/(4q\sqrt X)$.

Given fixed accuracy, first choose $B$ large enough for the desired class of signals. For asymptotically exact recovery let $B$ grow slowly with $BY^2=o(\sqrt X)$. Squeeze between every fixed $B$ and the full readout. The measured proportion of the detector can tend to zero even while the estimate remains consistent.

There is also a sampling version. A single uniform random direction on the whole period gives a Bernoulli hit with probability $r=O_f(1/\lambda)$. With $m$ independent directions the energy estimator has variance $4\lambda^2 r(1-r)/m=O_f(\lambda/m)$. Instead draw uniformly on the selected intervals, of known total length $s$, and multiply the observed hit frequency by $2\lambda s$. This is unbiased for the **selected** readout and has variance at most $\lambda^2s^2/m=O_{B,K}(1/m)$ for fixed $B,K$. Angular placement must still resolve intervals of order $1/X$. The hardware has not become independent of the spatial scale. The [finite experiment](the-one-bit-diffraction-test.md) uses a regular pixel grid and checks a coarser grid. It does not measure this random-sampling variance bound.

## 3. One vector exposure

Stack the windows as a complex column $g$ and the amplitudes as $A=A_X(v)$, using either of the normalizations in the intensity law. For a nonzero vector $a$ put $P(a)=aa^*/\|a\|^2$. For a fixed number of channels the bright directions give the limit
$$
 2\lambda\int_{\|A\|^2>\lambda}P(A)\,dv
      \longrightarrow \int g(u)g(u)^*\,du .                            \tag{1}
$$

Indeed throughout the upper tail and its slightly enlarged approximation, the error vector in the rational approximation is $o(\sqrt\lambda)$. The main vector has norm at least $(1-o(1))\sqrt\lambda$. The difference of the two projectors is uniformly $o(1)$ by normalizing the vectors. Their scalar phase difference is irrelevant. The narrowing shell around the threshold has measure $o(1/\lambda)$ by the scalar tail estimate for the vector norm, applied to the two squeezing levels. The projector is bounded. We may therefore replace it by $P(\widehat g(t))$ at each rational offset, choosing an arbitrary bounded value where the vector vanishes. Counting the denominators as before gives
$$
 \int P(\widehat g(t))\|\widehat g(t)\|^2\,dt,
$$
which equals the right side of (1) by Plancherel. For binary openings use the convergent effective windows from the tail proof. This argument works as well with any bounded continuous function of the rank-one projector in place of the projector itself.

Conditioning on a bright reading makes its intensity in units of threshold have limiting survival probability $1/z$ for each $z\ge1$. Replacing $\lambda$ by $z\lambda$ in the last proof shows that in the limit this relative brightness and the projector are independent. The direction has the law of $P(\widehat g(t))$ with $t$ sampled in proportion to $\|\widehat g(t)\|^2dt$.

The matrix in (1) is a second-order tensor. The law arises because the same local arithmetic factor multiplies every component at a common angle. This is a specific reason a projection preserves information. It gives no evidence for a hidden spatial dimension.

## 4. What noise would do

If each zero bit flips to one independently with chance $p$, then for $M$ full-grid pixels of which $m$ are read and $h$ are genuine hits, the bias and standard deviation of the added high-threshold power are
$$
 2\lambda p(m-h)/M,\qquad (2\lambda/M)\sqrt{p(1-p)(m-h)} .
$$
If $p$ is known and the only fault is a zero-to-one flip, replacing the observed count $h'$ by $(h'-pm)/(1-p)$ removes the bias but leaves variance. A drifting background or missed true hits requires another model. See the [numerical effect on the weakest input](the-one-bit-diffraction-test.md).
