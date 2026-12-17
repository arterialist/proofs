# What the triclinic mineral scans revealed

**17 December 2026 · Held-out comparison on an existing dataset.** We supplied one mineral specimen's known lattice dimensions, its X-ray powder scan and another specimen's scan. We tried to infer the second specimen's lattice dimensions. The minerals here have the least restrictive crystal symmetry, so the cell can change along all six independent directions.

The six-entry fit beat copying in 18 of 31 cases, lost in 12 and tied once when it could not fit the data. It also beat a uniform change of scale in 18 of 31. The result passes the [planned median and strict-majority tests](measuring-shape-from-mineral-scans.md). The sample is small and the result is sensitive to how one measures improvement.

## How big was the gain?

All errors refer to the dimensionless reciprocal metric, with all nine entries included in Frobenius norm. A shear enters twice. The error of a single length or angle is a different quantity.

| Unit of comparison | Copy | Uniform change | All six entries | Wins over copy | Wins over uniform |
|---|---:|---:|---:|---:|---:|
| 31 distinct targets | 0.004458 | 0.005084 | 0.002768 | 18 | 18 |
| 22 mineral names | 0.005839 | 0.005148 | 0.003257 | 14 | 12 |

Each of the three error columns is a median. For the second row take medians within mineral first. The ratio of the two overall medians, six entries divided by copy, is 0.621. Computing each target's own ratio and taking the median gives 0.904, a **9.6% paired reduction**. The corresponding paired reduction for mineral medians is 11.8%. Different targets set each method's median.

For Montebrasite R050500, the error fell from 0.01268 to 0.00115. For Paravauxite R050314 it rose from 0.000589 to 0.001285. For Talc R050087 too few independent directions survived. All methods used the unchanged reference and incurred error 0.16429. None of these cases has been removed.

## What came from direction?

Decompose any symmetric change $D$ into the common part $(\operatorname{tr}D)I/3$ and a remaining traceless part. They are orthogonal. Squared error splits exactly into a common-scale error and a shape error. This makes it possible to check the part of the prediction that a uniform change can never capture.

* On 24 of 31 targets the predicted shape had positive inner product with the reported shape. On 17 it actually reduced the shape error. The median shape error went from 0.004008 to 0.001775.
* On 12 of 31 the total error beat even the best possible uniform change chosen with knowledge of the target cell. This is a diagnostic lower bound for scalar predictions, unavailable at prediction time.
* The mean of the within-name mean shape cosines was 0.391. Rotating all estimated shapes for each name together by an independently chosen determinant-one signed permutation produced no value that high in 100,000 draws. This asks whether alignment survives artificial relabeling. Instrument and axis conventions need not be rotation-invariant, so this is not a calibrated significance test.
* Omitting any one mineral left the difference in target medians in favor of six entries by 0.00141 to 0.00359. When resampling the 22 mineral summaries with replacement, the middle 95% of 50,000 differences of medians ranged from −0.000768 to 0.006615. Even its sign is uncertain under this resampling model.

These checks were developed **after** inspecting the scores. They are included to make the weak points visible. The [direction table](../../certificates/prime-birth/mineral_directions.csv) gives the individual comparisons.

## What the test establishes

The [RRUFF archive in JARVIS](https://atomgptlab.github.io/jarvis/databases/#rruff-databases) contains laboratory observations. We compared different specimens, which may vary in composition, quality and indexing convention. RRUFF's [reported cells can come from refinement of those same scans](https://www.rruff.net/about/equipment/). We measure agreement with a reported analysis. We have no independent physical measurement of strain. The test does not validate the special [single-site cubic design](how-six-powder-lines-determine-a-tensor.md) and does not benchmark against a crystallographer using a full refinement package.

The three development names supplied 15 pairs. Predictions for the other 22 names used no target cell parameters. The [31 predictions](../../certificates/prime-birth/mineral_predictions.csv) were frozen in commit `fe3ec654` before the [scores](../../certificates/prime-birth/mineral_scores.csv) were calculated. Every pair was parsed and counted. This chronology documents the workflow and uses no external preregistration service.

## Reproduce

Use Python 3.11.7, NumPy 2.4.6 and SciPy 1.17.1 for the original environment. Download [Figshare v1, file 62967574](https://figshare.com/articles/dataset/RRUFF_Database/31817977/1) into a fresh working directory. Raw observations stay outside Git. Run from `certificates/prime-birth`.

```sh
work=$(mktemp -d)
archive="$work/rruff_powder_xrd.json.zip"
curl -fL https://ndownloader.figshare.com/files/62967574 -o "$archive"
python3 mineral_scans.py "$archive" --prepare "$work/masked"
python3 mineral_metric.py "$work/masked/test" > "$work/triclinic.csv"
diff -u mineral_predictions.csv "$work/triclinic.csv"
python3 mineral_scans.py "$archive" --score "$work/triclinic.csv" > "$work/scores.csv"
diff -u mineral_scores.csv "$work/scores.csv"
python3 audit_mineral_metrics.py "$archive" "$work/triclinic.csv" > "$work/directions.csv"
diff -u mineral_directions.csv "$work/directions.csv"
```

The preparation program verifies the archive's SHA-256. Rebuilding the masked inputs separately reproduced all three tables byte for byte on this machine. Numerical libraries can affect the last digits. Continue with the same directory for the [larger symmetry comparison](symmetry-in-the-mineral-scans.md).
