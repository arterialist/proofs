# Counting a fermion ring from coarse waves

**17 December 2026 · Proposed theorem for review.** In a particular quantum model we derive a way to count particles from repeated measurements with limited spatial resolution. The frequency cutoff can be any fixed positive fraction of the largest count under consideration. The argument gives a logarithmic upper bound on the number of snapshots as the scale grows, with constants depending on that fraction. We make no priority claim. This method does not require RH.

## 1. The physical question

Suppose particles are arranged along a ring and the sensor gives the first few waves of their density. The average is unavailable. That removes the one measurement that would have given the count immediately. The waves are too coarse to resolve the individual particles.

In the model below, once the count exceeds the cutoff, the expected power at *each* available frequency is exactly the same for all candidate counts. Yet combinations of those frequencies remember the count. We predict a drop at a precise index and use the change in neighboring powers to distinguish it from background fluctuations.

There is an arithmetic reason for the weighting. Each combination of frequencies adding up to $m$ can also be read as a list of cycle lengths of a permutation of $m$ objects. The fraction of permutations still available after we block the high frequencies controls the signal. In a large system the same fraction describes how often a whole number has no large prime factor.

This links three counting problems through a common law. It does not identify a gas of particles with the primes. There are specific hypotheses to check before applying the measurement to a real device.

## 2. Model and statement

On a circle of circumference one, use a Slater determinant of $N\ge1$ occupied consecutive plane waves. A simultaneous position measurement gives $z_i=e^{2\pi i x_i}$, $1\le i\le N$, with density
$$
  \frac1{N!}\left|\det[z_i^{j-1}]_{i,j=1}^N\right|^2
$$
against the product of uniform probability measures on the circle. This follows by squaring the normalized determinant. A common frequency shift multiplies rows by phases and leaves the law unchanged. This is the circular unitary ensemble (CUE). See [Cunden, Mezzadri and O’Connell](https://arxiv.org/abs/1705.05932) on the relation to free fermions. For even $N$ the lowest periodic energy can be degenerate. We specify the occupied block.

Set $T_j=\sum_i z_i^j$. We observe, on each independent snapshot,
$$
 Y_j=T_j+\eta_j,\qquad j=1,\ldots,B,
$$
with independent centered circular complex Gaussian errors independent of the particles, of known variances $\mathbb E|\eta_j|^2=\tau_j^2$. Zero variance is allowed. We assume the phases of the modes are available and use the unnormalized density. The constant mode $T_0=N$ is withheld.

Fix $U\ge1$ and $V<\infty$, and suppose
$$
 N\le M\le UB,\qquad \sum_{j=1}^B\tau_j^2/j^2\le V.                    \tag{1}
$$
This includes a fixed absolute RMS error per mode. Define
$$
 a_m=[z^m]\exp\left(-\sum_{j=1}^B Y_j z^j/j\right),\quad
 P_m=[z^m]\exp\sum_{j=1}^B z^j/j,\quad
 H_m=[z^m]\exp\sum_{j=1}^B (1/j+\tau_j^2/j^2)z^j.                   \tag{2}
$$
For a block of snapshots let $R_m=H_m-\mathrm{mean}(|a_m|^2)$ and $J_m=R_m-R_{m-1}$.

**Claim.** The population mean of $J_m$ is zero for $1\le m\le N$ and **exactly $P_{N+1}^2$ at $m=N+1$**, including with the specified noise. Moreover there is a constant depending only on $U,V$ bounding the variance of a single-snapshot $J_m$ for every $1\le m\le M+1$. The probability of an erroneous count can be made at most $\delta$ using
$$
 O_{U,V}\big(\log((M+1)/\delta)\big)
$$
independent snapshots and a median of block means. We give the estimator and a coarse explicit bound below. The constants can grow very rapidly when $B$ is a small fraction of $M$.

The [first numerical test](what-the-blind-ring-reader-counted.md) uses ordinary sample means. The logarithmic guarantee here is for the median procedure. We will also treat a count that changes randomly from snapshot to snapshot.

## 3. Exact signal at the first missing coefficient

Start without noise. The elementary symmetric polynomial of degree $m$ is, up to sign, $[z^m]\prod_i(1-zz_i)$. Taking the logarithm of that product gives (2) with all frequencies. With only the first $B$, write the formal expression in abstract power sums $p_j$ before substituting $T_j$. A partition $\lambda$ of $m$ specifies $r_j$ parts of size $j$, and $z_\lambda=\prod j^{r_j}r_j!$. Expanding the exponential gives
$$
 a_m=\sum_{\lambda\vdash m,\ \lambda_1\le B}
      (-1)^{\ell(\lambda)}\,p_\lambda/z_\lambda,\qquad
 p_\lambda=\prod p_j^{r_j}.
$$

Here are the symmetric-function facts used in the calculation. With the Hall inner product the $p_\lambda$ are orthogonal with squared norms $z_\lambda$ and the Schur functions $s_\mu$ are orthonormal. This follows by expanding the Cauchy identity
$$
 \sum_\mu s_\mu(x)s_\mu(y)=\prod_{i,j}(1-x_i y_j)^{-1}
 =\exp\left(\sum_{j\ge1}p_j(x)p_j(y)/j\right)
$$
in each homogeneous degree with sufficiently many variables. The first equality follows by expanding the determinant of geometric series by Cauchy–Binet and using the Cauchy determinant. In the ring model, Schur functions of more than $N$ rows vanish, and the others remain orthonormal. Indeed their alternant denominators cancel the density, leaving determinants of distinct integer modes. Integrating products of determinants proves orthogonality. These identities also give $\mathbb E|T_j|^2=j$ for $j\le N$. See the [unitary moment formulas](https://www.maths.ox.ac.uk/system/files/media/Haar5.pdf) for related background.

The abstract squared norm of $a_m$ is $\sum_{\lambda_1\le B}1/z_\lambda=P_m$. At $m\le N$ no Schur component disappears. At $m=N+1$ precisely the column $(1^m)$ disappears. Its polynomial is the elementary symmetric function whose power-sum coefficients are $(-1)^{m-\ell(\lambda)}/z_\lambda$. The coefficient of this column in $a_m$ is $(-1)^m P_m$. Thus its squared norm, and the whole deficit at this index, is $P_m^2$.

For later use there is another description of the Schur coefficients. Apply the standard involution $p_j\mapsto(-1)^{j-1}p_j$ and change $z$ to $-z$ in the Cauchy identity. The involution exchanges $s_\mu$ with $s_{\mu'}$, by the dual Jacobi–Trudi identity. The squared coefficient of $s_{\mu'}$ in $a_m$ is consequently
$$
 \left(\det [P_{\mu_i-i+j}]_{1\le i,j\le\ell(\mu)}\right)^2,             \tag{3}
$$
with $P_0=1$ and negative indices zero. This uses the specialization $p_j(y)={\bf1}_{j\le B}$ in the ordinary Jacobi–Trudi formula. It holds whether or not the column restriction is active.

For noise, let $b_l$ be the coefficients obtained by putting only $\eta_j$ in (2). Rotation of the $j$-th noise by $e^{ij\theta}$ preserves its law. Hence $\mathbb E b_l\overline{b_h}=0$ for $l\ne h$, and the complex Gaussian exponential identity gives
$$
 \mathbb E|b_l|^2=[z^l]\exp\sum_{j\le B}\tau_j^2 z^j/j^2 .
$$
The mean powers with noise are the convolution of the clean mean powers with this sequence. The same holds for $H$ relative to $P$. The noise sequence starts at one. This proves the exact first-deficit statement.

## 4. How much of the signal survives

A uniform permutation of $m$ letters has cycle counts $r_j$ with probability $1/z_\lambda$, by counting orderings modulo cycle rotations and exchanges of equal lengths. Thus
$$
 P_m=\Pr(\text{no cycle longer than }B),\qquad
 mP_m=\sum_{j=1}^{\min(m,B)}P_{m-j}.
$$
The recursion follows by looking at the cycle of the first letter. It gives $P_m=1$ for $m\le B$ and $P_m-P_{m-1}=-P_{m-B-1}/m$ thereafter. In particular on $B<m\le2B$, $P_m=1-\sum_{j=B+1}^m1/j$. As $m/B\to u$ with $B\to\infty$ this tends to the Dickman function $\rho(u)$, equal to one on $[0,1]$ and given successively by $u\rho'(u)=-\rho(u-1)$. Indeed the last difference identity gives uniform Riemann-sum convergence on successive intervals of length one by induction. By [Dickman's theorem, reviewed by Granville](https://dms.umontreal.ca/~andrew/PDF/msrire.pdf), $\rho(u)$ also gives the limiting fraction of integers up to $x$ with all prime factors at most $x^{1/u}$ for fixed $u\ge1$. For $u=2$, the surviving fraction is $1-\log 2$ and the first deficit approaches $(1-\log 2)^2$.

We need only a uniform positive lower bound. Put $A=\lceil U\rceil+1$, so $M+1\le AB$. At $m>B$ the recursion includes at least $B/2$ terms with $j\ge\lceil B/2\rceil$, each at least $P_{m-\lceil B/2\rceil}$. Iterating at most $2A$ times gives $P_m\ge p_*=(2A)^{-2A}$ throughout the range. A direct recursion gives much better values in practice.

## 5. Why neighboring differences have bounded variance

This is the step that makes a measurement with many unknown particles potentially feasible. A bound on the fourth moment of one coefficient alone can grow with its index. We control the difference directly.

First omit the noise and write $a_r^0$ for the resulting coefficients, zero at negative indices. For $0\le r,s\le M+1$ define
$$
 D_{rs}=a_r^0\overline{a_s^0}-a_{r-1}^0\overline{a_{s-1}^0}.
$$
We shall prove $\mathbb E|D_{rs}|^2\le C_A$ uniformly. Even $M$ much larger than the true $N$ is allowed under (1).

**Two missing columns.** Define $c_t=[z^t]\prod_i(1-zz_i)$ with $c_t=0$ outside $[0,N]$ and $\Delta=\det[z_i^{j-1}]$. Then
$$
 (c_r\overline{c_s}-c_{r-1}\overline{c_{s-1}})\,\Delta                 \tag{4}
$$
is either zero or, up to sign, a single alternant with exponents
$$
 S\setminus\{N-r,s-1\},\qquad S=\{-1,0,\ldots,N\}.
$$
If either index exceeds $N+1$, or the two omitted exponents coincide, (4) vanishes. To see the formula append the two variables $x^{-1},y$ to the Vandermonde with columns indexed by $S$. By the product formula its determinant is
$$
 (-1)^{N+1}x^{-N}y^{-1}(1-xy)\,\Delta
               \prod_i(1-xz_i)(1-y/z_i).
$$
Extract the coefficient of $x^{-N+r}y^{-1+s}$ instead by expanding along the last two rows. This gives the claimed pair of omitted columns.

**Putting the missing modes back in the calculation.** Factor the truncated exponential as
$$
 \prod_i(1-zz_i)\ \exp\left(\sum_{j>B}T_jz^j/j\right).
$$
This identity is formal. No high mode is needed by the reader. In $D_{rs}\Delta$ choose a list of $p$ positive shifts $j>B$ of total $a\le r$ from the second factor, and $q$ negative shifts of magnitudes $j>B$ of total $b\le s$ from its conjugate. Use ordered lists with coefficient $1/(p!q!\prod j)$ where $j$ here denotes positive magnitude. The remaining factor is (4) with indices $r-a,s-b$. Both $p,q\le A$. It starts with holes
$$
 x=N-r+a,\qquad y=s-b-1.                                             \tag{5}
$$
Multiplying an alternant by $T_j$ is the sum of alternants obtained by shifting one column exponent up by $j$, by expansion in permutations. The conjugate shifts it down. A collision kills that term. Reorder the surviving columns after each step. Each history is specified by the initial holes and the ordered list of moves from an exponent $u$ to an exponent $v$, with $v-u$ its signed shift. Its coefficient has modulus at most $B^{-p-q}$. Every exponent lies between $-1-AB$ and $N+AB$, since the total movement in either direction is at most $AB$.

**Counting pairs of histories.** In the squared norm with integration measure $1/N!$ times product uniform measure, alternants on different final sets are orthogonal and each ordered alternant has norm one. Consider two histories with the same final set. Use primes on variables of the second history and put $d=p+q+p'+q'$. There is a multiset identity
$$
 \{x,y,\text{all }u,\text{all }v'\}
   =\{x',y',\text{all }v,\text{all }u'\}.                              \tag{6}
$$
Indeed both histories start from $S$ minus their holes, and every move removes its source and adds its destination. There are at most $(d+2)!$ possible matchings of the labelled entries. For each matching assign an integer variable to each of its $d+2$ pairs.

We need two independent equations on these variables. Denote the upward and downward move lists of the first history by $P,Q$. Equation (5) gives
$$
 x+\sum_P(u-v)=N-r,\qquad y+\sum_Q(u-v)=s-1.                          \tag{7}
$$
Take also the two primed equations, with their signs reversed. Each matched variable occurs once positively and once negatively among the four equations before combining like terms. Thus the matrix is an incidence matrix on four vertices, one per equation, with loops allowed. Each of the first two vertices has one more positive than negative occurrence. The last two have the opposite imbalance. In a connected component the imbalances must sum to zero. There are at most two components. Hence the rank is at least two, by taking a spanning tree in each component. This works even with empty move lists.

All but two variables can now be chosen in at most $((3A+2)B)^d$ ways. Two independent columns determine the last two uniquely if a solution exists. This counts every nonzero pair of histories, since the holes and directed moves determine the lists and the altered columns. Ignoring forbidden collisions and extra equalities can only enlarge the bound. The product of coefficient bounds is $B^{-d}$. We obtain, for example,
$$
 C_A=(A+1)^4(4A+2)!(3A+2)^{4A}.                                      \tag{8}
$$
The large constant comes from counting matchings without cancellations. Its independence of the size of the system is the useful point.

**Read noise.** With $b_l$ as in Section 3 the noisy difference at index $m$ is $\sum_{a,b=0}^m b_a\overline{b_b}D_{m-a,m-b}$. The expectations of all products $b_a b_d\overline{b_b b_c}$ are nonnegative real numbers. Their generating function in four formal variables is
$$
 \exp\left(\sum_{j\le B}\frac{\tau_j^2}{j^2}
                 (x_1^j+x_2^j)(y_1^j+y_2^j)\right)
$$
by the Gaussian exponential identity. The sum of all coefficients is at most $e^{4V}$. Independence from the signal and Cauchy–Schwarz on the pairs of $D$ give a second moment bound $C_Ae^{4V}$ for the noisy difference. Subtracting the deterministic reference in $J_m$ does not change the variance.

## 6. A uniform count guarantee

Take blocks of at least $16 C_Ae^{4V}/p_*^4$ independent snapshots. At any one index Chebyshev's inequality bounds the probability of a block error of at least $p_*^2/2$ by $1/4$. Use an odd number of blocks at least $8\log((M+1)/\delta)$ and take the median of their $J_m$ values separately at each index. The probability that half or more blocks are bad at a fixed index is at most $\exp(-\#\mathrm{blocks}/8)$ by Hoeffding's inequality. A union bound works even though indices are dependent.

Read the first $m$ whose median exceeds $P_m^2/2$ and return $m-1$. On the simultaneous good event, Section 3 shows that it is exactly $N+1$ that first crosses. No sign assumption at later indices is needed. This proves the claim. The block-size bound is theoretical and much larger than the [sample sizes in the simulation](what-the-blind-ring-reader-counted.md). The direct recurrence $m a_m=-\sum_{j\le\min(B,m)}Y_j a_{m-j}$ uses $O(BM)$ operations per snapshot.

## 7. The boundary for one snapshot

If the candidate counts are strictly below $2B$, in the absence of noise they can be distinguished almost surely from a single snapshot. For each candidate $n<2B$ check whether $|c_j|=|c_{n-j}|$ at every pair of available indices $0\le j,n-j\le B$. For the true count this follows from complementation of subsets of unit complex numbers, and $a_j^0=c_j$ up to $B$. Include also the condition $c_j=0$ for available $j>n$. If $c_B=0$, first return the last nonzero coefficient index, which is correct almost surely since $c_B$ is almost surely nonzero when $N\ge B$. Otherwise $N\ge B$, and every false candidate fails a test almost surely. If $n\le B$, use $|c_n|=1$, which fails at coincident phases for $N>n$ and vanishes for $N<n$. If $n>B$, use $j=B$ and $n-B<B$. For $N\ge B$ the values at coincident phases are binomial coefficients, equal at distinct indices only when their sum is $N$. The exceptional zero sets of nonzero real analytic functions have measure zero under the joint density.

At $N\ge2B$ a single noiseless snapshot cannot almost surely distinguish any two possible such counts. For the first $2B$ positions the Jacobian of the real and imaginary parts of the harmonics has rows proportional to evaluations of $\sin(j\theta)$ and $\cos(j\theta)$, $1\le j\le B$. It has full rank at some distinct positions since the functions are linearly independent. For overlapping laws we need such positions at a common output. If $N>2B$, the regular $N$-gon has output zero and full row rank by discrete Fourier orthogonality. For $N=2B$ that polygon can have a rank loss, but arbitrarily close to it are full-rank configurations, by analyticity of the minor and its nonvanishing somewhere. Their outputs are arbitrarily close to zero. Thus for any two distinct candidate counts at least $2B$, the output laws both have positive densities on some common open set, by the submersion theorem applied off the collisions. This explains the range used in the simulations. If the count itself is given, reconstructing all the positions is a separate question.

## 8. When the count itself fluctuates

Assume a fresh random $N$ at each snapshot, with probabilities $\pi_n$ on a known interval of integers $n_0\le n\le M$, where $n_0\ge B$, $M-n_0\le B$ and (1) holds. We first work without read noise. At $m\le M+1$ and $n<m$ write $r=m-n-1\le B$. The squared norm lost for count $n$ is the sum in (3) over $\mu_1>n$. Such partitions have $\mu_1=m-d$ for $0\le d\le r$.

For $d=0$ the loss is $P_m^2$. For $d>0$ every index of $P$ below the first row in (3) is at most $d$, since the sum of the lower parts is $d$. Thus the entries there are zeros for negative indices and ones otherwise. The second row is all ones. If $\mu_3\ge2$ so is the third, giving zero determinant. It remains to consider $(m-d,b,1^{d-b})$ for $1\le b\le d$, all allowed since $m-d\ge n+1>B$. The remaining rows start with progressively longer strings of zeros. Taking consecutive column differences gives determinant of absolute value $|P_{m-b+1}-P_{m-b}|$.

Put $d_m=P_{m-1}-P_m$. It follows by summing over $d,b$ that for a fixed $n<m$ the expected deficit $R_m$ is
$$
 L_m(n)=P_m^2+\sum_{l=n+2}^m(l-n-1)d_l^2 .
$$
For $m\le n$ it is zero. Taking the difference and averaging over $n$ gives the triangular relation
$$
 \mathbb E J_m=P_m^2\pi_{m-1}
       +\sum_{n=n_0}^{m-2}\pi_n[-2P_m d_m+(m-n-2)d_m^2],
 \qquad n_0+1\le m\le M+1.                                          \tag{9}
$$
Thus the law is identifiable and can be recovered successively. Each row only needs the preceding mass and first moment. With noise, deconvolve the expected differences first by the coefficients of $\exp(-\sum \tau_j^2 z^j/j^2)$. Their absolute sum is at most $e^V$. All earlier expected differences are zero.

Here is a uniform stability bound. Each off-diagonal coefficient in (9) has modulus at most $3/B$, by $d_m\le1/m$, $P_m\le1$ and $m-n-2\le B$. If all input differences have absolute error at most $\epsilon$, the maximum component error in the recovered probabilities is at most
$$
 \frac{e^V\epsilon}{p_*^2}\left(1+\frac{3}{B p_*^2}\right)^B
 \le \frac{e^V\epsilon}{p_*^2}\exp(3/p_*^2).
$$
Indeed each new error is at most $e^V\epsilon/p_*^2$ plus $3/(Bp_*^2)$ times the sum of earlier errors. The second moment bound in Section 5 is uniform also for any mixture. With the same median argument, accuracy $\epsilon$ in maximum component norm with probability at least $1-\delta$ therefore takes at most $O_{U,V}(\epsilon^{-2}\log((M+1)/\delta))$ independent snapshots, for $0<\epsilon<1$. This is an upper bound with poor constants. It does not give a similar guarantee for relative error on rare counts or for the sum of absolute errors without further factors.

The [second protocol](when-the-number-of-particles-changes.md) uses this inversion with ordinary means and without forcing the estimates to be probabilities. The [results and exact finite checks](which-kind-of-noise-breaks-the-count.md) include a missed accuracy target at 65,536 snapshots. Fixed known read noise and random failure to detect individual particles are different models. Formula (9) does not correct the latter.

## 9. What is common with prime products

In [the prime-product calculation](what-changes-at-each-product-length.md), adding up frequencies corresponds to multiplying integer factors. In the ring model, joint powers of the modes are grouped by the sum of their frequencies. At the first forbidden total the loss in the entire matrix of inner products is rank one, since a single Schur column has been removed. The statistic in (2) is the projection of this missing column onto the frequencies the sensor can still see. In fact, among homogeneous polynomials of weighted degree $m$ in the measured clean modes, its relative drop in mean squared modulus from $N\ge m$ to $N=m-1$ is the largest possible. Orthogonal projection and Cauchy–Schwarz give the bound $P_m$ and the projection attains it. This is an optimality statement for this particular loss criterion. It does not establish optimal sample complexity among all readers.

There is a second common feature in the [one-snapshot half-band question for infinite point sets](the-half-band-for-point-patterns.md). It is important to distinguish a realized configuration, a probability distribution inferred over repeated measurements, and the integer count studied here. An answer for one of them does not settle all three.
