# Which way does the detector record run?

**17 December 2026 · A prospectively specified test in public scientific data.** The program found the correct category and direction of recording on all three new detector files. It detects a known asymmetry of recorded events. Here is the evidence, including what happens when the time bins are too wide.

## 1. What we hid

Think of 128 unlabeled counters. Every four microseconds we see how many events arrived at each one. We have thrown away the order of arrivals within each bin and scrambled the category names. One category tends to be followed by a slightly longer pause. Can we tell which one it is and tell whether someone has reversed the movie?

The [test plan](https://github.com/arterialist/proofs/blob/bbcc923902d6fb5975fb7032a12efcf0392313f8/building-blocks/successor-and-division/can-we-tell-which-way-the-recording-runs.md) was committed before we read the times and energy channels of [GRB 211211A](https://gcn.nasa.gov/circulars/31210). We already knew the physical explanation to look for. The [Fermi team’s account of pulse processing](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2009JA015242) reports a nominal dead time of 2.6 microseconds after an ordinary detection and 10.4 after an event in the last, overflow, energy channel. PHA 127 is the last of 128 zero-based channels. It has nothing to do with exceeding the capacity of our [simulated counter](when-the-counter-fills-up.md).

The measured time unit is two microseconds. If neighboring **four-microsecond bins** are both occupied, two events in those bins have recorded separation of one, two or three ticks. That can happen across a short recovery. A sufficiently long recovery prevents it. We compare the two directions, using every row, including background, from each detector independently.

## 2. What the program found

Call a current event flagged if the next bin contains one or more events in the same detector. Repeat using the previous bin. We looked for a combination of category and direction with unusually few flags relative to a within-frame random assignment. The predicted recording direction is the side of the deficit.

| Detector in GRB 211211A | Events | In PHA 127 | Previous bin occupied | Next bin occupied | Next expected under random labels | Winning score | Runner-up |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| n1 | 857,109 | 44,101 | 183 | 0 | 196.35 | 196.35 | 5.52 |
| n2 | 1,069,865 | 31,267 | 253 | 0 | 230.23 | 230.23 | 11.66 |
| n5 | 773,831 | 18,580 | 83 | 0 | 73.51 | 73.51 | 4.91 |

In total **519 of 93,948** events in the chosen channel had a neighbor in the preceding bin, and **zero** had one in the following bin. On each file the winning category mapped back to 127 and the inferred direction was correct. All three scores exceeded the specified 11.249 threshold. Both predictions passed. On reversing the bins the program checked that all 256 scores swapped directions exactly. The two directions are the same data.

We selected the method after seeing the earlier two bursts. On those six files all six primary identifications also succeeded. The program that scores a file receives only bin counts with anonymous IDs. We know the true time order and labels outside the scoring function. These are controlled software tests, without external blinding.

### What fails when the clock changes

| Bin width | Correct category **and** direction, first six | Correct, three new files | New files correct and above threshold |
| --- | ---: | ---: | ---: |
| 2 microseconds | 5 / 6 | 3 / 3 | 2 / 3 |
| **4 microseconds, primary** | **6 / 6** | **3 / 3** | **3 / 3** |
| 8 microseconds | 6 / 6 | 3 / 3 | 3 / 3 |
| 16 microseconds | 4 / 6 | 3 / 3 | 2 / 3 |
| 32 microseconds | 0 / 6 | 1 / 3 | 0 / 3 |
| 64 microseconds | 0 / 6 | 0 / 3 | 0 / 3 |
| 128 microseconds | 0 / 6 | 0 / 3 | 0 / 3 |
| 4 microseconds with one label shuffle per file | 0 / 6 | 0 / 3 | 0 / 3 |

These are simultaneous observations at different resolutions of the same files. At eight microseconds all three new scores were actually larger than at four. At two microseconds even ordinary events rarely have a neighbor so close. At large widths most pairs in neighboring bins are too far apart to reveal recovery. A single shuffle within each short frame destroyed the identification in all nine cases. That shuffle preserves every recorded event time and the exact number in each category per frame.

The [full scores](../../certificates/prime-birth/time_direction.csv) include every secondary result. The main finding is that a very small piece of **ordered** information can do something an ordinary count cannot. In the three new files the number of events per frame in each category is unchanged by the shuffle, yet the short-term ordering has changed.

## 3. How we allowed for changes in the event rate

Write $X_{ba}$ for the count in bin $b$, category $a$, and $I_b$ for whether the detector recorded anything in bin $b$. All directional observations are sums of products
$$
 s_{a,\pm}=\sum_b X_{ba} I_{b\pm1}.
$$
This is a two-index array of interactions. The same variables with no time shift would lose the directional distinction. Products with $I$ count at most one neighboring flag per event. A product with the neighboring count instead would measure every cross-bin pair, which is a different statistic.

Within each 32.768 millisecond frame $i$, take the total number $n_i$ of events, the number $m_i$ with the chosen category and the number $k_i$ flagged in the chosen direction. A flag can depend on a neighboring bin in a different frame. We condition on all bin occupancies, so the flags are fixed before any label reassignment.

Assume the category labels are uniformly assigned to event rows within each frame given the category counts, independently across frames. This is a specific null model. It permits arbitrary variations in total intensity over time, and different category proportions in every frame. It excludes faster dependence between the category and the time of a row. The expected number of flags for the category is
$$
 \mu=\sum_{i:n_i>0} k_i m_i/n_i.
$$
With observed count $s$ use the deficit score
$$
 D(s,\mu)=
 \begin{cases}
 \mu,&s=0,\\
 \mu-s+s\log(s/\mu),&0<s<\mu,\\
 0,&s\ge\mu .
 \end{cases}
$$

### A finite-sample bound

Under the model, for $t\ge0$, the expectation of $e^{-tS_i}$ for a frame is the mean of products of $m_i$ distinct entries in a list containing $k_i$ copies of $e^{-t}$ and $n_i-k_i$ copies of one. This is at most the $m_i$th power of their mean. To see this, replace any two entries by their mean. The terms containing neither or one have unchanged sum. The terms containing both increase or stay fixed. Repeatedly averaging the largest and smallest entries converges to the constant list, since each step removes half the squared range from the sum of squares.

Multiplying the bounds for frames gives
$$
 \mathbb E e^{-tS}\le\exp[-\mu(1-e^{-t})].
$$
Apply Markov's inequality and use $t=\log(\mu/s)$ for $0<s<\mu$, or take $t$ to infinity for $s=0$. The probability of getting at most $s$ flags is bounded by $e^{-D(s,\mu)}$. Since the score is nonincreasing in $s$, the probability of any score at least $u>0$ among 128 labels and two directions on three files is at most $768 e^{-u}$. Dependence between detectors is allowed for this union bound. Taking $u=\log(76800)$ gives the stated 1% threshold. For scale, at $u=73.5$ this bound is below $10^{-29}$.

This number only describes the specified random labeling model. It is **not** the probability that we have found the right physical explanation, the error rate on a new detector or a guarantee about future files. Other mechanisms could generate a time asymmetry. The time ordering of recorded pulses, a known instrument specification and a test on another trigger support the recovery interpretation. NASA also documents [timing caveats](https://fermi.gsfc.nasa.gov/ssc/data/analysis/GBM_caveats.html). We have not inferred parameters of the source or estimated exact recovery durations.

## 4. When direction can vanish completely

There is a simple model where this loss of information can be proved. Start at an event and observe a fixed number of gaps to successive events. Independently for each event, choose a category $A_i$ then a positive waiting time $W_i$ from a distribution depending on $A_i$. The pairs $(A_i,W_i)$ are independent and identically distributed. If we discard categories, the resulting sequence of gaps is independent and identically distributed. Its law is unchanged on reversing the order. No decision rule on those gaps can beat chance with a fair prior for the two directions.

Keep the marks. If the waiting time law depends on the category, some set of waiting times has a different probability after one category from its unconditional probability. The preceding gap has the unconditional law for every category. Comparing empirical proportions on the two sides then identifies the direction with probability tending to one, assuming the model of an effect after the mark and at least one category with positive probability that changes the law. The strong law applies to the two alternating subsequences of interior events separately, since neighboring comparisons can share data.

This example shows precisely what extra information can reveal an arrow of time. We did not assume the Fermi gaps were independent or that the sky was stationary. For an actual detector, this could serve as a check of timestamp orientation or of an expected recovery signature. A deployed check would require measurements across more operating modes and explicit tests of faults. It would say nothing by itself about the origin of the thermodynamic arrow of time.

## 5. Data and verification

Use Python 3.10 or later, without optimization. The [script](../../certificates/prime-birth/time_direction.py) uses only the standard library and the earlier counter readers. Each file is checked by SHA-256, FITS time convention and ordering. Data come from NASA's [2017](https://heasarc.gsfc.nasa.gov/FTP/fermi/data/gbm/bursts/2017/bn170817529/current/), [2009](https://heasarc.gsfc.nasa.gov/FTP/fermi/data/gbm/bursts/2009/bn090510016/current/) and [2021](https://heasarc.gsfc.nasa.gov/FTP/fermi/data/gbm/bursts/2021/bn211211549/current/) public TTE archives, version 00 for all nine files. The largest deviation from the nearest two-microsecond tick in the third sample was 0.071 tick or less. Use the trigger as the origin and floor division for negative and positive bin indices. The permutation uses the filename as a seed. The separate within-frame shuffle uses the specified seed independently per file.

~~~sh
python3 certificates/prime-birth/time_direction.py /tmp/fermi --fetch > /tmp/direction.csv
cmp /tmp/direction.csv certificates/prime-birth/time_direction.csv
~~~

The primary run alone and the full table agreed on all primary entries. A separate array calculation with exact rational averages matched the forward and reverse flag counts and the displayed expectations for category 127 on all nine primary cases. The [stress comparison](when-the-counter-fills-up.md) independently counts close gaps by their original order and reports the number of affected frames if the earlier reader were used. All events are included in the direction test, irrespective of the latter comparison.
