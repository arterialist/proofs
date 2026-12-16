# Measuring the next prime range

**17 December 2026 · A held-back comparison over 536,870,912 steps.** The [test design](https://github.com/arterialist/proofs/commit/941ce905eeedb2097414f9e56132f9e248d77b98) followed a failure of the Brownian approximation on the [first sample](what-a-finer-ruler-revealed.md). The [numerical predictions and program](https://github.com/arterialist/proofs/commit/ea3f2b619f6057a1ea7df2544963e65a9157f093) were committed before the new sample was scored. This was our own held-back comparison. It was not blinded or independently supervised.

## 1. What did the correction buy?

The question was how many more regions of a curve we would see by increasing measurement resolution by a factor of 16. For the prime signal the corrected prediction was **3.8205 times**. We measured **3.7846 times**. The earlier Brownian model gave 4.3498. Simply predicting the same value as in the first interval gave 3.7751 and won on the primary score.

| Method | Predicted box ratio | Absolute error | Relative error |
| --- | ---: | ---: | ---: |
| Brownian model at these cutoffs | 4.3498 | 0.5651 | 14.93% |
| Corrected variance, Gaussian approximation | 3.8205 | 0.0359 | 0.95% |
| Repeat earlier prime observation | 3.7751 | 0.0095 | 0.25% |

The corrected model is interesting because the coefficients of its covariance formula can be written down without first measuring prime gaps. The choice to try this correction was informed by the earlier error. The table does not establish a forecasting advantage over using prior data. The 0.95% is one aggregate error. It is neither a guaranteed precision nor the fraction of individual primes located.

The second requested comparison was the number of long gaps divided by the number of occupied boxes at the finer setting. The observed share was 0.53686. Here the correction won, with predicted share 0.53307 and absolute error 0.00379. The earlier prime reading missed by 0.01236 and the Brownian model by 0.05076.

## 2. All three observation scales

Positions run over the logarithms of integers in $[2^{29},2^{30})$. The cutoff within a unit of length $h$ changes from $1/32$ to $1/512$. Use the strict gap count and the averaged box count of the [original measurement plan](wave-resolution-test-plan.md). The first row is primary. The other two use different magnifications of the same range.

| Log unit | Measured box ratio | Corrected prediction | Corrected error | Repeat error | Brownian error |
| --- | ---: | ---: | ---: | ---: | ---: |
| $2^{-10}$ | 3.7846 | 3.8205 | 0.0359 | 0.0095 | 0.5651 |
| $2^{-12}$ | 3.8240 | 3.8808 | 0.0568 | 0.1194 | 0.5257 |
| $2^{-14}$ | 3.8061 | 3.8984 | 0.0923 | 0.2224 | 0.5437 |

| Log unit | Measured fine share | Corrected prediction | Corrected error | Repeat error | Brownian error |
| --- | ---: | ---: | ---: | ---: | ---: |
| $2^{-10}$ | 0.53686 | 0.53307 | 0.00379 | 0.01236 | 0.05076 |
| $2^{-12}$ | 0.53724 | 0.52324 | 0.01400 | 0.02589 | 0.05115 |
| $2^{-14}$ | 0.54752 | 0.52106 | 0.02646 | 0.12128 | 0.06142 |

The corrected box prediction is high and the predicted fine share low in every row. At the primary setting the delete-one-block scales of variation of the prediction and measurement for the box ratio are about 0.0253 and 0.0251. At $2^{-14}$ they are 0.0193 and 0.0067 while the miss is 0.0923. These are descriptive measures. Repeated systematic differences deserve attention even though the correction beats the Brownian comparison. Smaller logarithmic windows at the same finite height run into individual prime spacings sooner.

### The independent comparison also repeated

The other three rules use ordinary integer positions, with $L=65{,}536$ ticks per observation unit.

| Rule | First box ratio | Next box ratio | Next fine share | Next gap ratio |
| --- | ---: | ---: | ---: | ---: |
| Cubefree | 2.1035 | 2.0970 | 0.8145 | 2.5021 |
| Squarefree | 2.5812 | 2.5760 | 0.6767 | 2.8144 |
| Independent with squarefree density | 4.3761 | 4.3780 | 0.4799 | 4.7773 |

The ordering and close agreement across samples support the usefulness of the measurement for telling these rules apart. There is as yet no guarantee for an arbitrary new source or short noisy record. The arithmetic-to-wave argument for the first two rules is [given separately](division-and-the-formation-of-shocks.md).

## 3. Where the correction came from

The phase model of [the high-magnification argument](the-prime-dial-at-high-magnification.md#6-a-correction-at-finite-resolution) gives an exact variance of increments of a random velocity. We replace this velocity by a Gaussian process with the same covariance. With $\ell=\log(1/h)$, for a displacement $u$ the variance is
$$
 v_h(u)=2B(h|u|)/(h\ell).
$$
Here $B$ is the known background in the rotation formula. All separations in the simulation have $h|u|<\log2$, where there is no arithmetic hinge. The variance at unit displacement for $h=2^{-10}$ is 0.79609. A change in scale also changes the variance **per unit displacement**, because of the logarithm in the expansion of $B$ at zero. Fitting one Brownian amplitude would miss that feature.

Let $s=h/2^{16}$ be the physical log step. If we multiply each velocity increment by $2^8$ to match the grid convention of the Brownian simulation, the target covariance at lag $j$ is
$$
 c_j=\frac{B(|j-1|s)+B((j+1)s)-2B(js)}{s\ell}.
$$
The program forms the second difference of $-x\log x/2$ using logarithms of ratios. It evaluates the smooth remainder for $j\ge1$ using $s(B''(js)+1/(2js))/\ell$. This is the midpoint version of a triangular average with error $O(s^3/\ell)$ since the regularized second derivative is analytic on and near the small interval. At lag zero it uses (2) of [the high-magnification note](the-prime-dial-at-high-magnification.md#3-a-local-brownian-limit), including the quadratic term, with error $O(s^2/\ell)$. In 21 checks against the direct Hurwitz zeta and Lerch formula at 55 decimal places, the largest absolute discrepancy after conversion to double precision was below $5\cdot10^{-16}$. These are spot checks. They do not rigorously enclose the whole simulation.

The program evaluates the eigenvalues of the circulant extension. Their measured minima were 0.08315, 0.21622 and 0.32396. These were safely positive. Simulation, integration, choice of guards, grid coarsening and block ratios then follow [the first calculation](what-a-finer-ruler-revealed.md#4-computation) with the new seeds specified in [the plan](a-prediction-for-a-different-prime-range.md).

## 4. Data and checks

The [prediction summary](../../certificates/prime-birth/wave_predictions.csv) and [its 32 replicates](../../certificates/prime-birth/wave_predictions_blocks.csv) can be compared with the [new measurements](../../certificates/prime-birth/wave_next_range.csv) and [arithmetic blocks](../../certificates/prime-birth/wave_next_range_blocks.csv). To reproduce them run the following with the first experiment's Python packages plus mpmath for the separate covariance check.

```sh
python3 certificates/prime-birth/check_wave_covariance.py
python3 certificates/prime-birth/wave_next_range.py /tmp/fresh predict
python3 certificates/prime-birth/wave_next_range.py /tmp/fresh score
cmp /tmp/fresh/wave_predictions.csv certificates/prime-birth/wave_predictions.csv
cmp /tmp/fresh/wave_next_range.csv certificates/prime-birth/wave_next_range.csv
```

The [driver](../../certificates/prime-birth/wave_next_range.py) selects the larger arithmetic domain in the [hull calculation](../../certificates/prime-birth/wave_resolution.cpp). There are $2^{28}$ guard ticks at either end. In the integer models the curvature is rounded to a multiple of $2^{-34}$ for this range. This keeps exact signed 128-bit cross products within range, since the total span is at most $2^{30}$, and each integral difference is at most $2^{60}$. This adjustment was made before measuring the new interval. It changes the precision of the finite approximation, with no change to the definition of the scores. The prime results are numerical and again passed checks with an affine offset and perturbations of the curvature. The arithmetic pass was repeated with the compiler's undefined-behavior checks enabled and both raw outputs agreed byte for byte.

The experiment compares two theories of **resolution**, with no prediction of a particular next prime, financial series, sound recording or actual shock in a fluid. Using it in an instrument would require a separate measurement model and comparison against existing estimators on data from that instrument.
