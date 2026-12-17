# A test of local frequency filters

**17 December 2026 · Before running the filter measurements.** We want to see how well [the proposed one-bit equivalence](all-local-spacings-from-one-bit-observations.md) works at modest heights. It has no finite guarantee. We have previously used the same 100,000 frequencies for other experiments.

## Setup

Use [Odlyzko's first 100,000 ordinates](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros1.gz), $R=256,1024,4096,8192$, $L=\log R$ and the same recording rule as in the note with $b=0.85$, $Q=\lceil L\rceil$. Use 24 independent Gaussian directions with NumPy PCG64 seeds 240600 through 240623, the real coefficients followed by the imaginary ones as in the earlier experiments. Reuse a direction across resolutions. For Bernoulli masks use a separate PCG64 seed $3000000+10000i+R$, where $i$ is the trial number starting at zero. Generate one uniform draw per fine-grid site in ascending order. A sign is retained when the draw is below $1/Q$. Use the same bits for every filter at that resolution.

Let $F(u)=\exp(-u^2/(1-u^2))$ on $|u|<1$ and zero elsewhere. Use the following two windows, each normalized to squared integral $\lambda=1/4$ and again to $\lambda=1$.

* One lobe, $F(t/0.40)$.
* Two lobes, $F((t+0.30)/0.09)+iF((t-0.30)/0.09)$. The lobe separation 0.60 probes differences beyond the half-band. The phase is part of the test.

Use a frequency grid of Fourier bins in $[R,2R]$ with separation no larger than $\pi/(2L)$, averaging uniformly on those bins. This is a finite version of the integral in the note. Use the same grid for the comparisons below.

## Three readings and four targets

Read each filter with the original formula, with the exponential multiplier removed, and with a finite correction using only the model and the known sampling rate. For the finite correction replace $\kappa$ by $c(h)/L$ in the coefficient $\beta$ and in the outside factor of $D_w$ using [the bend calibration](one-bit-per-bend.md#1-the-observation-and-the-answer). Leave $K/\kappa$ inside the arcsine unchanged. Replace the unit mask term in the square bracket by $1-1/Q$. This variant uses neither prime nor zero tables in its decoder. Do not clip the answers to $[0,1]$.

Calculate the reference mean of $\exp(-V_R)$ from the actual finite zero list. Also compare it with the [prime-only expression](all-local-spacings-from-short-prime-sums.md#2-statement-of-the-test), the expression with prime powers restored and the constant term replaced by $a(0)\log(x/(2\pi))/L$, and the limiting sine-process determinant. The last comparison is diagnostic. The limiting conjecture has no accuracy target at these heights.

**Main prediction.** At $R=8192$, one lobe and $\lambda=1/4$, the finite correction will lower the mean absolute error relative to the actual finite-zero reference compared with the original formula. Publish all settings and count the number of improved trials at each one. Check the Fourier computation against direct sums at selected points, verify numerical stability of the reference integrals with increased resolution, and include any failures. These trials test numerical behavior, not the truth of GUE.
