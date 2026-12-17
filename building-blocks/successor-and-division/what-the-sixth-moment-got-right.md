# What the sixth moment got right

**17 December 2026 · Prospective prime-sum experiment.** All three criteria in the [advance plan](https://github.com/arterialist/proofs/blob/a40fe7978458d863a766b6cca5dc721cb7297798/building-blocks/successor-and-division/a-sign-change-in-the-sixth-moment.md) passed. The finite gap model predicted the correct sign in **all 24 cases**. The windows overlap and the height scales are related, so these comparisons are dependent.

## A prediction that can change sign

When we compare the power of products of three waves, there are nine ways to match one of the three factors on the left with one of the three on the right. After subtracting the corresponding two-factor term we can ask whether the remaining waves tend to reinforce or cancel. We measure $Z=D_3-9D_2$ in the normalization of the plan. A negative value means more power remained than the model based on exact matches and the measured two-factor deficit would suggest.

The [derivation](which-products-lose-a-common-direction.md#4-triples-from-ordinary-primes) explains why the extra terms enter for finite unitary matrices and in the conjectured limit for primes. A separate heuristic substitutes the [finite gap profile](a-prediction-from-the-gaps-between-products.md) for the limiting ramp. The measurements use only ordinary primes. All three predicted values in the last columns refer to the largest height.

| Prime band | Measured at $2^{18}$ | $2^{20}$ | $2^{22}$ | Limit | Density adjustment | Gap model |
|---|---:|---:|---:|---:|---:|---:|
| 0.25–0.64 | 0.10281 | 0.12737 | 0.15081 | 0.17055 | 0.16314 | 0.16779 |
| 0.30–0.72 | 0.14075 | 0.14928 | 0.16090 | 0.09678 | 0.12438 | 0.17429 |
| 0.33–0.775 | 0.08611 | 0.08656 | **0.08720** | −0.01045 | 0.03309 | 0.09553 |
| 0.35–0.77 | 0.06492 | 0.06606 | **0.06598** | −0.02420 | 0.01607 | 0.07255 |
| 0.40–0.75 | 0.01817 | 0.02954 | **0.02933** | −0.03815 | −0.00859 | 0.03130 |
| 0.40–0.85 | −0.07360 | −0.09156 | −0.10306 | −0.16962 | −0.12947 | −0.10155 |
| 0.48–0.94 | −0.22148 | −0.22307 | −0.23350 | −0.26805 | −0.23915 | −0.23604 |
| 0.30–0.97 | −0.23026 | −0.26828 | −0.28349 | −0.41455 | −0.33610 | −0.28809 |

The gap model got eight signs out of eight at the primary height against a target of seven. All three disputed cases were positive against a target of at least two. The limiting formula gave the correct sign in 15 of 24 comparisons and the density adjustment in 21. In particular a limiting formula can have a different sign from what we measure over the entire accessible range.

Across all 24 settings the mean absolute errors were as follows.

| Quantity | Limit | Density adjustment | Gap model |
|---|---:|---:|---:|
| $D_2$ | 0.034495 | 0.016394 | 0.001897 |
| $D_3$ | 0.243350 | 0.119703 | 0.015167 |
| $Z$ | 0.077993 | 0.036554 | **0.018580** |

On the three highest-frequency windows in the plan at $2^{22}$, the first whole-product term alone gave mean absolute error 0.520692 for $Z$. Adding the other two terms reduced it to 0.002880. These extra terms are necessary for the negative sign. In the first five bands at the smallest height the finite model systematically forecast too large a positive result. Its largest such miss was about 0.0560.

## Reproduction

The [data](../../certificates/prime-birth/triple_waves.csv) contain $D_2,D_3,Z$ at each height, the normalized moments, all forecasts and diagnostic errors. In the prediction columns, "raw" denotes retaining just the whole-product term for $Z$. Run the [driver](../../certificates/prime-birth/triple_waves.py) with NumPy and SciPy. It uses the shared [wave evaluation](../../certificates/prime-birth/close_prime_products.py) and [gap profile](../../certificates/prime-birth/gap_forecast.py) code.

```sh
python3 certificates/prime-birth/triple_waves.py > /tmp/triple-waves.csv
cmp certificates/prime-birth/triple_waves.csv /tmp/triple-waves.csv
python3 certificates/prime-birth/check_mode_products.py
```

We repeated the table and rechecked the earlier fourth moments after extending the shared evaluator. Selected direct wave values agreed within $1.711\cdot10^{-8}$, and the largest moment change on time-grid refinement was $3.536\cdot10^{-10}$. Refining the forecast mesh and kernel cutoff changed entries in the three base profiles by at most $2.112\cdot10^{-7}$. Moving the specified switch from 6 to 7 changed those base readings by at most 0.000176. For clarity, the three readings in this diagnostic are $D_2$, the whole-product part of $Z$ and $Z$ itself. These are empirical numerical checks. No bound is known here on the distance of the actual prime statistic from its conjectured limit.
