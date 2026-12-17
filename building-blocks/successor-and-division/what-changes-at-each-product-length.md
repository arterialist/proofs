# What changes at each product length

**17 December 2026 · Derivation for review.** We start from ordinary primes, obtain a result by unique factorization for short products, and give the prediction of the full GUE conjecture in the next range. The conjectural step is explicit. This is a calculation in the existing theory of restricted correlations and mock-Gaussian statistics. No priority is claimed.

## 1. The question in plain language

Give every prime a steady wave. The frequency is the logarithm of the prime, so multiplying two numbers adds their frequencies. Listen for a time of order $R$. Compare a wave made from $k$ factors to another wave made from $k$ factors.

* Equal products have exactly the same factors, up to order. They reinforce each other every time.
* Unequal products below $R$ by a fixed power have enough separation for their waves to drift apart many times. Their total effect disappears after averaging.
* Once the products grow past $R$, even different lists of primes can have almost the same pitch. One must now account for the **signs** of their effects. Proximity alone does not tell us whether the waves reinforce or cancel.

Each prime below $R^{1/k}$ stays on the short side of this comparison. Thus we can hide the effect from the test of two factors by lowering the cutoff and look for it in a test of three. At the first order where it can appear, the random-matrix prediction takes a particularly simple form. Only the average over all ways to split a fixed total frequency matters.

[An experiment with two factors](when-two-prime-products-nearly-agree.md) tests the prediction, including deliberately scrambled waves.

## 2. A hierarchy of tests

Fix an integer $k\ge2$ and $0<a<b<1/(k-1)$. Take a smooth, possibly complex $W$ on the line supported on $[a,b]$. Put
$$
 L=\log(R/(2\pi)),\quad u_p=\log p/L,\quad
 B_W(t)=\sum_p c_p p^{-it},\quad c_p=u_p W(u_p)/\sqrt p,\quad
 V_R=\sum_p |c_p|^2\to \sigma^2=\int u|W(u)|^2\,du .
$$
The limit follows from the prime number theorem by partial summation. Use the probability density $8\sin^4(\pi(t/R-1))/(3R)$ on $[R,2R]$ and denote averages by brackets. The same arguments work with a fixed smooth probability density of $t/R$ supported inside the interval $(1,2)$.

**By separation alone**, for $m+n\le 2k$ with $(m,n)\ne(k,k)$,
$$
 \lim_{R\to\infty}\langle B_W^m\overline{B_W}^n\rangle
 ={\bf1}_{m=n}m!\sigma^{2m}.                                      \tag{1}
$$
This also holds for $(k,k)$ if $kb\le1$. These are the moments of a complex Gaussian with independent real and imaginary parts of variance $\sigma^2/2$. The same conclusion with the appropriate covariances holds for mixed windows.

**Assuming the full GUE conjecture** for the local distribution of zeta zeros, with [RH](https://math.mit.edu/~drew/shortgrh/) as an input to the explicit formula, the remaining moment in this range satisfies
$$
 \lim_{R\to\infty}\langle |B_W|^{2k}\rangle
 = k!\sigma^{2k}-\int (s-1)_+ |W^{*k}(s)|^2\,ds.                     \tag{2}
$$
Here $x_+=\max(x,0)$ and $W^{*k}$ is the ordinary $k$-fold **additive** convolution. For nonnegative $W$ positive somewhere above $1/k$, the deficit is strictly positive. Even with RH available, the GUE input for (2) when $kb>1$ is an additional assumption.

## 3. Direct separation and unique factorization

Group the terms of $B_W^m$ by their integer product $M$, with coefficients $d_m(M)$. Unique factorization fixes the multiset of primes given $M$. Consequently
$$
 \sum_M |d_m(M)|^2=(m!)^2 [z^m]\prod_p\sum_{j=0}^m
              \frac{|c_p|^{2j}}{(j!)^2}
 \le m! V_R^m.                                                     \tag{3}
$$
Terms with a repeated prime cost $O_m(\max_p |c_p|^2 V_R^{m-1})$ in the unrestricted expansion for $m\ge2$, by counting the pairs of positions that could coincide. Thus the bound is asymptotically an equality up to $o(1)$. A product of $m$ primes cannot equal a product of $n\ne m$ primes.

The time average of $(M/N)^{-it}$ has modulus $O((1+R|\log(M/N)|)^{-5})$, by four integrations by parts and one more on the remaining smooth interval, including its endpoint terms. For $|\log(M/N)|>\log 2$, the total error is $O(R^{-5+b(m+n)/2})=o(1)$, using (3) and Cauchy–Schwarz over products. For closer ratios both products are at most $H=2\exp(bL\min(m,n))$. Away from the diagonal each row and each column of absolute kernel values has sum $O((H/R)^5)$, by $|\log(M/N)|\ge |M-N|/H$. The operator norm has the same bound by Cauchy–Schwarz. This proves (1) whenever $b\min(m,n)<1$.

At $m=n=k$, $kb=1$, the kernel still has bounded norm. First cut $W$ off smoothly just below $b$. The discarded part has arbitrarily small limiting coefficient norm in (3) for $m=1$. In the product difference, each term has at least one such small factor. For different windows the same norm bound follows by Cauchy–Schwarz over at most $m!$ orderings per product. This controls the discarded contribution uniformly in the limit and proves the endpoint by approximation.

Equation (3) is also the exact finite mean square if each prime has an independent uniform phase on the circle. Independent phases therefore provide a comparison with no fitted parameters.

## 4. What the zero conjecture supplies

Write $f(x)=\widehat W(x)=\int W(u)e^{-2\pi ixu}\,du$ and let $\mathcal S$ be the intensity-one sine process, whose $j$-point factorial density is the determinant of the $j$ by $j$ matrix with entries $\sin(\pi(x_i-x_l))/(\pi(x_i-x_l))$, interpreted as one on the diagonal.

Under GUE, $-B_W$ converges in joint moments to $\sum_{x\in\mathcal S} f(x)$, for any finite list of these windows. We give details since the normalization, weighting of the height and moment tails matter here.

* In the [distributional explicit formula](all-local-spacings-from-short-prime-sums.md#3-why-the-test-only-needs-primes), pair with $L^{-1}e^{-itv} W(v/L)$. Only the positive-frequency prime-power term enters, with a minus sign. The background is $o(1)$ uniformly since $W$ is supported away from zero and $e^{bL/2}/R\to0$. The omitted negative ordinates contribute $o(1)$ by rapid decay. The powers of exponent at least two are bounded uniformly in $t$ and tend to zero in mean square by the same short-polynomial estimate as in that note. Interpolation removes them in every fixed moment.
* For $\xi_{R,t}=\sum_{\gamma>0}\delta_{(t-\gamma)L/(2\pi)}$, every fixed $L^q$ norm of $\xi_{R,t}([j,j+1])$ is bounded uniformly for integer $|j|\le RL/(4\pi)$ under uniform sampling on $[R,2R]$. Indeed translate the sampling interval by $-2\pi j/L$ and cover it by a bounded number of dyadic intervals of comparable height. Apply [Fujii's bound in Arias de Reyna and Rodgers, Corollary 35](https://arxiv.org/pdf/2311.13441#page=27), covering a fixed multiple of the microscopic interval if necessary. On more distant strips use the deterministic unit-interval bound $O(\log(2+R+|j|))$. Rapid decay of $f$ and the triangle inequality now give a tail tending to zero in every fixed $L^q$, uniformly as $R$ grows. The sine law has the corresponding bounds from its determinantal densities. This extends compactly supported GUE moment convergence to the Schwartz tests used here.
* Replacing $\log R$ by $L$, or by $\log(cR)$ for fixed $c>0$, changes the scale by a factor tending to one. The preceding tail argument and uniform continuity on compacts justify this for the statistics of zeros. To pass from uniform averaging to the stated weight, apply GUE on each dyadic interval in $[0,cR]$, $1\le c\le2$, keeping only a fixed number $J$ from the top. The remaining interval of relative length $c/2^J$ has vanishing contribution as $J\to\infty$ in the iterated limit. Indeed above $\sqrt R$ the strip argument applies there with comparable logarithms on each dyadic interval and gives bounded moments. Below $\sqrt R$ even the deterministic $O(\log R)$ bound for the statistic suffices. Subtract two such integrals and approximate a continuous weight by step functions. All these estimates apply to products by Hölder's inequality.

## 5. Why the first correction is one convolution

For a moment, dilate the sine process by sending each point $x$ to $x/d$ for $d>0$. The kernel is now the Fourier projection with interval $[-d/2,d/2]$. Consider the joint cumulant of $k$ copies of the statistic of $f$ and $k$ copies of its conjugate. A cumulant is the coefficient of $z_1\cdots z_{2k}$ in the logarithm of the joint exponential generating function with a separate variable for each copy. All lower moments at $d=1$ agree with Gaussian moments by (1). Thus this cumulant is exactly the difference of (2) from its Gaussian term.

Assign variables $v_i$ with sum zero, the first $k$ positive and the last $k$ negative. Weight them by
$$
 \prod_{i\le k} W(v_i)\prod_{i>k}\overline{W(-v_i)}
$$
and integrate in the first $2k-1$ coordinates, with the last determined by the sum. The extra multiplier for the cumulant is
$$
 \sum_{\mathcal P} (-1)^{m-1}(d-\operatorname{span}(\mathcal P))_+.       \tag{4}
$$
Here $\mathcal P$ runs over cyclically ordered partitions of the labelled indices into $m$ nonempty blocks, for all $1\le m\le 2k$. Sum the $v_i$ within each block. The span is the largest minus the smallest partial sum of these block sums, starting at zero. A cyclic rotation leaves the span unchanged.

For completeness, the determinantal expansion of the exponential generating function has vertex weight $h=e^{\sum z_i f_i}-1$ with $f_i=f$ or $\bar f$. Expand each determinant in permutations. A permutation splits uniquely into cycles. Taking the formal logarithm retains single cycles, each with sign $(-1)^{m-1}$. Extracting the coefficient assigns nonempty blocks of labels to the vertices, with each cyclic order counted once. These are finite expansions at the specified degree, with absolutely integrable vertex weights. Write each kernel along the cycle as the integral of an exponential over $[-d/2,d/2]$. The vertex integrations require successive frequency differences to be the block sums, by Fourier inversion. One free frequency remains in the intersection of the translated intervals. Its length is exactly $(d-\operatorname{span})_+$. This proves (4).

We can avoid a separate combinatorial cancellation identity for the affine part of (4). For $d>kb$ every span is below $d$. The statistic $f(x/d)$ for the unit sine process corresponds to $W_d(v)=dW(dv)$, which has endpoint $b/d<1/k$. By Section 4 under the same GUE hypothesis and the already proved (1) in this short range, its cumulant is zero. The integral of the expression with the positive parts removed is affine in $d$ and vanishes on that entire ray. It therefore vanishes at $d=1$ as well.

Write $s=\sum_{i\le k}v_i$. A span exceeding one requires a consecutive sequence of blocks whose sum exceeds one. It must contain **every** positive index because $(k-1)b<1$. It must contain **no** negative index since the absolute sum on the complementary sequence would then be at most $(k-1)b$. Conversely, if all positive blocks are consecutive and all negative blocks are consecutive with no mixed blocks, the span equals $s$.

For $j$ positive blocks and $l$ negative blocks the count is $j!S(k,j)l!S(k,l)$, where $S(k,j)$ counts partitions of $k$ labelled objects into $j$ nonempty sets. Start at the unique transition from negative to positive. The signed count of these partitions is
$$
 -\left(\sum_{j=1}^k(-1)^j j!S(k,j)\right)^2=-1,
$$
by evaluating the expansion of $x^k$ in falling factorials at $x=-1$. Adding the positive parts back into (4) therefore integrates to
$$
 -\int (s-1)_+\,|W^{*k}(s)|^2\,ds ,
$$
as claimed. No spacing conjecture was used in the direct separation argument of Section 3.

## 6. A tensor test that can fail

Instead of weighting each factor the same way, take a symmetric finite sum of products of possibly different permitted windows, written $H(u_1,\ldots,u_k)$. Form the sum over **ordered** $k$-tuples of primes
$$
 C_H(t)=\sum_{p_1,\ldots,p_k}
    H(u_{p_1},\ldots,u_{p_k})
    \prod_{j=1}^k\frac{u_{p_j}}{\sqrt{p_j}}p_j^{-it}.
$$
Write $A_H(s)$ for its weight integrated over all ways to split $s$,
$$
 A_H(s)=\int H(u_1,\ldots,u_{k-1},s-u_1-\cdots-u_{k-1})\,
                        du_1\cdots du_{k-1}.
$$
By polarization of (2), or by the same labelled calculation, the GUE prediction is
$$
 \lim\langle |C_H|^2\rangle
 =k!\int |H(u)|^2\prod_j u_j\,du_1\cdots du_k
       -\int(s-1)_+ |A_H(s)|^2\,ds .                                 \tag{5}
$$
Thus **at fixed total frequency the correction has rank at most one**. The full dependence on how we split that frequency survives in the first term. The correction only sees one linear functional. This distinction is important for the idea that a single projection might encode a much larger object.

For example take $k=2$ and put
$$
 H(u,v)=W''(u)W(v)+W(u)W''(v)-2W'(u)W'(v).
$$
On each line $u+v=s$ this is the second derivative in $u$ of $W(u)W(s-u)$. Hence $A_H(s)=0$ for every $s$, even when $b$ is close to one. The predicted deficit vanishes. This is a symmetric nonzero weight for a nonzero real smooth bump, so the sum itself need not vanish. It gives a control on exactly the same inputs as the usual fourth moment.

## 7. Context and limits

The separation range is closely related to the restricted correlations of [Rudnick and Sarnak](https://www.math.tau.ac.il/~rudnick/papers/RudnickSarnakCRAS1994.pdf). See [Rodgers on arithmetic consequences of GUE](https://brad-rodgers.github.io/gueandarith.MMJ.03312024.pdf) for a wider arithmetic formulation. [Baluyot, Conrey, Irfan and Snaith](https://arxiv.org/abs/2611.05000) study long polynomials with coefficients given by convolutions of the von Mangoldt function, their mean squares and the related short-interval variances. The formulation here uses a separate smooth restriction on each prime and isolates the first possible departure for that restriction. It does not evaluate all the contributions for longer products. A prediction for this one family of second moments of products is weaker than a proof of the [full spacing criterion](all-local-spacings-from-short-prime-sums.md).
