# Measuring shape from mineral scans

**17 December 2026 · Data split and evaluation plan.** Broad simulated powder lines led us to try overdetermined fits. This test uses real observations on related but different minerals and specimens. It cannot validate the specific eight-site cell in [the simulation plan](a-powder-test-with-six-peaks.md).

## Question

Can a single one-dimensional X-ray powder scan of a second specimen, compared with a known specimen of the same mineral, improve our estimate of the second specimen's six lattice parameters? The reference specimen can supply its reported cell and its scan. The new specimen can supply only the scan, the shared mineral name and the fact that both entries are triclinic. This avoids assuming a higher symmetry that would force some of the six parameters to agree.

We use the [RRUFF powder scans distributed by JARVIS](https://atomgptlab.github.io/jarvis/databases/#rruff-databases), [Figshare version 1](https://doi.org/10.6084/m9.figshare.31817977.v1), file 62967574. [RRUFF describes the instrument and cell refinement](https://www.rruff.net/about/equipment/). No raw scans will be redistributed. File SHA-256 is `139e4ea9319fc7d7e31c08b5599a2afef7e6d9ea375f1076a4947b33bff9d59a`.

## Separation

Before this plan we saw the field names and scan ranges, the counts by crystal system, the names and IDs of repeated triclinic minerals, and a few cell labels at the start of the data, including several for albite. We have not inspected the intensities of any of the triclinic specimens. We saw part of a separate calcite example.

Select all records with the crystal system labeled triclinic and group by exact mineral name. Of 122 such records, 25 names are repeated. Use the lexicographically first RRUFF ID in each repeated group as reference and every other member as a separate target. Use **Albite, Anorthite and Axinite-(Fe)** for development. All remaining groups, including Axinite-(Mn), are held out by exact name. Chemically related minerals can therefore appear across the split. Assign any unusual scan lengths by the same rule. Do not remove a mismatch by referring to its target cell.

Write prediction inputs separately without the target parameters. Keep the held-out target parameters out of model fitting and output. Freeze the method and predictions before comparing them with held-out reported cell parameters. Include any pair where parsing fails in a separate accounting. A failed prediction uses the unchanged reference for scoring and counts as no improvement.

## Scoring

Let $B$ contain the reference direct lattice vectors as columns in a common Cartesian reference frame. From any reported or predicted cell use its direct Gram matrix $G$ to form the dimensionless reciprocal metric change $D=B G^{-1} B^T-I$. Compare predictions with reported metrics by Frobenius norm. This assumes consistent axis conventions across specimens and does not search for a favorable basis change after scoring. The direction of a laboratory strain is outside the question.

Compare a six-component estimate with copying the reference ($D=0$), and with a common relative change in all three dimensions inferred from the scans. Report all three median errors, individual wins and losses, and summaries by mineral so that repeated targets do not go unnoticed. Also report relative errors against copying wherever its error is nonzero. Success on the main question requires a lower median error than copying and a strict win on more than half the held-out targets. Report the comparison with a uniform change even if the full fit loses. Do not infer agreement with an independent ground truth. RRUFF's reported parameters can themselves come from the same powder scans. This is a test of recovery against a laboratory reference analysis.

The difficult part is assigning crowded lines to directions. A synthetic experiment with known assignments does not measure this difficulty.

## Prediction freeze

We inspected 15 development comparisons belonging to the three named development minerals. Axes can have different conventions between specimens, including a factor two on one axis for anorthite. We kept the score as defined. The development median errors were 0.004236 for copying, 0.004627 for a uniform change and 0.003345 for the six entries. The latter won against copying in 10 of 15 and against the uniform prediction in 11. These development results informed the choice to average three fits.

The [preparation and scoring program](../../certificates/prime-birth/mineral_scans.py) separates input from evaluation. The [predictor](../../certificates/prime-birth/mineral_metric.py) aligns strong reference peaks to possible reciprocal directions, with allowance for ambiguity, a copper doublet, and angle offsets. A scalar stretch and displacement are estimated without directional assignments. The tensor fit uses this estimate to initialize and regularize a shift model with six directional coefficients plus displacement. It averages three settings for handling unresolved lines.

The [frozen table](../../certificates/prime-birth/mineral_predictions.csv) contains all 31 held-out predictions from 22 other names. One, R050087, fell back to copying because too few independent assignments survived. No target parameters have been used in these predictions. The baseline receives the same fallback for that pair. The spread column is the largest distance from the average over the three fits. It is a sensitivity measure and has not been calibrated as an error bar.
