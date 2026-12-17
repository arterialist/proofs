# What the gap forecasts got right

**17 December 2026 · Test on new heights.** We [published the 15 predictions](https://github.com/arterialist/proofs/blob/454c2f2764616b56689dcd9fe40c1aea73648ba2/certificates/prime-birth/gap_forecast.csv) and [scoring rules](a-prediction-from-the-gaps-between-products.md) before measuring these settings. Earlier product data prompted the new model.

**The divisibility rules reduced the prediction error in every comparison with the earlier density adjustment.** In the cases with four factors, simply guessing zero still produced the lowest mean absolute error.

## What the predictions use

A nearby pair of large prime products has an even gap. Consider also division by three. The first product must leave a remainder of 1 or 2. If the gap is a multiple of three, either starting remainder still works for the second product. If the gap is one more than a multiple of three, only the starting remainder of 1 works. This is a reason to weight different gaps differently.

We compared guessing zero, the large-height prediction from the conjectured random-matrix law, an adjustment for varying density, a model with only even gaps, and a model accounting for the local restrictions at all primes using the Hardy–Littlewood singular series. There are no fitted coefficients. Treating these separate restrictions as a product model for pairs of the actual integers is the conjectural step.

## Scores

The first three rows show mean absolute errors for five smooth windows each. For the overall score we divided the absolute error in each case by its predicted positive limiting deficit, then averaged. This keeps the larger two-factor effects from dominating.

| Factors | Guess zero | Limiting law | Density adjustment | Even gaps | All prime restrictions |
|---|---:|---:|---:|---:|---:|
| 2 | 0.026651 | 0.026409 | 0.013493 | 0.003607 | **0.001830** |
| 3 | 0.011594 | 0.020801 | 0.012792 | 0.007050 | **0.003490** |
| 4 | **0.000485** | 0.003350 | 0.002172 | 0.001076 | 0.000812 |
| All, normalized | 0.307119 | 0.716654 | 0.423482 | 0.182534 | **0.120840** |

The full gap model won on the overall score. It beat the density adjustment 15 times out of 15 against a target of at least 11. It also beat the density adjustment and parity alone on the four-factor group average. These were the three criteria. The windows overlap, and each group uses a common height, so the 15 comparisons are correlated.

The four-factor result is the main caution. At the first three of its windows the measured differences were **negative** while every nonzero forecast was positive. The model also overshot all five triple results and undershot all five pair results. These systematic misses give reason to test the assumed smooth product density and the size of finite fluctuations. We have no estimate that bounds the difference between the quantities for actual primes and this model.

## Reproduction

The [forecast file](../../certificates/prime-birth/gap_forecast.csv) and [measurement file](../../certificates/prime-birth/gap_measurements.csv) include all the individual cases. The latter uses $2^{21},2^{25},2^{33}$ as the heights for two, three and four factors. The [scoring code](../../certificates/prime-birth/check_gap_forecast.py) calls the same [product integrator](../../certificates/prime-birth/product_kernel.cpp) as the previous experiment, now with a single unshifted band also for pairs. The previous 36 output rows were checked again after the change.

```sh
python3 certificates/prime-birth/gap_forecast.py > /tmp/gap-forecast.csv
python3 certificates/prime-birth/check_gap_forecast.py > /tmp/gap-check.csv
cmp certificates/prime-birth/gap_forecast.csv /tmp/gap-forecast.csv
cmp certificates/prime-birth/gap_measurements.csv /tmp/gap-check.csv
```

We observed matching measurements in two runs. The maximal forecast change under mesh and cutoff refinement was $3.027\cdot10^{-8}$. The largest estimated tail bound in the product calculation was $1.472\cdot10^{-12}$, and the separate calculation of the exact-product term agreed within $1.776\cdot10^{-14}$. Numerical libraries can change the last digits. The measured differences and forecast errors are much larger than those checks.
