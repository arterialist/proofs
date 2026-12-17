# Which small grids determine the rest?

**17 December 2026 · Predictions recorded before the general tests.** We have already studied the [three cubic parents](counting-crystal-cells-by-symmetry.md), seen the published hexagonal and tetragonal totals, and inspected the spglib database format. The proposed extension below has yet to be tested across the database. The tests use ordinary spatial symmetries with no magnetism.

## Proposed threshold

Take a finite group $G$ of lattice symmetries in three dimensions. An improper matrix may be multiplied by $-I$ because inversion preserves every sublattice. Work with the resulting effective group of determinant-one integral matrices. Use a primitive basis. The measurement at index $n$ is the action on **all** index $n$ sublattices. It includes which states stay fixed under several operations together.

I predict the action on the **91 index-six sublattices** determines, up to relabeling, the action on index $n$ sublattices for **every** $n$. We can use the seven at index two and thirteen at index three separately instead. The smaller two probes need a common identification of the operations. The claim concerns permutation actions, with no assumption of reconstructing lattice lengths, exact atomic positions or decorations.

More precisely, compare actions of an identified group through two faithful integral rotation representations of rank three. The proposed list of all single indices sufficient for this inference, uniformly across groups, is
$$
 v_2(n)=1\ \text{or}\ v_2(n)\ge3,\qquad v_3(n)\ \text{odd}.
$$
Both restrictions apply. Thus 6, 18, 24 and 30 need care. The prediction is yes, **no**, yes, yes. At 12 the two centered actions of three perpendicular half-turns should coincide and then separate at two. At 18 two split triangular representations of the six-element dihedral group should coincide and then separate at three. The single-index statement includes common dilations.

## Tests

1. Use the rotation and pure translation data from [spglib](https://spglib.readthedocs.io/en/stable/) for all 530 Hall settings, covering all 230 space-group types and all 73 arithmetic classes. Convert each to primitive translations. Predict every subgroup's fixed counts using only its abstract type, incidence and the small measurements.
2. For a representative of each arithmetic class, check the counts by direct matrix enumeration through index 32, both including and excluding common dilations. Compare the predictions across other settings by conjugacy-invariant summaries. Include the two proposed exceptional comparisons above. Test the ordinary hexagonal and primitive tetragonal totals against the full [A300783](https://oeis.org/A300783) and [A300784](https://oeis.org/A300784) tables available to us. These known totals are cross-checks.
3. For a monatomic cubic lattice, distinguish a single site out of each $n$ by a substitution. Predict the resulting rotational symmetries for $2\le n\le8$ in the unrelaxed ideal coordinates. A face-centered parent at eight should have 24 oriented choices in one class with just identity and inversion left after ignoring translations. A body-centered parent should have none at eight and one **class** at six. Test by passing coordinates, with two distinguishable species, to a symmetry finder. This test concerns geometry and implies nothing about material stability.

A numerical success will check implementation and conventions. The infinite assertion needs a separate derivation. This study uses elementary arithmetic of lattices, independently of any zeta-zero locations.
