# Calibrating the blind count

**17 December 2026 · Derivation and prospective simulations.** The [previous tests](which-kind-of-noise-breaks-the-count.md) exposed two failures. Before generating new data we [fixed the corrections and scoring rules](https://github.com/arterialist/proofs/blob/545a8781486062b117122362e2ccc47e90c0f0de/building-blocks/successor-and-division/two-predictions-for-imperfect-counts.md). Both corrections improved the targeted measurements on fresh simulated data. Neither has been tested on a physical fermion detector.

## 1. When a detector occasionally misses a particle

In the new sample, at 99% detection the calibrated model recovered **18 out of 20** counts, against 12 for calibrated power and 4 for the earlier method. At the two lower efficiencies the calibrated power method matched the more complicated model at 8,192 snapshots. If the efficiency is known and the simpler method is accurate enough, its much lower cost is attractive.

The table counts exact answers out of 20. The last column is the root mean square error of the predicted energy differences, using the true hidden count only for scoring and averaging over the five indices and 20 records. The two calibrated readers both know the efficiency. The original reader assumes perfect detection.

| Detection | Snapshots | Original | Calibrated power | Calibrated model | RMS discrepancy |
|---:|---:|---:|---:|---:|---:|
| 99% | 512 | 4 | 6 | 13 | 0.02210 |
| 99% | 8,192 | 4 | 12 | **18** | 0.00694 |
| 95% | 512 | 3 | **10** | 8 | 0.07286 |
| 95% | 8,192 | 4 | **20** | **20** | 0.01723 |
| 90% | 512 | 4 | **12** | **12** | 0.16019 |
| 90% | 8,192 | 4 | **20** | **20** | 0.02683 |

### Why the correction works in this model

Let $q$ be the probability of retaining each particle, independently of the others and of position. Use a common retention decision across the harmonics for that particle. Write
$$
 F(t)=\exp\left(-\sum_{j=1}^B t^j/j\right)=\sum_{l\ge0} c_l t^l .
$$
For an observed configuration the [reader's generating function](counting-a-fermion-ring-from-coarse-waves.md#2-model-and-statement) is the product of $F(xz_i)$ over retained particles. Multiply by its conjugate for real $x$. Conditional expectation over the retention marks gives
$$
 \prod_{i=1}^N\big[1-q+q F(xz_i) F(x/z_i)\big].
$$
Averaging over the positions turns this product into a Toeplitz determinant. To see that, expand the two Vandermonde determinants of the density in permutations and integrate each position. Only the difference of the two column exponents matters. Relabeling one permutation to the identity cancels the factor $1/N!$. The resulting determinant has entry at distance $d$ from its diagonal
$$
 r_d(x)=(1-q){\bf1}_{d=0}+q\sum_{l\ge0}c_l c_{l+d} x^{2l+d}.
$$
Rotational invariance makes all terms involving two unequal coefficient indices vanish after averaging. Thus
$$
 \mathbb E|a_m|^2=[x^{2m}]\det[r_{|i-j|}(x)]_{1\le i,j\le N}.           \tag{1}
$$
This exact calculation accounts for the fact that a missed particle simultaneously removes **all** its harmonics. The implementation uses rational arithmetic through $x^{42}$ and a symmetric Toeplitz recurrence. At $q=1$ we checked all 25 predicted differences against the [independent triangular formula](counting-a-fermion-ring-from-coarse-waves.md#8-when-the-count-itself-fluctuates). To classify a new record we select the candidate whose five predicted differences are closest in squared distance to the observation. Calibration error, correlations in losses and uncertainty in the occupied momentum states would require additional tests.

## 2. When the population fluctuates

For each of twelve new distributions on counts 16 through 20 we used 65,536 independent snapshots with full detection, then used the same snapshots with read noise added. We compared solving the triangular equations directly to fitting the equations subject to nonnegative probabilities adding to one. No generating probabilities were provided to either fit. For five candidates we can enumerate the 31 possible nonempty supports, solve equality-constrained least squares on each, discard infeasible solutions and take the best. This includes the optimum on the relevant face of the simplex.

| Sensor | Direct mean absolute error | Constrained error | Reduction | Largest direct error | Largest constrained error |
|---|---:|---:|---:|---:|---:|
| Ideal | 0.04455 | **0.01161** | 73.9% | 0.19887 | 0.03781 |
| RMS 0.20 | 0.04919 | **0.01359** | 72.4% | 0.23205 | 0.04384 |

The goals were a constrained mean below 0.03 and an improvement of at least 30% in each condition. In each condition the maximum error was below 0.08 for all twelve constrained fits and six of the twelve direct fits. One clean mixture had slightly worse mean absolute error with the constraint. The average improvement does not imply a pointwise improvement in the probabilities.

## 3. Reproduce and interpret

The [code](../../certificates/prime-birth/imperfect_ring.py) requires Python, NumPy and Numba. The [full table](../../certificates/prime-birth/imperfect_ring.csv) contains every returned count and all mixture components. We obtained identical output in two local runs. Last digits can vary by numerical library.

```sh
python3 certificates/prime-birth/imperfect_ring.py > /tmp/calibrated-ring.csv
cmp certificates/prime-birth/imperfect_ring.csv /tmp/calibrated-ring.csv
```

The model assumes a very special source, eight available nonconstant harmonics, 16 to 20 particles, many repeat preparations, and known response characteristics. A device that measures the constant mode reliably would already have a direct way to count particles with ideal detection. The proposed use is a measurement in which the mean is inaccessible or obscured, and the higher modes remain calibrated. The strongest result here is that under explicit physical assumptions the hidden population distribution can be inferred, with a quantitative record of the accuracy and cost in this test.
