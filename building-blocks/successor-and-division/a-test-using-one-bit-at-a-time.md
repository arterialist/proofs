# A test using one bit at a time

**17 December 2026 · Prospective follow-up to the [random projection plan](a-test-of-one-random-view.md).** The first experiment on scalar samples is complete. The direct rule succeeded 63 times out of 64 at 128, the repeat-aware rule 46 times out of 64 at 1,024, at 26 fractional bits. No one-bit run has been made yet. We specify new random draws to test that question.

Use the same 100,000 frequencies, grid, Gaussian projection and second differences as the first plan. Use 128 seeds 20271217 through 20271344, inclusive. The first seed is the example to save. Do not round the sampled curve before taking the second difference. Keep only whether each second difference is nonnegative. Supply those 131,070 bits to the decoder. **No amplitude, original slope, spectrum, seed or projection coefficients are decoder inputs.** The grid, range and mathematical model are known.

Write the signs as $s_j\in\{-1,1\}$. For the same $J,k,u,h$ as in the first plan use
$$
 R_n=-\frac{\sqrt n}{\log n}
 \frac{c(h)}{2/3-u^2+|u|^3/2}
 \sin\left(\frac\pi2\frac{\sum_{j=0}^{J-1}s_js_{j+k}}{J}\right),
 \quad
 c(h)=\frac23\log(1/h)+\frac{11}9-
 \frac23(\log(2\pi)+2\log2+\gamma_{\rm E}).
$$
Here $c(h)$ comes from the local variance expansion for the infinite model. It does not use fitted coefficients. Use both decisions and ranges as in the first test. **Primary prediction** — with the rule marking higher powers of newly declared primes and threshold one half, more than half of the independent traces will be perfect through 128. Report the performance of the direct three-quarter rule too.

As controls, for the first 16 seeds repeat with the independently shuffled frequencies specified in the first plan. For all 128 genuine-frequency trials also test independent sign flips at a rate of 1% and 5%. Generate one uniform array with PCG64 seeded by the trial seed plus two million. Flip at each of the two thresholds on that same array. Leave the decoder unchanged, including its thresholds. These are sensitivity checks. No prospective success requirement is placed on them.

This simulation tests information in an idealized sequence of **signs of bends**. Its input stage still has to resolve tiny second differences accurately enough to decide their signs. It is not a demonstration of one-bit digitization of the raw signal or a test on a physical detector.
