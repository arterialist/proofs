# What the brightest prime waves should do

**17 December 2026 · Plan before computing these spectra.** Earlier work looked at prime pairs, local congruences and another [use of the first 100,000 zeros](what-one-projection-recovered.md). The same zero file will be used here. We know the qualitative arithmetic of the examples. The new tests concern the absolute normalization, the predicted size distribution of the brightest frequencies, and recovery of a pair statistic from zeta waves alone.

## Light from a line of numbers

On $1<u<2$ use two real windows $g$, zero elsewhere, each rescaled to have integral of its square equal to one.

1. $g(u)$ proportional to $\sin^8(\pi\log_2 u)$.
2. $g(u)$ proportional to $\sin^8(\pi(u-1))\cos(6\pi(u-1))$.

With $e(t)=\exp(2\pi it)$ write
$$
 A_X(v)=X^{-1/2}\sum_n \Lambda(n)g(n/X)e(-nv),\qquad I_X(v)=|A_X(v)|^2.
$$
Here $\Lambda(p^j)=\log p$ and the other coefficients vanish. This describes a synthetic line of scatterers. It also comes from a band of real zeta frequencies. The observable is one full period of brightness. We can discard phase after measuring the power.

### Direct test with zero data

For the first window and $X=128,256,512,1024,2048$ use only the [Odlyzko file](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros1.gz). Take the ordinates with $\pi X\le\gamma\le10\pi X$ and on $1\le v<2$ compute

$$
 Z_X(v)=-\sum_\gamma X^{i\gamma}\int_1^2 g(u)u^{-1/2+i\gamma} e(-Xvu)\,du .
$$

Compare this directly with $A_X(v)$ and the first 64 positive Fourier coefficients of its **power** with the weighted pair counts computed from integers. Use at least $8X$ samples of $v$. Repeat with twice the quadrature resolution, and use a control replacing each zero by a random height in the same bin of size 128, with seed 260617 and the existing scrambling function. This control preserves broad density but changes the phases.

I predict a maximum complex amplitude error below 0.001 and a maximum absolute error in the recovered 64 coefficients below 0.001 at all five sizes for the real zeros. I expect both bounds to fail in the controls. Also report the second coefficient with and without higher prime powers. Its exact finite value can be far from the Hardy–Littlewood prediction. No conjecture about infinitely many twin primes is assumed.

### Tests at larger scales

Use $X=2^{18},2^{20},2^{22},2^{24}$ with both windows. Compute the spectrum from the arithmetic side. Compare 8 and 16 samples per unit $1/X$ of frequency or finer. Determine the fraction of the period where $I_X>\lambda$, with $\lambda=X^{0.56},X^{0.60},X^{0.65}$. Our asymptotic prediction for the fraction multiplied by $\lambda$ is **one half**. For $X=2^{24}$ I predict at least five of the six readings between 0.40 and 0.60. For comparison, at the largest size randomly permute the coefficients $\Lambda(n)$ on odd positions before applying the first window, leave the even positions alone and use NumPy default seed 260617. I expect all three products below 0.15. The few surviving rational spikes in this control include the one forced by parity.

Measure the fraction of power within $6/X$ of reduced fractions modulo one having denominator at most $Q=\lfloor\sqrt X/\log X\rfloor$. Compare the **absolute** power there with
$$
 \left(\sum_{q\le Q}\frac{\mu(q)^2}{\varphi(q)}\right)
 \int_{-6}^6|\widehat g(t)|^2\,dt .
$$
Here $\mu$ is the Möbius function and $\varphi$ counts coprime residues. We expect under 10% relative error in both windows at the largest size and over 30% of total power there. Also report the fraction of the axis covered and the deviation from the contribution to the gap-two coefficient. Fixed numerical choices here test finite accuracy. For the theorem about almost half of the power, the window in units of $1/X$ must also widen slowly as $X$ grows.

These are deterministic checks on strongly related spectra. They provide no independent trials or formal certification. [The scattering literature](https://arxiv.org/abs/1804.06279) motivated looking at bright rational directions. The [counting diffraction limit](https://arxiv.org/abs/2406.13687) concerns a different scale of observation.
