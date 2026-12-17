# Two predictions for imperfect counts

**17 December 2026 · Advance test.** We know the [earlier mixture and detection failures](which-kind-of-noise-breaks-the-count.md). We now specify a correction for each, before running it on new snapshots. No parameters will be fitted on the test data. The count range is again 16 to 20, using eight nonconstant harmonics.

## 1. Detection losses

Repeat the previous QR protocol with four records per count, in increasing count order. For zero-based record $i$ use PCG64 seeds $310000+2i$ for the matrices and $310001+2i$ for the detection marks. Include 8,192 snapshots per record with detection probabilities 0.99, 0.95 and 0.90 using common marks, without additive noise. Compare the uncorrected difference reader and the previous calibrated power reader to the following loss-aware model.

Let $c_l=[x^l]\exp(-\sum_{j=1}^8 x^j/j)$. Define the symmetric Toeplitz matrix of size $n$ by its diagonals at distance $d$,
$$
 r_d(x)=(1-q){\bf1}_{d=0}+q\sum_{l\ge0}c_l c_{l+d} x^{2l+d}.
$$
Use $F_m(n,q)=[x^{2m}]\det(r_{|i-j|}(x))_{1\le i,j\le n}$ for the expected energy of coefficient $m$. Compare observed mean energy differences between $m$ and $m-1$ to $F_m-F_{m-1}$ at $m=17,\ldots,21$. Choose the candidate $n$ giving the smallest sum of squared discrepancies. Break ties by choosing the smaller count.

At 99% detection we predict this model beats both alternatives in number of exact answers and gets at least 14 out of 20 right. At 90% detection we predict the calibrated power reader does at least as well as the loss-aware difference reader. Include all 512 and 8,192 snapshot results and report calibration errors. The comparison gives the two calibrated readers the true $q$.

## 2. Changing counts with full detection

Generate twelve new mixtures of 65,536 independent snapshots using the polynomial source of the [first experiment](what-the-blind-ring-reader-counted.md). For the first six mixtures draw probabilities from a symmetric Dirichlet law with concentration 1 per entry, then for the last six use 0.3 per entry. Use a single PCG64 stream with seed 318000 in order. For zero-based mixture $i$ use PCG64 seeds $320000+3i,320001+3i,320002+3i$ respectively for the counts, source and additive noise. Generate all counts first, generate the source in ascending count groups, then put the snapshots back into their sampled order.

Compare the previous triangular inversion to nonnegative least squares with the sum constrained to one. Minimize the unweighted squared error in the five deconvolved differences at indices 17 through 21 using [equation (9)](counting-a-fermion-ring-from-coarse-waves.md#8-when-the-count-itself-fluctuates). Use identical observations for both. Test both the ideal sensor and additive read noise of RMS 0.20. Record error relative to the generating probabilities for every mixture.

Predict that the constrained method at 65,536 snapshots has mean absolute component error below 0.03 in each sensor condition, and at least 30% lower mean absolute component error than the raw inversion in each. Also report maximum component errors, including the number of records clearing the previous threshold of 0.08. We do not claim independent evidence from two readings of the same source.
