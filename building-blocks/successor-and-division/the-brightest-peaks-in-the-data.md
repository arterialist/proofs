# The brightest peaks in the data

**17 December 2026 · Numerical checks on computed waves.** The [plan](what-the-brightest-prime-waves-should-do.md) was saved in `f9c038c1` before these calculations. All its numerical targets passed. Two checks were added after seeing data, the finite count of available denominators and the shorter stationary-phase approximation. None of these measurements came from a physical diffraction instrument.

## 1. Reading the wave from zeta zeros

Look only at the listed heights of zeta zeros in a band. At each height form the wave in [equation (1)](what-the-fainter-half-still-hides.md#1-a-wave-built-from-zeros). Add these waves before taking their squared magnitude. The resulting intensity should carry the weighted numbers of pairs of prime powers separated by one, two, three and so on. This is a finite recovery question. It does not assume that prime pairs follow their predicted long-term distribution.

I compared the first 64 positive Fourier coefficients of this intensity with direct counts at each size. The target was a maximum absolute error below 0.001. As a control I moved each zero to a uniformly chosen height in the same bin of width 128, respecting the ends of the data, before selecting the band. A few zeros can move into or out of the selected band.

| $X$ | Zeros used | Worst error in complex wave | Worst gap error | Scrambled gap error | Gap two with powers | Gap two, primes only |
|---:|---:|---:|---:|---:|---:|---:|
| 128 | 3,293 | 8.34 × 10⁻⁹ | 2.65 × 10⁻⁹ | 2.81 | 2.20664 | 1.99895 |
| 256 | 7,384 | 2.72 × 10⁻⁸ | 8.14 × 10⁻⁹ | 3.08 | 0.91339 | 0.56465 |
| 512 | 16,367 | 3.09 × 10⁻⁸ | 7.85 × 10⁻⁹ | 3.69 | 0.31855 | 0.24111 |
| 1,024 | 35,928 | 3.83 × 10⁻⁸ | 9.63 × 10⁻⁹ | 3.68 | 1.32074 | 1.24369 |
| 2,048 | 78,243 | 5.04 × 10⁻⁸ | 5.83 × 10⁻⁹ | 3.78 | 1.00075 | 1.00070 |

The worst scrambled complex wave error exceeded 8 at every size. The good gap-two match to 1.3203 at $X=1,024$ disappears at the next size. The precise reconstruction is the success here. It gives no limiting estimate for twin primes.

The [code](../../certificates/prime-birth/zero_diffraction.py) first sums on a regular grid in log position. It then computes the integral on $8X$ regular frequencies by a second exponential sum. Both use nearest Fourier bins and degree 17 Taylor corrections with residual angle at most $\pi/4$. Selected direct exponential sums differed by at most $1.07\times 10^{-8}$ across real and control cases. Doubling the integration grid from $16X$ to $32X$ changed the wave by less than $5.7\times10^{-12}$. These are numerical comparisons using rounded ordinates. See the [complete output](../../certificates/prime-birth/zero_diffraction.csv).

The separate [direct stationary-phase computation](../../certificates/prime-birth/phase_of_a_zero.py) uses only one phase per zero and no interpolation of the zero sums. At $X=2,048$, adding the first correction, which uses the second derivative, reduced the maximum error in the 64 recovered gaps from 0.000699 to 0.0000453. At $X=128$ the two-term error was still 0.00634. [All five comparisons](../../certificates/prime-birth/phase_of_a_zero.csv) use $4X$ frequency samples.

## 2. How rare are the brightest spots?

The [intensity law](which-part-of-the-light-is-predictable.md) predicts that threshold times the fraction of the frequency axis above it approaches one half for a unit-energy input in the stated range. We used two different shapes called log and split in the [plan](what-the-brightest-prime-waves-should-do.md). For large sizes we computed the integer sum directly, without a zero table. The columns below give that product, with thresholds equal to the indicated powers of $X$.

| $X$ | Window | 0.56 | 0.60 | 0.65 | Power near selected fractions | Outside contribution to gap two |
|---:|---|---:|---:|---:|---:|---:|
| 262,144 | Log | 0.535 | 0.555 | 0.595 | 40.15% | −0.03007 |
| | Split | 0.596 | 0.623 | 0.600 | 40.13% | −0.02140 |
| 1,048,576 | Log | 0.594 | 0.520 | 0.591 | 40.29% | +0.02580 |
| | Split | 0.548 | 0.584 | 0.661 | 39.88% | +0.02528 |
| 4,194,304 | Log | 0.517 | 0.593 | 0.561 | 40.51% | +0.01242 |
| | Split | 0.575 | 0.552 | 0.604 | 40.34% | −0.00098 |
| 16,777,216 | Log | 0.503 | 0.528 | 0.532 | 40.76% | +0.00602 |
| | Split | 0.530 | 0.540 | 0.524 | 40.56% | +0.00130 |
| | Shuffled odds, log | 0.010 | 0.018 | 0.038 | 12.89% | +0.01629 |

All six primary readings at the largest size were between 0.40 and 0.60, with at least five required. The shuffled controls were all below 0.15. At this size the selected regions cover only 1.318% of the frequency axis, yet contain over 40% of the power for each original window. They cover frequencies within $6/X$ of fractions of denominator up to 246. The estimated absolute powers 6.844 and 6.834 were within 1.14% of the measured 6.921 and 6.906. The actual denominator cutoffs at the four sizes were 41, 73, 134 and 246.

The last column measures a **signed** contribution from the rest of the axis. Its small size is suggestive. Four related scales cannot test convergence to zero. Moreover, the finite search used wider coverage in denominators and a different radius from the asymptotic [equivalence for twin primes](what-the-fainter-half-still-hides.md#4-separating-the-known-part-from-the-missing-part).

### A refinement after seeing the numbers

Before taking the large-size limit one can count the widths of the available peaks directly. For each squarefree $q$ add $\varphi(q)$ copies of the length of $\{t:X|\widehat g(t)|^2>\lambda\varphi(q)^2\}$ divided by $X$. This uses no fitted parameter. It reduced mean absolute error for the 24 threshold products from 0.06509 to 0.00206, improving every entry. This is a retrospective check, with [its own data](../../certificates/prime-birth/predicted_peak_area.csv). The [new binary test](the-one-bit-diffraction-test.md) specified a modified prediction before using the new shapes.

### Numerical audit

The [large calculation](../../certificates/prime-birth/prime_brightness.py) uses shifted grids to evaluate $16X$ directions and checks a subset of $8X$. The maximum changes were 0.00489 in the threshold products, 0.000044 in the integrated power near fractions and 0.000068 in their contribution to gap two. The [separate check](../../certificates/prime-birth/check_brightness.py) uses trial divisibility, a single zero-padded Fourier transform and literal distances to each reduced fraction at $X=8,192$. It agreed with the shifted-grid calculation to $1.8\times10^{-15}$. The refined peak model integrated over offsets up to 32. Its computed power integral was within $10^{-10}$ of one. Halving the mesh changed the threshold products by at most $1.75\times10^{-7}$. Grid agreement does not constitute a certified error enclosure. The [full scores](../../certificates/prime-birth/prime_brightness.csv) include the actual and predicted gap-two contributions.

## Reproduction

Use Python 3.11, NumPy 2.4.6 and SciPy 1.17.1 from `certificates/prime-birth`. The [Odlyzko table](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros1.gz) is a separate input whose SHA-256 is checked before use. The largest Fourier calculation may take substantial memory. Results near machine precision can vary with library and processor.

```sh
work=$(mktemp -d)
curl -fL https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros1.gz -o "$work/zeros1.gz"
python3 zero_diffraction.py "$work/zeros1.gz" > "$work/waves.csv"
python3 phase_of_a_zero.py "$work/zeros1.gz" > "$work/phases.csv"
python3 prime_brightness.py > "$work/bright.csv"
python3 check_brightness.py > "$work/areas.csv"
```

Compare with the four linked tables. The last command uses the stored brightness table as its reference.
