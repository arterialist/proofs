# Hearing delay through repeating measurements

**17 December 2026 · A test on published room responses.** [Six short periods](periods-that-can-withstand-a-bad-reading.md) can determine a much longer delay, even when one reading is completely wrong. That is exact in a model. In a room, reflections and device responses can make several of the readings wrong at once. There is a further surprise. The delay calculated from the positions of a loudspeaker and microphones can disagree with what several methods read from the sound itself.

**The practical finding.** For a different loudspeaker type held back until the procedure was fixed, a strict agreement check gave an answer on **99 of 240** microphone pairs. All 99 answers agreed with the full broadband delay estimator within two samples. Of those, 98 agreed with a simple timing check on the waveforms, and only **63** agreed that closely with the reported geometry. Other ways of picking 99 high-confidence answers also matched the broadband estimator 99 times. There is some promise for deciding when a more expensive computation might be skipped. This experiment supplies no evidence of superior physical ranging.

## 1. What was measured

We used the estimated impulse responses of [Aalborg University's Single- and Multichannel Audio Recordings Database](https://www.es.aau.dk/research/audio-analysis-lab/smard/download). Credit J. K. Nielsen, J. R. Jensen, S. H. Jensen and M. G. Christensen, [*The Single- and Multichannel Audio Recordings Database (SMARD)*, IWAENC 2014](https://www.aaudxp-cms.aau.dk/media/3yhdemt5/smardpaperiwaenc2014.pdf). The archives contain estimates from an exponential sine sweep at 48,000 samples per second. The measurements share one room. Three types of loudspeaker were used in different arrangements.

The input to each test is a pair of measured responses to the same speaker. Sound generally arrives at one microphone later than at the other. Our first reference is the difference of the distances from the published coordinates, divided by an approximate speed of sound from the reported temperature. We use the dry-air approximation $331.3\sqrt{1+T/273.15}$ metres per second with $T$ in Celsius, see [Pirinen on acoustic localization](https://trepo.tuni.fi/bitstream/handle/10024/114119/pirinen.pdf?isAllowed=y&sequence=1#page=57). A two-sample delay is about 42 microseconds, equivalent to about 14 mm of path difference near room temperature. Position uncertainty, source directionality, acoustic centers, humidity and multiple arrivals matter at this precision.

For each of 48 configurations take all 15 pairs of channels 1, 6, 9, 14, 17 and 22. All 720 inputs were available. Use the first 32 configurations, with speaker types 0 and 1, for the initial results, then the remaining 16, with type 2, for transfer. Pairs share microphones and placements. They cannot be treated as independent trials or as a sample of different rooms.

### Making six readings

Consider one repeating delay scale of $P$ samples. Use the frequencies $48000j/P$ Hz within 300–12,000 Hz. At each one take the complex response at the second microphone times the conjugate at the first. Normalize this product to magnitude one, keeping zero as zero, to give $Z_j$. Use the score
$$
 C_P(d)=\frac1{\#J_P}\sum_{j\in J_P}\Re(Z_j e^{2\pi i jd/P}).
$$
For identical waveforms separated only by a delay $d_0$, all nonzero terms are maximized at $d_0$ modulo $P$. The same values of the responses can be obtained by folding each time series into $P$ bins and taking the discrete Fourier transform, since adding $P$ to a sample index leaves every phase factor unchanged. For the broader method see [the review of phase-weighted time-delay estimation](https://pmc.ncbi.nlm.nih.gov/articles/PMC11557718/).

Use $P$ equal to eight samples times 5, 7, 8, 9, 11 and 13. This requires **96 distinct frequencies** across six grids. Retain just the delay of the highest peak of each score on a grid of eighths of a sample in one period. The six reported locations can be encoded separately in $9+9+9+10+10+10=57$ bits using fixed-length binary indices. This is just a representation count. It excludes calibration, the observations needed to compute peaks and any communication overhead.

Allow one arbitrary peak and error at most 1.875 samples in the other five. This is less than a quarter of an eight-sample tick. Use [the exact interval algorithm](periods-that-can-withstand-a-bad-reading.md#6-decoding-a-reading-and-checking-the-boundary) to decide whether the readings fit any delay in $[-1152,1152]$ samples. If so return the midpoint of the extreme feasible values, otherwise abstain. This search is common to all methods and does not use positions. The geometric reference is used only for scoring.

## 2. Main comparison

The [first design](../../certificates/prime-birth/phase-delay-design.md) was fixed at [2835898](https://github.com/arterialist/proofs/commit/28358987ba00962b8436e9433209b0f49f3611bc) before computing the signal results. The other procedures keep the six full periodic scores, keep only each fundamental, use 96 pseudo-random frequencies from the same band, or use the entire band. For full curves take the peak of their sum, also trying the sum of the five highest scores **at each proposed delay**. Random and full-band use equal weights on normalized cross spectra, the latter a broadband phase transform correlation (GCC-PHAT). Use the same delay grid. A fixed random grid of 96 frequencies is just one comparison, without tuning.

| Method | Answers out of 480 | Within two of geometry | Miss by more than eight | Answers out of 240 | Within two of geometry | Miss by more than eight |
|---|---:|---:|---:|---:|---:|---:|
| Six peaks, allow one bad | 202 | 91 | 58 | 145 | 92 | 26 |
| Six full curves | 480 | 160 | 243 | 240 | 126 | 81 |
| Best five curves at each delay | 480 | 157 | 245 | 240 | 128 | 80 |
| Six fundamentals alone | 24 | 13 | 6 | 9 | 6 | 2 |
| Random 96 frequencies | 480 | 156 | 251 | 240 | 127 | 77 |
| Full band | 480 | 202 | 178 | 240 | 150 | 48 |

Abstentions count as unsuccessful for the all-pairs score and contribute to neither error column. On transfer, only 83 of 240 geometric references fit at least five peaks within tolerance, and 58 fit all six. The corresponding initial numbers were 81 and 52 out of 480. Each time the premise held the five-of-six decision was within 1.875 samples, as required by the proof. A feasible decision can still be a poor estimate when the premise fails. The six peaks answered on 145 transfer pairs and had 26 large misses. The fundamentals alone rarely sufficed.

**A fault added deliberately.** Shift each one of the six periodic curves and its peak by a half-period in turn. This tests one wrong reported period. A faulty microphone could spoil all the curves together. The comparison remains against the geometric reference. A pass on all six shifts means an answer within two samples each time.

| Method | Initial answers / 2,880 | Within two | Pass all shifts / 480 | Transfer answers / 1,440 | Within two | Pass all shifts / 240 |
|---|---:|---:|---:|---:|---:|---:|
| Peaks | 831 | 381 | 55 | 649 | 410 | 62 |
| Full curves | 2,880 | 815 | 93 | 1,440 | 729 | 104 |
| Best five | 2,880 | 855 | 114 | 1,440 | 742 | 109 |

Keeping more than the maximum of each curve helps in these tests. Even the full-band method can be misleading about the first arrival. Reflections may dominate a waveform and produce a different best alignment.

## 3. Can we at least predict the full-band decision?

The initial comparison prompted a second question. In configuration 1120, channels 1 and 9, the positions predict a difference of +41.7 samples. The full-band peak is −17.1. The first samples reaching 20% of each response's maximum absolute amplitude differ by −17. This discrepancy cannot be resolved by small rounding errors. We have not established the cause. In particular a discrepancy with the coordinates does not by itself show a mistake in the published database.

We kept the geometry scores and added two **different** comparisons, against that 20% onset rule and against the full-band decision. Both use the waveforms under test. They are useful for understanding signal processing and neither is a separate measurement of the physical distance. We also tried requiring all six peaks to agree to the original tolerance. The [follow-up comparison](../../certificates/prime-birth/phase-delay-transfer-design.md) was recorded at [7975896](https://github.com/arterialist/proofs/commit/797589682b80822e37cee91035e476ff7a2c18f9) after seeing both the initial full-band discrepancies and the initial scores of the stricter rule, before scoring the remaining 240 pairs. These are local design records.

| Which peaks have to agree | Answers | Within two of geometry | Within two of onset | Within two of full band | More than eight from full band |
|---|---:|---:|---:|---:|---:|
| Initial, all six | 121 / 480 | 57 | 120 | 121 | 0 |
| Initial, five | 202 / 480 | 91 | 190 | 196 | 5 |
| Transfer, all six | 99 / 240 | 63 | 98 | 99 | 0 |
| Transfer, five | 145 / 240 | 92 | 132 | 140 | 3 |

The full-band decision itself was within two samples of the onset difference on 415 of 480 initial and 201 of 240 transfer pairs. If we stopped on the 99 strict transfer answers and used full-band processing for the other 141, 74 delay values would change by a nonzero amount. None would change by more than two samples. Relative to the full-band procedure, one additional answer would be within two of geometry, one additional answer within two of onset, and none would be lost by either measure. In the initial set the corresponding gains and losses were 2 and 1 for geometry, 0 and 0 for onset. The number of stops varies from 1 to 15 per transfer configuration and from 0 to 15 per initial configuration.

### Other ways to select easy cases

For each of the comparison curves take the difference between its maximum and the best score more than eight samples from there. Rank pairs by this gap. The last rule below ranks by the mean of the six individual gaps with circular exclusion, then uses the pooled delay. Take just as many pairs as the peak decision answered, with no use of the references for selection. These can be different pairs, and sorting a batch requires more information than one online decision.

| Selection on transfer | Within two of geometry, onset, full band at 99 answers | Same at 145 answers |
|---|---:|---:|
| Peak agreement | 63, 98, 99 | 92, 132, 140 |
| Gap of pooled score | 65, 96, 99 | 96, 132, 143 |
| Gap of best-five score | 65, 96, 99 | 96, 130, 141 |
| Gap on 96 random frequencies | 64, 94, 99 | 97, 135, 144 |
| Mean gap of individual scores | 62, 96, 99 | 91, 127, 138 |

All four alternative selectors also matched the broadband estimate within two on all 121 selected initial pairs. After the synthetic half-cycle shifts, the six-peak rule allowing one error agreed with the **original** full-band estimate within two on 812 of 831 answers in the first set and 638 of 649 on transfer. It declined 2,049 and 791 decisions respectively, and 18 and 9 answers were more than eight away. See the [complete counts](../../certificates/prime-birth/room-delay-results.txt).

### What could be useful

A device receiving only one peak location from each of several calibrated channels could use the agreement check as a reason to ask for more data. This is particularly relevant if the six summaries come from different locations. A device with the entire waveform in memory may find the full-band computation easier. In fact here we used complete measured impulse responses to emulate the channels. A spectral grid with 96 distinct frequencies does not imply 96 independent experiments or a particular savings in money, time or power. The best of the gap alternatives was competitive and sometimes better. A hardware test and independent timing and position references in other rooms would be needed to establish a deployment advantage.

The direct connection to arithmetic is the periodicity and the choice of clocks. RH is used in a separate argument about the **frequency of exceptional period ceilings**. Neither extracting the peaks nor decoding the six remainders requires RH.

## 4. Reproduction

Use Python 3.10 or later with NumPy and SciPy and a system curl. The run here used NumPy 2.4.6 and SciPy 1.17.1. From the repository root the following commands check the DFT evaluation against a direct oversampled inverse transform on a small case, check pure delays including both boundaries, fetch the [48 response archives](https://www.es.aau.dk/research/audio-analysis-lab/smard/download) into a temporary directory, verify [SHA-256 hashes](../../certificates/prime-birth/smard-ir-sha256.txt), and reproduce the comparisons. The microphone response files are read directly from each ZIP. No recordings are included. The official download page listed the same estimated-response link twice for one row at retrieval. For 1003 we used the standard file name 1003_estimated_ir.zip on the same university server and verified the configuration number in the setup file, as for every archive.

~~~sh
cache=$(mktemp -d)
cd certificates/prime-birth
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
{
  python3 room_delay.py "$cache" --speakers 01 --fetch --csv "$cache/first.csv"
  python3 room_delay.py "$cache" --speakers 2 --fetch --csv "$cache/transfer.csv"
  python3 room_transfer.py "$cache/first.csv" "$cache/transfer.csv"
} > "$cache/results.txt"
diff -u room-delay-results.txt "$cache/results.txt"
~~~

In [the signal program](../../certificates/prime-birth/room_delay.py), the chirp transform evaluates only the desired lags of the zero-padded inverse DFT for the full-band baseline. An eighth-sample grid is interpolation, not an eightfold increase in the available bandwidth. The [comparison script](../../certificates/prime-birth/room_transfer.py) needs both CSVs. The log starts each configuration with the six within-two counts in table order from §2, then reports the subgroup and fault results. Values in the evaluation are floating point except for the interval decisions after fixing the grid indices.
