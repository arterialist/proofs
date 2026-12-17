# Comparing two powder scans

**17 December 2026 · Research prototype.** Given two X-ray powder scans of the same known phase and an indexed cell for the first, [compare_powder_scans.py](../../certificates/prime-birth/compare_powder_scans.py) estimates a starting cell for the second. It can also predict where some high-angle peaks may fall using only the low-angle part of the second scan. Both tasks use existing diffraction geometry and a search over plausible peak assignments.

## Quick start

From `certificates/prime-birth` use Python 3 with NumPy and SciPy. The reference environment was Python 3.11.7, NumPy 2.4.6 and SciPy 1.17.1. Provide text scans with two columns, increasing $2\theta$ in **degrees** followed by intensity. Comma and whitespace separators are accepted. Use a regular angular grid and start comments with `#`. For the first specimen supply $a,b,c$ in ångströms followed by $\alpha,\beta,\gamma$ in degrees. The first three lengths in this example belong to RRUFF Forsterite R040018.

```sh
python3 compare_powder_scans.py reference.xy target.xy \
  --system orthorhombic --cell 4.7617 10.2255 5.9927 90 90 90
```

The output is JSON. The `directional` field contains the estimated cell for the second scan. The `uniform` field gives a simpler fit assuming every length changes by the same proportion. The triclinic uniform method uses the preliminary pair alignment, while the higher-symmetry uniform method uses the matched line assignment model. The reciprocal metric change is expressed in the reference Cartesian frame. The cell lengths and angles are recovered from $G=B^T(I+D)^{-1}B$, where $B$ is the reference direct basis.

The sensitivity field reports the largest Frobenius distance from three fits to their mean. This shows what happens when we vary assumptions about unresolved peaks. All three can have similar errors in the same direction. Treat that field as a warning indicator only.

Add `--low-only` to use only target intensities through 44° and return candidate line positions in the reference interval 48° to 73°. The full reference scan is still required. Only the five higher-symmetry systems are supported for this mode. Weights of alternative directions are divided among rows with the same reference peak ID. Each forecast is in degrees of $2\theta$. This mode does not compute a score and does not require high angles in the second file.

## Recreate the example

Follow the [download](what-the-mineral-scans-revealed.md#reproduce) and [preparation steps](symmetry-in-the-mineral-scans.md#reproduce) to obtain the masked RRUFF inputs in `$work/groups`. The following conversion uses the archived scans without any second-cell parameters.

```sh
python3 - "$work" <<'PY'
from pathlib import Path
import sys
import numpy as np

work = Path(sys.argv[1])
with np.load(work / "groups" / "R040052.npz", allow_pickle=False) as d:
    for filename, prefix in (("reference.xy", "ref_"), ("target.xy", "")):
        xy = np.column_stack((d[prefix + "x"], d[prefix + "y"]))
        np.savetxt(work / filename, xy, fmt="%.17g")
PY
python3 compare_powder_scans.py "$work/reference.xy" "$work/target.xy" \
  --system orthorhombic --cell 4.7617 10.2255 5.9927 90 90 90
```

The directional estimate is 4.75512, 10.19659 and 5.98078 ångströms. The corresponding uniform estimate is 4.75035, 10.20113 and 5.97842. See the [full results including errors](symmetry-in-the-mineral-scans.md) and the [angle test](testing-unseen-diffraction-angles.md).

## Required assumptions and failure behavior

* The fitting model uses copper radiation with nominal wavelengths of 1.54059 and 1.54439 ångströms. It expects the same phase, small changes, comparable scans, reasonably strong peaks, and matching axis conventions. Use scans with adequate coverage across about 5° to 75°. Do not apply this to an unknown mixture, large phase change or different source.
* Choose triclinic, monoclinic, orthorhombic, tetragonal, hexagonal or cubic. Use the conventional setting, with the two equal in-plane axes first for tetragonal and hexagonal and 120° for the hexagonal included angle. One non-right angle selects the unique monoclinic axis. A different basis can change the numerical answer even for the same crystal.
* Input checks reject nonfinite or irregular measurements, nonphysical cells, and excessively large index searches. The wrapper also checks the rank of the reference responses with possible nearby target peaks, including the displacement term. This is a necessary check for the local linear fit under the chosen assignments. It cannot certify the assignments. A spurious shoulder can pass.
* The program exits with a diagnostic for failed fits. The recorded benchmark used copying when a fit failed. We retain the original scores including those failures. The wrapper adds conservative input checks for interactive use.
* Small residuals do not establish sample purity or accuracy. Use an independent calibration and a crystallographic refinement before drawing physical conclusions.

## Checks

Run `python3 check_powder_comparison.py` for 500 generated changes of cell, inverse round trips and input checks. After [generating the saved forecasts](testing-unseen-diffraction-angles.md#reproduce), run `python3 check_powder_comparison.py "$work"` for a [full text-file replay](../../certificates/prime-birth/check_powder_comparison.py).

The text-file replay checks the output against the fixed numerical predictions before scoring. In the triclinic set 30 were returned and matched, and one previously failed case was rejected. Of 475 higher-symmetry cases, 457 full estimates and 449 low-angle forecasts were returned. Every returned result matched, including the scalar baseline. The full mode rejected 14 previous fallbacks and 4 additional cases. The low-angle mode rejected 22 previous non-fits and 4 additional cases. In each mode the extra rejections involved three irregular grids and one failed support check. These are checks of the interface on the original data, not additional tests of how well the method generalizes.
