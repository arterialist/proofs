# How many primes can the raw dial never show?

**17 December 2026 · Multiscale bound with a rational certificate, for review.** This strengthens the [single-scale test](the-raw-readout.md). It uses [externally checked RH](https://math.mit.edu/~drew/shortgrh/) and finitely checked facts about the zeros. It needs no assumption about rational independence of all the ordinates.

## 1. Result and interpretation

The curve
$$
 F(t)=2\sum_{\gamma>0}\frac{1-\cos(\gamma t)}{\gamma^2}
$$
has corners at every positive logarithm of a prime power by [the rotation formula](where-the-rotations-change-direction.md). Count zeros with multiplicity. The raw dial tries to select $s$ by maximizing $F(s)-(s-y)^2/2$ over $s\ge\log2$, as $y\ge\log2$ varies. A number $m$ is **hidden** if $\log m$ never wins, even in a tie.

**More than 35% of prime weight is hidden.** Here weight means that $p$ receives $\log p/p$, so in the long run each doubling of the scale contributes about the same total weight. For each fixed integer $k\ge1$ we obtain
$$
 \liminf_{X\to\infty}\frac1{\log X}
   \sum_{\substack{p\le X\\p^k\ {\rm hidden}}}\frac{\log p}p
 > 0.3509. \tag{1}
$$
This is different from an assertion about the unweighted fraction below every cutoff. Yet **more than 67.5% of knob positions** in the long run select an actual prime. By [the knob-length argument](the-raw-readout.md#6-which-settings-return-primes) the squares can take up at most $0.6491/2$ of the length in the limit superior, and the higher powers take a vanishing share. The lower limit for primes is at least $0.67545$.

The two statements are compatible. Some corners get a long interval of settings. Others cannot be selected at all. Changing the measurement by subtracting the known background makes every corner accessible again.

## 2. Looking both ways at five distances

If $s$ wins and $s-b$ and $s+a$ are allowed, comparing to those positions and eliminating $y$ gives
$$
 Z_{ab}(s)=\frac{b(F(s+a)-F(s))+a(F(s-b)-F(s))}{ab(a+b)}\le\frac12 . \tag{2}
$$
Take the five distances
$$
 (h_0,\ldots,h_4)=10^{-6}(530,2250,8000,26300,77500).
$$
All 25 choices of $a,b$ must satisfy (2). The initial segment where a comparison may be outside the domain contributes vanishing weight in (1).

Only nine functions are needed. Use in order the pairs $(h_0,h_0)$, $(h_i,h_0)$ and $(h_0,h_i)$ for $i=1,\ldots,4$ in each of the latter two groups. Indeed $(a+b)Z_{ab}$ is a difference of secant slopes, so
$$
 (a+b)Z_{ab}=(a+h_0)Z_{a,h_0}+(h_0+b)Z_{h_0,b}-2h_0 Z_{h_0,h_0}.
$$
Exactly the same identity holds with $Z$ replaced by its slack $1/2-Z$.

Index these nine pairs by $i=0,\ldots,8$. Use positive rational normalizers $d_i$ from the [certificate](../../certificates/prime-birth/visibility_bound.json). Split $d_i Z_{a_i b_i}=X_i+T_i$ after the first 8,192 positive ordinates. Write $L_i=d_i/2-X_i-T_i$. For the nine initial comparisons use $L_i$ as slack. For the others form the linear combinations just displayed, dividing each $L_i$ by $d_i$. Denote these 25 expressions by $L_r^*$. Every winner satisfies $L_r^*\ge0$ for every $r$.

## 3. A polynomial that pays for every visible point

Form two columns
$$
 u=(1,X_0,\ldots,X_8)^\top,\qquad
 v=(1,X_i,\ (X_i X_j)_{i\le j},\ T_i)^\top .
$$
The pairs are in lexicographic order. The larger column has length 64. The certificate supplies a symmetric matrix $P$ of size 64 and 25 symmetric matrices $U_r$ of size 10. All numbers are rational. It proves the polynomial inequalities
$$
 v^\top P v\ge0,\qquad
 v^\top P v\ \ge\ 1+\sum_r L_r^*\,u^\top U_r u,\qquad U_r\succeq0 .\tag{3}
$$
Consequently $v^\top P v$ dominates the indicator of visibility everywhere the comparisons are legal. This avoids needing a limiting law for an indicator with a potentially large boundary.

Here is what the verifier does. It decodes the stored upper triangles by dividing by $10^{12}$. It represents the right side of the second inequality as $v^\top A v$. A term $X_i X_j T_k$, for example, pairs the coordinate $X_i X_j$ with the coordinate $T_k$. Products can have multiple representations. The certificate shifts coefficients between such products using 825 identities without changing the polynomial, and then symmetrizes $A$. It tests positive definiteness of $P$, $P-A$ and every $U_r$ using the exact leading minors after clearing denominators. These 27 tests suffice for (3).

### How the coefficients were found

In exploratory computations let $G$ be the moment upper bound from §4. A matrix $Y$ of moments restricted to the successful comparisons must satisfy $0\preceq Y\preceq G$, the monomial identities and positivity of the matrices corresponding to $L_r^*uu^\top$. Maximizing its constant entry gives a semidefinite relaxation. We tried several sets of distances and solved for dual multipliers with CVXPY and Clarabel. We rounded the entries, added small diagonal cushions and tested the resulting inequalities directly. Search, floating-point convergence and optimality of the chosen distances are irrelevant to the final inequalities. The [checker](../../certificates/prime-birth/check_visibility_bound.py) imports no optimization package.

## 4. Bounding the average of the majorant

Angle brackets denote a long-time average. All series used in (2) converge absolutely and uniformly for these fixed distances. Products have averages obtained by retaining zero frequencies. [Weighted partial summation](the-raw-readout.md#3-from-a-time-average-to-a-count-of-primes) gives exactly the same average for the test function sampled at $s=k\log p$ with the weights in (1).

An ordinate $\gamma$ contributes $c_i(\gamma)\cos(\gamma s)+q_i(\gamma)\sin(\gamma s)$ to the normalized comparison for row $i$. With $(a,b)=(a_i,b_i)$,
$$
 (c_i,q_i)=\frac{2d_i}{\gamma^2 ab(a+b)}
 \big(a+b-b\cos(a\gamma)-a\cos(b\gamma),\
          b\sin(a\gamma)-a\sin(b\gamma)\big).
$$
Its contribution to a covariance matrix for a simple isolated frequency is $(cc^\top+qq^\top)/2$.

The signed sum checks in §5 imply that the first four mixed moments of the $X_i$ are exactly those obtained with independent uniform phases for the first 8,192 terms. Moreover $\langle T_i\rangle=\langle X_jT_i\rangle=\langle X_jX_kT_i\rangle=0$. The last identity uses the separate check against later frequencies. No fourth moments of the tail are required by the choice of $v$.

Construct a matrix $G$ above $\langle vv^\top\rangle$ in the positive-semidefinite order.

* Keep the exact constant, first and second moments of $X$, and their zero third moments. Write $S=\langle XX^\top\rangle$.
* For four factors use $S_{ij}S_{kl}+S_{ik}S_{jl}+S_{il}S_{jk}$. This gives an upper bound in matrix order on the quadratic-coordinate block, even if some individual entries move down. For a real quadratic form, its expected square can be expanded into contributions from phase indices. All mixed terms are unchanged on replacing each independent circle pair with a centered Gaussian of covariance $\tfrac12 I$. For four factors from one phase the squared quadratic form is nonnegative and homogeneous of degree four. The Gaussian has the same uniform direction and twice the fourth radial moment. Thus the change in the expected square is nonnegative. The displayed formula follows by expanding Gaussian fourth moments.
* Use the exact zero entries adjoining the tail. For its covariance use the sum over the remaining verified ordinates up to $A=74921$, plus the diagonal upper bound below.

Write $m_\gamma$ for the multiplicity of a distinct height above $A$. The [multiplicity estimate](the-raw-readout.md#5-what-the-numerical-check-has-to-prove) gives $m_\gamma\le4\log\gamma$. The zero-mass identity with the measured part removed gives $\sum_{\gamma>A}m_\gamma/\gamma^2<0.0000221$ on the positive side. Put $e_i=d_i/(a_i b_i)$. The coefficient pair above has Euclidean length at most $4e_i/\gamma^2$. Therefore the unmeasured contribution to the variance in any real direction $z$ is at most
$$
 8\sum_{\gamma>A}\frac{m_\gamma^2}{\gamma^4}
     \left(\sum_i|z_i|e_i\right)^2
 \le 32\frac{\log A}{A^2}\cdot0.0000221
       \left(\sum_i e_i\right)\sum_i e_i z_i^2 .
$$
This gives the claimed diagonal matrix, with no independence assumption in the tail.

Finally $P\succeq0$ implies
$$
 \langle v^\top P v\rangle\le {\rm tr}(PG)<0.6491 .
$$
The computed interval is inside $(0.64907242,0.64907246)$. Applying (3) to the prime-weighted average and using total weight $1+o(1)$ proves (1).

## 5. Numerical checks and scope

The [zero-isolation procedure](reading-a-thousand-steps-from-zeros.md#5-checking-the-source-and-reproducing-the-run) confirms all 100,000 positive ordinates through $A$ in disjoint intervals of radius $4\cdot10^{-9}$. The verifier refines the first 19,000 with Arb. It rounds to units of $10^{-14}$ with verified enclosures. Height 19,000 in this ordering exceeds twice the 8,192nd height. The following list of **67,127,864** positive forms is checked for coincidences.

1. The first 19,000 individual heights.
2. All unordered sums of two of the first 8,192, including doubles.
3. All positive differences of two of the first 8,192.

The smallest separation of the rounded forms is 2,891 units, above the required 2. A nontrivial signed relation with at most four terms from the first group of 8,192 would give a coincidence or a zero form, after cancellation and rearrangement. In particular three against one becomes a sum against a difference. A signed pair from that group matching a later height is covered too. Repeated indices in the moments are allowed. The covariance calculation uses the original enclosures, with 128 bits of working precision. Leading minors are checked in integer arithmetic.

Using Python with NumPy and python-flint 0.9.0, download [Odlyzko's first table](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros1.gz) into the repository root as `zeros1.gz` or substitute a local path. Run

~~~sh
python3 certificates/prime-birth/check_visibility_bound.py zeros1.gz
~~~

The full run repeats the isolation and resonance checks. The sorted array alone takes about 537 MB. After the full checks, `--reuse-frequency-check` skips those two steps. It still checks the table digest, rational inequalities and covariance estimates. The published computation used the full run. This is a reproducible numerical certificate accompanying a mathematical argument. It has not been formally verified or independently refereed.
