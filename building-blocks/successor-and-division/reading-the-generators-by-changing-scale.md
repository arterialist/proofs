# Reading the generators by changing scale

**17 December 2026 · Synthetic data and analysis.** The [predictions](the-tensor-in-the-counting-errors.md) come from counting products. The input to the experiment is a table of counts. We know exactly which hidden list generated it, but the classifier does not receive those labels. All scores, including the calibration failures, are for this controlled mathematical experiment.

## 1. What is different about the measurement?

Looking at the zeta zeros alone would give exactly the same answer for every system in this experiment. Instead, pick a cutoff $x$ and count how many products can be built through that cutoff. Repeat at $7x$ and $\sqrt7\,x$. Collect many such triples. Subtract a fitted straight line from each column. Compare the small remaining deviations with the first column. In the model, a deletion at 7 gives negative correlation in the first comparison. Using a square root at 7 gives positive correlation in the second.

This is a change in **what** we observe. We use fluctuations of the count of **all** products, not just the frequencies associated with weighted prime counts. The [mathematical derivation](the-size-and-distribution-of-counting-errors.md) gives the limiting correlations. The full [tensor formula](the-tensor-in-the-counting-errors.md) extends to other roots and combined magnifications.

## 2. Fixed experiment and results

The [design](../../certificates/prime-birth/scale-probe-design.md) and [program](../../certificates/prime-birth/scale_probe_experiment.py) were committed in [ade0cb7](https://github.com/arterialist/proofs/commit/ade0cb7505699ed1c6901b554e41f8743b93c632) before running the classification trials. In each of 24 systems three of the 15 primes from 7 to 61 are deleted, four replaced by their square roots and eight retained. We also delete 2, 3 and 5 in every system. We do not score these controls. The classifier uses neither the number in each class nor the identities of the changes.

The finite lists alone have different densities. By [Pavlenkov, Proposition 4.3](https://arxiv.org/pdf/2611.37453) they can all be completed to infinite systems of density one while preserving every reading and the full interior zero set. Choose the remaining square roots beyond the largest observation, prescribing the logarithm of the required density ratio. The program needs no numerical construction of those tails. The classification concerns only the 15 specified candidates. Neither the tail nor the true density is supplied to the classifier.

At $n$ sample points between $2^{52}$ and $2^{53}$ the program obtains $31n$ counts per system. It takes $N_Q(x)$ and two other readings per prime $p$, at $px$ and $\sqrt p\,x$. Its integer square roots and inclusion-exclusion give exact totals. For example, if $s$ is the squared cutoff and $w$ the product of a subset of the four replaced primes, that component counts integers coprime to the deleted primes through $\lfloor\sqrt{s/w}\rfloor$. The 16 components add. A separate small enumeration checks the formula on and between jumps. With no added noise the straight-line removal uses integer arithmetic up to the final division. The correlations use floating point. Noise levels are standard deviations of independent Gaussian perturbations of the **counts**, in count units.

| Sample points | Readings per system | Noise | Correct out of 360 | All 15 right out of 24 |
|---:|---:|---:|---:|---:|
| 32 | 992 | 0 | 328 | 5 |
| 32 | 992 | 0.5 | 323 | 5 |
| 32 | 992 | 2 | 318 | 5 |
| 128 | 3,968 | 0 | 358 | 22 |
| 128 | 3,968 | 0.5 | 358 | 22 |
| 128 | 3,968 | 2 | 356 | 20 |
| 512 | 15,872 | 0 | 360 | 24 |
| 512 | 15,872 | 0.5 | 360 | 24 |
| 512 | 15,872 | 2 | 360 | 24 |

Always predicting the majority class gives 192 correct labels and zero complete lists. At 32 points with no noise the method found all 72 deletions and 90 of 96 roots, but falsely changed 26 of 192 ordinary primes. At 128 points with no noise both remaining mistakes were false changes. The sample sizes and noise conditions reuse the same trials. These are not nine independent experiments.

## 3. A failure that looks like precision

In [a follow-up test](../../certificates/prime-birth/scale_probe_calibration.py) all 30 comparison cutoffs are multiplied by $1+\epsilon$ while the base column remains unchanged. There is no added measurement noise. The 24 systems and 512 sample points are the original ones. The precision sweep was selected after the first experiment.

| Relative offset $\epsilon$ | Labels correct | Complete lists | Mean first correlation for removed primes | Mean second correlation for roots |
|---:|---:|---:|---:|---:|
| $2^{-60}$ | 360 | 24 | −0.4820 | 0.5221 |
| $2^{-56}$ | 360 | 24 | −0.4800 | 0.5204 |
| $2^{-52}$ | 360 | 24 | −0.4702 | 0.5102 |
| $2^{-48}$ | 360 | 24 | −0.4103 | 0.4534 |
| $2^{-44}$ | 346 | 12 | −0.2721 | 0.3327 |
| $2^{-40}$ | 204 | 0 | −0.1225 | 0.1770 |
| $2^{-32}$ | 192 | 0 | −0.0042 | 0.0052 |
| $2^{-24}$ | 192 | 0 | −0.0035 | −0.0013 |
| $2^{-16}$ | 192 | 0 | 0.0045 | −0.0031 |

Even $2^{-40}$, about one part in a trillion, moves a cutoff of $2^{52}$ by 4,096 before applying the probe magnification. This is large relative to many of the periods in the count. The [calibration theorem](the-tensor-in-the-counting-errors.md#6-calibration-and-loss-of-agreement) gives a limiting expression for this loss in the infinite family. The precise finite breakpoints in this table are specific to the experiment.

## 4. Two ways to use stable calibration

### A. Compare within the affected group

After seeing the failure in §3, we committed an [internal comparison rule](../../certificates/prime-birth/scale_probe_internal_reference.py) in [17d2356](https://github.com/arterialist/proofs/commit/17d23568b126f97ea78f35b66e9dcfb6f9e8ad1f) before running that rule. It ignores the base column. The ratio of the two comparison cutoffs for prime $p$ is $\sqrt p$ even if the group is miscalibrated. Detect a root if the correlation between these columns exceeds half its predicted value $v_p=(p+1)/(2p)$. If no roots are detected, abstain on the list and count every label wrong.

For the other primes $p$, the correlation with a detected root column $\sqrt q$ should be $K(p/\sqrt q)=K(p)v_q$ by the product formula. Estimate $K(p)$ by least squares against all such columns and choose the closer of $1/p$ and $-(p-1)/(2p)$. No extra readings are used.

| Trials | Offset of the 30 comparison columns | Correct labels | Complete lists | Abstained lists |
|---|---|---:|---:|---:|
| Original 24 | Common $2^{-40}$ | 360 | 24 | 0 |
| Original 24 | Common $2^{-16}$ | 360 | 24 | 0 |
| Fresh 24 | Common $2^{-40}$ | 360 | 24 | 0 |
| Fresh 24 | Common $2^{-16}$ | 360 | 24 | 0 |
| Fresh 24 | Common $2^{-16}$ plus separate fixed offsets | 28 | 0 | 21 |
| Fresh 24 | Common $2^{-16}$ plus offsets changing at every reading | 0 | 0 | 24 |

The separate offsets are uniform on a grid in $[-2^{-40},2^{-40}]$. The [same code](../../certificates/prime-birth/scale_probe_internal_reference.py) runs both original and fresh systems. It assumes a root can be found as a reference. The zero in the last row is the penalty for abstention, not 360 confident wrong classifications.

### B. Measure each channel once at the same command

We then fixed [a second follow-up](../../certificates/prime-birth/scale_probe_pilot.py) in [7e6d5c8](https://github.com/arterialist/proofs/commit/7e6d5c8d7a6b710771f0dc2fcc4d8db471036853) before running it on another 24 fresh systems. Each of the 31 channels has a separate unknown gain in $[0.75,1.25]$. Take one count per channel at command $2^{52}$. Multiply each subsequent command by the base pilot count divided by that channel's pilot count. Then apply the original rule. The [derivation](the-tensor-in-the-counting-errors.md#6-calibration-and-loss-of-agreement) explains why that can work. There are 15,872 ordinary readings plus 31 pilot readings per system in the corrected cases. No extra noise is added to the counts.

| Correction | Correct labels | Complete lists |
|---|---:|---:|
| None | 192 | 0 |
| Exact pilot ratio | 360 | 24 |
| Pilot ratio rounded to multiples of $2^{-56}$ | 360 | 24 |
| Pilot ratio rounded to multiples of $2^{-48}$ | 360 | 24 |
| Pilot ratio rounded to multiples of $2^{-40}$ | 270 | 0 |
| Exact pilot ratio, new gain errors at every subsequent reading | 192 | 0 |

In the last row independent offsets on a uniform grid in $[-2^{-40},2^{-40}]$ are added to the original gains for each subsequent reading. In all rows the nominal prime and square-root scales themselves are evaluated exactly. This makes the precision requirement particularly clear.

## 5. What this establishes

A comparison based on ratios can survive the wrong absolute units. Even a large, stable, separate gain can be measured and corrected in this experiment. Small unpredictable changes can destroy the answer. There is a genuine reason for using two different features of one record. The overall straight line supplies the calibration in the pilot test. Its small departures supply the classification.

The result is for simulated access to a particular family of counts, with extremely precise command locations. The zero data were **not** input to the classifier. Mathematical equality of those data is why it was worth looking for a different measurement. We have not shown that a physical device achieves these settings, that a large set of unknown candidate scales can be discovered this way or that this is optimal. The [molecular test](recovering-vibrations-from-energy-levels.md) studies a different question on published data.

## 6. Reproduce

Run the four programs in order with Python 3.10 or newer. They use the standard library. The first prints the reference and fitted correlations for trial 1 and all nine confusion matrices.

~~~sh
python3 certificates/prime-birth/scale_probe_experiment.py
python3 certificates/prime-birth/scale_probe_calibration.py
python3 certificates/prime-birth/scale_probe_internal_reference.py
python3 certificates/prime-birth/scale_probe_pilot.py
~~~

No hidden data files are needed. The scripts use pseudorandom draws from fixed seeds. The calibration checks repeat large integer calculations and can take a few minutes.
