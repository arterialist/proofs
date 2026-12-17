# A sign change in the sixth moment

**17 December 2026 · Forecast before evaluating these sixth moments.** We have already seen [prime pair comparisons](when-two-prime-products-nearly-agree.md), [triple measurements below the half cutoff](a-common-effect-with-no-primes-in-common.md), [gap model tests](what-the-gap-forecasts-got-right.md) and theoretical integrals for choosing these bands. We have checked finite identities in the unitary model. We now let the triple products include **two** factors whose combined frequency exceeds one.

## What to measure

Use $R=2^j$, $j=18,20,22$, the [smooth bump $W$ and log frequency scale](a-test-of-close-prime-products.md) on each band below and the [normalized sixteenth power of the sine for time averaging](a-test-of-the-same-pitch-from-different-primes.md). Normalize coefficients by $\sqrt{\sum|c_p|^2}$ so that the independent-phase variance is one. Write $B$ for the normalized sum. With $r_j$ now denoting sums of the $j$-th powers of absolute normalized coefficients, measure
$$
 D_2=2-r_4-\langle |B|^4\rangle,\qquad
 D_3=6-9r_4+4r_6-\langle |B|^6\rangle,\qquad
 Z=D_3-9D_2 .
$$
The first terms remove exact product matches at each order. Subtracting $9D_2$ also removes the leading term when one of three frequencies on each side is matched. It does not exclude every repeated-prime coincidence at finite height. Unlike the raw power, the remaining $Z$ can have either sign.

Use bands $(0.25,0.64)$, $(0.30,0.72)$, $(0.33,0.775)$, $(0.35,0.77)$, $(0.40,0.75)$, $(0.40,0.85)$, $(0.48,0.94)$, $(0.30,0.97)$ in order.

## Predictions and scoring

Put $v=\int u W(u)^2\,du$, $C_k=W^{*k}$ and $J_k(t)=\int W(u) C_k(t+u)\,du$. Define the linear functional $\mathcal R(f)=\int K(t) f(t)\,dt$ and compute
$$
 \widehat D_2=\mathcal R(C_2^2)/v^2,\qquad
 \widehat Z=\mathcal R(C_3^2-6 C_2 J_3+9J_2^2)/v^3,\qquad
 \widehat D_3=9\widehat D_2+\widehat Z .
$$
Use three different kernels for $K$.

* The random-matrix limit uses $(t-1)_+$.
* The density adjustment uses the time average of $(t-1-\log(x/R)/L)_+$, $x$ being the observation time.
* The finite gap model uses the [singular series forecast](a-prediction-from-the-gaps-between-products.md) applied to the displayed profiles. In detail, for $y=(t-1)L\le6$ use the profile $-2\sum_{h\ge1}\mathfrak S(h)K_{\rm time}(he^{-y})/L$, where $K_{\rm time}$ is the same cosine integral as before. Above 6 use the density adjustment to avoid summing an exponentially long series. Report sensitivity to moving the switch to 7. Use the switch at 6 to score. This extension is heuristic.

At the largest height the gap forecast for $Z$ is approximately $(0.168,0.174,0.096,0.073,0.031,-0.102,-0.236,-0.288)$. The limiting predictions for the third, fourth and fifth bands are negative. Thus finite and limiting predictions disagree even in sign.

1. Predict the gap forecast gets at least 7 of 8 signs of $Z$ right at the largest height, including a positive value in at least two of bands 3, 4 and 5.
2. Predict it beats both the limit and the density adjustment by mean absolute error for $Z$ across **all 24 settings**.
3. Predict that on the final three bands at the largest height, including the $-6 C_2J_3+9J_2^2$ terms lowers mean absolute error for $Z$ compared with using just $C_3^2$, with the same gap kernel for both.

Give the results for $D_2,D_3$ as well. Verify grid refinement and check selected readings by direct sums. The bands and height ranges overlap. The score is a comparison of forecasts, with no independence claim.
