# Predicting the recovery edge from wide windows

**17 December 2026 · Test plan for GRB 160625B, trigger 160625945.** We have checked the public archive listing and the [trigger description](https://gcn.nasa.gov/circulars/19581). We have not yet downloaded the individual event files for this trigger. We set the test here before doing so. The earlier [three GRB 211211A records](what-division-can-recover-about-time.md) were used to choose both the question and the alternative prediction.

## 1. Data and targets

Use all 14 detectors in the [version 00 TTE listing for the first trigger](https://heasarc.gsfc.nasa.gov/FTP/fermi/data/gbm/bursts/2016/bn160625945/current/). The twelve NaI detectors n0 to nb form the primary sample. Report the two BGO detectors b0 and b1 separately as a transfer test. Never count cross-detector pairs. Use the entire EVENTS record of each file, including background. Hash the files and use the same whole two-microsecond ticks as before. Report missing files and exceptions.

Fix the marked category to PHA 127, the last energy channel. Count all events $j$ recorded ticks before or after a marked event in the same file, for $1\le j\le16$. The other event can have any category, including 127. This counts pairs and excludes equal-tick pairs. Call the histograms $P^-$ and $P^+$, respectively.

## 2. Test the observation method

For nonnegative gap $g$, take two windows of equal length $n$ ticks, starting at $t$ and $t+n+g$. Sum the product of the marked count in the first and the total in the second over **every integer start** $t$, zero-padding the finite record. Denote this $C_n^+(g)$. Interchange the counts for $C_n^-(g)$. We intend to test the exact formula, separately in each direction, for $g=j-1$,
$$
 P_j=2C_{65}(g)-2C_{64}(g+1)-C_{129}(g)+C_{128}(g+2).
$$
The decoder receives only window-product sums. Check all 448 answers against direct pair counts. A mismatch is a failure of implementation or of the proposed identity and should be investigated and reported. We can also stress-test modular versions. The wide windows still require a fine clock for their edges.

## 3. Test a prediction of the recorded onset

A simple trial model for the true pair intensity is constant beyond a threshold $\tau$ ticks and zero below it. With an independent uniform phase inside a tick, rounding to the clock gives an expected relative height
$$
 K_j(\tau)=\int_{\tau}^\infty (1-|j-x|)_+\,dx .
$$
This is deliberately a simplified description. In the before direction it treats the preceding detection as an ordinary pulse, ignoring the possibility of an earlier overflow. It also ignores energy dependence, rate changes, pile-up and processing effects. The [published detector dead times](https://iopscience.iop.org/article/10.1088/0004-637X/702/1/791) are 2.6 and 10.4 microseconds. Their use in this step model is our baseline. They are not published predictions of these four pair ratios.

For each group of files add the counts within each direction and divide by its own mean count at lags 9 through 16. Compare four numbers in the order before at ticks 1 and 2, then after at ticks 5 and 6. An absent denominator makes the comparison inconclusive.

| Prediction | Thresholds, ticks | Before 1 | Before 2 | After 5 | After 6 |
| --- | --- | ---: | ---: | ---: | ---: |
| Documented durations inserted into this model | 1.3 and 5.2 | .245 | .955 | .320 | .980 |
| Empirical half-tick model | 1.5 and 5.5 | .125 | .875 | .125 | .875 |

The second model is motivated by the rounded first occupied bins in GRB 211211A. It uses an extra delay of exactly four recorded ticks between the two shapes. **Primary prediction** — the sum of the four squared errors is strictly lower for the half-tick model on pooled NaI data. Compare the same errors for each file and the pooled BGO data as secondary checks. Report all counts even if they disagree. Also report the number of after-pairs at ticks 1 through 4. Do not adjust the thresholds or denominators to score this prediction.

The result concerns a description of **recorded pair counts**. Either model can fail. The comparison cannot on its own change an instrument calibration, establish a causal electronics model or characterize the gamma-ray source. We will report descriptive errors without a sampling significance claim.
