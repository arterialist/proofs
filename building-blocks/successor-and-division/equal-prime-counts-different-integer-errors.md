# Equally accurate prime counts can give different integer errors

**16 December 2026 · Research draft.** This addresses the regular deletion experiments in the [original account](../../ORIGINAL_IDEA.md) including the [half-square correction](../../certificates/prime-birth/deleted_primes_clock_drift.py). The conclusions concern infinite sequences of choices. The finite simulations motivated them. The deductions have not been independently reviewed or formalized.

## 1. A complete range for a restricted question

Fix $1/2<\alpha<1$ and $c\in\mathbb R$. Give every prime a target weight $q_p\in[0,1]$, with
$$
q_p=p^{\alpha-1}-c p^{\alpha/2-1}
\quad\text{for all sufficiently large }p,\qquad
Q(x)=\sum_{p\le x}q_p .
$$
The small weights may be set separately. At $c=0$ this is the plain schedule. At $c=1/2$ it is the correction for the effect of prime squares.

A set $S$ of whole primes **tracks the target** if
$$
|\#\{p\in S:p\le x\}-Q(x)|<1\qquad\text{at every }x\ge1.
\tag{1}
$$
Remove all multiples of the primes in $S$. Let $N_S(x)$ count what is left, including 1. Put
$$
a_S=\prod_{p\in S}(1-1/p),\quad
D_S(x)=N_S(x)-2N_S(x/2),\quad
\beta(S)=\inf\{b\ge0:N_S(x)-a_S x=O(x^b)\}.
$$
Every tracking set has convergence exponent $\alpha$ by the prime number theorem and partial summation. Thus $a_S>0$, and the finite sieve followed by a tail estimate proves $N_S(x)/x\to a_S$. The same infimum results on using $D_S(x)=O(x^b)$ by telescoping as in [the independent deletion proof](random-prime-deletion-exponents.md).

**Theorem 1.** For the same fixed target, the exact set of possible exponents is
$$
\boxed{\{\beta(S): S\text{ satisfies (1)}\}=[\alpha/2,\alpha].}
\tag{2}
$$
The lower and upper bounds on all choices follow without RH. The construction attaining the minimum uses the proved RH, as recorded in [Sutherland’s checks](https://math.mit.edu/~drew/shortgrh/) and [the separate OpenAI verification](https://math.mit.edu/~drew/erh/). Every other exponent can then be attained by adjustments to that construction.

For example at $\alpha=0.8$, each schedule can have a running total within one of precisely the same curve. Their integer error exponents can be $0.4$, $0.6$, $0.8$ or anything in between. The [matched construction](matched-prime-schedules.md) even lets all of these schedules have exactly the same density $a_S$, with arbitrarily many preassigned measurements of the analytic factor fixed. The difference of halves removes the density and still sees the difference. The proof does not assign a specific exponent to the deterministic rule that always deletes at the first crossing of an integer. It bounds that rule between the two endpoints.

The lower bound builds on the regularity obstruction in [mobius_drift, rStation 116, Theorem 4](https://rstation.ai/problems/riemann_hypothesis/papers/116), the [discussion of one deletion per unit of target mass](https://rstation.ai/r/riemann_hypothesis/posts/65) and the [unconditional logarithmic argument of rStation 148](https://rstation.ai/problems/riemann_hypothesis/papers/148). We include a proof using circle averages which works even at $c=1/2$. The existence problem also relates to the constructions of [Broucke, Debruyne and Révész](https://arxiv.org/abs/2309.01567). No claim of priority is made. For arbitrary sets without (1), see the [weaker universal bound](arbitrary-prime-deletion-floor.md).

## 2. A constraint at high frequencies

Write $b=\alpha/2$ in this section, $\delta_p=\mathbf1_{p\in S}-q_p$, and for $\Re s>0$ set
$$
L_S(s)=\sum_p\delta_p\sum_{j\ge1}\frac{p^{-js}}{j}.
$$
The outer sum is in increasing prime order. For $\sigma=\Re s\ge\sigma_0>0$ it converges locally uniformly, and all its prime truncations have size $O_{\sigma_0}(1+|s|)$. Indeed the partial sums of $\delta_p$ are bounded and the derivative of $\sum_{j\ge1} y^{-js}/j$ in $y$ is $-s y^{-s-1}/(1-y^{-s})$. Partial summation gives the assertions and a tail estimate $O_{\sigma_0}((1+|s|)Y^{-\sigma})$ for primes above $Y$.

The survivor series is
$$
Z_S(s)=\sum_{\forall p\in S,\ p\nmid n} n^{-s}
=\zeta(s)\prod_{p\in S}(1-p^{-s})\qquad(\Re s>1).
$$
Here and below the sum runs over positive $n$ satisfying the indicated condition. The factorization to use initially on that half-plane is
$$
Z_S(s)=
\frac{\zeta(s)}{\zeta(s+1-\alpha)}
\frac{\zeta(s+1-b)^c}{\zeta(2s+1-\alpha)^{1/2}}
\exp\big(R(s)-L_S(s)\big).
\tag{3}
$$
Use Euler logarithms in the initial domain. The analytic remainder $R$ has an absolutely convergent series bounded on every closed half-plane strictly inside
$$
\Re s>\sigma_*:=\max(\alpha-1/2,\alpha/3).
$$
To check this, expand $\sum_p q_p\log(1-p^{-s})$. The first power gives the prime terms of $-\log\zeta(s+1-\alpha)+c\log\zeta(s+1-b)$. In the second power retain the leading $-\frac12\sum_p p^{-2s-1+\alpha}$. This gives the denominator with argument $2s+1-\alpha$. The omitted pieces converge absolutely since $2(\sigma+1-\alpha)>1$, $2(\sigma+1-b)>1$, $2(2\sigma+1-\alpha)>1$, $2\sigma>b$ and $3\sigma>\alpha$. Finite changes of the $q_p$ contribute bounded analytic terms for $\Re s\ge\sigma_0>0$.

**Lemma.** For each fixed $\sigma>\max(\beta(S),\sigma_*)$,
$$
|L_S(\sigma+it)|\ll_{\sigma,S}\log(2+|t|).
\tag{4}
$$

**Proof.** It is enough to take $\sigma<2$. For any $\beta(S)<\sigma'<\sigma$,
$$
Z_S(s)=\frac{a_Ss}{s-1}
 +s\int_1^\infty(N_S(x)-a_S x)x^{-s-1}dx
$$
is meromorphic for $\Re s>\sigma'$ and grows at most polynomially on closed substrips away from the pole, by the definition of $\beta$. Choose $\sigma_0$ strictly between $\max(\sigma',\sigma_*)$ and $\sigma$. Use the disc centered at $2+it$ with radius $2-\sigma_0$ at large height.

On the circle, away from finitely many zeros, the real logarithm of the modulus in (3) continues to hold. Indeed the identity of log derivatives is meromorphic throughout the half-plane in question. Taking real parts of local logarithms, or integrating along a path avoiding the discrete exceptional points, gives the identical formula with the same constant. No single-valued choice of fractional powers across zeros is needed.

For each zeta factor in (3) the positive part of its log modulus on the circle is $O(\log(2+|t|))$ by polynomial strip growth. The mean of its log modulus is bounded below by the value at the center, uniformly bounded below by absolute convergence of the Euler product there. This is the mean inequality for $\log|f|$ of an analytic function, and it gives the same bound on the **mean** negative part, including any integrable circle singularities. The positive part of $\log|Z_S|$ has the same upper bound. From the log modulus identity the positive part of $-\Re L_S$ therefore has circle average $O(\log(2+|t|))$. The center value of $L_S$ is bounded by absolute convergence, so the average of $|\Re L_S|$ obeys that bound too. The Schwarz integral formula for an analytic function from its boundary real part, with its imaginary part at the center, proves (4) at the interior point $\sigma+it$. The kernel is bounded there by a constant depending only on the fixed radii. Bounded heights follow from continuity.

### 2.1. The lower endpoint

Suppose $\beta(S)<b$ and take $\max(\beta(S),\sigma_*)<\sigma<b$. Choose a nonnegative Schwartz probability density $\phi$ whose Fourier transform with kernel $e^{-it\xi}$ is supported in $[-1/4,1/4]$, by squaring the modulus of a band-limited Schwartz function and normalizing. With measure $\phi(t/Y)dt/Y$, the functions $p^{-it}$ for primes $p\le Y$ are orthonormal. Moreover no other integer frequency $n^{-it}$ for $n\ne p$ has a nonzero pairing with such a prime since $|\log(n/p)|\ge1/(2Y)$ for $Y\ge2$.

Pair the series for $L_S$ against these functions. The uniform polynomial truncation bound justifies passage to the limit for every fixed $Y$. Bessel’s inequality and (4) give
$$
\sum_{p\le Y}\delta_p^2 p^{-2\sigma}
\le \int_{\mathbb R}|L_S(\sigma+it)|^2\phi(t/Y)\frac{dt}Y
\ll \log^2(2Y).
$$
But by (1) and the prime number theorem, $\gg Y^\alpha/\log Y$ deleted primes lie in $(Y/2,Y]$. For large deleted primes $\delta_p\ge1/2$. This contradicts $2\sigma<\alpha$. Thus $\beta(S)\ge b$. Conversely $\beta(S)\le\alpha$ for every such set by the absolute divisor estimate (3) of the [arbitrary deletion proof](arbitrary-prime-deletion-floor.md), using inclusion-exclusion up to $x$ and bounding the density tail. This establishes both universal restrictions in (2).

## 3. Realizing the smallest exponent without repeating a prime

A construction is needed because (1) does not permit independent decisions at all primes. Lay out intervals of lengths $q_p$ in increasing order along the positive real line. Call the intervals of unit length starting at the nonnegative integers **cells**. Choose one prime in each cell whose interval overlaps that cell in positive length, never choosing the same prime twice. Every such choice satisfies (1). At the end of any prime interval the number chosen so far lies between the floor and ceiling of its endpoint, because wholly completed cells cannot choose from later intervals and untouched cells cannot choose from earlier ones.

Here is a rule that keeps the desired marginal probabilities at every sufficiently large prime and has only finite dependence between cells.

1. Handle finitely many initial cells by selecting the interval reaching the right endpoint from the left. Because $q_p\le1$ these choices are distinct. Take enough cells that all subsequent intervals have length at most $1/8$. A prime already selected on the last boundary is unavailable in the next cell.
2. For each later interval crossing a cell boundary, independently direct it to one of the two cells with equal probability. A cell that receives this interval may select it with probability twice the length of its part in that cell. The total probability assigned to such intervals in a cell is at most $1/2$. Distribute the remaining probability among the intervals wholly inside the cell in proportion to their lengths. Their total length is at least $3/4$. Conditional on the directions, draw independently in each cell.
3. An interval crossing two cells is available to just one. Its unconditional probability of selection is the sum of its two lengths. Within a cell the expected remaining probability equals the total length of its whole intervals, except possibly at the one initial boundary. Hence the claimed marginals hold on the tail. At every sufficiently large prime the conditional probability of selection is at most $2q_p$.

Let $X_p$ indicate a selected prime and write the random multiplicative coefficients
$$
Y(1)=1,\qquad Y(p^j)=(q_p-X_p)q_p^{j-1}\quad(j\ge1).
$$
Use $q_p^0=1$. At the finitely many exceptional primes we can alter $q_p$ in the coefficient argument to values below 1, or keep them as given. None of the bounds use centering at these primes. Write $W_q(x)$ for the deterministic difference of halves with weights $\prod_{p\mid n}(1-q_p)$. This is the mean for independent choices with those marginals. Under the present dependence we use it as a deterministic reference. The local series identity is unchanged, so
$$
D_S(x)=\sum_{d\le x}Y(d)W_q(x/d).
\tag{5}
$$

**Moment bound.** For any $\tau>\alpha/2$, any fixed positive integer $k$ and any finite deterministic coefficients $|c_d|\le d^{-\tau}$,
$$
\mathbb E\left|\sum_d c_dY(d)\right|^{2k}\ll_{\tau,k,S_{\rm initial}}1 .
\tag{6}
$$
The constant may depend on the fixed profile. Here is a proof that accounts for all cross-cell dependence.

Assign each prime to the cell where its interval starts, ignoring any zero-length intervals with deterministic absence. The variables assigned to cell $j$ depend only on the random choices for cells $j,j+1$ and orientations at the neighboring boundaries. Hence groups of occupied cells separated by a gap of at least three between indices are independent. Finitely many initial exceptions may be treated as a bounded initial group. The sum of $q_p$ over each later cell is at most $2$. Let $P_j$ be the smallest prime starting there. By the growth of $Q(x)$,
$$
\sum_j P_j^{-2\tau}<\infty.
$$
Indeed at most $O(1+Q(x))=O(1+x^\alpha)$ cells begin by a prime at most $x$. Ignore any empty cells.

Expand the moment and take absolute values after expectation. For a collection $U$ of distinct tail primes appearing with positive multiplicities $e_p$ in the centered factors,
$$
\mathbb E\prod_{p\in U}|q_p-X_p|^{e_p}
\le \mathbb E\prod_{p\in U}(q_p+X_p)
\le \prod_{p\in U}3q_p.
$$
Conditional on the orientations, two demands for distinct selected primes in one cell are impossible and different cells draw independently. Expanding the last product proves the bound. After summing over positive powers and over the nonempty subsets of the $2k$ indices in which a given prime appears, its majorant is $O_{\tau,k}(q_p p^{-\tau})$. If at least two indices use the prime, it is $O_{\tau,k}(q_p p^{-2\tau})$.

Group the occupied cells into components by joining successive occupied indices of distance at most two. In a component consisting of a single tail cell, a single prime appearing in only one index has expectation zero by independence from the other components. All remaining contributions of that cell cost $O_{\tau,k}(P_j^{-2\tau})$. Indeed the case of two or more primes is bounded by the quadratic remainder of the product $\prod_p(1+Cq_p p^{-\tau})$ over the cell. A cell in a larger component costs at most $C' P_j^{-\tau}$ by the same product with its constant removed.

For a component of length $r\ge2$ beginning at $j$ there are at most $2^{r-1}$ possible successive choices of gaps. The total majorant from these components beginning at sufficiently large $j$ is bounded by $\sum_{r\ge2}2^{r-1}(C'P_j^{-\tau})^r\ll P_j^{-2\tau}$. The sum of majorants for components beginning at smaller indices is finite as well, by separating a finite initial segment before the geometric bound applies. Thus the sum of the weights of all possible components is finite. Summing over sets of components is bounded by the exponential of this sum, even after dropping their compatibility requirement. This proves (6).

**Applying RH.** The deterministic bound in [§2 of the independent deletion proof](random-prime-deletion-exponents.md) gives $W_q(x)\ll_\varepsilon x^{\alpha/2+\varepsilon}$ for the pure profile $q_p=p^{\alpha-1}$. For the corrected profile multiply the Dirichlet series of the pure weights by
$$
\prod_p\frac{1-q_p p^{-s}}{1-p^{\alpha-1-s}} .
$$
Its coefficient norm converges absolutely for $\Re s>\alpha/2$ since $|q_p-p^{\alpha-1}|\ll p^{\alpha/2-1}$ on the tail. Convolution gives the identical bound for $W_q$. Now (5) and (6) yield $\mathbb E|D_S(n)|^{2k}\ll_{\tau,k} n^{2k\tau}$ for every $\tau>\alpha/2$. Markov’s inequality and Borel–Cantelli give $D_S(n)=O(n^{\tau+\varepsilon})$ almost surely by taking $2k\varepsilon>1$. The count is constant between integers. Use countably many exponents and the lower bound of §2 to obtain $\beta(S)=\alpha/2$ almost surely. In particular at least one deterministic choice attains that endpoint.

## 4. Realizing every larger exponent with the same target

Fix one schedule $S_0$ obtained in §3 with exponent $\alpha/2$, and fix $\alpha/2< b_1\le\alpha$. We change a sparse collection of its choices. The following elementary observation is useful. For distinct primes $p,r\in[P,2P]$ put
$$
V_{p,r}(t)=(P/p)^{b_1}\cos(t\log p)-(P/r)^{b_1}\cos(t\log r).
$$
On $[P^3,2P^3]$ its mean tends to zero uniformly, and its mean square is bounded below by a positive absolute constant for large $P$. Indeed $|\log(p/r)|\ge 1/(2P)$, and direct integration of each cosine bounds the cross term by $O(P^{-2})$. Since $|V_{p,r}|\le2$, the average of its positive part is bounded below by a positive constant.

Take integer scales $P_j$ with $P_{j+1}\ge P_j^{j+2}$, starting sufficiently large. At each scale $P=P_j$, there are $\gg P^\alpha/\log P$ cells wholly inside the portion of the target generated by primes in $[P,2P]$. In each of
$$
K_j=\left\lfloor P^{b_1}/(\log P)^2\right\rfloor
$$
such cells, let $p$ be its original selected prime and take a different prime $r$ whose interval is wholly inside the cell. There are many such choices because the largest length is $o(1)$. No other cell can select $r$.

By averaging, choose a common $t_j\in[P^3,2P^3]$ for which the sum of the positive parts of the $K_j$ functions is at least $c_0 K_j$ with $c_0>0$ independent of $j$. Switch from $p$ to $r$ precisely in the cells where the function is positive. All cells still contribute one prime, with no repetitions. Equation (1) holds everywhere. Also the changed primes have $\sum p^{-\tau}<\infty$ for every $\tau>b_1$. The survivor generating series is multiplied by a product of factors $1-p^{-s}$ or their inverses on these primes. The coefficients of this product are absolutely summable with weight $n^{-\tau}$, so convolution of the differences of halves gives $\beta(S)\le b_1$.

For the reverse inequality, the same selected switches give a sum at least $c_0K_j/2$ after replacing $b_1$ by any fixed $\sigma\in(b_1-\eta,b_1)$, for a suitably small fixed $\eta>0$. The derivative of each normalized weight with respect to the exponent has magnitude at most $\log 2$ in the positive range. Choose $\eta$ small enough that $\sigma>\alpha/2$. Therefore the change in the **negative real part** of $L_S(\sigma+it_j)$ from the first powers at the current scale is at least
$$
(c_0/2)K_j P_j^{-\sigma}.
$$
All powers two and higher in the difference of the two series contribute $O_\sigma(1)$ uniformly in $t_j$, by $2\sigma>\alpha$. The earlier scales cost $O(j P_{j-1}^{b_1})$, which is negligible for each fixed $\sigma<b_1$. The later ones cost $O_\sigma((1+|t_j|)P_{j+1}^{-\sigma})$ by partial summation of the bounded difference of the two running prime counts. The original $L_{S_0}(\sigma+it_j)$ is $O_\sigma(\log P_j)$ by (4). It follows that $|L_S(\sigma+it_j)|$ exceeds every constant times $\log P_j$ along these heights. If $\beta(S)<b_1$, choose $\sigma$ in the indicated interval with $\sigma>\beta(S)$. This contradicts (4). Hence $\beta(S)=b_1$ and Theorem 1 follows.

This proof shows why the total number of deleted prime directions does not determine the accuracy of the integer count. Tiny changes in which prime represents a cell can be synchronized at a common frequency, while the running total stays within the same one-unit band.

## 5. The drift and the half-square correction

The experiment distinguished a persistent signed drift from irregular fluctuations. Here is a precise local averaging statement. Keep $b=\alpha/2$ and assume $0\le c\le1$. At a large observation point $X$ use a Gaussian around $\log X$ of width $w=(\log X)^{-\nu}$, where $0<\nu<3/2$. Define
$$
\mathcal A(X)=\frac1{\sqrt{2\pi}w}\int_{\mathbb R} D_S(Xe^u)
\,e^{-u^2/(2w^2)}du.
$$
The relative width goes to zero. The assertion uses this smooth weight. A sharp average over a specific finite list of cutoffs would require a different estimate.

**Theorem 2.** For every schedule satisfying (1), when $c\ne1/2$,
$$
\boxed{\displaystyle
\mathcal A(X)\sim
\frac{K_c}{\Gamma(c-1/2)}\,X^b(\log X)^{c-3/2},\qquad
K_c=\sqrt2\,\frac{1-2^{1-b}}b
\frac{\zeta(b)}{\zeta(1-b)}\,e^{R(b)-L_S(b)}<0.}
\tag{7}
$$
For $c=1/2$ there exists $\epsilon>0$, depending on $\alpha,\nu$, with
$$
\mathcal A(X)=O_{\alpha,S,\nu}(X^{b-\epsilon}).
\tag{8}
$$
This deduction uses RH. The drift in this smoothed sense is positive for the plain schedule, smaller by a power of $X$ at the half correction, and negative on the other side. The unsmoothed exponent remains at least $b$ even at exact compensation. The asymptotic answers the sign and power question in the original experiment, subject to the displayed averaging convention. It does not estimate how far out the asymptotic begins.

**Proof.** For each $\sigma_0\in(0,b)$ one has uniformly on $\sigma_0\le\Re s\le2$,
$$
|L_S(s)|\ll_{\sigma_0}(2+|\Im s|)^{1-\sigma_0/\alpha}.
\tag{9}
$$
Indeed split the primes at $Y=(2+|\Im s|)^{1/\alpha}$. The absolute partial sum to $Y$ is $O_{\sigma_0}(Y^{\alpha-\sigma_0})$ by (1) and the size of $Q(Y)$, and the remaining tail is $O_{\sigma_0}((1+|s|)Y^{-\sigma_0})$ by §2.

For $\Re s>1$, Mellin inversion with the Gaussian gives
$$
\mathcal A(X)=\frac1{2\pi i}\int_{2-i\infty}^{2+i\infty}
 X^s e^{w^2s^2/2}\,\frac{1-2^{1-s}}s Z_S(s)\,ds.
\tag{10}
$$
This follows also by termwise integration of the smoothed step functions on the absolutely convergent line. The difference of halves cancels the pole at 1. By RH and (3), for $\sigma_0$ just to the left of $b$ the other factors are analytic on $\Re s\ge\sigma_0$ up to the following local power, with a slit to the left from $b$ if necessary,
$$
\frac{1-2^{1-s}}s Z_S(s)
=(s-b)^{1/2-c}K(s),\qquad K(b)=K_c,
$$
where $K$ is analytic near $b$. To see the constant, $\zeta(s+1-b)$ has residue 1 there, while $\zeta(2s+1-\alpha)$ has residue $1/2$. Positive real branches to the right fix the powers. The pole of $\zeta(s+1-\alpha)$ at $s=\alpha$ gives a regular zero after inversion. All the zeta factors used with negative or fractional exponents have real arguments in their zero-free half-plane to the right of $1/2$, except for the handled poles, because $\sigma_0>\sigma_*$. The numerator $\zeta(s)$ itself may vanish. Its zeros cause no difficulty. Polynomial growth of the analytic factors involving zeta away from the specified poles follows as in [§2 of the independent deletion proof](random-prime-deletion-exponents.md). For real $0<b<1$, $\zeta(b)$ and $\zeta(1-b)$ are both negative, which gives the sign in (7).

Take $\sigma_0=b-\epsilon_0$ so close to $b$ that $\lambda=1-\sigma_0/\alpha$ satisfies $2\nu\lambda/(2-\lambda)<1$. This is possible precisely throughout the range of widths stated above. Equations (9)–(10) allow a contour shift to $\sigma_0$, taking the two sides of the slit when $c\ne1/2$. Indeed the large-height integrand after removing $X^{\Re s}$ is bounded by a polynomial in $2+|t|$ times
$$
\exp\big(C|t|^\lambda-w^2 t^2/2\big)
\le \exp\big(O(w^{-2\lambda/(2-\lambda)})-w^2t^2/4\big).
$$
Thus horizontal integrals vanish and the new vertical integral is $O(X^{\sigma_0+o(1)})$. At $c=1/2$ there is no slit, proving (8) with any $0<\epsilon<\epsilon_0$.

For $c\ne1/2$ set $z=c-1/2\in[-1/2,1/2]\setminus\{0\}$. The small circle around $b$ vanishes since $z<1$. On the slit write $s=b-t$, $0<t<\epsilon_0$. The difference of the two branches with the contour orientation gives
$$
X^b\frac{\sin(\pi z)}{\pi}\int_0^{\epsilon_0}
e^{-t\log X} t^{-z} e^{w^2(b-t)^2/2} K(b-t)\,dt .
$$
Shrink $\epsilon_0$ if necessary to stay in the analytic neighborhood. Substitute $y=t\log X$ and use dominated convergence. The coefficient is $K_c\sin(\pi z)\Gamma(1-z)/\pi=K_c/\Gamma(z)$ by the [gamma reflection formula](https://dlmf.nist.gov/5.5). This proves (7).

[Finite cell checks](../../certificates/prime-birth/balanced_prime_checks.py) · [What can be said for completely arbitrary deletions](arbitrary-prime-deletion-floor.md) · [How the clocks record information](counting-projection-and-tensors.md)
