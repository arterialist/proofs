# Which kind of noise breaks the count?

**17 December 2026 · Prospective simulation with a second source.** We [specified the tests](https://github.com/arterialist/proofs/blob/440d8963a7ab81344ef4827155e385e25cefa551/building-blocks/successor-and-division/when-the-number-of-particles-changes.md) after the first simulation. These results limit the practical claim about the [coarse-wave count](counting-a-fermion-ring-from-coarse-waves.md).

The second simulator gave the same positive result for steady counts with all particles detected. **Losing even 1% of particles independently was enough to make the unmodified reader unreliable.** Estimating a mixture of different counts also missed the specified accuracy.

## Fixed counts

We generated independent random unitary matrices by QR with a diagonal phase correction, then summed powers of their eigenvalues, as opposed to the polynomial recursion of the [first simulation](what-the-blind-ring-reader-counted.md). See [Mezzadri on generating random matrices](https://arxiv.org/abs/math-ph/0609050). The reader received just eight complex modes.

The table counts exact answers out of 20. Each sequence lists the prefixes of **32, 128, 512, 2,048 and 8,192** snapshots in order. Undecided counts as incorrect. The two full-detection targets were at least 18 at the longest prefix. The missed-detection comparison at 90% predicted that the calibrated reader would beat the unmodified difference method at that prefix.

| Detection | Additive RMS | Difference method | Direct method | Calibrated power |
|---:|---:|---|---|---|
| 100% | 0 | 11, 14, 15, 19, **20** | 6, 6, 9, 16, 17 | — |
| 100% | 0.20 | 8, 14, 15, 19, **20** | 5, 8, 8, 13, 18 | — |
| 99% | 0 | 4, 4, 4, 5, **4** | 2, 3, 1, 0, 0 | 3, 6, 4, 5, **8** |
| 95% | 0 | 4, 5, 4, 4, **4** | 0, 0, 0, 0, 0 | 6, 4, 12, 12, **18** |
| 90% | 0 | 5, 4, 4, 4, **4** | 0, 0, 0, 0, 0 | 5, 7, 17, 18, **20** |

All three fixed-count predictions passed. A practical reader would need to know which measurement model applies. Treating missing particles as additive read noise is a substantial error.

For calibrated efficiency $q$, two distinct particles survive jointly with probability $q^2$ while the same-particle term survives with probability $q$. The expected observed power at harmonic $j\le N$ is therefore
$$
 q^2j+q(1-q)N.
$$
This explains why calibrated power can become useful with loss. The signal proportional to $N$ vanishes at perfect detection. At 99% it is small enough to make estimation difficult. At 90% the simple calibrated test gave the best observed results on the dropped-particle data. Its advantage includes knowledge of the correct efficiency.

## When every snapshot can have a different count

The true probabilities on counts 16 through 20 were set in advance. We used 65,536 snapshots per mixture. The same positions entered both noise conditions. The estimates below are the raw outputs of [the triangular inversion](counting-a-fermion-ring-from-coarse-waves.md#8-when-the-count-itself-fluctuates), without probability normalization.

| Mixture | Quantity | 16 | 17 | 18 | 19 | 20 | Sum |
|---|---|---:|---:|---:|---:|---:|---:|
| A | True | .300 | 0 | .450 | 0 | .250 | 1 |
| A | Sample fraction | .301 | 0 | .452 | 0 | .247 | 1 |
| A | Estimate, clean | .304 | .017 | .479 | .025 | .341 | 1.167 |
| A | Estimate, noisy | .314 | .022 | .482 | .024 | .364 | 1.207 |
| B | True | .100 | .200 | .350 | .200 | .150 | 1 |
| B | Sample fraction | .098 | .202 | .353 | .201 | .146 | 1 |
| B | Estimate, clean | .100 | .176 | .301 | .141 | .043 | .761 |
| B | Estimate, noisy | .097 | .199 | .307 | .176 | .091 | .870 |

The four maximum component errors were 0.0911, 0.1139, 0.1069 and 0.0590 against a goal below 0.08 in each case. The mean absolute error across 20 components was 0.03716 against a goal below 0.03. Both predictions failed. The last component was always the worst. Earlier estimation errors propagate in the inversion and this version did not exploit the known total probability of one.

## Reproduction

The [code](../../certificates/prime-birth/changing_ring.py) uses NumPy, Numba and the same [reader](../../certificates/prime-birth/ring_reader.py). The [table](../../certificates/prime-birth/changing_ring.csv) includes each individual guess, with −1 indicating undecided. We obtained identical output twice locally. QR and eigenvalue routines can change last digits across platforms.

```sh
python3 certificates/prime-birth/changing_ring.py > /tmp/changing-ring.csv
cmp certificates/prime-birth/changing_ring.csv /tmp/changing-ring.csv
python3 certificates/prime-birth/check_ring_identities.py
```

The separate [exact checks](../../certificates/prime-birth/check_ring_identities.py) multiply alternants by power sums directly using rational arithmetic. They check 517 mean identities and 371 cases of the two-column difference formula, plus noise deconvolution. They verify finite examples of the mathematical calculation. No physical apparatus is being validated here.
