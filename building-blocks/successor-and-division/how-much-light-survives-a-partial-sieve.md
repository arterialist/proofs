# How much light survives a partial sieve?

**17 December 2026 · Derivation for review.** Open a long row of identical slots, then close every second slot, every third slot, every fifth slot, and so on up to a stopping point $z$. What happens to the bright directions? The calculation below links a wave experiment, taking a greatest common divisor, and a question about how many particles one can count on a ring.

Here is an example of the link. At one setting, the number of bright directions divided by a simple reference count approaches $1-\log 2$, about 30.7%. In a model of a quantum ring, observe enough waves to see half the relevant frequencies. The fraction of available signal under a certain optimal power criterion approaches the same 30.7%. The size of the actual drop in mean power for our specified statistic approaches its **square**, about 9.4%. The approach to the limit can be very slow in the first experiment.

Both calculations ask how much is left after imposing an upper bound on the size of an individual part. The parts and the measurements differ. This is a mathematical connection. It makes a prediction across models without asserting a physical interaction between them.

## 1. Reading a divisor from an angle

Take an integer $z\ge2$. Set $P_z=\prod_{p\le z}p$ over primes and $J_z=P_z/\varphi(P_z)$. Over one complete period open the $\varphi(P_z)$ residues coprime to $P_z$. In the ideal Fourier model, normalize the central intensity to one. At a direction $k/P_z=a/q$ reduced to lowest terms, the amplitude and intensity are
$$
 A(a/q)=\frac{1}{\varphi(P_z)}
 \sum_{\substack{n\bmod P_z\\(n,P_z)=1}}e^{-2\pi i an/q}=\frac{\mu(q)}{\varphi(q)},
 \qquad I(a/q)=\frac1{\varphi(q)^2}.
$$
The sum means one representative of each unit. Each prime coordinate in the Chinese remainder theorem contributes one if absent from $q$. If present, all roots of unity other than 1 average to $-1/(p-1)$. The formula follows by multiplying. There are $\varphi(q)$ directions with denominator $q$, including the central one when $q=1$.

The total intensity of these discrete directions is $\sum_{q\mid P_z}1/\varphi(q)=J_z$. Choose a direction with probability proportional to its intensity and call the reduced denominator $Q$. Then **exactly**
$$
 \Pr(Q=q)=\frac1{J_z\varphi(q)}
         =\Pr(\gcd(U,P_z)=q),\qquad q\mid P_z,                      \tag{1}
$$
where $U$ is uniform on all residues. Each prime $p\le z$ independently enters $Q$ with probability $1/p$. Uniformly choosing a direction would give a different formula.

For example, take $z=5$, so the period is 30. Denominator 5 has four spots, each with intensity $1/16$. The total intensity is $30/8$. The four spots together receive probability $1/15$. The residues with greatest common divisor 5 are 5 and 25, also a fraction $1/15$.

## 2. How many bright directions?

Let $D_z(y)$ count the directions with intensity at least $1/y^2$, for $y>0$. Define
$$
 D_z(y)=\sum_{\substack{q\mid P_z\\ \varphi(q)\le y}}\varphi(q),
 \qquad F_z(y)=2D_z(y)/y^2 .
$$
The reference count $y^2/2$ is the asymptotic number of spots if one allows **all** squarefree denominators. Let $\rho(u)=1$ on $[0,1]$, extended successively by $u\rho'(u)=-\rho(u-1)$ for $u>1$. For $y=z^{u+o(1)}$ and fixed $u>0$ we obtain
$$
                         F_z(y)\longrightarrow \rho(u).              \tag{2}
$$
This counts spots equally after thresholding. It differs from (1), which weights every spot by its intensity. Both lead to the Dickman function.

**Proof.** For all squarefree denominators write $F(y)=2D(y)/y^2$. By [the elementary count](which-part-of-the-light-is-predictable.md#3-counting-denominators-by-how-dim-they-are), $F$ is bounded, vanishes for $y<1$, and tends to one. To remove an unwanted prime $p>z$, invert the operation of adjoining its optional factor $w_p=p-1$. That operation on normalized counts is $1+T_p$, where
$$
                      T_pf(y)=w_p^{-1} f(y/w_p).
$$
Thus we may expand each inverse as $1-T_p+T_p^2-\cdots$. The expansion is finite at $y$ because only products of weights at most $y$ can contribute and $w_p\ge z$. Ordering the chosen primes and dividing by $k!$ gives
$$
 F_z(y)=F(y)+\sum_{1\le k\le\lfloor\log_z y\rfloor}
 \frac{(-1)^k}{k!}\sum_{p_1,\ldots,p_k>z}
 \frac{F(y/\prod_i w_{p_i})}{\prod_i w_{p_i}}+O_u(1/z).            \tag{3}
$$
Indeed repeated primes in either expansion cost $O_u(1/z)$, since $\sum_{p>z}w_p^{-2}=O(1/z)$, $\sum_{z<p\le y+1}1/w_p=O_u(1)$ by Mertens' theorem, and the number of factors is bounded.

On any fixed $[1,C]$, the measures putting mass $1/w_p$ at $\log_z w_p$ for $p>z$ converge weakly to $dv/v$, by the same prime reciprocal sum. The surface $\sum v_i=u$ has measure zero. Away from it the remaining $F$ converges uniformly to one on the lower side and zero on the upper side, after removing an arbitrarily thin strip. Thus the limit is
$$
 1+\sum_{1\le k\le u}\frac{(-1)^k}{k!}
       \int_{\substack{v_i\ge1\\\sum v_i\le u}}\prod_i\frac{dv_i}{v_i}.
$$
This is $\rho(u)$. On differentiating each integral, multiply by $u=\sum v_i$ on the boundary. The $k$ terms are equal. Each cancels one denominator and leaves the preceding integral with $u-1$ in place of $u$. This gives the defining delay equation. The variant with a strict threshold has the same limit by squeezing between $(1\pm\epsilon)y$ and then letting $\epsilon$ decrease to zero.

## 3. What a random unit of energy sees

From (1) and partial summation, for $0\le a<b$ the probability of $z^a<\varphi(Q)\le z^b$ is
$$
 \frac{F_z(z^b)-F_z(z^a)}{2J_z}
        +\frac{\log z}{J_z}\int_a^b F_z(z^v)\,dv .
$$
The finitely many spots with $\varphi=1$ have vanishing total probability. By (2), $0\le F_z\le F$, and $J_z\sim e^{\gamma_{\rm E}}\log z$, the limit has density $e^{-\gamma_{\rm E}}\rho(v)$ on $v\ge0$, with $\gamma_{\rm E}$ Euler's constant. No probability escapes to infinity since
$$
 \mathbb E\log\varphi(Q)=\sum_{p\le z}\log(p-1)/p\sim\log z.
$$
One can also replace $\log\varphi(Q)$ by $\log Q$ since their expected difference is bounded by the convergent sum $\sum_p p^{-1}\log(p/(p-1))$. See [Pinsky on Mertens products and Dickman distributions](https://arxiv.org/abs/1809.04888).

A convenient interpretation is that asymptotically $e^{-\gamma_{\rm E}}$, about 56.1% of the total energy, goes into directions with $\varphi(q)\le z$. This is a different experiment from [the half-power result for actual primes](which-part-of-the-light-is-predictable.md#5-half-the-power-and-a-uniform-weak-limit).

## 4. The ring comparison

Take the [ring of free fermions](counting-a-fermion-ring-from-coarse-waves.md) with $N$ particles, retain the lowest $B$ positive modes and put $m=N+1$. At the first missing coefficient the population change in the statistic there is exactly $P_m^2$, where $P_m$ is the probability that a random permutation of $m$ letters has no cycle longer than $B$. The recurrence $P_m-P_{m-1}=-P_{m-B-1}/m$ above $B$, with $P_j=1$ through $B$, gives the same delay equation in the limit $m/B\to u$, $B\to\infty$. The ring statistic also achieves the largest relative loss $P_m$ among the specified homogeneous polynomials of clean modes. See [the projection argument](counting-a-fermion-ring-from-coarse-waves.md#9-what-is-common-with-prime-products).

Thus the optical count in (2) and this optimal relative loss have the same limit. By [Dickman's theorem](https://dms.umontreal.ca/~andrew/PDF/msrire.pdf), it also equals the limiting proportion of integers up to $z^u$ whose prime factors are all at most $z$. The numerical comparison has a [separate plan](two-experiments-and-the-largest-allowed-part.md).

## 5. A finite strip with continuous angles

Realistic strips need not contain a full period, whose length can be enormous. Here is one range in which the result still follows, with a smooth incident wave. Let $X\to\infty$ through integers, $z\to\infty$, $\log z\le C\sqrt{\log X}$ with $C$ fixed. Take $g$ as in the [prime wave calculation](which-part-of-the-light-is-predictable.md#1-the-intensity-law). Let $S$ consist of the $n$ in $[X,2X)$ with $\gcd(n,P_z)=1$. Use
$$
 A(v)=\frac{\sqrt X}{|S|}\sum_{n\in S}g(n/X)e^{-2\pi i nv}.
$$
For $Y=\sqrt{X/\lambda}=z^{u+o(1)}$ and fixed $u>0$, we obtain, in one full period of $v$,
$$
       2\lambda\,|\{v:|A(v)|^2>\lambda\}|
             \longrightarrow \rho(u)\int_1^2 |g(x)|^2\,dx .          \tag{4}
$$
The result remains true in probability if $S$ is replaced throughout by a uniform sample of size $M\le |S|$ without replacement, provided $M/(Y^2\log X)\to\infty$. This includes $M\sim X/\log X$. The estimates give no useful numerical error for the [earlier small strip](how-ordinary-gratings-compared.md).

**Proof.** Put $R=\lfloor\log X/(4\log z)\rfloor$, $D=z^R\le X^{1/4}$. In the divisor sum for coprimality discard products of more than $R$ distinct primes. The sum of $1/d$ over discarded divisors of $P_z$ is bounded by
$$
  \sum_{j>R}\frac{(\sum_{p\le z}1/p)^j}{j!}=o(z^{-K})
                      \quad\text{for every fixed }K.
$$
Indeed $R\gg_C \sqrt{\log X}$ and the prime reciprocal sum is $O(\log\log(3z))$. Every discarded $d$ divides at most $2X/d$ positive integers below $2X$. Hence both the unweighted count and the numerator before normalization incur errors $o_g(Xz^{-K})$ uniformly in angle. For the retained terms with $d\le D$, counting multiples gives $|S|=X/J_z+O(D)+o(Xz^{-K})$.

For the amplitude normalized by $J_z/\sqrt X$, Poisson summation in each retained progression gives
$$
 J_z\sqrt X\sum_{\substack{d\mid P_z\\\omega(d)\le R}}\frac{\mu(d)}{d}
                   \sum_{j\in\mathbb Z}\widehat g\big(X(v-j/d)\big),
$$
where $\omega(d)$ counts distinct prime factors. All reduced centers here are at least $D^{-2}$ apart on the line. At most one is closer than $1/(3D^2)$. The combined contribution from the rest, after dividing by $\sqrt X$, is $O_g(J_z^2(D^2/X)^7)$, by the decay of $\widehat g$, summing distances in units of $D^{-2}$ and bounding each coefficient by $J_z\sum_{d\mid P_z}1/d\le J_z^2$.

At a reduced center $a/q$ with $q\mid P_z$, $q\le D$, fill in the coefficient from all discarded denominators too. This costs $o(z^{-K})$ after division by $\sqrt X$, for arbitrary fixed $K$. The coefficient now equals
$$
                 J_z\sum_{\substack{d\mid P_z\\q\mid d}}\frac{\mu(d)}d
                 =\frac{\mu(q)}{\varphi(q)}.
$$
We may include centers with no initial coefficient in this argument. This proves that the threshold test is squeezed by the tests on the isolated peaks with amplitude thresholds $(1\pm o(1))\sqrt\lambda$. Changing back to normalization by the actual count only changes the same factors.

Every peak passing either test must satisfy $\varphi(q)\ll_g Y$ and $|t|\ll_g Y^{1/7}$ for $t=X(v-a/q)$. Since $q\le2\varphi(q)^2$, these imply $q\le D$ and $|t|<X/(3D^2)$ eventually. We can therefore count all passing peaks by integrating $D_z((1\pm o(1))Y|\widehat g(t)|)$ over $t$ and dividing by $X$, using also the strict version. Multiply by $2\lambda$, apply (2) for every $t$ with $\widehat g(t)\ne0$, and dominate by a constant times $|\widehat g|^2$. Plancherel gives (4).

Finally compare the normalized field using $M$ sampled openings with the original one, after dividing both by $\sqrt X$. At any fixed angle the difference is a sampling error in a mean of bounded complex values. Hoeffding's inequality without replacement on the two components and a union bound over $X^3$ equally spaced angles give maximum error $O_g(\sqrt{\log X/M})$ there with probability tending to one. The derivatives of both means are $O_g(X)$, so interpolation costs $O_g(X^{-2})$. Both errors are $o(1/Y)$. This proves the assertion by the same squeeze.

## 6. What the comparison leaves open

The proof of (4) allows the period to far exceed the strip length, but limits the growth of $z$. Taking $z$ near $\sqrt{2X}$ would leave only primes. That choice is outside the proof. In particular it would be unsafe to treat the bright-count rule for primes as a consequence of substituting a large cutoff here. The [prime rule](which-part-of-the-light-is-predictable.md) has its own proof and uses estimates for Dirichlet characters. The present sieve and ring limits need no Riemann hypothesis.

This is a draft derivation, without a claim of priority, an independent proof check or a laboratory demonstration.
