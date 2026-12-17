# What the crystal rotations kept

**17 December 2026 · Computational results and a small planning tool.** [Advance plan](https://github.com/arterialist/proofs/commit/bdb179d6) · [Arithmetic derivation](counting-crystal-cells-by-symmetry.md) · [Difference law](when-two-crystals-differ-by-one.md)

## A decision the count can answer

Suppose a simulation needs a repeating cell with eight times the volume of a primitive parent cell, with no surviving proper rotation of the parent other than the identity. Is there any cell worth looking for before choosing the atoms?

* For the **face-centered cubic parent**, exactly one of 20 shapes qualifies.
* For the **body-centered cubic parent**, none of the 20 does.
* For the **simple cubic parent**, none of the 24 does.

The two centered totals are identical at every volume factor. Relying on totals alone would miss this difference. If instead a fully cubic cell is needed at volume factor two, a body-centered parent permits one and a face-centered parent permits none. At factor 16 a face-centered parent permits a fully cubic choice even when whole-number enlargements are excluded.

These are checks on the cell's *translation lattice relative to the parent*. A decoration can destroy a symmetry of the cell. A lattice without a parent rotation can gain a rotation outside the parent. Supercell enumeration is a real part of [searching candidate material structures](https://arxiv.org/abs/0804.3544), and [stabilizers are used in enumerating configurations](https://arxiv.org/abs/1701.02382). The calculation can rule out an impossible symmetry constraint, forecast the size of an enumeration, or check for missing or duplicated candidates. It does not replace generating coordinates or calculating energies. No speedup of a full materials simulation was measured.

## Use the counter

From `certificates/prime-birth` with Python 3, run

```sh
python3 cubic_supercells.py all 2 8 14 18 64
python3 cubic_supercells.py fcc 1 2 4 8 16 --unscaled
```

The [calculator](../../certificates/prime-birth/cubic_supercells.py) needs only the standard library. Input a positive integer volume factor relative to a **primitive** parent cell. Use `sc`, `fcc`, `bcc` or `all`. The optional flag drops any sublattice obtained by uniform integer enlargement of another one inside the same parent. This can be useful for comparing shapes across indices, but may discard relevant choices at a fixed volume. It is off by default.

The output is CSV. `oriented` counts sublattices before rotations. `classes` counts them up to rotation. Each remaining column counts classes with **exactly** that subgroup type as stabilizer. `C1` has no nonidentity parent rotation and `O` has all 24. The [key to all 11 columns](counting-crystal-cells-by-symmetry.md#2-fixed-count-table) distinguishes half-turn axes and explains why the tetrahedral-only count is always zero. For code needing a particular subgroup rather than an exact stabilizer, `fixed_counts(parent, n)` returns oriented counts invariant under each specified representative, including those invariant under a larger subgroup.

## Results

The advance test range was 1 through 64. All predictions passed, including the first corrected diagonal-axis count at factor 27. There are five sublattices at 27 fixed by all six rotations preserving a given unoriented body diagonal in each parent. Of these, four have no common scale. At index two the centered parents each have seven oriented choices. The face-centered orbits have sizes three and four. The body-centered ones have sizes one and six. At all odd indices the detailed counts agree.

We extended the direct test to 128, retaining the original range and checking the extension separately. [All 768 rows](../../certificates/prime-birth/cubic_supercell_profiles.csv) contain both inclusion rules, three parents and 128 indices. The [independent check](../../certificates/prime-birth/check_cubic_supercells.py) constructs every Hermite form and acts on its columns by each of the 23 nonidentity signed permutation rotations. In Cartesian coordinates a basis $A$ is preserved by $R$ exactly when $\operatorname{adj}(A)RA$ is entrywise divisible by $\det A$. In that case $A^{-1}RA$ is integral and its determinant is one. Counting the four types of nonidentity rotation identifies the stabilizer. All values are small enough for signed 64-bit arithmetic in the checked range.

| Index range | Sublattices tested per parent | Without a common scale | Mismatched stabilizer columns |
|---|---:|---:|---:|
| 1–64 | 176,874 | 176,476 | 0 of 4,224 |
| 1–128 inclusive | 1,397,353 | 1,394,335 | 0 of 8,448 |

We compared the ordinary **totals** with all 1,000 entries each of [A300782](https://oeis.org/A300782/b300782.txt) and [A159842](https://oeis.org/A159842/b159842.txt) for the simple and both centered parents. They agreed throughout. Those tables validate the totals only. We had seen their initial terms and the known formulas before setting the test.

A [separate arithmetic check](../../certificates/prime-birth/check_cubic_difference.py) verified every entry of the centered difference formula through 100,000 and both prime criteria at all 25,000 doubled odd indices in that range. This check compares formulas using an independent count of triples. It is not a literal cell enumeration at those larger indices.

## Size and cost

Here are sample times for counting all three parents by formula, median of 31 runs on an Apple M3 Pro. The prime-power and factorization caches were cleared each time, retaining the fixed group table and small parity polynomials. The benchmark includes elementary trial division. All test inputs below have small factors. These are single-machine observations, with no claim about arbitrary large integers.

| Volume factor | Oriented cells per parent | Face-centered classes | Time for all three |
|---:|---:|---:|---:|
| 64 | 10,795 | 587 | 73 µs |
| 1,000 | 3,147,430 | 133,412 | 98 µs |
| 1,000,000 | 3,431,585,372,020 | 142,985,973,764 | 116 µs |
| 1,000,000,000 | 3,467,137,188,844,103,137 | 144,464,053,003,872,233 | 130 µs |

Producing the list would be a different task. Fast counting uses a handful of local coefficients for each prime exponent and a small finite subgroup calculation.

## Reproduction

The direct test additionally needs NumPy. The two external tables are optional. To reproduce their comparison place the downloaded files in a local directory and add `--tables /path/to/directory` to the first command. Their SHA-256 values on the test date were `56d48e322201bf16d7d58f926cb3e4e0a3ed790ffcd450f43c31b1e53a708ca0` for `b300782.txt` and `c6cb3128709ccf91e2c21f777399a9e9c6a8f39c9dbc5bc47841ac250f892ea7` for `b159842.txt`.

```sh
python3 check_cubic_supercells.py --through 128 > /tmp/cells.csv
diff -u cubic_supercell_profiles.csv /tmp/cells.csv
python3 check_cubic_difference.py --through 100000
```
