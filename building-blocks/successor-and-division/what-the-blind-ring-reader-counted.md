# What the blind ring reader counted

**17 December 2026 · Prospective simulation.** We used the [fixed plan](https://github.com/arterialist/proofs/blob/022022904da9b1643daf11a7dcdf38899f41a86a/building-blocks/successor-and-division/a-blind-count-from-low-frequencies.md). The reader found the exact hidden count in **64 of 64** simulated records after 8,192 snapshots each. With known additive read noise on the same records it also got **64 of 64**. The direct comparison got 47 and 45 respectively. This is an ideal quantum model. No laboratory particle measurements enter this test.

## What the reader saw

Imagine observing particles distributed along a ring but only seeing very blurry waves. The average brightness is missing and nobody tells the reader where the individual particles are. It sees complex harmonics numbered 1 through $B$ on each independently prepared snapshot. Their mean powers are $1,2,\ldots,B$ regardless of the count in the tested range. All 64 counts were between $2B$ and $5B/2$, chosen with replacement according to the plan.

The reader combines the waves in every way that adds up to a chosen frequency number, with a particular sign and weight for each combination. It watches for a drop in average power relative to a known reference. The direct reader checks the size of the drop. The difference reader checks the **change** in the drop from one index to the next. Neighboring readings have common fluctuations which can be much larger than this change.

## Outcomes

Every entry below counts exact answers out of 64. The extra noise was circular Gaussian of root mean square 0.20 per mode. An undecided answer counts as incorrect.

| Snapshots | Difference | Direct | Difference with noise | Direct with noise |
|---:|---:|---:|---:|---:|
| 32 | 23 | 10 | 19 | 9 |
| 128 | 36 | 14 | 34 | 11 |
| 512 | **57** | 25 | **54** | 19 |
| 2,048 | 62 | 41 | 62 | 35 |
| 8,192 | **64** | 47 | **64** | 45 |

Both targets at 8,192 and both comparisons at 512 passed. At 512 the difference reader alone was right 34 times on clean and 37 times on noisy readings. The direct reader alone was right twice in each case. At 8,192 the direct reader returned undecided in 10 clean and 8 noisy records. It is possible for one record to get worse as more snapshots are included. The mean is recomputed and the first threshold crossing can move.

Here is the bandwidth breakdown, with **difference / direct** in each cell, out of 16. The two sensor conditions share the underlying snapshots, and the shorter runs are prefixes of the longer ones.

| Noise | Snapshots | $B=8$ | $B=16$ | $B=32$ | $B=64$ |
|---|---:|---:|---:|---:|---:|
| 0 | 32 | 4 / 5 | 8 / 3 | 5 / 2 | 6 / 0 |
| 0 | 128 | 8 / 2 | 11 / 5 | 10 / 4 | 7 / 3 |
| 0 | 512 | 12 / 9 | 14 / 6 | 16 / 4 | 15 / 6 |
| 0 | 2,048 | 16 / 8 | 14 / 8 | 16 / 13 | 16 / 12 |
| 0 | 8,192 | 16 / 15 | 16 / 10 | 16 / 10 | 16 / 12 |
| 0.20 | 32 | 4 / 5 | 6 / 2 | 4 / 2 | 5 / 0 |
| 0.20 | 128 | 8 / 3 | 8 / 5 | 10 / 2 | 8 / 1 |
| 0.20 | 512 | 12 / 7 | 14 / 5 | 16 / 2 | 12 / 5 |
| 0.20 | 2,048 | 16 / 8 | 14 / 8 | 16 / 8 | 16 / 11 |
| 0.20 | 8,192 | 16 / 16 | 16 / 9 | 16 / 10 | 16 / 10 |

## Reproduction and scope

Run the [simulator and reader](../../certificates/prime-birth/ring_reader.py) with NumPy and Numba. The [640-row table](../../certificates/prime-birth/ring_readings.csv) records the hidden count, returned answers and prefix length. The value −1 means undecided.

```sh
python3 certificates/prime-birth/ring_reader.py > /tmp/ring.csv
cmp certificates/prime-birth/ring_readings.csv /tmp/ring.csv
```

We got identical output twice. The simulator uses the [Killip–Nenciu model](https://web.ma.utexas.edu/mp_arc-bin/mpa?yn=04-151) and the Szegő recursion with independent reflection coefficients. For small separate draws, direct summation over roots and the truncated recursion agreed within $5.24\cdot10^{-14}$ per complex harmonic. With all modes through degree $N+3$ the coefficient at $N$ had unit modulus and the next three vanished to numerical accuracy. The reader receives only the matrix of the first $B$ nonconstant modes and the noise level. The fixed prior range $[2B,5B/2]$ is part of its specification.

Perfect recovery here applies to a finite sample under the assumed preparation, repeated readout and calibration. It gives no guarantee about warm gases, interactions, dropped particles or unknown gain. The [follow-up plan](when-the-number-of-particles-changes.md) includes a second source implementation, changing counts and missing detections.
