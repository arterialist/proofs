# A prediction from the gaps between products

**17 December 2026 · Prospective comparison of five predictions.** We have seen [two-prime data](when-two-prime-products-nearly-agree.md) and [the first tests with longer products](a-common-effect-with-no-primes-in-common.md). We explored a congruence model on those measurements, including the failed four-factor prediction. We have not measured the 15 settings in the [new forecast table](../../certificates/prime-birth/gap_forecast.csv). All use heights absent from the previous product tests. Prime lists overlap between windows, so the cases are correlated.

## What is different here

For large products made of odd primes, a gap of one is impossible. If neither product has a factor of three, a gap divisible by three is favored. Given a gap $h$, at an auxiliary prime $p$ the forbidden residues for the first integer are 0 and $-h$. Sometimes they coincide. Normalize the allowed share by the product of the two separate allowed shares. Multiplying gives the Hardy–Littlewood pair singular series
$$
 \mathfrak S(h)=\begin{cases}
 0& h\text{ odd},\\
 2C_2\displaystyle\prod_{p\mid h,\ p>2}(p-1)/(p-2)& h\text{ even},
 \end{cases}
 \qquad C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right).
$$
The local count is exact. Using the infinite product as a smooth pair-density model for these particular weighted products is a heuristic. See also [Evans on correlations of almost primes](https://doi.org/10.1017/S0305004122000251) for rigorous results under other restrictions and shift averages.

Use the same smooth bump $W$ and time window $\sin^{16}$ as in the [previous plan](a-test-of-the-same-pitch-from-different-primes.md). Write $L=\log(R/(2\pi))$, $s=\log M/L$ for the size of the product, $C=W^{*k}$ and $v=\int u W(u)^2\,du$. Replacing the prime counts by $dp/\log p$ gives a continuous product coefficient density $C(s)/(L\sqrt M)$ per integer. For two close products $M,M+h$, approximate their log ratio by $h/M$. This yields the forecast
$$
 D_{\rm gap}=\frac{-2}{L v^k}\int C(s)^2
 \sum_{h=1}^{\infty}\mathfrak S(h)\,K(h e^{(1-s)L})\,ds ,
$$
where $K$ is the integrated cosine in [the product calculation](a-common-effect-with-no-primes-in-common.md#how-to-check-it). Use the separate forecast with $2{\bf1}_{2\mid h}$ in place of $\mathfrak S(h)$ to measure the effect of parity alone. No coefficient was fitted. The [forecast code](../../certificates/prime-birth/gap_forecast.py) computes continuous integrals using two meshes, including cutoffs on the kernel argument of 32 and 48.

## What will count as a pass

At the heights and bands already specified in the CSV measure $D_{k,R}$ of the previous plan. On each of the three five-window groups $k=2,3,4$, compare mean absolute error to the five predictions of zero, the GUE limit, the local-density adjustment, parity alone and the full congruence model. For an overall score normalize each absolute error by that row's positive GUE limit and take the unweighted mean across all 15 cases.

1. We predict the full congruence model has lower overall error than each of the other four.
2. We predict it beats the density adjustment in at least 11 of 15 rows.
3. The harder test is the failed four-factor regime. We predict its five-row mean absolute error is below that of both parity alone and the density adjustment.

Use the exact integer product code, the same time kernel and numerical checks. Record all comparisons. A single full run can evaluate all 15 cases without accessing zeta zeros.
