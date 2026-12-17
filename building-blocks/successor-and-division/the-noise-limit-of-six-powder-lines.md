# When broad peaks hide the shape of a crystal

**17 December 2026 · Simulation, with noise and mismatch.** Six positions determine six changes in the [ideal geometry](how-six-powder-lines-determine-a-tensor.md). The limiting factor quickly becomes the quality of the individual readings. In a controlled test at the same expected total count, measuring twelve lines once worked better than doubling the exposure on six. When the model for the line widths was wrong, dropping the four most overlapped lines helped.

## The first test

The [measurement and seeds](a-powder-test-with-six-peaks.md) were set before these simulations in commit `5182971f`. Errors measure the Frobenius norm of the difference of two dimensionless reciprocal metrics. The target perturbation has operator norm 0.0025. Width denotes a Gaussian standard deviation on the dimensionless **squared** reciprocal length scale.

| Six-line input | Error limit | Below limit | Median error | Worst error |
|---|---:|---:|---:|---:|
| Unlabeled positions with relative noise at most 0.0001 | 0.0008 | 10,000 / 10,000 | 0.000170 | 0.000345 |
| Counts, width 0.08 | 0.001 | 509 / 512 | 0.000407 | 0.001148 |
| Counts, width 0.5 | 0.001 | 1 / 512 | 0.002700 | 0.004991 |

The first result now follows from the deterministic bounds alone. A relative error of 0.0001 on the deformed position contributes at most $1.0025\times10^{-4}$ relative to the reference. The total displacement stays below $1/151$. After sorting, the metric error is at most $4.364\times1.0025\times10^{-4}<0.000438$. The [simulated values](../../certificates/prime-birth/six_powder_scores.csv) are consistent with this bound.

For counts we used background-subtracted centroids in a window of half-width 0.45. A width of 0.5 spills far outside that window. The neighboring lines at 75 and 76 contaminate each other. At that width a centroid near its predicted location can mostly reflect the choice of window. The last prediction concerned this specific estimator. Other estimators did better.

The [missing-line test](../../certificates/prime-birth/powder_rank_checks.csv) also exceeded the original target of tolerating three missing lines. Every deletion of four of twelve left enough independent equations. Losing five could be fatal in 21 of 792 cases. This is a statement about known missing indices, before adding noise.

## More directions or more counts per direction?

The [follow-up plan](testing-extra-powder-lines.md) in commit `318b0e99` specified three new batches. Each has 512 targets. All use a nominal width of 0.5. The table counts errors below 0.001, with medians in parentheses. The basic exposure has a mean area of 500 counts per line, independently drawn between 400 and 600, plus an expected background of three per channel. The higher exposure multiplies signal and background by four.

| Estimator | Basic | Higher | Higher with widths wrong |
|---|---:|---:|---:|
| Six centroids | 0 (0.002764) | 1 (0.002549) | 0 (0.002589) |
| Six lines jointly | 15 (0.002263) | 194 (0.001127) | 61 (0.001893) |
| Six jointly, twice that exposure | 65 (0.001592) | 390 (0.000772) | 89 (0.001679) |
| Eight isolated lines jointly | 157 (0.001221) | 459 (0.000635) | **467 (0.000617)** |
| All twelve jointly | **270 (0.000974)** | **508 (0.000484)** | 413 (0.000734) |

At basic exposure the twelve-line fit reduced the median centroid error by a factor of 2.84 and had a lower error than a six-line joint fit in 491 of 512 trials. It also beat the double-exposure six-line fit in 423 trials. At higher exposure, 508 of 512 met the target, ahead of the predicted 90%. The small number of misses still matters for any proposed measurement.

In the third column the true widths vary independently between 0.4 and 0.6. The fit still assumes 0.5. Now the full fit beats the eight isolated lines in only 205 trials. These four extra lines are two overlapping pairs. A wrong peak width can be mistaken for a change in sample geometry. The mismatch is a deliberate stress test, with fresh random draws, so comparing 459 and 467 across columns does not isolate an effect of mismatch on the eight-line method.

## What the fit knew

[Each joint fit](../../certificates/prime-birth/fit_powder_patterns.py) uses the common six metric entries and one log-area per included line. The reference, nominal width, background and exposure are known. The method forms the Poisson score and its expected information matrix, takes twelve Fisher scoring steps and limits the largest change in log-area to 0.45 per step. Initial shifts are zero and initial areas equal the nominal means.

There are 171 bins per selected reflection, spaced by 0.02. The two close pairs each share one window of 342 bins. Each Gaussian is normalized within the recorded window for its group. Groups have independent counts. This idealization cuts off tails outside the group. It differs from the continuous interval used in the first test. The different methods reuse counts when they use the same exposure and windows. The double-exposure six-line comparison uses a fresh Poisson draw at the same metric and line properties. Its overall **expected** count, averaged over the random areas and including background, matches the twelve-line budget. Equal count is not a guarantee of equal instrument time.

The [full scores](../../certificates/prime-birth/powder_pattern_scores.csv) include the largest remaining update in units of log-area and thousandths of metric change. In the width-mismatch batch the last unrestricted update exceeded $10^{-5}$ in 32 of 512 six-line fits and 24 double-exposure fits. Repeating all experiments with 60 steps instead of twelve removed every such flag. All threshold and paired win counts stayed unchanged. This checks one stopping choice. It does not certify a global optimum.

## Reproduce

Run from `certificates/prime-birth` with Python 3.11 and NumPy 2.4.6. Last digits may vary with numerical libraries.

```sh
python3 six_powder_lines.py > /tmp/positions.csv
diff -u six_powder_scores.csv /tmp/positions.csv
python3 fit_powder_patterns.py > /tmp/patterns.csv
diff -u powder_pattern_scores.csv /tmp/patterns.csv
sed 's/steps=12/steps=60/' fit_powder_patterns.py | python3 - > /tmp/longer-fit.csv
```

No real instrument, measured intensities, chemical ordering energies or physical line profiles enter these simulations. The next tests use [existing mineral scans](what-the-mineral-scans-revealed.md) and a [separate prediction of hidden angles](testing-unseen-diffraction-angles.md).
