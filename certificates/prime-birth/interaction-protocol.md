# Recovering the fluctuations from the cost of retaining periodic signals

**17 December 2026 · Test specified before evaluating the two larger bands.** The development sample used 192 integer points in each of eleven ranges $[2^e,2^{e+1})$ for $e=13$ through 23. We saw a large bias and chose adjustments after examining those results. The code for the next comparison is fixed in this commit.

The target is $(\psi(x)-x)/\sqrt x$ at the integer $x$. The inputs are four differences of optimal bank sizes at the supplied ceilings, comparing the price of retaining the original prime-power periods with that of a free choice. The [period selection argument](../../building-blocks/successor-and-division/the-price-of-leaving-out-more-readings.md) supplies both costs. The C++ program uses a prime sieve to simulate the observations and also to calculate the target separately. This is a test of information retained by the observations. It cannot demonstrate computational speedup.

The two new bands have $e=24,25$. In each, draw one uniformly chosen integer in each of 1,024 equal consecutive subintervals in the order and with the Python seed in the program. Primary metric is the root mean squared error on these 2,048 points together, also reported for each band. Report the mean signed error and Pearson correlation for the corrected prediction. No parameters are to be fitted on these bands.

Compare the following on the same observations where applicable.

1. Predict zero for the fluctuation.
2. Use the leading four-cost reconstruction.
3. Use the more precise scales and smooth Riemann count, omitting the local bias estimate.
4. Use the same adjustment with the proposed Brownian minimum correction. This is the main prediction.
5. Use one cost difference with the analogous one-sided correction.

Use Python 3.10 or later with SciPy, and a C++17 compiler with 128-bit integers. From the repository root, choose an unused executable path.

~~~sh
d=$(mktemp -d)
c++ -std=c++17 -O3 -Wall -Wextra certificates/prime-birth/interaction_prices.cpp -o "$d/prices"
python3 certificates/prime-birth/prime_error_from_prices.py "$d/prices" check
python3 certificates/prime-birth/prime_error_from_prices.py "$d/prices" development
python3 certificates/prime-birth/prime_error_from_prices.py "$d/prices" holdout
~~~

The score measures reconstruction on a deterministic arithmetic sequence. Nearby values are dependent. There is no claim of 2,048 independent trials, a model of a physical source, or a proved Brownian approximation for the primes.
