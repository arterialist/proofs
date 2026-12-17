# When the number of particles changes

**17 December 2026 · Plan before simulation by a different generator.** We have seen the [fixed-count results](what-the-blind-ring-reader-counted.md). We now generate independent Haar unitary matrices by complex Gaussian QR with diagonal phase correction and sum harmonics of their eigenvalues. This separate source provides individual positions for simulating missed detections. As before, the reader receives only nonconstant harmonics. Use $B=8$, candidate counts 16 through 20, NumPy PCG64 and the thresholds and prefixes of the [first plan](a-blind-count-from-low-frequencies.md).

## Fixed count and missing particles

Use each count four times in increasing order, 20 records in total. For zero-based record $i$ take independent streams with seeds $143000+3i,143001+3i,143002+3i$ for the matrices, additive read noise and independent uniform particle-detection marks. Use the same marks for all detection probabilities. Include the first 8,192 snapshots per record.

We predict at least 18 of 20 exact answers at 8,192 snapshots with ideal detection and also with ideal detection plus additive read noise of RMS 0.20. Separately try keeping each particle with probability $q=0.99,0.95,0.90$ with no additive noise. Run the unmodified clean reader on these partial observations to measure model failure.

Also try a calibrated second-moment estimate for missed detections. A mode observed after thinning has mean power $q^2j+q(1-q)N$. Estimate $N$ by a weighted average of $(\mathrm{mean}|Y_j|^2-q^2j)/(q(1-q))$ with weights $(q^2j+18q(1-q))^{-2}$, rounding to the nearest candidate and clipping at the ends. We predict that at $q=0.90$ it beats the unmodified difference test at 8,192. Report all three efficiencies and all prefixes. The two estimators use different information because the latter knows $q$.

## Fluctuating count

Use independent snapshots of two mixtures on the five counts 16 through 20, with probabilities $(0.30,0,0.45,0,0.25)$ and $(0.10,0.20,0.35,0.20,0.15)$. For zero-based mixture $i$ take PCG64 streams $157000+3i,157001+3i,157002+3i$ for counts, QR draws and read noise. Use 65,536 snapshots, both without read noise and with RMS 0.20 read noise. Do not drop particles in this part.

Use the first plan's differences $J_m=R_m-R_{m-1}$, $m=17,\ldots,21$. For read noise convolve the differences with the coefficients of $\exp(-\tau^2\sum_{j=1}^B z^j/j^2)$, using zero expected differences at $m\le16$. Invert the proposed triangular mean law directly in increasing order of $m$,
$$
 \mathbb E[J_m]_{\rm clean} =
    P_m^2\Pr(N=m-1)
  + \sum_{n=16}^{m-2}\Pr(N=n)\big[-2P_m d_m+(m-n-2)d_m^2\big],
 \qquad d_m=P_{m-1}-P_m.
$$
Use the raw estimates with no normalization, clipping or tuning. We predict maximum absolute component error below 0.08 for each mixture at each noise level, and mean absolute error below 0.03 over all 20 estimates. Compare to the generating probabilities. Report the sampled proportions separately.
