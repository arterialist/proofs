# Testing the 20-state measurement across crystallography

**17 December 2026 · Numerical and exact finite checks.** [Predictions before the tests](https://github.com/arterialist/proofs/commit/126c588a) · [Argument for all indices](a-finite-measurement-of-crystal-symmetry.md) · [Check using atomic positions](a-single-substitution-in-a-cubic-crystal.md)

## What the calculation needs

A crystal's translations form a three-dimensional grid. A supercell is specified here by a repeating subgrid of a given index. Two choices count as the same if a symmetry of the parent carries one to the other. To plan a search, one might want just the number of choices that lose all the parent's effective point symmetries. This condition differs from counting atomic arrangements. Filling a cell can break a symmetry, and a new translation grid can have additional symmetries on its own.

For every point operation we record its effect on seven possibilities at index two and thirteen at index three. These tiny grids are the kernels of nonzero linear forms modulo two or three, with scalar multiples identified. An inverse transpose acts on their labels. Combine the two actions on 91 pairs. The [arithmetic program](../../certificates/prime-birth/supercell_probes.py) receives only these permutations and a multiplication table for the operations at its reconstruction step. It checks the action and uses which states are left unchanged. There is no fitting to counts at larger sizes.

In a primitive basis the effective operation of a determinant-minus-one matrix is its negative. The two have identical effects on all sublattices. This drops inversion and ignores translation parts of space-group operations once the **full translation lattice** is identified. Passing conventional rotations without first accounting for centering can give wrong answers. The [spglib interface](../../certificates/prime-birth/space_group_cells.py) uses pure translations to find a primitive basis before applying this convention. In units of a small common denominator it finds an integer sublattice containing the generators with the correct covolume. Equality then follows from containment and index.

## A tool for proposed cell sizes

Use Python 3.11 or later with [spglib](https://spglib.readthedocs.io/en/stable/) and NumPy. From `certificates/prime-birth` run

```sh
python3 space_group_cells.py --group 225 2 6 8 14 18 --detail
python3 space_group_cells.py --hall 485 8 64 1000
python3 space_group_cells.py --group 229 8 1000 --unscaled
```

The group number selects the first Hall setting for the given international space-group type. An explicit Hall number chooses a setting. There is also `--cell path.json` for an input cell with keys `lattice` (three row vectors), `positions` (fractional coordinates) and `numbers` (species labels), using spglib's Python convention. The tolerance `--symprec` is in the units of the input lengths. This last mode depends on numerical symmetry recognition. Check the reported group, especially near a symmetry change. An ideal face-centered conventional cell example is

```json
{"lattice":[[4,0,0],[0,4,0],[0,0,4]],"positions":[[0,0,0],[0,0.5,0.5],[0.5,0,0.5],[0.5,0.5,0]],"numbers":[13,13,13,13]}
```

Indices are relative to a primitive cell, even for conventional input. `oriented` counts all sublattices before rotations. `classes` is the number after identification. `C1` counts classes with no nonidentity effective operation. The optional detail columns give conjugacy classes of exact stabilizers. Their codes refer to [the coefficient table](a-finite-measurement-of-crystal-symmetry.md#the-fixed-count-table). Multiple classes sharing a code get suffixes .2, .3 and so on. The numbering may depend on the basis. In Python `probe.classes` gives a representative subgroup and its number of conjugates. Use `probe.elements` for the actual matrices when starting from matrices. Without matrices, `Probe.from_permutations(table, images)` expects one permutation of 0 through 90 per operation. It assumes the action arises from a three-dimensional lattice. It does not certify the realizability of an arbitrary proposed permutation system.

At index 1,000 the primitive hexagonal parent (group 191) has 3,147,430 oriented choices and 266,248 classes. Of these, 258,430 have trivial effective stabilizer. A program generating a candidate list under these conventions can use the counts to detect omissions before doing any energetic calculation. These are planning and consistency checks. They do not supply the list.

## What was tested

We used spglib 2.8.0 and NumPy 2.4.6. The [summary file](../../certificates/prime-birth/crystal_classes.csv) contains one row for each of the 73 arithmetic classes. All 530 Hall settings were read, covering all 230 international group numbers. With inversion removed the 24 integral rotation types in the calculation all occur. For each arithmetic class we checked the fixed and exact counts summarized by type, subgroup order and number of supergroups across settings at 2, 3, 4, 6, 8, 12, 18, 24, 27, 64 and 10,935. We also conjugated one representative per class by an integer change of basis and scrambled the 91 state labels.

For direct tests we enumerated triangular matrices for one representative per arithmetic class. For each operation we tested whether all rotated basis vectors were integral combinations of the original basis columns. This uses the full input matrices and the index being checked. It shares the choice of primitive parent and the identification of its subgroups with the predictor. It bypasses the 91-state action and all prime-power formulas. The [test script](../../certificates/prime-birth/check_supercell_probes.py) compares **both** fixed and exact counts for each individual subgroup and verifies the total. It runs twice per size, including and excluding common enlargements.

| Indices through | Sublattices per class | Sublattice and class combinations | Checks of a subgroup under one inclusion rule |
|---|---:|---:|---:|
| 32, planned | 22,528 | 1,644,544 | 43,584 |
| 64 | 176,874 | 12,911,802 | 87,168 |
| 128 | 1,397,353 | 102,006,769 | 174,336 |

All matched. A given abstract sublattice enters the third column once per class. These are deterministic checks with shared data. The direct enumeration stopped at 128. The [separate occupied-site test](a-single-substitution-in-a-cubic-crystal.md) uses actual coordinates and a symmetry finder.

### When more states reveal less

Among the first 100,000 indices the ordinary rule predicts 9,373 sufficient indices. For the additional rule excluding common scales it predicts 9,258. The formula-based comparison agreed throughout. For this comparison the signature was the abstract group type and the multiset of its subgroup types and fixed counts. Distinct signatures suffice for distinction. The failures use pairs whose marks actually agree for every matched subgroup. The direct checks include the following examples.

* The two orthorhombic centered parents F and I, under their four effective rotations, have 155 classes apiece at 12 and 83 free classes each. The entire actions agree there. At six both have 34 classes, of which 16 versus 13 are free.
* The two split triangular groups D3_plus and D3_minus agree at 18. At three they have two and four jointly fixed grids respectively.
* The difference at three can disappear when common dilations are removed at high powers of three. This additional possibility is the reason for the second rule in the argument.

Known ordinary totals agreed at all 1,000 entries in the [hexagonal table](https://oeis.org/A300783/b300783.txt) and all 56 available entries in the [primitive tetragonal table](https://oeis.org/A300784/b300784.txt). The [published formulas](https://oeis.org/A300783) and their early values were visible before the experiment. These comparisons cover totals only.

## Reproduce

```sh
python3 check_supercell_probes.py --through 128 --collisions 100000 > /tmp/crystal.csv
diff -u crystal_classes.csv /tmp/crystal.csv
```

For the optional external comparisons add `--tables /path/to/directory` pointing to b300783.txt and b300784.txt. Their SHA-256 values at the time of the check were `cb6bd5e484b978e128137e39c737468eb35b52c605068c0bf6903ce6164cbb1f` and `8de197e18b602fb14f9b1fb99555c2dd9cf55d9dc64b707292efbc1265b5ff9e`. The formulas predict infinite families. Only the finite checks described above have been run.
