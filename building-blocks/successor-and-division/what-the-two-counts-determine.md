# Can two running counts reveal the building blocks?

**16 December 2026 · Research draft, written arguments for review.** We classify three growth exponents for generalizations of the prime numbers. The statements about the two counts use no hypothesis on the zeros of the Riemann zeta function. RH, now proved, gives a further interpretation of the shared zeros. For that external input see the [MIT verification record](https://math.mit.edu/~drew/shortgrh/). No formalization, independent refereeing or priority claim is intended.

## 1. The question

When we count by ones, 6 can already be made by multiplying 2 and 3. At 7 we need a new building block. This is the distinction in [the original idea](../../ORIGINAL_IDEA.md). Now run the question backwards.

Change the list of building blocks. A block may be a real number bigger than 1. Keep multiplication and unique factorization into the chosen blocks. Keep two running counts through $x$.

* $\pi_Q(x)$ counts the blocks.
* $N_Q(x)$ counts everything we can build, including 1 and the blocks themselves. Count every possible list of exponents once.

This is a discrete Beurling prime system $Q$. Its elements go to infinity. Products are counted with multiplicity in general. The examples constructed below can have all products distinct. With ordinary primes $P$ we get $\pi(x)$ and $\lfloor x\rfloor$.

How different can the two lists be if $\pi_Q(x)$ always stays within one of $\pi(x)$? Knowing this tolerance does not tell us the exact integer at which the count jumped. We will measure the accuracy of the second count relative to its straight line $ax$.

**The conclusion in words.** If you change the locations of many building blocks by a detectable amount, the count of all products must pay at least a square-root cost in the growth exponent. At the threshold this cost is attainable. Even lists with exactly the same zeta zeros in the open right half-plane can behave very differently at individual steps. There is another surprise. Changes too small to detect at *any* fixed power of the resolution can have an almost linear effect on the product count.

The experiment allows hypothetical arithmetic. A prime of $Q$ need not be an integer. Requiring precisely the usual ordered integers and their multiplication leaves no freedom of this kind.

## 2. A classification

Write $X=2^j$, $j\ge1$, and use the interval $[X,2X)$. For each $k=1,2,\dots$, pair ordinary primes with blocks of $Q$ in that interval, one to one, allowing a distance of at most $X^{-k}$. Let $D_k(X)$ be the fewest **unpaired entries on the two lists together**. Write $R(X)$ for the analogous cost when two entries must be exactly equal. For a nonnegative quantity $L$ define its exponent by
$$
e(L)=\limsup_{j\to\infty}\frac{\log(1+L(2^j))}{\log(2^j)}.
$$
Put
$$
d=\sup_{k\ge1}e(D_k),\qquad r=e(R).
$$
Thus $d$ sees displacements detectable with sufficiently fine polynomial resolution. The exponent $r$ counts even unimaginably small changes. Take $a>0$ with $N_Q(x)\sim ax$. Define
$$
b_1=e\left(X^{-1}\int_X^{2X}|N_Q(x)-ax|\,dx\right),\qquad
b_\infty=e\left(\sup_{X\le x\le2X}|N_Q(x)-ax|\right).
$$
In these expressions $e$ acts on a function of $X$. Changing $x$ to $\lfloor x\rfloor$ in the linear comparison changes neither exponent when $a=1$.

**Theorem 1.** Suppose $\pi_Q(x)-\pi(x)=O(1)$. Then
$$
\boxed{\quad 0\le d\le r\le1,\qquad d/2\le b_1\le b_\infty\le r.\quad} \tag{1}
$$
Conversely, for **every** $0\le d\le r\le1$ and $d/2\le b\le r$ there is such a system with exactly these $d,r$ and $b_1=b_\infty=b$. The same $b$ then holds for every fixed intermediate absolute moment after taking its root. We can require all of the following at once.

1. $|\pi_Q(x)-\pi(x)|\le1$ at every real $x$, $N_Q(x)\sim x$, and no two different finite exponent vectors have the same product.
2. For every $k\ge1$, $e(D_k)=d$.
3. The quotient of the two zeta functions extends to a holomorphic **nonvanishing** function on $\Re s>0$. In particular every zero and pole there agrees, including multiplicity.

The third property holds already under the bounded prime-count difference. It is a statement about a divisor of a meromorphic function. Equality of the two functions themselves would be far stronger.

| Visible exponent $d$ | Exact exponent $r$ | Possible common error exponent $b$ | Interpretation |
|---|---|---|---|
| $1$ | $1$ | $1/2$ through $1$ | A change on the full power scale can be hidden down to the square-root scale. |
| $2/3$ | $2/3$ | $1/3$ through $2/3$ | The cost depends on which changes reinforce each other. |
| $0$ | $1$ | $0$ through $1$ | Even agreement at every fixed power of the resolution can coexist with very large product errors. |

Exponent 1 for a count does not by itself mean positive proportion. The construction below uses $X^u/(\log X)^2$ changes of type $u$ on a dyadic interval. The end case $b=1$ is compatible with $N_Q(x)/x\to1$.

## 3. How two different counts force local agreement

Here is a more general version of the inverse argument. It explains why the root appears.

**Lemma 2 (local agreement).** Let $P,Q$ be two discrete Beurling systems with $N_i(x)\sim a_i x$, $a_i>0$, and average absolute errors of exponent at most $\beta<1$ as defined above. Suppose the two zeta functions have the same zeros with multiplicity on $\Re s>\beta$. For every fixed $\beta<\sigma<1$ and $0<h\le1$ put
$$
L_h(u)=\#\{q\in Q:e^u<q\le e^{u+h}\}
       -\#\{p\in P:e^u<p\le e^{u+h}\}.
$$
Then
$$
\int_{\mathbb R} e^{-2\sigma u}|L_h(u)|^2\,du
\ll_\sigma h\log^2(2/h). \tag{2}
$$
The constant may depend on the systems. More generally the same conclusion holds when the divisor agreement is only known on $\Re s>\beta'$ and $\sigma>\max(\beta,\beta')$.

**Proof.** In $\Re s>1$ the Euler products are
$$
Z_i(s)=\prod_{q\in i}(1-q^{-s})^{-1}
      =\int_{1^-}^\infty x^{-s}\,dN_i(x).
$$
The integral formula
$$
Z_i(s)=\frac{a_i s}{s-1}
       +s\int_1^\infty (N_i(x)-a_i x)x^{-s-1}\,dx \tag{3}
$$
continues each one to $\Re s>\beta$. The integral converges absolutely and locally uniformly by summing dyadic intervals. It is bounded uniformly on each closed half-plane strictly inside this domain. In particular the functions have at most linear growth in height away from their pole at 1.

The quotient $Z_Q/Z_P$ has a holomorphic logarithm $H$ on the common half-plane, fixed by the Euler products on the right. For each fixed $\sigma$ as in the lemma,
$$
|H(v+it)|\ll_\sigma \log(2+|t|)\qquad(v\ge\sigma). \tag{4}
$$
We give the details since small denominators near common zeros could otherwise invalidate this step. For $|t|\ge4$ take a disc centered at $2+it$ of radius strictly between $2-\sigma$ and $2-\max(\beta,\beta')$ (use $\beta'=\beta$ in the first case). On its boundary each $\log|Z_i|$ is bounded above by $O_\sigma(\log(2+|t|))$ by (3). Its circular mean is bounded below by the value at the center, bounded below uniformly by absolute Euler product convergence. Thus the *absolute* integral with normalized angular measure is $O_\sigma(\log(2+|t|))$. Zeros on the circle give integrable logarithmic singularities, or one may choose radii in a fixed compact subinterval avoiding them. Subtraction gives the same bound for the boundary real part of $H$ in absolute integral. The Schwarz integral formula now bounds $H$ throughout the disc of radius $2-\sigma$, since its imaginary part at the center is bounded by the Euler logarithms. Bounded heights follow by compactness, and $v\ge2$ by absolute convergence.

Remove the higher powers by ordinary Möbius inversion. The analytic function
$$
F(s)=\sum_{\ell\ge1}\frac{\mu(\ell)}{\ell}H(\ell s)
=\sum_{q\in Q}q^{-s}-\sum_{p\in P}p^{-s}\qquad(\Re s>1) \tag{5}
$$
satisfies the bound (4) throughout $v\ge\sigma$. Indeed the large $\ell$ tail decays exponentially there since the smallest block exceeds 1. The equality with the two ordinary sums is asserted on the right only.

Let $\nu$ place a unit mass at every $\log q$ and a negative one at every $\log p$, counting repetitions. The Fourier transform of $e^{-\sigma u}\nu(du)$ in the distributional sense is $F(\sigma+it)$ with convention $e^{-itu}$. To justify this even when the tilted absolute mass is infinite, test against a smooth compactly supported function $f$. Write $\int f(u)e^{-\sigma u}\nu(du)$ on the line $\Re s=2$ by inverting $\int f(u)e^{(s-\sigma)u}\,du$. Shift to $\sigma$ by (4) and rapid vertical decay. This identifies the distribution with the inverse transform of a function of logarithmic growth, hence with a tempered distribution.

Convolve with $e^{-\sigma v}\mathbf1_{[-h,0)}(v)$. The result is $e^{-\sigma u}L_h(u)$ almost everywhere. The kernel transform is $O_\sigma(\min(h,1/|t|))$ by integration. Plancherel and (4) give
$$
\int e^{-2\sigma u}|L_h(u)|^2du
\ll_\sigma\int_{\mathbb R}\log^2(2+|t|)\min(h^2,t^{-2})\,dt
\ll_\sigma h\log^2(2/h).
$$
This proves (2). One may smooth the compact kernel and pass in $L^2$ on the transform side and in distributions on the physical side.

**From average to individual entries.** In Theorem 1 the divisor agreement is automatic. If $A(x)=\pi_Q(x)-\pi(x)$ is bounded, the prime difference on the right of (5) extends by $s\int_1^\infty A(x)x^{-s-1}\,dx$ to $\Re s>0$. Summing this extension at $\ell s$ with weights $1/\ell$ gives $H$, normally convergent on compact subsets. Exponentiation proves the claimed continuation of the quotient. This argument also works on $\Re s>\alpha$ for $A(x)=O_\epsilon(x^{\alpha+\epsilon})$.

If $b_1\ge1/2$ the lower bound in (1) is automatic. Otherwise take $b_1<\sigma<1$ in (2), comparing with the ordinary system. Divide the log axis into bins of length $h=X^{-k-1}/4$, starting at a uniformly random offset in $[0,h)$. Each bin within $[\log X,\log(2X))$ has ordinary width at most $X^{-k}$. Pair as many entries as possible inside each. The number left in a bin is the absolute value of an **integer**, at most its square. The expected sum of these squares over the interior bins is at most
$$
(2X)^{2\sigma}h^{-1}\int_{\mathbb R} e^{-2\sigma u}|L_h(u)|^2du
\ll_{\sigma,k} X^{2\sigma}\log^2(2X). \tag{6}
$$
This follows by averaging the left endpoints of the bins over one period. Each partial bin at the boundary contains $O(1)$ entries since the ordinary primes are separated by at least 1 and the cumulative difference is bounded. Some offset attains the upper bound, so $e(D_k)\le 2\sigma$. Let $\sigma$ decrease to $b_1$, then take the supremum over $k$. This proves $d/2\le b_1$.

The same argument for two general systems pairs entries within the specified distance with the same bound on unmatched entries *in* $[X,2X)$ if partners just outside it are allowed. Use the two complete boundary bins too. No separation of the systems is then needed.

## 4. Why exact differences give an upper bound

The elementary inequalities in (1) follow from the definitions, except for $b_\infty\le r$. When $r=1$ it follows from the density assumption. For $r<\tau<1$, cancel all common prime factors in $Z_Q/\zeta$. The remaining Euler factors define a signed discrete measure $M$ on $[1,\infty)$ by multiplicative convolution, with
$$
\int u^{-\tau}|dM|(u)<\infty .
$$
Indeed the sum of $q^{-\tau}$ over all extra or missing labels converges by the definition of $r$. A missing prime contributes $\delta_1-\delta_p$, an extra one contributes $\sum_{j\ge0}\delta_{q^j}$. Multiplication of the series gives
$$
N_Q(x)=\int \lfloor x/u\rfloor\,dM(u).
$$
Replacing the floor by $x/u$ costs $O(x^\tau)$ because $|\lfloor y\rfloor-y|\le\min(1,y)\le y^\tau$. This identifies $a=\int u^{-1}dM(u)$ and proves the bound by decreasing $\tau$ to $r$. In particular the upper bound does not need the bounded prime-count difference.

## 5. A construction attaining all the exponents

Fix $d,r,b$ in the stated range. For $0\le u\le1$ put
$$
m_u(X)=\left\lfloor X^u/(\log X)^2\right\rfloor.
$$
Start at a sufficiently large dyadic cutoff. On each $[X,2X)$ use three separated subintervals, for example the interiors of
$$
[X,9X/8],\qquad [5X/4,11X/8],\qquad [3X/2,13X/8].
$$
Take the primes from smaller fixed subintervals strictly inside these ranges. The prime number theorem provides all the primes needed. All unmentioned labels remain ordinary. There will be three kinds of changes.

### A. Visible changes whose signs cancel

In the first range take $m_d(X)$ disjoint pairs of consecutive primes $p<q$. Independently for each pair keep two copies of $p$ and none of $q$, or two copies of $q$ and none of $p$, each with probability $1/2$. For the moment allow equal labels.

Write $N_A$ for the product count of this system. Almost surely, for every $\epsilon>0$,
$$
N_A(x)=a_A x+O_\epsilon(x^{d/2+\epsilon}) \qquad(a_A>0). \tag{7}
$$
Here and below implied constants may depend on the realization. We prove (7) to control all cutoffs at once.

The local quotient factor for a pair is the Mellin transform of $\delta_1+\xi_{p,q}$. The signed measure $\xi_{p,q}$ equals one of
$$
\sum_{j\ge1}(\delta_{p^j}-\delta_{p^{j-1}q}),
\qquad
\sum_{j\ge1}(\delta_{q^j}-\delta_{q^{j-1}p}).
$$
Their first terms cancel in expectation. In the weighted total variation norm $\|\xi\|_\tau=\int u^{-\tau}|d\xi|(u)$ this gives
$$
\|\xi_{p,q}\|_\tau\ll_\tau p^{-\tau},\qquad
\|\mathbb E\xi_{p,q}\|_\tau\ll_\tau p^{-2\tau}
\quad(\tau>0). \tag{8}
$$
The product of the factors converges absolutely in norm at 1, even for $d=1$, since $\sum_X m_d(X)/X<\infty$ on dyadic $X$. Therefore the coefficient $a_A$ is the convergent positive product of the factors evaluated at 1. With $f(y)=\lfloor y\rfloor-y$, the error is the integral of $f(x/u)$ against the product measure, as in §4.

Take $d/2<\tau<1$ and a positive integer $l$. First truncate to finitely many pairs. Expand the $2l$-th moment of the error, choosing in each copy either $\delta_1$ or $\xi$ at every pair. When $\xi$ appears in just one copy, independence permits replacement by its expectation before taking absolute values. When it appears $j\ge2$ times the expected tensor product has norm at most $C_{\tau,l}p^{-j\tau}$ using the product weight. Bounding each $|f(x/u)|$ by $(x/u)^\tau$ now gives
$$
\mathbb E|N_A(x)-a_Ax|^{2l}
\le x^{2l\tau}\prod_{(p,q)}(1+C_{\tau,l}p^{-2\tau})
\ll_{\tau,l} x^{2l\tau}.
$$
For the infinite product use the convergence at 1 and Fatou's lemma. For $\eta>0$ choose $2l\eta>1$. Markov's inequality and Borel–Cantelli bound the error by $n^{\tau+\eta}$ eventually at every positive integer $n$. All products in this step are integers, so monotonicity or constancy between consecutive integers gives the real-cutoff result. Countably many choices of exponents give (7).

This uses the independent-factor moment argument in [the deletion calculation](random-prime-deletion-exponents.md), related to [rStation 116](https://rstation.ai/problems/riemann_hypothesis/papers/116/v4). The cancellation here comes from exchanging a pair. Fix one realization satisfying (7).

### B. Changes that act together at a very high frequency

In the second range choose $m_b(X)$ primes, collected in $S_X$. Put
$$
T_X=\exp((\log X)^2).
$$
Choose $w_X=1$ or $-1$ so that $\Re(\overline{w_X}\sum_{p\in S_X}p^{-iT_X})\le0$. For each $p\in S_X$ replace $p$ by
$$
q=p\exp(\theta_p/T_X),\qquad 2\pi\le\theta_p\le4\pi,\qquad
\Re(\overline{w_X}q^{-iT_X})\ge 3/4. \tag{9}
$$
There is an interval of positive length of such choices since the phase makes a whole turn. Every movement is smaller than every fixed inverse power of $X$ eventually. Nevertheless
$$
\left|\sum_{p\in S_X}(q^{-iT_X}-p^{-iT_X})\right|\ge (3/4)m_b(X). \tag{10}
$$
For the product count these changes preserve an upper exponent of $b$. For $b<\tau<1$ the extra quotient factors have absolutely convergent product in norm $\tau$ since $\sum_X m_b(X) X^{-\tau}<\infty$. Convolve (7), with exponent $\tau$, against this measure exactly as in §4. For arguments below 1 the count is zero and the same bound on the error holds. At $b=1$ the norm at 1 still converges and dominated convergence gives a positive density. The upper exponent of 1 then follows.

Here is why (10) forces a lower exponent of $b$ **even after the changes in part C**. If $b>0$ and $b_1<b$, choose $b_1<\sigma<b$. Use (4)–(5) for the final system. For any smooth compactly supported weight $W$ on $(0,\infty)$ the Mellin inversion bound is
$$
\left|\int W(u/X)u^{-it}\,d(\pi_Q-\pi)(u)\right|
\ll_{\sigma,W} X^\sigma\log(2+|t|). \tag{11}
$$
Indeed integrate $\widetilde W(s) X^s F(s+it)$ first on $\Re s=2$, then move to $\sigma$ using rapid decay of $\widetilde W(s)=\int_0^\infty W(v)v^{s-1}\,dv$. Choose $W$ supported inside the second range after rescaling and equal to 1 throughout the smaller range and its small displacements. At $t=T_X$, (10) contradicts (11) for large $X$, since $\log T_X=(\log X)^2$ and $m_b(X)\gg X^b/(\log X)^2$. Thus $b_1\ge b$. At $b=0$ this lower bound needs no argument.

### C. Changes below the other resolutions

Choose $m_r(X)$ additional primes in the third range. Move them to the right by distances in $(e^{-p^2}/2,e^{-p^2})$. At each doubled location $p$ in part A move just the additional copy by such a distance as well, using the value of the doubled location for $p$. The result has no duplicated labels. All these changes can occur together without increasing the product-count exponent.

To see this, let $N_0$ be the count just before part C with density $a_0$. For a given large observation point $x$ implement the changes of part C first at locations $p\le Y=\sqrt{4\log x}$. Each replacement contributes a factor of weighted norm at most a constant $C_\tau$ for any fixed $0<\tau<1$. There are $O(Y)$ replacements. If $b<\tau<1$, the error relative to the new density line for this partial system at $z\in[x/2,x]$ is therefore
$$
O_\tau(C_\tau^{O(Y)}x^\tau)=O_\tau(x^{\tau+o(1)}).
$$
The relative change of density from the remaining factors is $O(e^{-Y^2})$ by the bound $\sum_{p>Y} e^{-p^2}/p^2\ll e^{-Y^2}$. A product of value at most $x$ uses $O(\log x)$ labels counted with repetitions. The remaining upward changes multiply it by at most $1+O(e^{-Y^2}\log x)$. Bracket the new count by the partial count at $x$ and at $x/(1+C e^{-Y^2}\log x)$. This proves the asserted upper exponent. At $b=1$ the full replacement factors also converge absolutely at 1 since $\sum_X(m_r(X)+m_d(X))/X<\infty$. This supplies the density and the trivial upper exponent there.

### D. Normalization and uniqueness

At every cutoff the discrepancy of the block count has modulus at most one. The changes lie in disjoint stretches. In part A one loses one prime and gains an extra copy of its neighbor, possibly just to the right of that neighbor. Each part B or C shift of a single ordinary prime ends before the next ordinary prime. In fact the discrepancy returns to zero after each individual operation or pair.

The density $a'$ after A–C can be made as close to 1 as desired by starting sufficiently far out. This follows already from the convergent absolute norms at 1 bounded by products of $1+O(1/p)$ over all the affected labels, with uniformly small tails. Replace 2 by
$$
q_2=(1-a'/2)^{-1}.
$$
Choose the starting point so that $1.9<q_2<2.1$. The factor $(1-1/2)/(1-1/q_2)$ makes the density exactly 1. A finite replacement preserves every positive upper exponent by convolution in norm $\tau>0$ (for exponent bounds use $\tau<1$), and does not meet any of the large changed blocks. Its discrepancy has modulus at most one.

To obtain distinct products when $r>0$, choose the displacements permitted in B and C independently with continuous densities on allowed subintervals. For a putative multiplicative relation of finite support involving $q_2$ with nonzero exponent, condition on all variables except one unused part C displacement. The density $a'$ is strictly monotone in that variable, so the relation has probability zero. Without $q_2$, any relation involving a moved label has probability zero by conditioning on that label. The unchanged ordinary primes have no such relation. There are only countably many finite integer relations, so a choice avoiding all of them exists. When $r=0$ use the ordinary primes.

Finally the missing member of each pair in A is at distance at least $1/2$ from every final label in the block for large $X$. The other member remains. All changes in B and C away from these pairs are eventually smaller than $X^{-k}$ for every fixed $k$. Thus $e(D_k)=d$ for each $k$. The third range alone witnesses $e(R)\ge r$ when $r>0$ and all three ranges give $e(R)\le r$. The lower argument (11) now applies to the final system. This proves Theorem 1.

## 6. What this decides

The square root in (1) is a consequence of squared differences of local counts together with the fact that blocks come in whole units. The argument works even when the two systems have common zeros away from the critical line. RH places the shared nontrivial zeros of the examples at $\Re s=1/2$. It is unnecessary for this inverse bound. Confusing these two occurrences of a half would give a misleading explanation of RH.

The result concerns a growth exponent over arbitrarily large cutoffs. It gives neither a finite reconstruction algorithm from imprecise totals nor a universal constant for a single measurement. It does show that even **one** unit of allowed uncertainty in the cumulative block count and knowledge of all right-half-plane zeros leave a continuum of possibilities. Conversely the two count accuracies together bound the number of detectable deviations, even if the deviations were chosen deliberately.

For context, compare [Hilberdink's regularity problem and the examples of Broucke, Debruyne and Révész](https://arxiv.org/abs/2309.01567), [Broucke and Vindas on discretizing prime distributions](https://arxiv.org/abs/2102.08478), and [Pavlenkov's counterexample to Beurling uniqueness](https://arxiv.org/abs/2611.37453). Here the two block counts stay close to **each other**, and the quantity classified is the failure of local matching. These are additional data and a different question from whether $N_Q(x)$ alone forces the classical system.
