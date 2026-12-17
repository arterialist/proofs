# Symmetry in 392 mineral comparisons

**17 December 2026 · Comparison on recorded powder scans.** A one-dimensional X-ray scan contains information about which directions in a crystal changed most. We tested whether using that information helps estimate a second specimen's cell given one known specimen of the same mineral. The directional estimate beat a uniform change of scale on **281 of 392** targets. A useful estimate of the size of the effect is a **25% median paired error reduction**. In a second comparison, enforcing symmetry during the fit gave little clear advantage over fitting all six entries and applying symmetry afterward.

## What the number means

The unit cell is a small box, possibly tilted, that repeats through a crystal. It has three lengths and three angles. We already know the reference box, the mineral name and the crystal system for both specimens. The input also includes both scans. The target specimen's six reported numbers were withheld during fitting. Each target was a different specimen, so changes can have several physical and chemical causes.

For example, the recorded reference Forsterite R040018 had side lengths 4.7617, 10.2255 and 5.9927 ångströms. The estimate for R040052 was **4.7551, 10.1966 and 5.9808**. The recorded values were **4.7558, 10.1965 and 5.9817**. All angles are right angles in this crystal system. An equal percentage shrinkage in each direction would miss part of the change. This favorable example is one of the 392.

For the main score we compare reciprocal metrics, which put changes of length and angle in common units. If $B$ is the reference direct basis and $G$ the Gram matrix of the predicted or reported cell, use $D=B G^{-1} B^T-I$. The error is the Frobenius norm of the difference in $D$. For each target divide the directional error by the uniform error and take the median over targets. The result is 0.75038. It describes a relative change in **error**, not 25% better physical resolution or 25% shorter acquisition time.

## Main results

The [plan](when-symmetry-reduces-the-measurement.md) selected all eligible targets by the same first-ID rule within each crystal system and mineral name. Calcite was excluded in advance because of prior examination. The [475 predictions](../../certificates/prime-birth/mineral_group_predictions.csv) were committed in `5d71c941` before the [scores](../../certificates/prime-birth/mineral_group_scores.csv) in `323038b0`. Of these, 83 are cubic controls. This work extends the [smaller six-entry experiment](what-the-mineral-scans-revealed.md) in the same [RRUFF archive](https://figshare.com/articles/dataset/RRUFF_Database/31817977/1). We had examined the earlier results before designing this test.

The table reports median metric errors **multiplied by 1,000**. Each win column is a count, with a tolerance of $10^{-12}$ for numerical equality. Each directional estimate uses only changes allowed by the reported crystal system. The matched uniform fit uses the same line assignments, displacement term, weighting and nuisance model.

| System | Targets | Shape and size parameters | Copy | Uniform | Directional | Wins over copy | Wins over uniform |
|---|---:|---:|---:|---:|---:|---:|---:|
| Monoclinic | 149 | 4 | 5.558 | 4.298 | 2.211 | 108 | 99 |
| Orthorhombic | 101 | 3 | 2.578 | 1.714 | 1.094 | 84 | 75 |
| Tetragonal | 48 | 2 | 2.637 | 1.633 | 0.683 | 40 | 38 |
| Hexagonal | 94 | 2 | 4.974 | 2.609 | 1.138 | 73 | 69 |
| **Combined** | **392** | | **3.842** | **2.765** | **1.274** | **305** | **281** |
| Control, cubic | 83 | 1 | 1.957 | 0.545 | 0.545 | 57 | 0 |

Both median comparisons and both planned majority tests passed. Against copying the combined counts are 305 wins, 76 losses and 11 ties. Against uniform scaling they are 281 wins, 99 losses and 12 ties. For the cubic control the two models describe the same change, and the computed fits agreed on all 83 pairs. This checks internal consistency. It supplies no extra evidence for the directional model.

Each of the 392 noncubic targets had a parseable cell. The reduced fit fell back to the reference on 11 cases, the earlier full fit on 14. Controls added 3 and 17 fallbacks respectively. All are scored. A finite optimizer output can still be a poor or locally trapped estimate. We used no post-score corrections.

## How much does the choice of baseline matter?

| Alternative | Median error × 1,000 | Directional wins | Losses | Ties |
|---|---:|---:|---:|---:|
| Earlier direct uniform fit | 2.840 | 280 | 100 | 12 |
| Earlier six-entry fit | 1.380 | 223 | 157 | 12 |
| Earlier six-entry fit, then project | 1.302 | 192 | 188 | 12 |

The paired median error ratio against the last method is 1.000. The strongest evidence is for allowing directional changes at all. There is **no clear win over fitting a full tensor and then projecting it**.

Remove the common part $I\operatorname{tr}(D)/3$ to isolate changes of shape. Median shape error, in the same scaled units, went from 2.209 for copying to 0.641 for the directional fit. It improved on 295 targets. The counts by system are 101, 81, 42 and 71 in table order.

Projection has a simple explanation. Average a symmetric matrix over the known rotations, replacing it by its orthogonal projection $P D$ onto the allowed subspace. For reported change $T$ in that subspace, the exact saving in squared error is $\|D-PD\|_F^2$. For a general $T$ add $-2\langle T-PT,D-PD\rangle_F$ to that saving. The scoring code checks both versions through the general identity. Olivenite R050532 was the only exception above $10^{-7}$ outside the assumed subspace, with norm 0.003095. The recorded non-right angle changes axis. Both algorithms had fallen back on that pair. No projection loss above $10^{-10}$ appeared in this archive.

## Repeated minerals and failures

Targets sharing a reference are related. Giving equal weight to each of 205 system/name groups, covering 204 names, the medians of within-group median errors were 3.359, 2.592 and 1.455 in scaled units. The directional estimate beat copying on 156 groups, uniform scaling on 140 and late projection on 109. Its median ratio against uniform scaling was 0.813. The middle 95% of 40,000 resampled differences of group medians favored the directional fit by 1.27 to 3.22 against copying, and 0.66 to 1.71 against uniform scaling in scaled units. These are descriptive resampling diagnostics for this collection.

The tails tell a less favorable story. In **unscaled** units the arithmetic mean errors for copy, uniform and directional were 0.12429, 0.12321 and 0.12175. The counts under 0.001 were 52, 77 and 160. All three had 26 errors over 0.05. For Szaibelyite R070498 the reference lengths were 3.1746, 10.5971, 12.6798 and the reported target lengths were 12.5828, 10.4107, 3.1367. The first and third axes appear interchanged. The directional error under the agreed convention was **15.513**. The model has no way to predict an arbitrary relabeling of equivalent axes. We left this error intact.

A real application could provide starting parameters to a crystallographer comparing related specimens. The procedure assumes the same phase and basis convention, calibrated comparable copper scans and fairly small changes. It has no certified uncertainty estimate. We have not demonstrated an advantage over standard [whole-pattern refinement](https://doi.org/10.1107/S0021889881009618), or over an analyst identifying the right axes. The recorded cells and our estimates can both depend on the same X-ray scans. The [next test](testing-unseen-diffraction-angles.md) instead checks whether a hidden portion of each measurement can be predicted.

## Reproduce

Use the [download and environment instructions](what-the-mineral-scans-revealed.md#reproduce) and the same fresh directory. Run from `certificates/prime-birth`.

```sh
python3 mineral_groups.py "$archive" --prepare "$work/groups"
python3 fit_mineral_groups.py "$work/groups" > "$work/predictions.csv"
diff -u mineral_group_predictions.csv "$work/predictions.csv"
python3 mineral_groups.py "$archive" --score "$work/predictions.csv" > "$work/groups.csv"
diff -u mineral_group_scores.csv "$work/groups.csv"
python3 audit_mineral_groups.py "$work/groups.csv"
```

A separate run starting from the archive reproduced both CSVs exactly. To compare your own pair of scans see [the small analysis program](comparing-two-powder-scans.md).
