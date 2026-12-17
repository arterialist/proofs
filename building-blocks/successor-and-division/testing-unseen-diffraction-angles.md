# Testing unseen diffraction angles

**17 December 2026 · Existing specimens, new split of their scans.** Given only the low-angle part of a new specimen's scan, the directional model predicted hidden peaks better than a uniform change of scale in **238 of 392** cases. The size of the typical improvement depends on the question asked. A score rewarding closeness improved by 0.0105 on a scale from zero to one. At a fixed tolerance of 0.05° the median paired improvement was **zero**.

## What was and was not hidden

The specimens are the same ones used in the [whole-scan comparison](symmetry-in-the-mineral-scans.md). Those earlier observations informed this [angle split and scoring plan](predicting-the-missing-part-of-a-scan.md). The new prediction code received the first specimen's full scan and reported cell. For the second specimen it received only the scan through 44° in $2\theta$, the crystal system and identifying metadata. It had no target cell parameters or full-scan predictions. It estimated the locations of peaks appearing in the reference between 48° and 73°. The comparison used detected target peaks between 45° and 77°.

The plan was saved in `323038b0`. The [digest](../../certificates/prime-birth/missing_peak_forecasts.sha256) of all 475 forecasts was committed in `6ea8c23d` before the [scoring run](../../certificates/prime-birth/missing_peak_scores.csv). This makes the split reproducible. It gives no independent replication in a new collection.

We used the first-order shift in degrees

$$
\Delta(2\theta)=c\cos\theta+
\frac{180}{\pi}\tan\theta\ n^TDn
$$

for a unit reciprocal direction $n$, relative reciprocal metric change $D$ and a fitted displacement $c$. The second term follows by differentiating Bragg's law with $d^{-2}$ changing in relative terms by $n^T Dn$. Uniform scaling constrains $D$ to be a multiple of the identity. Both fits start from the observed reference position. Both allow displacement. The directional fit uses the changes permitted by the crystal system.

## Results

For each possible assignment of a reference peak, $r$ is the absolute distance in degrees to the closest detected target peak. Average $\exp[-(r/0.04)^2/2]$ with the [fixed weights](predicting-the-missing-part-of-a-scan.md#score). Larger is better. The three score columns are medians. The gain column is the median of the *paired differences* between the directional and uniform scores.

| System | Cases | Copy | Uniform | Directional | Paired gain | Wins vs uniform | Ties |
|---|---:|---:|---:|---:|---:|---:|---:|
| Monoclinic | 149 | 0.307 | 0.458 | 0.559 | 0.0092 | 84 | 11 |
| Orthorhombic | 101 | 0.468 | 0.594 | 0.634 | 0.0051 | 58 | 2 |
| Tetragonal | 48 | 0.537 | 0.654 | 0.753 | 0.0096 | 29 | 0 |
| Hexagonal | 94 | 0.366 | 0.582 | 0.701 | 0.0181 | 67 | 3 |
| **Combined** | **392** | **0.393** | **0.546** | **0.632** | **0.0105** | **238** | **16** |
| Cubic control | 83 | 0.387 | 0.744 | 0.744 | 0.0000 | 0 | 83 |

The directional fit beat copying on 297 of 392 targets with a median paired gain of 0.0969. All three planned comparisons passed. Against the stronger uniform baseline there were also 138 losses. The mean gain was 0.0542, with 100 improvements exceeding 0.1 and 11 losses exceeding 0.1. Large gains on a subset pull the mean well above the median.

The comparison counts 376 ordinary fits, 12 cases without usable reference assignments and 4 without sufficient target peaks. The latter two classes receive zero for all methods. A detector needs at least eight peaks to be considered usable. Cubic controls comprise 74 ordinary fits, 5 fallbacks to copying, 1 reference failure and 3 target peak failures. All 83 controls agreed between the fitted models. In these comparisons an absolute difference up to $10^{-10}$ is a tie.

### By mineral group

We took medians per method within each system/name group before comparing. Each group now contributes equally.

| System | Groups | Paired gain vs copy | Paired gain vs uniform | Wins vs uniform |
|---|---:|---:|---:|---:|
| Monoclinic | 83 | 0.0284 | 0.0000 | 41 |
| Orthorhombic | 56 | 0.0566 | 0.0044 | 34 |
| Tetragonal | 24 | 0.0918 | 0.0155 | 16 |
| Hexagonal | 42 | 0.1322 | 0.0090 | 31 |
| **Combined** | **205** | **0.0573** | **0.0050** | **122** |

### What changes with a hard tolerance?

Score a hit when $r\le0.05^\circ$ with the same weights. Median hit fractions were 0.4135, 0.6072 and 0.7069. The median paired gain over copying was 0.0734. Against uniform scaling, the directional fit won in 171 cases, tied in 133 and lost in 88. The median paired gain was zero for **each** noncubic crystal system as well as for the pooled specimens. Within the 205 groups it won in 88, tied in 63 and lost in 54. The paired median was also zero.

Forsterite R040052 illustrates why the two scores differ. The closeness score improved from 0.7392 to 0.8807 against uniform scaling. The hit fraction went from 0.9229 to 0.9211. Several predictions moved closer without changing whether they were within tolerance.

## Scope

Each forecast can match any nearby detected peak. Dense scans give more opportunities for accidental matches. Different forecasts can match the same peak. The test does not penalize new peaks in the target that have no reference counterpart, and it does not predict intensities. It cannot establish that a shorter scan will preserve a laboratory decision. An experiment on independent acquisitions with a specified decision, known noise and an appropriate refinement baseline would be needed for that claim.

## Reproduce

From `certificates/prime-birth` continue with the [prepared scans](symmetry-in-the-mineral-scans.md#reproduce). The low- and high-angle records are placed in separate directories. Only the low-angle directory is used to write the forecasts.

```sh
python3 predict_missing_peaks.py cut "$work/half" --from-masked "$work/groups"
python3 predict_missing_peaks.py predict "$work/half" > "$work/hash"
diff -u missing_peak_forecasts.sha256 "$work/hash"
python3 predict_missing_peaks.py score "$work/half" > "$work/peaks.csv"
diff -u missing_peak_scores.csv "$work/peaks.csv"
```

The [program](../../certificates/prime-birth/predict_missing_peaks.py) rounds the forecast rows to eight decimals before writing the digest. The original environment reproduced both files byte for byte when starting again from the downloaded archive. A small change to an optimizer or numerical library can change the hash.
