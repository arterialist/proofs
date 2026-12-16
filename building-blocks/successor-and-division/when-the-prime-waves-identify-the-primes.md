# When the prime waves identify the primes

**17 December 2026 · Research draft for review.** This is a proposed rigidity theorem for discrete Beurling primes. It uses the proved classical Riemann hypothesis, as recorded in the [MIT checks of the shortened proof](https://math.mit.edu/~drew/shortgrh/) and in the [separate checks of the extended result](https://math.mit.edu/~drew/erh/). The arguments below have not been independently refereed or formally verified. No priority claim is intended.

## 1. What the result would mean

Start with the integers in order. The list of numbers you need to introduce as new building blocks under multiplication is exactly the primes. Now hide that list. Allow real building blocks bigger than one. Imagine you know only these two things.

1. The count of **all products** keeps time with the integers, with bounded error on average in the precise sense below.
2. Over sufficiently long ranges you can find almost all the ordinary zeta zeros among the new zeros, with small errors in position. Extra zeros cost nothing.

Then the ordinary building blocks are forced, down to their exact positions, if the average rate of the count is one. This includes every small prime, even if all the low frequencies were omitted. No symmetry equation or rule for adding generalized integers is imposed.

The second test is demanding. Having every zero on the critical line says where to search for the waves. It does not specify the individual frequencies. And a test reaching arbitrarily high frequencies cannot be replaced here by a finite observation. The proof explains how an integer constraint can turn asymptotic agreement into exact recovery.

## 2. Definitions and statement

Let $Q$ be a locally finite multiset of real numbers greater than one tending to infinity. Count each finite vector of nonnegative integer exponents once, including the empty vector. Write $\mathcal N_Q$ for the resulting counting measure of products and $N_Q(x)$ for its mass through $x$. Let $P$ be the ordinary primes, with $N_P(x)=\lfloor x\rfloor$. Suppose $a>0$ and
$$
E(x)=N_Q(x)-ax,\qquad
\int_1^X |E(x)|^2\,\frac{dx}{x}\ll 1+\log X . \tag{1}
$$
In particular bounded error suffices. All logarithms are natural. The Dirichlet series
$$
Z_Q(s)=\int_{1^-}^\infty u^{-s}\,d\mathcal N_Q(u)
=\prod_{q\in Q}(1-q^{-s})^{-1}
$$
converges absolutely for $\Re s>1$. Integration by parts gives
$$
Z_Q(s)=\frac{as}{s-1}+s\int_1^\infty E(x)x^{-s-1}\,dx. \tag{2}
$$
Indeed (1) and monotonicity give $N_Q(x)=O(x)$ by averaging over $[x,2x]$. Cauchy–Schwarz on the log axis continues the last integral holomorphically to $\Re s>0$. The pole at one is simple.

List every nontrivial ordinary zeta zero $\rho=1/2+i\gamma$, with multiplicity. Use positive heights. Pair some or all of them, one-to-one, with zeros $\rho'$ of $Z_Q$ in the open right half-plane, again counting multiplicities. Each $\rho$ costs
$$
c(\rho)=
\begin{cases}
\min(1,|\rho-\rho'|)&\text{if paired},\\
1&\text{if unpaired}.
\end{cases}
$$
Unused zeros of $Z_Q$ are free. Define the condition
$$
\liminf_{T\to\infty}\frac1{\log T}
\inf_{\text{pairings for }0<\gamma\le T}
\sum_{0<\gamma\le T}\frac{c(\rho)}{\gamma}=0. \tag{3}
$$
The pairings may vary with $T$. A sufficient case is a single pairing with $\sum_{0<\gamma\le T}c(\rho)=o(T)$ by partial summation. For example, one may miss $o(T)$ zeros through height $T$ and pair the rest within $o(1/\log(2+\gamma))$ as $\gamma\to\infty$. Exact inclusion except at finitely many zeros is a special case. Condition (3) also allows arbitrarily long stretches on which the comparison is poor, provided their accumulated cost is negligible on a subsequence as indicated.

**Theorem.** Under (1), condition (3) holds if and only if $Q$ is obtained from $P$ by a finite number of the following operations at distinct primes.

* Remove $p$ entirely.
* Replace $p$ by $p^{1/k}$ for an integer $k\ge2$.

In that case the discrepancy $E$ is bounded pointwise and **all** zeros in the open right half-plane agree with multiplicities. If $a=1$ then $Q=P$.

Thus in the class (1), every other system incurs strictly positive lower limiting cost in (3). This is a qualitative separation for each fixed system. It gives no universal numerical constant.

**Two examples.** Deleting 2 gives the odd integers and $a=1/2$. Replacing 2 by $\sqrt2$ gives all integers and all $\sqrt2$ times the integers, so $a=1+1/\sqrt2$. Neither change alters the interior zeros. The normalization of the clock matters.

## 3. A band on which both tests are good

Take $T\to\infty$ along a subsequence from (3), choose a pairing of cost $o(\log T)$ before the normalization, and set $\sigma=1/\log T$. Discard matches at distance greater than $1/8$, multiplying the cost by at most 8. By (2) and Plancherel,
$$
\int_1^\infty |Z_Q(\sigma+it)|^2\,\frac{dt}{t^2}\ll \log T . \tag{4}
$$
In fact the transformed function is $E(e^u)e^{-\sigma u}$ on $u\ge0$, of squared norm $O(1/\sigma)$ by integrating (1) against the exponential weight. The pole term is harmless for $t\ge1$.

Among dyadic $U$ with $\sqrt T\le U$ and $3U\le T$, there is a sequence with
$$
\int_U^{2U}|Z_Q(\sigma+it)|^2\,\frac{dt}{t^2}\ll1,
\qquad D_U=\sum_{U/2\le\gamma\le3U}c(\rho)=o(U). \tag{5}
$$
There are $\asymp\log T$ choices. A fixed positive fraction have the first bound by (4), after choosing a sufficiently large constant. The sum of $D_U/U$ over all choices is $o(\log T)$ by bounded overlap. Take the best of the first group for the second bound.

Write $H=Z_Q/\zeta$. On this band one has the uniform estimate
$$
\frac1U\int_U^{2U}|H(\sigma+it)|^{4/3}\,dt\ll 1. \tag{6}
$$
Here are details of the zeta estimates needed for (6). RH and the logarithm of the Euler product at $2+it$ give
$$
|\zeta'(v+it)/\zeta(v+it)|\ll\log U\qquad(7/8\le v\le2,\ U\le t\le2U).
$$
For instance take a zero-free disc of radius $11/8$ centered at $2+it$, use the polynomial upper bound for $|\zeta|$ from (2) with $Q=P$, and apply Borel–Carathéodory and Cauchy to the analytic logarithm on smaller concentric discs. The same reasoning gives a polynomial bound for $1/\zeta$ down to $v=3/4$ by using an intermediate radius strictly larger than $5/4$. The classical functional equation and Stirling's estimate give
$$
\frac1{|\zeta(\sigma+it)|}\ll
\frac{U^{\sigma-1/2}}{|\zeta(1-\sigma+it)|}
\ll \frac{U^{-1/2}}{|\zeta(1+\sigma+it)|}. \tag{7}
$$
The real shift $2\sigma$ costs only a bounded factor since $\sigma\log U\le1$.

The fourth moment of $1/\zeta(1+\sigma+it)$ on the band, divided by $U$, is bounded. To see this directly, square the reciprocal series. Its coefficients are bounded by the divisor function $d(n)$. Majorize the band by a fixed nonnegative Schwartz weight $w(t/U)$ with compactly supported Fourier transform, for instance the squared modulus of the inverse transform of a sufficiently narrow smooth bump, rescaled to dominate 1 on $[1,2]$. Only pairs with $|\log(m/n)|\ll 1/U$ survive. The inequality $2|bc|\le |b|^2+|c|^2$ bounds the normalized integral by
$$
C\sum_{n\ge1}\frac{d(n)^2}{n^{2+2\sigma}}(1+n/U)
\ll 1+U^{-1}\zeta(1+2\sigma)^4\ll1 .
$$
We used $d(n)^2\le d_4(n)$, checked on prime powers. Apply Hölder to (7), with $Z_Q/\sqrt U$ in normalized $L^2$ by (5) and the reciprocal in $L^4$. This proves (6).

## 4. Moving the contour despite imperfect agreement

For $\Re z>\sigma$ put
$$
b_z(s)=\frac{s-z}{s+\overline z-2\sigma}.
$$
It has modulus one on $\Re s=\sigma$ and at most one to the right. For every ordinary zero with $U/2\le\gamma\le3U$ insert a factor in a finite product $R$.

* If unmatched, insert $b_\rho(s)$.
* If matched, put $\delta=|\rho-\rho'|$ and insert
$$
\frac{b_\rho(s)}{b_{\rho'}(s)}
\exp\!\left(-\frac{C_0\delta}{s+1-i\gamma}\right). \tag{8}
$$

Here $C_0$ is a sufficiently large absolute constant. At an exact match the factor is 1. Each new pole of (8) to the right of $\sigma$ is paid for by an actual zero of $Z_Q$. Every pole of $H$ in the rectangle $\sigma\le\Re s\le2$, $U\le\Im s\le2U$ is canceled in $R H$, including in the case of overlapping zeros with multiplicity. The estimates below concern the product of the two functions.

Two simple facts control the multiplier.

**Left and right edges.** We have $|R|\le1$ on $\Re s=\sigma$ and on $\Re s=2$. On the left this follows from the modulus identity. On the right, at $s=2+it$,
$$
|\log |b_\rho(s)|-\log |b_{\rho'}(s)||\le C\,\delta/(1+(t-\gamma)^2).
$$
Indeed for $z=x+iy$ the logarithm is half the difference of the logs of $(2-x)^2+(t-y)^2$ and $(2+x-2\sigma)^2+(t-y)^2$. Its two first derivatives in $x,y$ have the claimed decay for $3/8\le x\le5/8$. The real part of $1/(s+1-i\gamma)$ is $3/(9+(t-\gamma)^2)$ there. This proves the assertion for large enough $C_0$.

Moreover
$$
\int_{\mathbb R}|1-R(2+it)|^2\,dt\ll D_U . \tag{9}
$$
For fixed $U$, $R$ is holomorphic on and to the right of this line, with $R(s)=1-A/s+O_U(|s|^{-2})$ at infinity. Each unmatched factor contributes $2(\Re\rho-\sigma)$ to $A$. A match contributes $2(\Re\rho-\Re\rho')+C_0\delta$. Thus $A$ is real with $|A|\ll D_U$. Closing to the right on a semicircle gives $\int_{\mathbb R}\Re(1-R(2+it))\,dt=\pi A$. Use $|1-R|^2\le2\Re(1-R)$ on the line. This avoids summing the absolute values of long phase tails.

**Horizontal edges.** We need only a uniform bound $|R(s)H(s)|\ll U^{C_1}$ throughout the rectangle for a fixed $C_1$. Here is a justification which allows zeros on a proposed path of integration.

The number of ordinary zeros with $|\gamma-t|\le1$ is $O(\log U)$ for heights comparable to $U$. Apply Jensen's formula at $2+it$ with outer radius strictly between $\sqrt{13}/2$ and 2 and an inner radius still exceeding $\sqrt{13}/2$. Use RH, (2) for $P$, and the Euler lower bound at the center. Thus uniformly for $U\le t\le2U$,
$$
\sum_{U/2\le\gamma\le3U}(1+|t-\gamma|^2)^{-1}\ll\log U .
$$
In $\sigma\le\Re s\le1/4$ each inverse factor $1/b_{\rho'}$ has positive log modulus $O((1+|t-\gamma|^2)^{-1})$ since $\Re\rho'\ge3/8$. The other factors apart from $H$ have modulus at most one. The polynomial bound for $H$ follows from (2), (1) and the functional equation using the polynomial reciprocal bound on $\Re s\ge3/4$ up to 2, as in §3. In particular $1/\sigma\ll\log U$.

For $1/4\le\Re s\le2$ take a disc centered at $2+it$ of radius between $1.80$ and $1.90$, with $U$ large enough that $\sigma<0.05$. The product $R H$ is holomorphic in the disc, since all ordinary zeros there were included. On the boundary $\log^+|Z_Q|=O(\log U)$ by (2). The circular mean of $\log^-|\zeta|$ is $O(\log U)$ by Jensen's lower bound and the upper bound for $\log^+|\zeta|$. For each inverse factor $1/b_{\rho'}$ the circular mean of its positive log modulus is $O((1+|t-\gamma|^2)^{-1})$. For $|t-\gamma|\ge5$ this follows by the squared-distance formula. At bounded distance use the uniform upper bound for the numerator and Jensen's lower bound for the mean log distance to $\rho'$, at least the log radius. All singularities on the circle are integrable. Applying the Poisson bound for the subharmonic function $\log^+|R H|$ on the inner disc of radius $7/4$ gives the required polynomial bound.

## 5. Why the integer coefficients have to stop

In $\Re s>1$ write
$$
H(s)=\sum_{\lambda} A_\lambda\lambda^{-s},
\qquad \mathcal A=\sum_{\lambda}A_\lambda\delta_\lambda
=\mathcal N_Q *_\times \sum_{n\ge1}\mu(n)\delta_n . \tag{10}
$$
Here $*_\times$ multiplies locations and convolves masses. The support is locally finite, the coefficients are integers, and $A_1=1$. The series converges absolutely on the right.

Select any $m$ **distinct** support points $\lambda_j$ and choose $\epsilon_j=\operatorname{sgn}A_{\lambda_j}$. Define $F(s)=\sum_{j=1}^m\epsilon_j\lambda_j^s$. Choose a fixed integer $k>C_1+2$ and a polynomial
$$
w(v)=c_k(v-1)^k(2-v)^k,\qquad \int_1^2 w(v)\,dv=1.
$$
It is nonnegative on $[1,2]$. Apply Cauchy's theorem to $R(s)H(s)F(s)w(s/(iU))$ on the rectangle, dividing the vertical integrals by $U$. Along its horizontal sides the weight is $O_k(U^{-k})$, and $F$ is bounded for this fixed test. Hence the two upward vertical integrals with respect to $dt/U$ differ by $o(1)$.

On the right, (9) and (5) permit replacing $R$ by 1 at cost $o(1)$ since $F$ is fixed and $H$ bounded there. The weight can be replaced by $w(t/U)$ at cost $O_F(1/U)$. Absolute convergence and ordinary oscillatory integration give the limit
$$
\sum_{j=1}^m |A_{\lambda_j}|.
$$
The order of limits matters. The finite test is fixed while $U$ goes to infinity, so no minimal separation uniform in the test is needed.

On the left $|R|\le1$. By (6) and Hölder the upper limit of the absolute integral is at most
$$
C \limsup \left(\frac1U\int_U^{2U}|F(\sigma+it)|^4\,dt\right)^{1/4}
\le C m^{3/4}.
$$
Indeed $\|F\|_\infty\le m+o(1)$ there, and the normalized second moment tends to $m$ by orthogonality at fixed distinct frequencies and $\sigma\to0$. The constant $C$ is independent of the finite test. Since nonzero integers have modulus at least one,
$$
m\le\sum_{j=1}^m|A_{\lambda_j}|\le C m^{3/4}.
$$
There is a fixed upper bound on $m$. Thus $H$ is a **finite** Dirichlet polynomial. This is the point at which counting complete occurrences, with no arbitrarily small fractional masses, becomes decisive.

## 6. From finitely many coefficients to the exact list

Call the ordinary primes missing from $Q$ the set $D$. Cancel one copy of every ordinary prime retained in $Q$ and call the remaining multiset $B$.

Let $S$ be the finite support from (10) with 1 removed. The formal logarithm of $H$ has support in the multiplicative monoid generated by $S$. This is legitimate coefficient by coefficient since the least nonunit location exceeds one, or by absolute convergence far to the right. On the Euler product side this logarithm is
$$
\sum_{j\ge1}\frac1j\left(\sum_{q\in B}q^{-js}-\sum_{p\in D}p^{-js}\right).
$$
Möbius inversion in $j$ expresses the difference of the two first-power sums as $\sum_{j\ge1}\mu(j)\log H(js)/j$. Thus every member of $D$ and $B$ belongs to that monoid. In particular $D$ is finite, since the logs of distinct ordinary primes are linearly independent over the rationals and $\log S$ spans a finite-dimensional space.

After cancellation we have
$$
\prod_{q\in B}(1-q^{-s})^{-1}
= H(s)\prod_{p\in D}(1-p^{-s})^{-1}. \tag{11}
$$
The coefficients on both sides agree by uniqueness on $\Re s>1$ (successively isolate the least remaining location as $s\to+\infty$). The right-hand expansion now converges absolutely for every real $s>0$, so the nonnegative series on the left does too. Near $s=0^+$ its size is $O(s^{-|D|})$. Any $|D|+1$ labels in $B$ would already force faster growth. Hence $B$ is finite.

As an identity of entire functions,
$$
H(s)\prod_{q\in B}(1-q^{-s})=\prod_{p\in D}(1-p^{-s}). \tag{12}
$$
Evaluation at $s=2\pi i/\log q$ for each $q\in B$ forces $p=q^k$ for some $p\in D$ and integer $k\ge2$. The case $k=1$ was canceled. Two different ordinary primes cannot be powers of the same number. Two labels assigned to the same $p$ would give a double zero on the left at $2\pi i\,\operatorname{lcm}(k_1,k_2)/\log p$ and a simple zero on the right. This includes repeated equal labels. Thus the list has the stated form.

Conversely its factors in $H$ are $1-p^{-s}$ for outright removals and $\sum_{j=0}^{k-1}p^{-js/k}$ for replacements. These have no zeros in $\Re s>0$. The product count is exactly $\sum_\lambda A_\lambda\lfloor x/\lambda\rfloor$ by (10), so it has bounded error about the line of slope $H(1)$. That slope must equal $a$ in (1).

Finally, if there is any replacement, $H(1)$ is irrational. In the field generated by the finitely many positive roots, take an embedding into $\mathbb C$ carrying one selected $p^{1/k}$ to a different conjugate. This exists by Eisenstein for $X^k-p$ and extension of embeddings. All the root sums at 1 have modulus at most their original value under the embedding, by the triangle inequality. For the selected root the inequality is strict because the constant and first term have different arguments. The deletion factors are positive rationals. Their product with these sums therefore cannot be rational. With no replacement, a nonempty deletion set gives slope less than one. This proves the normalized assertion.

The [finite tests](what-a-finite-change-costs.md#finite-checks) compare (10) to the polynomial predicted by the classification in 256 examples. A [separate argument](what-a-finite-change-costs.md) sharpens the error threshold when only finitely many ordinary primes are absent.

## 7. Boundary of the conclusion

* If $N_Q(x)=x+O(1)$ and $\pi_Q(x)-\pi(x)=O_\epsilon(x^{\theta+\epsilon})$ for some $\theta<1/2$, the ordinary list is forced. Indeed partial summation of the prime difference and summation over powers continue $\log(Z_Q/\zeta)$ holomorphically to $\Re s>\max(0,\theta)$, so (3) is exact. The same conclusion holds with (1) at $a=1$. More generally an absolutely convergent comparison of the log Euler products on a neighborhood of each ordinary zero suffices.
* Condition (1) alone is an interesting question. We have not deduced (3) from it. Proving unrestricted uniqueness from bounded error would require an additional argument.
* [Pavlenkov, Theorem 1.1](https://arxiv.org/abs/2611.37453) constructs a nonordinary system of density one with bounded difference of the prime counts and integer error $O((\log x)^{\log 2/\log(201/100)})$. Its ratio has no interior zeros or poles by the previous observation. Our conclusion forces its logarithmic mean square in (1) to be unbounded after division by $1+\log X$. This neither settles nor presumes the revised conjecture in that paper.
* [The two-count constructions](what-the-two-counts-determine.md) show how far this can fail if the precision of the product count is relaxed, even with every interior zero fixed. [The functional equation approach](https://rstation.ai/problems/riemann_hypothesis/papers/126/v1) imposes a different type of information. We have used the functional equation of ordinary zeta only, and none for the unknown system.

For the original intuition, the most important step is (10). We compare the whole product list to all ordinary products by undoing the ordinary building blocks through Möbius inversion. Even if the answer consists of signed corrections at arbitrary real numbers, each surviving correction costs at least one. The wave information lets us bound the total that can survive.
