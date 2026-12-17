# Can an on-off detector measure wave power?

**17 December 2026 · Prospective numerical test.** The [first brightness experiment](what-the-brightest-prime-waves-should-do.md) used logarithmic weights on every prime power. At the largest scale it gave six normalized readings between 0.5025 and 0.5398 against a limiting prediction of 0.5. After inspecting those results we used the [finite number of available fractions](../../certificates/prime-birth/predicted_peak_area.csv) to improve all 24 estimates. The following test uses a binary pattern, new fields, a different size, and a competing design.

## A measurement that would have a use

Consider a coherent line of $X=2^{21}$ point emitters or openings, labeled $X$ to $2X-1$. The input is one of nine real fields $g$. Only $P$ locations are open. Use the sites labeled by primes as the first pattern. For comparison, select the same number $P$ uniformly among odd locations, without replacement, using NumPy default seed 260618. Write $\kappa=X/P$. Given an opening pattern $S$ the ideal detector returns one bit for each sampled direction $v$, indicating whether

$$
 I_{g,S}(v)=\frac{\kappa^2}{X}\left|\sum_{n\in S}g(n/X)e^{-2\pi i n v}\right|^2>\lambda .
$$

This assumes an accurately calibrated intensity scale, known phase relation, negligible background, and ideal equal transmission. We do not have an instrument. The question is whether the mask could help if only bright readings or one-bit data are available. Without such constraints there are much easier ways to measure a total.

Take $z=u-1$ on $1<u<2$. Multiply the three functions
$$
 1+z,\quad 0.42+\sin(4\pi z),\quad
 0.2+\sin(8\pi z-0.4)+0.25\cos(14\pi z)
$$
by $\sin^{10}(\pi z)$. Rescale the results separately to have integrated squared amplitudes $0.04,0.45,2.7$. Use these three fields and $(g_i\pm g_j)/\sqrt 2$ for $i<j$. The desired outputs are the nine integrated squared amplitudes and the three-by-three matrix $G$ with entries $\int g_i g_j$. Estimate the off-diagonal entries by half the difference of the corresponding plus and minus power estimates. Do not fit a positive definite matrix after reading the data.

## High and low thresholds

For the prime mask use a high threshold $\lambda=2048$. With $f$ the fraction of a period above this level, the proposed estimate of total input power is $2\lambda f$. The formula has no information about the field shape. Separately, predict $f$ by adding the widths for each squarefree denominator $q$, counting $\varphi(q)$ copies of
$$
 \frac{X}{\varphi(q)^2}|\widehat g_X(t)|^2>\lambda,\qquad
 g_X(u)=\frac{\kappa g(u)}{\log(Xu)},\quad dv=dt/X .
$$
Here $g_X$ accounts for equal openings and local prime density. This finite prediction is a check on the mathematics with the true shape supplied. It cannot serve as the blind estimate.

Report the high-threshold response of the random mask too. For a stronger comparison let this pattern use thresholds $\lambda=c(\kappa-2)$, separately for $c=1$ and $0.2$. The variance expected from random selection at most angles is approximately $(\kappa-2)\int g^2$. A circular Gaussian field would have exponential intensity there. Use the estimate $-c/\log f$, with zero when there are no hits. This approximation is a competing model, with no claim that the readings are independent. Report both settings and compare the prime estimate with the better of their overall errors.

Use a grid of $8X$ directions and report differences from the $4X$ grid. Also evaluate a reduced readout of the prime pattern. Inspect only grid points within $14/X$ of reduced fractions with squarefree denominator and $\varphi(q)\le2\sqrt{X/\lambda}$. Treat other directions as zero and retain the original full-grid denominator. Give the random pattern an equally large uniformly sampled set of directions for each low threshold, using seed 260619. For these random samples use the observed fraction within the sample.

## Predictions and checks

1. The finite prediction beats the limiting formula in absolute hit-fraction error on at least seven of the nine prime fields.
2. The blind prime estimate has a median absolute relative error below 20% and relative Frobenius error in $G$ below 20%. At the same high threshold the random pattern has a median error above 60%. I expect at least one of the two lower random thresholds to beat the prime pattern on the matrix.
3. The reduced prime readout uses below 5% of the directions and retains at least 95% of all its high readings in aggregate.
4. Model spurious detections by assigning each zero bit an independent chance $10^{-4}$ of flipping. Report expected bias and fluctuation for high-threshold power estimates in the full and reduced modes. No defect tolerance is assumed.

Retain all fields and results. Compare at the stated number of openings, and distinguish the cost of computing a spectrum from the number of its values read. Replaying identical synthetic data through different masks does not test fabrication, photon noise, misalignment or a detector's actual range.
