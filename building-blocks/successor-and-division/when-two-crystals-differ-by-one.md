# When two crystal counts differ by one

**17 December 2026 · A proposed exact correspondence, with derivation for review.** We count shapes of repeating cells with no nonidentity proper rotation inherited from their parent. Inversion is still present. The result concerns the lattice alone. It does not claim crystals choose these shapes, or that a physical property is controlled by primes. [Computational checks and usage](what-the-crystal-rotations-kept.md) · [All fixed counts](counting-crystal-cells-by-symmetry.md)

## 1. A one-cell difference

At volume factor 14 there are 399 oriented choices in each of the face-centered and body-centered cubic parents. Group rotations together and each has 28 shapes. The total counts agree even if we ask how many choices survive any one specified rotation. Now ask how many shapes retain **no** nontrivial parent rotation. The answers are eight and nine.

At volume factor 18 there are 60 shapes for each, of which 21 and 23 respectively have no rotation. The difference has doubled. What changed?

* Half of 14 is 7. The only way to multiply three positive integers to get 7, up to cyclic rearrangement, is $(1,1,7)$.
* Half of 18 is 9. The possibilities are $(1,1,9)$ and $(1,3,3)$.
* For a cube discard the triple with all three entries equal. For example at 27 the surviving triples have representatives $(1,1,27)$, $(1,3,9)$ and $(1,9,3)$. Cycling the axes preserves the distinction between the last two.

Here is the general rule. Let $b(n)$ and $f(n)$ count these rotation-free shapes in the body-centered and face-centered parents at index $n$. Let $\tau_3(m)$ count **ordered** positive triples with product $m$ and let $c(m)$ indicate an exact cube. For every odd positive $m$,
$$
 \boxed{\displaystyle b(2m)-f(2m)=\frac{\tau_3(m)-c(m)}3.}           \tag{1}
$$
This is precisely the count of nonconstant triples up to cyclic permutation. In particular **the difference is one exactly when $m$ is prime**. For $m=1$ the difference vanishes. For a composite there is always a triple $(1,a,b)$ with $a,b>1$ as well as $(1,1,m)$, in different orbits. This is a counting identity. We do not posit a physical correspondence between an individual cell and a particular triple.

If copies enlarged by a common integer are omitted, the same prime criterion holds. There is an even simpler formula. For odd $m>1$ with $m=\prod_{i=1}^k p_i^{e_i}$ in distinct primes, the difference is
$$
 \boxed{\displaystyle b_*(2m)-f_*(2m)=3^{k-1}\prod_{i=1}^k e_i.}       \tag{2}
$$
For $m=1$ take zero. Along a single prime power the difference is its exponent. For two coprime inputs greater than one the new difference is three times the product of the previous differences. These statements tell us how multiplication affects **a residual hidden by equal totals**. Counting cells is not proposed as an efficient primality test.

## 2. Why the triple count appears

There is a short argument using only subgroups of the cubic rotation group $G$. The general [fixed-count table](counting-crystal-cells-by-symmetry.md#2-fixed-count-table) supplies another way to check it.

### Split off the factor two

For any parent $M$, index $2m$ sublattices with $m$ odd are in rotation-preserving bijection with pairs of sublattices of indices 2 and $m$. Intersect the two to get the new lattice. The two original sublattices sum to $M$ by coprimality, so the quotient of the intersection is the product of the two quotients. Conversely the canonical primary components of the quotient recover the two kernels. The same reasoning works for any coprime pair of indices.

The odd-index choices agree in all three cubic parents, including the rotation action. Indeed $M\subseteq\mathbb Z^3$ has index a power of two, so $M/mM\to\mathbb Z^3/m\mathbb Z^3$ is an isomorphism. Every index $m$ subgroup contains $mM$. This gives the common odd part.

### Seven choices at index two

Each choice is the kernel of a nonzero linear form on $M/2M$, a three-dimensional space over the two-element field. The body-centered list decomposes into one fixed choice and six orientations with a mixed $D_2$ stabilizer. The face-centered list splits into three choices with $D_4$ and four with $D_3$ stabilizers. One direct way to see this uses the perfect pairing between $M_F$ and $M_B$ given by the dot product divided by two. It is integral by parity and unimodular since $2\cdot4/2^3=1$ for its determinant in parent bases. The seven forms on $M_B$ thus correspond to nonzero elements of $M_F/2M_F$, and conversely.

* In $M_F/2M_F$ the parity classes are $000,110,101,011$, each with two lifts. The nonzero lift of $000$ is fixed. The six remaining elements are represented by the vectors $(1,\pm1,0)$ and their coordinate placements up to overall sign. Their stabilizer preserves the edge axis, with two edge half-turns and one face half-turn.
* In $M_B/2M_B$ the nonzero even classes are represented by twice the three coordinate unit vectors. The four odd classes are the four long diagonals, represented by vectors $(\pm1,\pm1,\pm1)$ up to overall sign. These give the stated groups.

Every individual rotation has identical fixed counts on the two lists. A matrix and its inverse transpose have fixed spaces of the same dimension. For a subgroup the intersections of fixed spaces can differ. Here is the full list of unequal **joint** fixed counts, for a specified subgroup of each type. One can read these off by acting on the axes just listed.

| Subgroup | Number of such subgroups | Body-centered fixed | Face-centered fixed | Difference |
|---|---:|---:|---:|---:|
| $D_2$ face | 1 | 1 | 3 | $-2$ |
| $D_2$ mixed | 3 | 3 | 1 | $+2$ |
| Tetrahedral $T$ | 1 | 1 | 0 | $+1$ |
| Full cube $G$ | 1 | 1 | 0 | $+1$ |

For example three perpendicular face half-turns preserve all three face axes but no individual edge axis. A mixed $D_2$ preserves its two edge axes and the perpendicular face axis. Each $D_3$ and $D_4$ fixes one item on each list.

### Which odd choices survive those rotations?

For either kind of $D_2$ the odd-index count is $\tau_3(m)$. In coordinates along the three perpendicular axes, the rotations give independent sign changes once inversion is included. For mixed axes use $(x+y,x-y,z)$, an invertible coordinate change modulo odd $m$. Sign changes and division by two now isolate each coordinate. Hence an invariant subgroup is a product of three coordinate subgroups. Their three indices multiply to $m$. For $T$ or $G$ a cyclic permutation of the axes imposes equality, leaving $c(m)$ choices.

The number of oriented choices with trivial stabilizer is the fixed count for the identity after subtracting all choices with larger stabilizers. Write $\mu(H)$ for the inclusion-exclusion weight on subgroups, with $\mu(1)=1$ and $\mu(H)=-\sum_{K<H}\mu(K)$. This works because for an object fixed by exactly the group $J$ the total weight is $\sum_{H\le J}\mu(H)$. For the four rows above the weights are $2,2,4,-12$. To check them, the cyclic subgroups of prime order have weight $-1$, the three cyclic subgroups of order four have weight zero, $D_3$ has weight 3, $D_4$ has weight zero and $T$ contains three involution subgroups, four third-turn subgroups and one $D_2$. The [full subgroup counts](counting-crystal-cells-by-symmetry.md#2-fixed-count-table) give the last weight.

Multiply each row of the difference table by the number of such subgroups, its weight and its odd fixed count. Divide by 24 because a rotation-free shape has 24 orientations. The result is
$$
 \frac{2(-2+3\cdot2)\tau_3(m)+(4-12)c(m)}{24},
$$
which proves (1). To remove common scales, remove the common divisor of the three entries of a triple. The index changes by its cube exactly as for the cell. Both counts decompose uniquely by this divisor, hence the same identity holds for triples of greatest common divisor one. For a prime power $p^e$ with $e>0$, distributing the exponent across three entries while forcing the minimum exponent to vanish gives $\binom{e+2}{2}-\binom{e-1}{2}=3e$ choices, interpreting the second binomial as zero for $e<3$. Multiply over primes and divide by three for the cyclic order. The only equal primitive triple has product one. This proves (2).

## 3. All volumes and all symmetry types

Here is a stronger algebraic check. Write $n=2^\ell m$ with $m$ odd and put
$$
 J={\bf1}_{\ell=1}c(m),\qquad
 D=\begin{cases}
 0 & \ell=0,\\
 (\tau_3(m)-c(m))/3 & \ell=1,\\
 (2-\ell)\tau_3(m) & \ell\ge2 .
 \end{cases}
$$
For ordinary counts including enlargements, take **face-centered minus body-centered** in this table. In particular the first entry is $f(n)-b(n)$.

| Exact stabilizer | $C_1$ | $C_2$ edge | $D_2$ face | $D_2$ mixed | $D_3$ | $D_4$ | $G$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Shape difference | $-D$ | $3D$ | $D$ | $-3D-J$ | $J$ | $J$ | $-J$ |

All other differences vanish. The row sums to zero. Equality in every column holds at odd indices and at $4m$ for odd $m$. At $8m,16m,\ldots$ the sign of the rotation-free difference reverses relative to $2m$ for $m>1$.

To verify the row, use $x=2^{-s}$, $Z=\zeta(s)$, $V=\zeta(3s)$ in [the fixed-count table](counting-crystal-cells-by-symmetry.md#2-fixed-count-table). The $D_2$ face fixed difference is the coefficient $z$ of $(2x-6x^2+4x^4)Z^3$, the mixed difference is $-z$, and the $T,G$ fixed differences are both the coefficient of $(x^4-x)V$, namely $-J$. All other fixed differences vanish. Expanding $(2x-6x^2+4x^4)/(1-x)^3$ gives coefficient 2 at $\ell=1$ and $12-6\ell$ at $\ell\ge2$. Hence $z=6D+2J$. Descending subgroup inversion gives the table. More explicitly, the exact oriented difference per specified subgroup is $-J$ at $G$, zero at $T$, $J$ at $D_3,D_4$, $z-2J$ at $D_2$ face and $-z$ at $D_2$ mixed. A given edge half-turn is in two $D_3$, one $D_4$ and one mixed $D_2$, giving $z-2J$ at that half-turn. A face half-turn is in three $D_4$, the face $D_2$ and one mixed $D_2$, giving zero. The third- and quarter-turn differences also vanish by the same subtraction. Converting to orbits and using equality of totals gives the row. For the version excluding common scales, use the ordinary coefficient formula and remove all scaled copies by inversion on cube divisors.

## 4. The connection to RH

This pushes the original question beyond a test for an individual prime. Can a sequence of geometrical differences be used to read the zeta zeros? Define
$$
 A(m)=\begin{cases}
 3\big(b_*(2m)-f_*(2m)\big)+{\bf1}_{m=1} &m\ \text{odd},\\
 0&m\ \text{even}.
 \end{cases}
$$
It counts ordered triples of odd integers of product $m$ with no common scale. In $\Re s>1$, writing $Z_o(s)=(1-2^{-s})\zeta(s)$ gives
$$
 \sum_m A(m)m^{-s}=\frac{Z_o(s)^3}{Z_o(3s)}.                        \tag{3}
$$
The cube in the numerator comes from three independent choices. The three in the argument of the denominator comes from dividing **all three by the same number**. This is the same scale change that controls the [higher-dimensional grid measurements](the-same-zero-in-every-dimension.md).

For $X>0$ take
$$
 F(X)=\sum_{i=0}^3(-2)^i\binom3i\sum_m A(m)(1-2^i m/X)_+^3 .
$$
The multiplier $(1-2^{1-s})^3$ removes the entire triple pole at one, including the logarithmic smooth terms. A consequence of [the established RH theorem](https://math.mit.edu/~drew/shortgrh/) is that for every $\epsilon>0$,
$$
 |F(k^3)|\ll_\epsilon k^{1/2+\epsilon},\qquad k=1,2,\ldots.         \tag{4}
$$
Conversely, **either sign alone** of this growth bound implies RH. This equivalence is a proposed derivation about the measurement. It gives no independent proof of RH.

Here are details to make the analytic step checkable. The Mellin transform is
$$
 T(s)=\frac{6(1-2^{1-s})^3}{s(s+1)(s+2)(s+3)}
      \frac{Z_o(s)^3}{Z_o(3s)}.
$$
By [the same zeta bounds and contour argument](the-same-zero-in-every-dimension.md#5-the-continuous-transform), shift from $\Re s=2$ to $1/6+\delta$ under RH with fixed small $\delta>0$. The numerator zetas cost at most $(1+|t|)^{1+3\eta}$ up to constants. The reciprocal zeta costs $(1+|t|)^\eta$ and the powers of two cause no poles in this strip after the cancellation at one. The kernel decays as $|t|^{-4}$. This proves (4) on taking $3\delta\le\epsilon$.

Also
$$
 \sum_{k\ge1}F(k^3)k^{-1-w}=\tfrac13 T(w/3)+H(w),
 \qquad H\text{ holomorphic for }\Re w>0 .
$$
Indeed $\sum_{m\le X}A(m)\le X(1+\log X)^2$ by counting the first two factors first. For $g(t)=F(t^3)t^{-1-w}$ the derivatives through order three satisfy $g^{(j)}(t)\ll_{\mathcal K} t^{2-\Re w-j}(1+\log t)^2$ locally uniformly on compact $w$-sets for $t\ge1$, almost everywhere at order three. The first two derivatives are continuous with locally absolutely continuous second derivative. Euler–Maclaurin through order three gives the holomorphic remainder by [the sparse sampling argument](the-same-zero-in-every-dimension.md#6-why-observations-at-the-sparse-indices-suffice).

If there were a zero $\rho$ right of the critical line at the smallest positive height among such zeros, $\zeta(\rho/3)$ could not vanish, by reflection at smaller height. No elementary factor vanishes at $\rho/3$. Thus the sampled transform has a pole at $w=\rho$ but no positive real pole. Either one-sided bound in (4) contradicts this by applying Landau's principle to $C\zeta(1+w-a)$ plus or minus the sampled transform for $1/2<a<\Re\rho$, choosing $C$ so all coefficients are nonnegative. Under RH every nontrivial zero gives a pole of full order, so this measurement also retains multiplicities in the limiting transform sense.

An elementary equality of totals, a difference revealed by joint rotations, and a bound for an aggregate signal are three different statements. Only the last bound uses RH.
