# A common effect with no primes in common

**17 December 2026 · Prospective experiment.** The [dated plan](https://github.com/arterialist/proofs/blob/8898ea0ad240f10ed5a9e835351de33180a5c9ab/building-blocks/successor-and-division/a-test-of-the-same-pitch-from-different-primes.md) specified three checks on prime pairs and two predictions on longer products. The first three passed, the prediction for triples passed, and the prediction for four factors **failed**. The calculation used ordinary primes only.

## How the same effect can appear in different groups

Take three ways to make the same total pitch. Use two mid-range notes, then one lower and one higher, then one much lower and one much higher. We are free to spread the notes around each chosen center in exactly the same way. We chose three groups that **never use the same prime**. They cannot give even one identical product across groups.

We compared the waves with a model in which each prime starts at a random angle independent of the others. That model gives exactly zero average cross terms between the groups. The measured cross terms were negative. After subtracting the measurement from the independent prediction, the results for the different groups were nearly equal. Here is the full table of these differences at the largest height.

| Two frequencies centered at | 0.65 + 0.65 | 0.52 + 0.78 | 0.39 + 0.91 |
|---|---:|---:|---:|
| 0.65 + 0.65 | 0.039426 | 0.037474 | 0.036851 |
| 0.52 + 0.78 | 0.037474 | 0.036934 | 0.034662 |
| 0.39 + 0.91 | 0.036851 | 0.034662 | 0.034547 |

The [rank-one calculation](what-changes-at-each-product-length.md#6-a-tensor-test-that-can-fail) predicts the same limit $D=0.04556525$ in every cell. In plain language, it predicts one shared part of the difference. Subtracting any two waves should make this part disappear from the comparison, even though each wave still has substantial power. The [measurement plan](a-test-of-the-same-pitch-from-different-primes.md) gives definitions, including the common normalization across cells.

* All six distinct entries are closer to $D$ than to zero.
* Subtracting pairs of waves gives differences from the independent model of 0.001412, 0.000271 and 0.002157, all below the specified threshold $D/2=0.022783$ in absolute value.
* The largest eigenvalue divided by three is 0.036573, or 80.3% of $D$, inside the stated 60–140% range.

Here are the eigenvalues of the difference matrix at each height. The last column is the heuristic density adjustment to the predicted **individual entry**. Negative small eigenvalues are possible at finite height since this is a difference of matrices.

| Height | Smallest | Middle | Largest | Largest / 3 | Adjusted target |
|---|---:|---:|---:|---:|---:|
| $2^{18}$ | −0.000713 | 0.005585 | 0.106698 | 0.035566 | 0.039796 |
| $2^{20}$ | −0.008490 | −0.005100 | 0.111121 | 0.037040 | 0.040461 |
| $2^{22}$ | 0.000001 | 0.001188 | 0.109719 | 0.036573 | 0.040988 |

The shared effect looks strong. There is no monotone convergence here. Even the best agreement in shape leaves an appreciable error in size.

## What happened with more factors

We measured the power of a product of $k$ prime waves against its exact independent-phase mean. In each row the primes are short enough that a product of $k-1$ factors is still in the direct separation range. The prediction concerns the first order at which that argument no longer works.

| $k$ | Height exponents in order | Measured deficits in the same order | Adjusted target at last height | Limiting prediction |
|---|---|---|---:|---:|
| 3 | 18, 20, 22, 24, 26, 28 | 0.010796, 0.017555, 0.015432, 0.016329, 0.023441, **0.025761** | 0.036472 | 0.044799 |
| 4 | 26, 28, 30, 32, 34 | −0.000959, 0.003889, 0.000238, 0.000855, **0.001454** | 0.004602 | 0.006257 |
| 5 | 34, 36, 38, 40 | −0.0001139, 0.0000048, 0.0001672, 0.0005778 | 0.0003743 | 0.0006387 |
| 6 | 42, 44, 46 | −0.00000191, 0.00000281, −0.00004622 | 0.00002915 | 0.00005540 |

The triple result was closer to the limiting prediction than to zero, clearing the threshold by only 0.00336. The four-factor result was much closer to zero and missed the declared target. Among the exploratory cases, five factors ended close to the predicted value. Six ended with the opposite sign. At that last scale we had 67,945,521 different products but only 2,917 pairs within the numerical cutoff. The independent value was about 576.15 and we are measuring a change of order 0.00005. A large number of inputs does not ensure a stable estimate of a tiny difference.

## How to check it

Run the [Python driver](../../certificates/prime-birth/same_pitch.py) with NumPy, SciPy and a C++17 compiler. It compiles the [integer product and integration routine](../../certificates/prime-birth/product_kernel.cpp) into a temporary directory. The largest sorted array uses about 1.21 GB. The [output table](../../certificates/prime-birth/same_pitch.csv) includes every matrix entry, the exact-product contribution, both predictions, the number of nearby pairs and numerical checks.

```sh
python3 certificates/prime-birth/same_pitch.py > /tmp/same-pitch.csv
cmp certificates/prime-birth/same_pitch.csv /tmp/same-pitch.csv
```

Group by products in nondecreasing prime order, with the multinomial coefficient for repetitions. For $z=R|\log(M/N)|/(2\pi)$ the normalized cosine integral is
$$
 K(z)=\cos(3\pi z)\frac{\sin(\pi z)}{\pi z}\prod_{j=1}^8\frac{j^2}{j^2-z^2}.
$$
Indeed, writing $t/R=3/2+x$ makes the window proportional to $\cos^{16}(\pi x)$ on $[-1/2,1/2]$. Expanding gives a weighted sum of shifted sinc functions. Dividing by the central sinc and comparing residues at $\pm1,\ldots,\pm8$ gives the displayed product, with equality also at zero. The code cancels the nearest removable singularity. For $z>48$ the absolute integral is bounded by $\prod_{j=1}^8(j^2/(48^2-j^2))/(48\pi)$. Multiplying by both absolute coefficient sums bounds the omitted tail.

We compute integer differences before converting to floating point and use a compensated sum. The largest tail estimate in the table is $6.883\cdot 10^{-11}$, the largest measured change between cutoffs 28 and 48 is $9.081\cdot 10^{-18}$ and a separate generating-function calculation of the independent part agreed within $4.547\cdot10^{-13}$. Direct time sampling at $k=3$, $R=2^{18}$ agreed within $4.379\cdot10^{-13}$. A first run stopped when the C++ stream reader encountered subnormal weights at a taper edge. We preserved these values using a decimal parser, then obtained matching output in two full runs. Last digits can vary by library. The tail inequality controls truncation in exact arithmetic. The other checks assess floating-point behavior empirically.

The experiment tests finite arrays of numbers. The rank-one formula is conditional on the full GUE conjecture in the derivation, and finite discrepancies are compatible with a range of eventual limits.
