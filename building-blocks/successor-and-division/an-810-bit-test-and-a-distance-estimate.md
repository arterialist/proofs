# An 810-bit test and a distance estimate

**17 December 2026 · Two predictions frozen before checking the targets.** These test different properties of the [Maryland microwave data](https://doi.org/10.13016/hozi-03g2). The common question is how much can still be recognized once the observer loses the magnitudes.

## 1. Distance, before checking the geometry

Following the [earlier plan](https://github.com/arterialist/proofs/blob/706c398d012d6e4d7a87c68ab2acedfeabf1bf36/building-blocks/successor-and-division/a-distance-prediction-from-a-single-bit.md), the primary 601-bit estimate from the lowest power is **20.65945 cm**. Our target is the one-way geometric distance between the port and wall A. In the round-trip convention this predicts **41.31890 cm**. We have not yet consulted that distance. The [15 estimates](../../certificates/prime-birth/one_bit_wall.csv) are stored including all five powers and both other readers. The [calculation](../../certificates/prime-birth/one_bit_wall.py) reads the two sweeps, compares their resistances at each frequency, and gives the resulting sequence of signs to the frequency estimator.

## 2. A fresh test of loss classification

The first [loss experiment](a-test-on-microwave-reflections.md) met its main criterion but its ordering changed with frequency spacing and drive power. The two campaigns have different sampling grids. We then explored exactly shared frequencies on the **same** initial indices 100 through 109. On this exploratory set the 28 MHz stride gave full separation of both loss groups at all five powers using either the [mirror statistic](reflecting-a-one-bit-recording.md) or the much simpler fraction of agreeing neighboring signs. This is a scale selected with knowledge of outcomes.

For a fresh test use **all indices 110 through 119**, previously unseen except for archive metadata. Include each of the same five common powers in both groups. This gives 100 sweeps from the same two experimental campaigns. No reference file from the other group and no power label will be supplied to the reader of a sweep.

Take the [common-grid calculation](../../certificates/prime-birth/common_microwave_grid.py) at the one fixed multiple 16. The shared frequency lattice has step 7/16 MHz from 4 GHz. In each of the original six one-GHz bands start at the first shared frequency in the band. Take every 16th shared frequency, hence step 7 MHz and stride 28 MHz. Take the signs of the second differences of the real part of the reflection coefficient. Use the same cropping as in the original test. This gives 135 signs per band, **810 bits per sweep**. Use the unbalanced signs as recorded, with zero counted positive. Average scores over bands.

Classify a sweep as high loss if the mirror score exceeds **56.62**. Predict at least 90 correct labels out of 100 for this primary reader. For the adjacent-agreement baseline use **0.79229**. The thresholds are rounded midpoints between the highest low-loss and lowest high-loss scores in the first sample, without using the power label. Also test both unchanged thresholds after shuffling signs within bands with the original permutation rule and seeds computed for the new indices. Report counts by method, loss group and power, including all failures.

This comparison tests whether the two selected acquisition campaigns can be distinguished on new configurations. It does not separate the effect of absorbing material from every other difference between the two campaigns, and it does not establish that the same thresholds would work on a different instrument or cavity.
