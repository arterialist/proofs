# How six powder lines determine a tensor

**Mathematical draft for review, 17 December 2026.** A powder diffractometer reduces spatial directions to distances. Sometimes it still sees enough distinct lengths to tell how the crystal changed along every axis and between axes. In a highly symmetric crystal many directions have identical lengths. Marking one regularly repeated site in a suitable larger cell removes that ambiguity. This note asks for the *smallest* such cell in three cubic grids.

## Result and limits

Start from a known, ideal simple cubic, face-centered cubic or body-centered cubic crystal. Mark exactly one site of each repeat cell by a second, distinguishable scatterer, with every site otherwise at its ideal parent position. Count **primitive parent sites** per repeat, not conventional cubes. Assume a single phase, a calibrated scale and the same homogeneous deformation in the reference crystal frame of every grain. Work with radial **line positions** under ordinary kinematic diffraction and allow a neighborhood of the undeformed state. The six independent metric changes are arbitrary in that neighborhood.

The least repeat sizes for recovery of all six changes in **fixed parent coordinates** are **9, 8 and 6**, respectively. At those indices six identifiable lines suffice. Below those sizes even the complete ideal radial pattern can be identical for two different, arbitrarily small changes. The lower bound concerns changes in labeled coordinates. If changes related by a surviving symmetry are identified with one another, it need not apply.

This is a design calculation. The detector cannot determine a rigid rotation of the sample. The result gives no composition, no prediction of chemical stability, no evidence for synthesis and no method of identifying an unknown phase. The six-line inversion requires contrast at its chosen reflections. A different atomic arrangement, texture, several phases, unresolved peaks, unknown scales or different strains across grains can break the argument.

[Powder indexing](https://onlinelibrary.wiley.com/iucr/itc/Ha/ch3o4v0001/), [unit-cell refinement from powder scans](https://doi.org/10.1107/S0021889881009618) and [strain from changes in cell dimensions](https://arxiv.org/abs/1204.3007) are established subjects. The specific calculation here combines an integer search for minimal single-site periods with a local inverse, guaranteed separation of lines and explicit loss tolerances. No priority claim is intended.

## Why smaller cells cannot work

Write the parent as $uP\mathbb Z^3$ and the larger cell as $uA\mathbb Z^3$ with $A=PH$. Choose the origin on a marked site. The marked sites form that entire sublattice. Choosing another representative simply translates the picture. The index is $n=\det H$.

A nonidentity proper rotation $R$ of the parent that preserves the sublattice preserves the full labeling. Let $F$ carry direct vectors to their deformed values and put

$$
M=(F^TF)^{-1}=F^{-1}F^{-T},\qquad D=M-I .
$$

Reciprocal vectors transform by $F^{-T}$. A reciprocal vector $q$ acquires squared length $q^TMq$. Replacing $M$ by $R^T M R$ permutes all these lengths, with their corresponding weights. Some symmetric $D$ fails to commute with $R$, since an orthogonal matrix commuting with all symmetric matrices must be scalar and $-I$ is improper in dimension three. Multiplying this $D$ by arbitrarily small real numbers gives the claimed ambiguity between positive definite metrics.

For a finite check use the 23 nonidentity determinant-one signed permutations, and upper triangular column Hermite forms $H$ with diagonal $a_1,a_2,a_3>0$, product $n$ and $0\le H_{ij}<a_i$ for $i<j$. For each such matrix test whether

$$
\operatorname{adj}(A)RA\equiv 0\pmod{\det A}.
$$

This tests $A^{-1}RA$ for integrality, and its determinant is one. The list of numbers of forms for $n=1,\ldots,9$ is $1,7,13,35,31,91,57,155,130$. The [integer enumeration](../../certificates/prime-birth/minimal_cubic_powder.py) finds that at every smaller index every form admits at least one such rotation. At each stated minimum exactly 24 forms admit none, hence one orbit of orientations. See also the [independent symmetry-software check](a-single-substitution-in-a-cubic-crystal.md). Inversion itself always survives and acts trivially on the metric.

## The three witnesses

Use the following column matrices. Write $a$ for the conventional lattice constant and $u=a$ for the simple case, $u=a/2$ for the other two.

$$
P_{\rm sc}=I,\quad
P_{\rm fcc}=\begin{pmatrix}0&1&1\\1&0&1\\1&1&0\end{pmatrix},\quad
P_{\rm bcc}=\begin{pmatrix}1&-1&1\\1&1&-1\\1&1&1\end{pmatrix}.
$$

$$
H_{\rm sc}=\begin{pmatrix}3&1&0\\0&3&2\\0&0&1\end{pmatrix},\quad
H_{\rm fcc}=\begin{pmatrix}2&1&0\\0&2&1\\0&0&2\end{pmatrix},\quad
H_{\rm bcc}=\begin{pmatrix}1&0&0\\0&2&0\\0&0&3\end{pmatrix}.
$$

Set $m=\det A$, respectively $9,16,24$. For each integer column $h$, take $v=\operatorname{adj}(A)^T h$. The reference reciprocal vector is $2\pi v/(um)$. The dimensionless squared reciprocal length for plane spacing $d$ is

$$
t=(um/d)^2=v^TMv,\qquad k=v^Tv .
$$

For every selected line $P^T v$ is nonzero modulo $m$. Thus this reciprocal vector defines a nontrivial character of the finite group of sites in the repeat cell. Its sum over the sites vanishes, as can be seen by translating by a site with phase different from one. With one scatterer replaced, the remaining amplitude at that line is the difference of the two scattering factors, up to phase. Assume this difference is nonzero. This establishes visibility in the ideal model only.

Enumerate all $k$ through cutoffs $45,140,360$ respectively. The bound $|h_i|\le\|A_i\|\sqrt{k}/m$ with $A_i$ the $i$th column follows from $A^Tv=mh$. The enumeration is therefore finite and complete. In each list below each selected $k$ has exactly one vector up to sign. For $v=(x,y,z)^T$ the measured quantity $t-k$ has row

$$
r(v)=(x^2,y^2,z^2,2xy,2xz,2yz)
$$

against $(D_{11},D_{22},D_{33},D_{12},D_{13},D_{23})^T$. The six rows form a matrix $C$. The absolute determinant in the table refers to these unnormalized **integer** rows.

| Parent | Six reference values of $k$ | Absolute determinant | Separation | Error gain |
|---|---|---:|---:|---:|
| Simple | 14, 18, 26, 29, 35, 41 | 344373768 | 3/79 | 4.3051 |
| Face-centered | 35, 44, 48, 59, 75, 76 | 34359738368 | 1/151 | 4.3640 |
| Face-centered | 35, 44, 48, 59, 83, 91 | 34359738368 | 1/23 | 5.8732 |
| Body-centered | 32, 56, 152, 200, 248, 344 | 3522410053632 | 1/44 | 5.8219 |

All four matrices are invertible. Within the neighborhood below, the line positions determine $D$ by a linear solve and the Green–Lagrange strain by $(M^{-1}-I)/2$. Fewer than six fixed line positions leave a nonzero null vector in the six-dimensional space of changes. This proves sufficiency and sharpness for this type of measurement.

## Recovering the labels and stability

A line of undeformed squared length $k$ lies within $k(1\pm\eta)$ if $\|D\|_{\rm op}$ plus absolute position error divided by $k$ is at most $\eta$. Use this bound for every potential interfering line, including every member of a split shell. The intervals for $k$ and $\ell$ are disjoint when

$$
\eta<\frac{|k-\ell|}{k+\ell}.
$$

The separation column takes the minimum over selected $k$ against **all** other reference lengths. The enumeration includes a larger occupied shell, so longer lengths cannot lower the bound. The second face-centered choice improves this guaranteed tolerance by $151/23$ with a cost in sensitivity. No extra peaks of other origin are allowed in this assignment guarantee.

If each measured $t$ differs from its true value by at most $\epsilon k$, the error vector of entries is $C^{-1}\operatorname{diag}(k_i)e$ with $|e_i|\le\epsilon$. Use weights $1,1,1,2,2,2$ in the squared Euclidean norm to count both copies of each off-diagonal tensor entry. Convexity gives the exact worst case at a sign vertex of the box. A global sign is irrelevant, leaving 32 checks. The gain in the table multiplies $\epsilon$ to bound Frobenius error. The [exact squared gains](../../certificates/prime-birth/minimal_powder_designs.csv) come from integer inverses and fractions. Optimization here is limited to the reported finite search windows.

## Losing lines and detecting bad readings

The first twelve face-centered squared lengths are

$$
35,44,48,59,75,76,83,91,107,108,115,131.
$$

The next is 140. The [complete subset calculation](../../certificates/prime-birth/powder_rank_checks.csv) checks all 4,096 subsets. Every eight rows have rank six. Exactly 21 of the 792 ways to retain seven rows give rank five. One example removes $35,44,59,91,108$.

Consequently two distinct metrics differ on at least five of the twelve readings, and some pair differs on exactly five. A nonzero vector in a seven-row null space can be scaled down as needed near $I$. In coding terminology the distance is five. Given the line identities, any $e$ known erasures and $b$ arbitrary errors with $2b+e<5$ have at most one compatible metric in the noiseless model. Otherwise two candidates would agree at eight or more entries. This includes two wrong values or four missing values. It gives no guarantee for two mislabeled peaks accompanied by small noise on all the others.

## Reproduce and examine the failure modes

In `certificates/prime-birth` with Python 3 and NumPy run

```sh
python3 minimal_cubic_powder.py > /tmp/designs.csv
diff -u minimal_powder_designs.csv /tmp/designs.csv
python3 six_powder_lines.py --ranks > /tmp/ranks.csv
diff -u powder_rank_checks.csv /tmp/ranks.csv
```

The [noise tests](the-noise-limit-of-six-powder-lines.md) examine how much of this survives with broad, overlapping lines. The [mineral experiments](what-the-mineral-scans-revealed.md) ask a related question with real specimens. Those specimens do not implement this marking scheme.
