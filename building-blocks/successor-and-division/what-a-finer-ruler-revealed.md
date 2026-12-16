# What a finer ruler revealed

**17 December 2026 · Finite arithmetic and simulation results.** We [committed the targets and scales](https://github.com/arterialist/proofs/commit/087f4cb67712795e493cb6b720a93c920d5fcb64) before computing these comparisons. This is a test of how useful a scaling model is on finite data. A proof of any infinite limit would have to come from a separate argument.

## 1. An experiment with the same average and a different rule

Keep each integer that is not divisible by a square greater than 1. About 61% remain. In a control, keep each integer independently with the same probability. Build a curve by adding up how far the count is ahead or behind the expected count, with the sign fixed in [the plan](wave-resolution-test-plan.md). Subtract a parabola. Place a straight ruler above the result and tilt it every possible way, recording the locations it touches.

How many boxes along the number line contain a touch? Make the boxes 16 times narrower. On 67,108,864 consecutive integers, the squarefree curve revealed **2.58 times** as many occupied boxes. Independent choices gave **4.38 times** as many. Both measurements average over grid placement and compare the same two resolutions in units of their respective scales.

So the frequency of acceptance alone leaves out information that is easy to see in this statistic. The distinction also goes beyond an input being deterministic. The independent model and a different simulated model with the correlations suggested by squarefree counting are both random, and the latter is much closer to the arithmetic sample.

## 2. All primary comparisons

For every gap of length $l$ between consecutive contacts, count it in $N(r)$ if $l>r$, and give it weight $\min(1,l/r)$ in $B(r)$. Sum over gaps with left endpoint in the observation window. The second number counts occupied boxes averaged over grid offset up to endpoints. The exact convention here uses the sum over gaps. Use $r_0=1/32$, $r_1=1/512$. A ratio in the table means the fine reading divided by the coarse reading.

| Sample | Limiting box ratio | Measured box ratio | $N(r_1)/B(r_1)$ | Gap count ratio |
| --- | ---: | ---: | ---: | ---: |
| Squarefree integers | 2 | 2.581 | 0.680 | 2.843 |
| Gaussian wave, $H=1/4$ | 2 | 2.473 | 0.701 | 2.718 |
| Cubefree integers | 1.587 | 2.104 | 0.816 | 2.533 |
| Gaussian wave, $H=1/6$ | 1.587 | 2.127 | 0.761 | 2.367 |
| Independent retention | 4 | 4.376 | 0.482 | 4.830 |
| Gaussian wave, $H=1/2$ | 4 | 4.337 | 0.486 | 4.726 |
| Zeta distance at prime powers | 4 under the extra assumption | 3.775 | 0.549 | 4.184 |

The limiting ratio comes from [a proposed size law](a-size-law-for-merged-waves.md). The limiting gap-to-box shares are respectively $3/4,5/6,1/2$ for $H=1/4,1/6,1/2$. None of the primary **box ratios** is particularly close to its infinite-resolution prediction at the precision of the simulations. Even the simulated waves show systematic differences at these cutoffs. The prime result misses the finite Brownian comparison by 0.562, with the opposite sign to the independent control's deviation. This is an important failure of a simple finite model.

The numerical variation across blocks is much smaller than some of these differences. Delete-one-block jackknife scales for the box ratios in table order were 0.020, 0.014, 0.014, 0.013, 0.028, 0.030 and 0.026. For arithmetic these are **descriptive**. Contiguous blocks of one deterministic sequence need not act as independent replicates, and the scales do not cover approximation, discretization or model errors.

### A case with a known answer at these exact cutoffs

For Brownian velocity, [Valageas, equations (152)–(154)](https://arxiv.org/pdf/0810.4332#page=30) gives the shock size law. In unit time with standard variance per unit length and unit initial density the length intensity is $e^{-l/2}dl/(\sqrt{2\pi}l^{3/2})$. Integrating gives the per-length values
$$
 n(r)=\sqrt{\frac{2}{\pi r}}e^{-r/2}-\operatorname{erfc}\sqrt{r/2},\qquad
 b(r)=n(r)+\frac{\operatorname{erf}\sqrt{r/2}}{r}.
$$
These yield a box ratio 4.350, fine gap-to-box share 0.4861 and gap count ratio 4.763. They closely match the simulated Brownian row. The exact formula for this check was evaluated after the main sample. This also demonstrates why comparing directly to the limiting 4 can be misleading.

## 3. Dependence on the observation scale

We also changed the unit of length while keeping the pair of relative cutoffs fixed. Here are **box ratios**. For ordinary and simulated rows the grid sizes per unit run from $2^{12}$ to $2^{16}$. For primes, units are logarithmic lengths $2^{-14},2^{-12},2^{-10}$ respectively.

| Input | Smallest unit | Intermediate | Largest, primary unit |
| --- | ---: | ---: | ---: |
| Squarefree | 2.778 | 2.634 | 2.581 |
| Cubefree | 2.503 | 2.250 | 2.104 |
| Independent | 4.461 | 4.402 | 4.376 |
| Prime powers | 3.584 | 3.705 | 3.775 |
| Gaussian $H=1/4$ | 2.463 | — | 2.473 |
| Gaussian $H=1/6$ | 2.111 | — | 2.127 |
| Gaussian $H=1/2$ | 4.339 | — | 4.337 |

The cubefree box ratio at the largest scale is close to its Gaussian comparison, yet its gap-to-box share changes sharply with scale, from 0.613 through 0.575 to 0.816. The counts are on a lattice. A cutoff that is exactly a common spacing can affect the strict inequality in the gap statistic much more than the continuous box weight. The box result alone would hide this instability.

The [complete table](../../certificates/prime-birth/wave_resolution.csv) includes all the cutoffs from 1 down to $2^{-16}$. For example once a cutoff is less than the spacing of integer ticks, every gap contributes one to both measurements. Taking resolution to infinity on a fixed discrete sample would erase the proposed scaling behavior. The order of limits matters.

## 4. Computation

The [C++ hull program](../../certificates/prime-birth/wave_resolution.cpp) and [Python driver](../../certificates/prime-birth/wave_resolution.py) reproduce the [block readings](../../certificates/prime-birth/wave_resolution_blocks.csv) and the summary. Use Python 3.10 or later with NumPy and SciPy, and a C++17 compiler with signed 128-bit integer support. The recorded run used Apple Clang, NumPy 2.4.6 and SciPy 1.17.1. From the repository root,

```sh
python3 certificates/prime-birth/wave_resolution.py /tmp/measurement
cmp /tmp/measurement/wave_resolution.csv certificates/prime-birth/wave_resolution.csv
```

The files use decimal display values. Different compilers and FFT libraries could affect the last digits. The run uses fixed seeds. The measurement is numerical, with additional exact arithmetic in the integer comparison below.

**Integer hulls.** The measurement region is $[2^{26},2^{27})$, with $2^{25}$ extra ticks on each side. For accepted locations $x$, evaluate the upper concave boundary of
$$
 \frac12\left(\mu-\frac{a_L}{L}\right)x^2-\sum_{n<x\ {\rm accepted}}(x-n).
$$
Omitting counts before the left guard changes only an affine function. Between accepted ticks the curvature is positive. Every new candidate is appended in increasing order of position, removing the preceding middle vertex whenever successive secant slopes increase. Equal slopes retain the intermediate contact. The curvature is rounded to a multiple of $2^{-42}$. All subsequent comparisons use exact signed 128-bit arithmetic by cross multiplication. The full domain length is $2^{27}$, with the integral term bounded by the square of this length. The products after scaling are bounded by $2^{125}$.

For $k=2,3$ the mask crosses off multiples of every $k$th power greater than one. The values of $a_L^2/L^{1/k}$ are 0.2384433659 and 0.2179378007, using the Euler product through primes below $10^7$. The omitted log product costs less than $5/(10^7-1)$ by comparison with $\sum n^{-2}$. For the independent mask use the leading 53 bits from the 64-bit Mersenne Twister with seed 2026121701 and threshold $\lfloor 2^{53}/\zeta(2)\rfloor$. Across the input with guards the squarefree and independent samples accepted 81,594,606 and 81,597,857 ticks respectively.

**Prime hulls.** Put $s=\log n$. Use the [distance formula](where-the-rotations-change-direction.md#2-the-distance-identity) with downward slope jumps and smooth curvature. Between jumps, advance the slope and height separately by the exact exponential integral with a Taylor evaluation for short distances. Include the parabolic penalty specified in the plan. The small correction $-e^{-s/2}/(e^{2s}-1)$ to the curvature has magnitude below $2\cdot10^{-19}$ on this domain and is omitted. Compensated sums preserve nearby differences. We verified that adding an affine slope of 123.456, or changing the curvature parameter by either sign of $10^{-9}$, preserved the entire computed sequence of contacts. This is a numerical sensitivity check, with no interval arithmetic claim for this larger experiment.

In each arithmetic run a contact exists strictly inside the inner portion of each guard. Cropping farther than those two fixed contacts cannot change the intervening hull. Any hidden point there already loses to a chord of retained contacts. This check concerns the finite sample. It cannot rule out an effect from unknown data beyond the original domain.

**Gaussian waves.** For each $H=1/(2k)$ generate 32 independent records, each covering 64 units with $2^{16}$ steps per unit. Use the central 32 units and use the same underlying path for the grid with $2^{12}$ steps per unit by summing consecutive groups of 16 increments and rescaling. The seed for NumPy PCG64 is $2026121702+k$. Brownian increments are independent. For $H<1/2$ use a real FFT on a doubled interval to embed the stationary increments with exact target covariances
$$
 c_j=\tfrac12\big(|j+1|^{2H}+|j-1|^{2H}-2|j|^{2H}\big).
$$
The first row is $(c_0,c_1,\ldots,c_{n-1},0,c_{n-1},\ldots,c_1)$ for $n$ desired increments. Its Fourier eigenvalues are positive since $c_j<0$ for $j>0$ and the sum of the row telescopes to $n^{2H}-(n-1)^{2H}>0$. Apply its positive square root to white noise. The upper left block has the desired covariance. The code checks positivity in floating point. Use the trapezoid sum of the resulting path with parabolic penalty, retaining only interior measurements.

There are 32 contiguous blocks in each arithmetic run. In the Gaussian case each block is a separate simulation. For any reported ratio $A/B$ sum the numerators and denominators before dividing. The jackknife scale is the population standard deviation of the 32 leave-one-block-out ratios multiplied by $\sqrt{31}$.

## 5. What to test next

The Brownian control and the independent mask agree far better than the finite prime approximation. The natural next comparison for the primes is a model that keeps the actual change of variance with scale in the zeta distance. The [next-range test](a-prediction-for-a-different-prime-range.md) records a separate comparison with that correction before looking at the new range.
