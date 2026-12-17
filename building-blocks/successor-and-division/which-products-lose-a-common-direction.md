# Which products lose a common direction?

**17 December 2026 · Calculation for review.** A finite matrix formula gives the [first prime-product correction](what-changes-at-each-product-length.md) and the extra terms tested in the [sixth-moment experiment](a-sign-change-in-the-sixth-moment.md). The finite identities concern the ideal unitary ensemble. Their use for zeta zeros in the limit requires the full GUE conjecture. The gap model for finite heights is a further heuristic.

We use established Schur orthogonality, Bernstein's row operators and inclusion-exclusion on the occupied sites of a partition. See [Bernstein's formula](https://link.springer.com/content/pdf/10.1023/A%3A1008732003019.pdf#page=13) and [Borodin and Okounkov](https://arxiv.org/abs/math/9907165) for related determinant expansions. For the wider restricted-correlation problem and earlier calculations, see [Demjan and Snaith](https://arxiv.org/abs/2412.11662). We claim no priority. The aim is to see where the signs, weights and observation thresholds come from in one counting argument.

## 1. A finite question about waves

Take the [ring of $N$ particles](counting-a-fermion-ring-from-coarse-waves.md#2-model-and-statement) or, equivalently, the eigenvalues of a Haar unitary of size $N$. Write $T_j=\sum_{a=1}^N z_a^j$. For two labelled lists of positive integer frequencies $\alpha,\beta$ with a common total $m$, compare
$$
 \mathbb E\left[\left(\prod_{a\in\alpha}T_a\right)\overline{\left(\prod_{b\in\beta}T_b\right)}\right]
$$
with the answer using independent circular complex Gaussians of variances $j$ in place of $T_j$. Unequal totals give zero in both models by rotation. Let $D_N(\alpha,\beta)$ be the Gaussian answer minus the unitary answer. The Gaussian answer is zero for different multisets and equals $\prod_j j^{r_j}r_j!$ for identical multisets with multiplicities $r_j$.

For the **first crossing** assume every sum obtained by removing a single part from either list is at most $N$. Then
$$
 D_N(\alpha,\beta)=(-1)^{|\alpha|+|\beta|}(m-N)_+,                      \tag{1}
$$
where $|\alpha|$ denotes the number of entries. For fixed total the matrix has rank at most one. This includes arbitrary repetitions and different lengths.

For the **next range** assume all individual parts are at most $N$ and removing any two parts from either list leaves sum at most $N$. Write $t=m-N$. The answer is $(-1)^{|\alpha|+|\beta|}$ times
$$
\begin{split}
 &t_+-\sum_{a\in\alpha}(t-a)_+-\sum_{b\in\beta}(t-b)_+
     +\sum_{a\in\alpha,b\in\beta}(t-a-b)_+\\
 &\hspace{24mm}+\sum_{a\in\alpha,b\in\beta,\ a=b}a(t-a)_+ .             \tag{2}
\end{split}
$$
In particular (2) covers **all triples on both sides with each part at most $N$**, including totals larger than $2N$. Terms in the last sum count pairs of labelled positions. At $N=5$ and $\alpha=\beta=(4,4,4)$, the five terms are $7,-9,-9,0,108$, giving deficit 97 from a Gaussian moment of 384. Keeping just the first term would give 7.

## 2. The exact loss and its successive bounds

Use power-sum monomials $p_\alpha$ and the Hall inner product as in [the ring calculation](counting-a-fermion-ring-from-coarse-waves.md#3-exact-signal-at-the-first-missing-coefficient). Apply the involution $p_j\mapsto(-1)^{j-1}p_j$ to each monomial and call the result $F_\alpha$. Schur rows and columns interchange under this involution. Consequently
$$
 D_N(\alpha,\beta)=\sum_{\mu\vdash m,\ \mu_1>N}
       \langle F_\alpha,s_\mu\rangle\langle s_\mu,F_\beta\rangle.       \tag{3}
$$
The identity extends by linearity and conjugate linearity. In particular the defect is positive semidefinite **as a matrix**, though individual terms away from its diagonal can have either sign.

Represent a partition by the strictly decreasing occupied sites $x_i=\mu_i-i+1$ for $i\ge1$, including trailing zero parts. Put $q_N(\mu)=\#\{i:x_i>N\}$. Write $D_N^{[r]}$ for (3) with weight $\binom{q_N(\mu)}r$ in place of the indicator of $\mu_1>N$. Inclusion-exclusion gives
$$
 D_N=\sum_{r\ge1}(-1)^{r+1}D_N^{[r]} .                                \tag{4}
$$
Every term before its sign is positive semidefinite. Partial sums ending in an odd number of terms are upper bounds on every quadratic form, and even ones give lower bounds, by the ordinary alternating binomial sum at each $\mu$. Term $r$ vanishes for $m<r(N+r)$, since $x_r>N$ would require the first $r$ rows to have length at least $N+r$. The rectangle attains that threshold in the full space. Thus the first term is automatically exact at $m<2(N+2)$. We shall see why it can stay exact even longer on particular lists.

## 3. A formula using just matches and finite differences

Choose a partial matching $\mathcal M$ of the two lists, matching equal frequencies across the lists and using each labelled entry at most once. Let $s_{\mathcal M}$ be the sum of one copy of each matched frequency, $w_{\mathcal M}$ their product and $U_{\mathcal M}$ the combined list of unmatched frequencies. Include the empty matching with weight one. Put $\Delta_a h(t)=h(t)-h(t-a)$, $h(t)=t_+$. At every total,
$$
 D_N^{[1]}(\alpha,\beta)=(-1)^{|\alpha|+|\beta|}
 \sum_{\mathcal M}w_{\mathcal M}
 \left(\prod_{a\in U_{\mathcal M}}\Delta_a\right)h(m-N-s_{\mathcal M}).
                                                                         \tag{5}
$$

Let $H(z)=\sum h_j z^j=\exp\sum p_i z^i/i$ and $E(z)=\sum e_j z^j=\exp\sum(-1)^{i-1}p_i z^i/i$, with $h_j,e_j$ the complete and elementary functions. Superscript $\perp$ denotes the Hall adjoint of multiplication. Bernstein's row operator is
$$
 B_l=[z^l] H(z)E^\perp(-1/z).
$$
It sends $s_\nu$ to the alternant with first row $l$ prepended to $\nu$, interpreted by the Jacobi–Trudi determinant. To see this, multiply the generating operators at $z_1,\ldots,z_r$ and apply them to one. Commuting $E^\perp(-1/z_i)$ past $H(z_j)$ supplies $1-z_j/z_i$, since $p_k^\perp=k\partial_{p_k}$. The product of these factors times $\prod H(z_i)$ is the generating determinant for Jacobi–Trudi. Extracting successive coefficients proves the assertion.

In occupied-site notation this operation places a site at $l$ and shifts the remaining sites down by one. Repeated sites give zero and sorting gives the sign. For $l>N$ the map on the nonzero outputs is one-to-one, since one can remove $l$ and shift the rest up by one. Thus $B_l B_l^\perp$ is the orthogonal projection onto partitions with site $l$. It follows that
$$
 D_N^{[1]}(\alpha,\beta)=\sum_{l>N}
              \langle B_l^\perp F_\alpha,B_l^\perp F_\beta\rangle.
$$
For $l_1>\cdots>l_r>N$ use $B_{l_1}B_{l_2+1}\cdots B_{l_r+r-1}$ in the same formula and sum over these strictly decreasing lists to obtain $D_N^{[r]}$. Each specified set of occupied sites is counted once.

To evaluate the first term, temporarily omit the sign of the involution. For $l>N$ set $d=m-l$. Write $a_I=\sum_{i\in I}\alpha_i$. Translating each $p_j$ by $z^j$ with $H^\perp(z)$ gives
$$
 B_l^\perp p_\alpha=
   \sum_{I\subseteq\{1,\ldots,|\alpha|\},\ a_I\le d}
      (-1)^{d-a_I} e_{d-a_I}\prod_{i\in I}p_{\alpha_i}.                 \tag{6}
$$
Take the inner product of (6) with its counterpart for $\beta$. To see the individual contractions, use
$$
 \left\langle E(-x)\prod_{i\in I}p_{\alpha_i},
          E(-y)\prod_{j\in J}p_{\beta_j}\right\rangle
 =\frac{1}{1-xy}\sum_{\mathcal M:I\leftrightarrow J}
 w_{\mathcal M}\prod_{i\in I\ \mathrm{free}}(-y^{\alpha_i})
                \prod_{j\in J\ \mathrm{free}}(-x^{\beta_j}).
$$
The identity is formal with real coefficients in $x,y$. It follows by repeatedly moving one $p_a$ across the inner product. Its adjoint either differentiates $E(-y)$, producing $-y^a$, or removes a matching $p_a$ with factor $a$. After extracting $x^{d-a_I}y^{d-b_J}$ the geometric series contributes one if $d\ge a_I+b_J-s_{\mathcal M}$ and zero otherwise. Summing over $0\le d<m-N$ gives $(m-N-a_I-b_J+s_{\mathcal M})_+$. For a fixed matching we must include its matched entries in $I,J$ and may choose any of the remaining entries at a minus sign each. This is precisely the finite difference in (5). Restoring the involution gives the displayed sign.

Under the first-crossing hypothesis, no nonempty $I$ can occur in (6). The result is a multiple of $e_d$, and the only occupied site above $N$ for a contributing partition is its first. Indeed $B_l$ on a column of length $d$ produces the hook $(l,1^d)$. This gives (1).

Under the next hypothesis, only empty sets and singletons can occur in (6). Every Schur shape appearing in $p_a e_{d-a}$ has first row of length at most $a+1\le N+1$. To check this, expand $p_a$ in degree $a$ Schur functions and multiply by a column using the vertical-strip rule. The latter also follows by multiplying the alternant numerator by the elementary polynomial, increasing a subset of the distinct exponents by one. Since $l>N$, the prepended row is at least as long as this first row. Hence $B_l$ produces a shape with second row at most $N+1$ and thus only one occupied site above $N$. In both cases this shows there are no omitted multi-site losses. Restricting (5) to empty sets and singletons now gives (2).

## 4. Triples from ordinary primes

For a real smooth $W$ compactly supported in $(0,1)$ put
$$
 v=\int uW(u)^2\,du,\quad C_j=W^{*j},\quad
 J_j(t)=\int W(u)C_j(t+u)\,du,\qquad
 \mathcal R(f)=\int(t-1)_+ f(t)\,dt.
$$
Use $W\ne0$. On the ring form $B_N=N^{-1}\sum_{a>0}W(a/N)T_a$. As $N\to\infty$ its variance tends to $v$. Relative to an independent complex Gaussian of the same variance, the normalized fourth- and sixth-moment losses tend to
$$
 D_2=\frac{\mathcal R(C_2^2)}{v^2},\qquad
 D_3=9D_2+\frac{\mathcal R(C_3^2-6C_2J_3+9J_2^2)}{v^3}.                  \tag{7}
$$

For the fourth moment apply (1) and sum at fixed total. For the sixth moment take triples on both sides of (2). The common total divided by $N$ is $s$. The whole-product term gives $\mathcal R(C_3^2)$. Removing a part $u$ on one side leaves a sum $t=s-u$ of two other parts. The unaltered side still has sum $t+u$, giving $C_2(t)J_3(t)$, with six negative choices. Removing one on each side gives nine choices and two factors $J_2(t)$ with $t=s-u-w$. Matching equal parts gives the integral of $uW(u)^2$ times $\mathcal R(C_2^2)$ with nine choices. These are ordinary Riemann sums. In the matched term the extra frequency factor in (2) balances the loss of one free index. No coincidences need to be removed by hand.

To pass to the sine process, scale the ring to circumference $N$. Its projection kernel with respect to length is $N^{-1}\sum_{a=0}^{N-1}e^{2\pi ia(x-y)/N}$. On compact sets this converges, up to phases that cancel in determinants, to the sine kernel. The correlation determinants are at most one by the Gram bound. The wave in $B_N$ is the periodization of $\widehat W$ up to reflection, by Fourier inversion. On the centered circle its tails have a uniform rapid-decay bound in distance from zero. Expanding fixed moments by equal indices and using these bounds proves moment convergence to the corresponding sine-process statistic.

Consequently the [explicit-formula and moment argument](what-changes-at-each-product-length.md#4-what-the-zero-conjecture-supplies) transfers (7) to ordinary prime sums **under full GUE**. A fixed smooth time weight, or the normalized sixteenth power of the sine on the stated time interval, gives the same limiting value. Removing exact prime-product matches at finite height gives the same limits since their normalized contributions tend to $2$ and $6$. Subtracting $9D_2$ leaves a signed expression, and the sign can depend on the window. Equation (7) explains the [advance forecast](a-sign-change-in-the-sixth-moment.md). Replacing the ramp by a model of the gaps is a separate prediction.

## 5. Exact finite checks

Run [check_mode_products.py](../../certificates/prime-birth/check_mode_products.py) with the Python standard library. It computes the Schur coordinates from determinants by moving exponents, independently of (5), and compares all pairs of partitions of each total from 1 through 12 across sizes 1 through the total. For (5) it groups equal matched parts by multiplicities. The calculation verified 70,292 first-term identities, including 49,161 cases below the automatic second-site threshold. It checked 13,602 instances of (1) and 20,384 of (2), with overlap. Finite checks are safeguards for the algebra and indexing. They do not establish the zeta conjecture.
