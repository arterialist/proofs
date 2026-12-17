# Can remainder counts reveal the zero frequencies?

**17 December 2026 · Predictions before running the frequency extraction.** The appearance of zeta zeros in singular-series averages is established mathematics. See [Goldston and Suriajaya](https://arxiv.org/abs/2007.16099). We have worked extensively with zero data, know the first several ordinates, and chose this test with that knowledge. The measurement below takes no table of zeros as input. A separate scoring step will compare its output with known ordinates.

## The signal

Use the [pair singular series](a-prediction-from-the-gaps-between-products.md), summing only over positive gaps divisible by five. Odd gaps contribute zero. Take $K(v)=(1-v)^2(1-4v)$ on $[0,1]$ and zero above one. At $x=e^y$ form
$$
 G_5(x)=-2\sum_{5\mid h,\ h\le x}\mathfrak S(h)K(h/x),\qquad
 Z(y)=e^{3y/4}\left[G_5(e^y)-y-c\right],
$$
where $c=\gamma_{\rm Euler}+\log(2\pi)-1-(1+1/2+1/3)-(3/4)\log5$.

The double zero at the cutoff makes the measurement insensitive to the exact entry of the last gap. Zero integral of the weight cancels the largest smooth background. Restricting to multiples of five removes one possible cancellation in the arithmetic factor of the transform. The remaining wave from a zeta zero of height $\gamma$ should have angular frequency $\gamma/2$ on this logarithmic scale.

## Extracting frequencies before comparison

* Take $y=4+j/32$, $0\le j\le448$, up to 18. Multiply by $\sin^2(\pi j/448)$ and transform with a zero-padded FFT of length $2^{17}$. Use no smoothing or other detrending.
* Index the spectrum by **twice** the angular frequency, $\gamma=4\pi\cdot32\,i/2^{17}$ for FFT bin $i$. Take local maxima in $8<\gamma<50$, strongest first, keeping a peak only if it is at least 0.9 away from every previously kept peak. Record the first ten retained maxima, or all of them if fewer.
* We predict the strongest three include a value within 0.12 of the first positive ordinate. We also predict at least six of the ten retained maxima fall within 0.20 of different true ordinates. Use one-to-one matching. Report all peaks, including misses.
* As a control, use constant weight $5/2$ at positive multiples of ten, zero otherwise. This has the same average density across all gaps. Replace $y+c$ by $5/2$, its own limiting background. Report its strongest amplitude on the same frequency range relative to that of the original signal.
* Repeat the extraction at twice the sampling rate and FFT length. Check selected values of the weighted sums by an alternate summation method or higher precision. Include the numerical errors and the relative size of the rescaled signal across the observation range.

This finite test of a transformed arithmetic sequence can neither prove the location of all zeros nor establish the GUE conjecture. The primary objects are the possible remainders for two integers, with one forbidden residue at each prime if the gap is divisible by it and two otherwise.
