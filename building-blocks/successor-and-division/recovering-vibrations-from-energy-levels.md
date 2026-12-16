# Can the original counting idea identify vibrations of a molecule?

**17 December 2026 · Exploratory data check.** The rule identified the three fundamental vibrational levels in one empirical water table and several related spectra. It also failed on real tasks, most clearly the computed spectrum of silylene. This is an investigation of a possible application of the [original idea](../../ORIGINAL_IDEA.md). The Riemann hypothesis plays no role in the classifier. The measurements are published data, and the tests, including the failures, are reproducible.

## 1. What can be built from earlier entries?

In an ideal collection of oscillators, the allowed energies are sums of integer multiples of a few basic energies. This is precisely the multiplication of prime factors after taking logarithms. At a new level, ask how close we can get by adding two earlier levels. We allow using the same level twice. A large miss is evidence that a new building block is needed.

We tried it with the [W2024 water database](https://doi.org/10.1038/s41597-024-03847-3) of Furtenbacher, Tóbiás, Tennyson, Gamache and Császár. This database contains energy levels inferred from a network of spectroscopic data. We selected the entries with overall rotational quantum number $J=0$ and used only the 85 positive energy values to compute the scores. The input is a prepared list of level energies measured from the ground state. A raw spectrum of absorption lines would first require a separate inversion.

| Level in increasing order | Energy in cm⁻¹ | Closest miss using two earlier entries, relative to this energy | Published assignment |
|---|---:|---:|---|
| 1 | 1594.7463 | no earlier positive entry | bend |
| 2 | 3151.6300 | 1.20% | two bend excitations |
| 3 | 3657.0531 | 12.79% | symmetric stretch |
| 4 | 3755.9286 | 15.08% | asymmetric stretch |

Across all the other 82 levels the largest relative miss was 2.08%. A rule that selects the first level and the group above the widest gap in the remaining scores picks ranks **1, 3 and 4**. It takes neither the number of modes nor their vibrational assignments as input. The data source was known and we inspected its labels while developing the method. This first example is exploratory.

## 2. Rules and reliability checks

For sorted positive energies $x_i$ the pair score for $i>1$ is
$$
s_i=\min_{1\le j\le k<i}\frac{|x_i-x_j-x_k|}{x_i}.
$$
The first level is always selected. Sort the finite scores in increasing order and split across the largest adjacent gap, breaking ties at the first such gap. If there are fewer than two scores or no positive gap, abstain. Select all the scores above the split. A second rule, called closure in the program, allows any sum of at least two earlier entries with repetition. Both rules were recorded in commit 2c8beb4 after exploring ordinary water and before scoring the other tables. We later corrected an optimization that could omit a large pair sum on very sparse input. For example, on $(6,22,37)$ the closest sum at 37 is 44, which exceeds $37+6$. The corrected code considers it. The table below uses the corrected rule, cross-checked by independently searching the sorted pair sums.

**One use per combination.** Developed after inspecting HDO. Suppose two levels are both close to twice the first energy. In an ideal system a *particular* pair of levels can generate only one sum. Take the midpoint of the original pair-score split as tolerance. Match levels to unordered pairs of predecessors within that tolerance, allowing each pair at most one use. First maximize the number of matched levels, then minimize total relative error among those maximum matchings. The unmatched levels are the candidates. If several assignments are optimal, we compute both the intersection and union of their unmatched sets.

For the exact optimization we first find a maximum matching by augmenting paths, generating candidate edges on demand. Start a final alternating search at every unmatched level. Every pair it reaches is already matched and its owner is reachable. If the search finds $u$ levels and $v$ pairs, exactly $u-v$ levels in the full graph are unmatched, and the reachable levels have only those $v$ neighbors. Therefore **every** maximum matching must use all these pairs inside the reachable region and must match all levels outside it. The choice of which levels are left unmatched can be optimized entirely inside the reachable region. The code uses exact fractions and exhaustive dynamic programming within its connected components. All resulting candidate sets in the table were unique. As an independent check, the answers agree with full enumeration in 1,039 small trials, with 23 flat cases where both methods abstained.

**Perturbing the readings.** For ordinary water the pair decision is unchanged if every input is perturbed by up to 0.4% in either direction. This is a deterministic sufficient bound on the given list. If each value changes by relative size at most $\epsilon$, its sorted order statistics change by the same relative bound, even when some neighbors switch. Each ratio $(x_j+x_k)/x_i\le2$ changes by at most $4\epsilon/(1-\epsilon)$, and so does the minimum score at that rank. Sorting the scores preserves this bound. The margin between the largest and next largest score gaps is $0.0841031\ldots$, exceeding $16\epsilon/(1-\epsilon)$ at $\epsilon=0.004$. The largest gap remains the largest. The selected ranks cannot exchange either energy order or score group with an unselected rank at this perturbation, as the program checks. The statement uses the same sorted-rank rule with multiplicity if two unselected readings coincide.

**Omissions.** Remove one of the 82 nonfundamental levels at a time. The pair rule and one-use rule both fail in one case. Removing the second bend level makes the third bend look new. Allowing sums of arbitrary length recovers the correct set on all 82 such tests. This says nothing about removing a fundamental itself or several levels at a time.

## 3. Checks on other spectra

Numbers below are ranks in each sorted list of positive $J=0$ energies. The reference set consists of the available entries with vibrational labels 100, 010 or 001. A rank refers only to the specified list. Some datasets mix empirical and calculated energies. The Ma rows use just the entries tagged empirical in the corresponding ExoMol states file.

| Data | Positive levels | Reference | Pair rule | Any sum | One use per pair |
|---|---:|---|---|---|---|
| W2024 H₂¹⁶O | 85 | 1,3,4 | 1,3,4 | 1,3,4 | 1,3,4 |
| H₂¹⁷O | 417 | 1,3,4 | 1,3,4 | 1,3,4 | 1,3,4 |
| H₂¹⁸O | 421 | 1,3,4 | 1,3,4 | 1,3,4 | 1,3,4 |
| HD¹⁶O | 599 | 1,2,4 | 1,4 | 1,4 | 1,2,4 |
| H₂S | 1,999 | 1,3,4 | 1,3,4 | 1,3,4 | 1,3,4 |
| H₂S, Ma | 39 | 1,3,4 | 1,3,4 | 1,3,4 | 1,3,4 |
| SO₂ | 578 | 1,3 | 1,3 | 1,3 | 1,3 |
| SO₂, Ma | 26 | 1,3 | 1,3 | 1,3 | 1,3 |
| SiH₂ | 626 | 1,3,4 | 1,20,21,40,41,70,71 | 1,20,21,40,41,70,71 | 1,2,4,20,21,40,41,70,71 |
| D₂¹⁶O | 38 | 1,3,4 | 1,3,4 | 1,3,4 | 1,3,4 |
| D₂¹⁷O | 2 | insufficient | abstain | abstain | abstain |
| D₂¹⁸O | 14 | 1,3,4 | 1,3,4 | 1,3,4 | 1,3,4,6,8 |

The extra matching condition fixed one problem and introduced another. In HDO the levels at about 2723.71 and 2782.01 both compete for twice 1403.50. The latter is closer, leaving the former as a proposed fundamental in accord with the label. We used this case to design the one-use rule. In the sparse D₂¹⁸O table two extra levels appear fundamental under that rule. In SiH₂ one fundamental, near 2005.54, sits closer to twice 998.61 than the actual overtone at 1978.35 does. The score separation also picks out unrelated higher levels. This is a clear failure, including on the rule that uses each pair only once.

These are small, related datasets with different completeness and energy ranges. Some share a source and some are nested. A rule that always picked ranks 1, 3, 4 would itself get many of the water-like examples right. The SO₂ score concerns the two fundamental labels present at $J=0$. It makes no claim that SO₂ has only two vibrational modes. Nonfundamental entries without vibrational labels, if present, remain in the input. We did not establish superiority to spectroscopy methods, performance on raw signals or blind generalization to new molecules.

## 4. What the interaction tensor measures

A different test uses the published assignments. Let $E_i$ denote one excitation of mode $i$ and $E_{ij}$ a known state with one excitation each of $i,j$, allowing $i=j$. Subtract the energy of the ground state. Define a symmetric matrix
$$
A_{ij}=E_{ij}-E_i-E_j .
$$
For the water data in the order symmetric stretch, bend, asymmetric stretch the entries in cm⁻¹, rounded, are
$$
A=\begin{pmatrix}
-112.57&-16.82&-163.16\\
-16.82&-37.86&-19.41\\
-163.16&-19.41&-66.81
\end{pmatrix}.
$$
Given three excitation labels, predict
$$
E_{ijk}\ \simeq\ E_i+E_j+E_k+A_{ij}+A_{ik}+A_{jk}.
$$
Repeated indices are counted by **positions**. In particular three bends add three copies of the two-bend shift. Each of the ten distinct three-excitation levels in W2024 was left out of both the one- and two-excitation data used for this formula.

| Prediction on the ten assigned levels | Mean absolute error in cm⁻¹ | Largest absolute error in cm⁻¹ |
|---|---:|---:|
| Add the three fundamental energies | 208.08 | 456.67 |
| Include the three pair shifts | 18.95 | 93.10 |

Every error decreased. This is ordinary quadratic interpolation in occupation numbers, related to the [spectroscopic expansion with anharmonicity constants](https://multiwell.engin.umich.edu/wp-content/uploads/sites/569/2022/05/Multiwell-User-Manual-2017.pdf#page=181). The matrix is a second-order array in a fixed mode basis. Its entries depend on that assignment. The remainder is a third finite difference and includes effects such as higher-order interactions and limitations of the assigned-mode description. Fitting it from the same ten observations would not constitute a further prediction.

These levels belong to a single published network of inferred energies. The test holds values out of an interpolation formula, not out of the spectroscopy analysis that produced the network. Its success illustrates a mechanism. It gives no new measured physical constant and provides no evidence that molecules implement RH.

## 5. Reproducing the checks

Run from the repository root with Python 3.10+, NumPy, curl and Poppler's pdftotext. The first data run retrieves the public tables into the specified local cache and checks SHA-256 digests. Subsequent runs can omit the fetch option. The data retain their original terms and are not redistributed here.

~~~sh
python3 certificates/prime-birth/verify_combination_rules.py
python3 certificates/prime-birth/spectral_recovery_check.py research-local/spectral-cache --fetch
~~~

The [experimental script](../../certificates/prime-birth/spectral_recovery_check.py) uses the [original rules](../../certificates/prime-birth/spectral_building_blocks.py) and [single-use matching](../../certificates/prime-birth/one_use_per_combination.py). It computes the same arbitrary-sum decision efficiently on large inputs by using pair scores as upper bounds for the tail. It only reports a split if the entire unresolved score range cannot change it. [The independent assignment checker](../../certificates/prime-birth/verify_combination_rules.py) exhausts small cases, including ties. The program for [thermal readings](how-many-energy-readings.md) addresses a different experiment.

Data selection and checks were as follows.

* [W2024 archive](https://doi.org/10.17605/OSF.IO/4E237), empirical energy table. Of 19,027 rows there are 86 with $J=0$, including the ground state. The archive range in the script targets the named release.
* [ExoMol database](https://www.exomol.com/data/), [HotWat78](https://arxiv.org/abs/1702.03570), [VTT for HDO](https://www.exomol.com/data/molecules/H2O/1H-2H-16O/VTT/), [AYT2 for H₂S](https://www.exomol.com/data/molecules/H2S/1H2-32S/AYT2/), [ExoAmes for SO₂](https://arxiv.org/abs/1603.04065) and [CATS for SiH₂](https://arxiv.org/abs/2004.01005). We use the first energy field, all $J=0$ entries above zero and the quantum-number columns indicated by the definitions. The downloaded ExoAmes state identifiers run consecutively through 3,270,270, one less than the state count in the definition file. The script checks the actual file's digest and sequence. It does not supply an extra state.
* [Tennyson and collaborators, Part IV](https://planetary.aeronomie.be/ProjectDir/Publications/Tennyson_14b.pdf), Tables 5–7. We use all positive numerical band origins in those tables except bracketed calculations, including the scarce D₂¹⁷O case. These are limited published tables, not exhaustive molecular state lists.

The score inputs multiply all energies by $10^{10}$ to use integer arithmetic. This preserves the published decimal numbers without implying that precision for the underlying physics.
