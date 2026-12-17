# A single substitution in a cubic crystal

**17 December 2026 · Exact geometric argument and coordinate checks.** [Original forecast](which-small-grids-determine-the-rest.md) · [Counting tool](testing-all-crystal-classes.md) · [Coordinates in VASP format](../../certificates/prime-birth/al7cu_index8.vasp) · [Proposed powder test](a-powder-test-with-six-peaks.md)

## Why a single marked site is useful

Take an infinite lattice of identical atoms. Replace the atoms on one repeating subgrid through the origin with a distinguishable second species. Keep every position fixed. The subgrid gives the whole translation group of the colored pattern. Any symmetry must preserve the union of the two species and must take the marked origin to another marked site. Subtracting that translation gives a point operation of the parent that preserves the subgrid. Conversely every such operation is a symmetry.

Thus the arithmetic prediction for a subgrid is exact for this particular decoration. Inversion always survives. A trivial stabilizer under the effective rotations means the decorated pattern has only identity and inversion modulo translations. This is space group number 2, written $P\bar1$. A monatomic parent and one marked coset are essential. This argument cannot be applied unchanged to a more general decoration.

## An explicit face-centered cell

Use the three primitive vectors $a(0,1,1)/2$, $a(1,0,1)/2$, $a(1,1,0)/2$ in conventional coordinates. Here $a$ is the conventional side length. The integer matrix below gives new columns in this primitive basis.

$$
 H=\begin{pmatrix}2&1&0\\0&2&1\\0&0&2\end{pmatrix}.
$$

Its determinant is eight. Mark the origin and repeat that choice by the new translations. The [coordinate file](../../certificates/prime-birth/al7cu_index8.vasp) uses shorter basis vectors with primitive-coordinate **rows** $(1,1,-2),(1,-2,0),(-2,0,0)$. These generate the same subgrid. It labels the sites Al and Cu and uses $a=4.05$ Å for illustration. These are inputs to a geometric example. No calculation of stability, synthesis, energy, forces or equilibrium lattice constant is implied.

A [coordinate check](../../certificates/prime-birth/single_substitution.py) via spglib reports space group 2 before and after basis reduction. Independently reading the emitted file with ASE 3.30.0 produced eight atoms of formula Al7Cu, volume 132.86025 Å³ and the same spglib identification. The cell has one nontrivial point operation left, inversion. This distinction matters, for example, in any attempt to interpret inversion-sensitive effects.

## Exhausting smaller choices

For each monatomic Bravais type the test used a generic undistorted representative. It generated every oriented sublattice at each volume factor from two through eight. For each it constructed all fractional atomic positions with a single marked site and asked [spglib](https://spglib.readthedocs.io/en/stable/) to recognize the decorated structure. Transforming its rotations back to the primitive parent gave the exact predicted counts by individual subgroup. The test involves 5,446 coordinate sets across 14 parent types. All agreed. The [full table](../../certificates/prime-birth/single_substitution_checks.csv) counts both orientations and symmetry classes.

| Parent | Volume factor | Inequivalent shapes | Shapes with just identity and inversion |
|---|---:|---:|---:|
| Simple cubic | 6 | 13 | 0 |
| Face-centered cubic | 6 | 10 | 0 |
| Body-centered cubic | 6 | 10 | 1 |
| Simple cubic | 8 | 24 | 0 |
| Face-centered cubic | 8 | 20 | 1 |
| Body-centered cubic | 8 | 20 | 0 |

The one face-centered choice at eight accounts for 24 of the 155 orientations. None at indices two through seven has this property for the face-centered parent. A second run at a tenfold tighter symmetry tolerance extended the test to volume factor twelve, totaling 18,536 structures including those tested before. The common entries and the emitted example matched.

## Reproduce

Use Python with NumPy and spglib. In `certificates/prime-birth` run

```sh
python3 single_substitution.py --example /tmp/marked.vasp > /tmp/marked.csv
diff -u single_substitution_checks.csv /tmp/marked.csv
diff -u al7cu_index8.vasp /tmp/marked.vasp
python3 single_substitution.py --through 12 --symprec 1e-6 > /tmp/extended.csv
```

For an optional file round trip with ASE run

```python
from ase.io import read
import spglib
a = read("al7cu_index8.vasp", format="vasp")
dataset = spglib.get_symmetry_dataset((a.cell.array, a.get_scaled_positions(), a.numbers))
assert dataset.number == 2 and len(dataset.rotations) == 2
print(a.get_chemical_formula(), a.get_volume(), dataset.international)
```

Different lattice reduction software can return an equivalent basis. The geometric comparison is independent of that choice.
