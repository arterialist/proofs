# A blind count from low frequencies

**17 December 2026 · Simulation plan fixed before sampling.** The mathematical model is a ring of $N$ noninteracting spinless fermions occupying $N$ consecutive momentum states, measured repeatedly with a fixed particle count. It is also the eigenangle distribution of an $N$ by $N$ Haar random unitary matrix, or CUE. See [Cunden, Mezzadri and O’Connell](https://arxiv.org/abs/1705.05932) for the correspondence. We use single Slater determinants, including for even counts. We have calculated theoretical signal sizes and variance estimates, with no simulated measurements from this protocol.

## What the reader receives

The sensor reports only the complex harmonics $1,\ldots,B$ of each density snapshot. The constant term would immediately give away $N$, so we withhold it, all resolved positions, the source parameters and all frequencies above $B$. Write $Y_j$ for the received harmonic. In each trial measure both an ideal sensor and one with independent circular complex Gaussian noise of root mean square 0.20 added per mode per shot. The same underlying snapshots enter both tests. This models additive read noise, leaving out losses of particles, temperature, interactions and systematic errors.

Use $B=8,16,32,64$ in order, 16 records per bandwidth and 8,192 independent snapshots per record. Generate one hidden count per record independently and uniformly on the integers from $2B$ through $5B/2$ inclusive. Use NumPy PCG64 with seed 119703 for the 64 counts, with scalar draws in record order. For record $i=0,\ldots,63$ use separate PCG64 streams with seeds $130000+2i$ for the CUE source and $130001+2i$ for read noise. Use the [Killip–Nenciu circle model](https://web.ma.utexas.edu/mp_arc-bin/mpa?yn=04-151) or the equivalent characteristic polynomial recursion, and check it separately. In particular the mean power of a noiseless mode $j$ is $j$ for every size considered. Compare at prefixes of 32, 128, 512, 2,048 and 8,192 shots.

## Reader and comparison

For each snapshot, in a dummy variable $z$, form
$$
 a_m=[z^m]\exp\left(-\sum_{j=1}^B Y_j z^j/j\right).
$$
Calculate the deterministic sequences
$$
 P_m=[z^m]\exp\sum_{j=1}^B z^j/j,\qquad
 H_m=[z^m]\exp\sum_{j=1}^B(1/j+\tau^2/j^2)z^j
$$
where $\tau=0$ or $0.20$ is known. Put $R_m=H_m-\mathrm{mean}(|a_m|^2)$ over the available snapshots. Starting at $m=2B+1$ and ending at $5B/2+1$, use the **first** $m$ such that
$$
 R_m-R_{m-1}>P_m^2/2.
$$
Return $m-1$. For the comparison, use the same test with $R_m$ in place of $R_m-R_{m-1}$. If there is no crossing return undecided, counted as incorrect. No training, clipping or fitting.

## Predictions

At 8,192 shots the difference test should give the exact count in at least 54 of 64 ideal records and at least 48 of 64 noisy records. At 512 shots we predict it beats the test using $R_m$ directly in number of exact answers for each sensor. Report both tests at every prefix and their bandwidth breakdown. Repeated prefixes, count coincidences and paired noise cases are dependent comparisons.

The count lies at or beyond twice the cutoff, out of reach of the direct single-snapshot coefficient symmetry test that works strictly below this boundary. We are testing a model-based route to information about an unmeasured quantity. This is a simulation of a known physical law. It cannot establish that a particular laboratory instrument realizes these assumptions.
