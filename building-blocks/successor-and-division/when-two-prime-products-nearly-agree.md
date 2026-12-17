# When two prime products nearly agree

**17 December 2026 · Prospective finite test.** We used primes alone to measure whether the waves attached to two different products tend to reinforce or cancel. The [predictions and checks](a-test-of-close-prime-products.md) were recorded in [commit 710a4a09](https://github.com/arterialist/proofs/blob/710a4a0932984d1e3b1db8176a5d28b33a71f8ba/building-blocks/successor-and-division/a-test-of-close-prime-products.md) before calculating these moments. All four windows at every height were defined.

## Result

In the main test we used 42,284 primes. If each prime were assigned an independent random phase, the predicted average of the squared wave power was **1.999772**. We measured **1.777989**. The difference of **0.221783** was closer to the large-height prediction of **0.247558** than to zero, as predicted. The mean wave power itself was 0.999999996 against a target of one.

Think of putting every pair of primes on a list, in order of its product. Equal products have identical factors up to their order. We removed exactly what those matches contribute. The residual measures the total from *unequal* products. A positive difference in the table means these other waves cancel in aggregate. It does not assign the same sign to every pair of nearby products.

## All scales

The height is $R=2^j$. A band $(a,b)$ uses primes between $(R/(2\pi))^a$ and $(R/(2\pi))^b$ with a smooth taper. The entries are the normalized fourth-moment difference $D_R$ defined in the plan. Values displayed as zero are rounded.

| Band | $j=12$ | 14 | 16 | 18 | 20 | 22 | Predicted limit |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.10–0.49 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0 |
| 0.30–0.70 | 0.010248 | −0.000884 | 0.006860 | 0.003619 | 0.004442 | 0.005507 | 0.029109 |
| 0.40–0.80 | 0.061065 | 0.018629 | 0.049388 | 0.070543 | 0.077548 | 0.085664 | 0.118934 |
| **0.40–0.98** | 0.134103 | 0.171905 | 0.195297 | 0.212095 | 0.216163 | **0.221783** | **0.247558** |

The [derivation for arbitrary product lengths](what-changes-at-each-product-length.md) explains why the first row goes to zero without a conjecture. In the other rows the prediction uses the full GUE conjecture for zeta zeros. The second row in particular remains far below its limiting prediction, even as a fraction of that prediction. The table leaves the limiting question open.

The secondary correction for the change in the local density of zeros from one end of the interval to the other gave 0, 0.018181, 0.101427 and 0.228094 at the largest height. It moved the last three predictions closer, while leaving a substantial mismatch in the second row. This is a heuristic finite-size adjustment.

At $j=18$ on the main band we measured 0.212095. All 16 sets of independently randomized starting phases were lower, ranging from −0.006384 to 0.010741 with mean 0.001019 and sample standard deviation 0.005240. The same frequencies, weights, time interval and exact-product comparison were used throughout. The original measurement ranked first among 17. The 16 controls give limited resolution for tail probabilities.

## Reproduction

The [code](../../certificates/prime-birth/close_prime_products.py) uses Python, NumPy and SciPy. The [40-row table](../../certificates/prime-birth/product_interference.csv) contains the two sampling resolutions, both moment tests, both predictions and numerical checks. No file of zeta zeros is read.

```sh
python3 certificates/prime-birth/close_prime_products.py > /tmp/prime-products.csv
cmp certificates/prime-birth/product_interference.csv /tmp/prime-products.csv
```

We obtained the same CSV twice on this machine. The last digits can vary with the numerical libraries. A block Fourier transform puts each frequency on a nearby grid point and corrects the residual phase, bounded by $\pi/4$, with a Taylor polynomial of degree 16. We compared selected values with direct sums, with maximum absolute error $1.311\cdot10^{-8}$. Increasing the sample count changed neither moment by more than $1.302\cdot10^{-11}$ in the reported checks. The theoretical integrals also use two resolutions.

At $R=4096$ we separately enumerated every pair of two-prime products. With $z=R\log(M/N)/(2\pi)$ the real time kernel is
$$
 \cos(3\pi z)\left[\operatorname{sinc}(z)+
 \tfrac23\sum_{\pm}\operatorname{sinc}(z\pm1)+
 \tfrac16\sum_{\pm}\operatorname{sinc}(z\pm2)\right],
 \quad \operatorname{sinc}(z)=\frac{\sin \pi z}{\pi z}.
$$
This is the integral of the cosine against the prescribed time weight, from expanding $\sin^4$. The four comparisons agreed within $2.032\cdot 10^{-13}$. These checks assess numerical accuracy. They do not estimate the distance to the mathematical limit.
