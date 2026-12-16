# Hearing the zeta zeros in interaction order

**17 December 2026 · Analytic research draft.** The [verification of RH](https://math.mit.edu/~drew/shortgrh/) is an input to the wave formulas. The equivalences in §3 also have reverse implications. No priority or independent verification claimed.

## 1. One change of scale

Take [the dials of period at most $N$](how-many-readings-make-a-wave.md). For each frequency in a full cycle count how many of the $h=\pi(N)$ possible readings can be spared in reproducing it. Call the resulting saving $S$. All frequencies have equal weight.

* With the highest prime powers available separately, take $N=x^2$.
* With all whole periods available, take $N=x^3$.

The two histograms have different shapes. Their limiting means in the Poisson laws are $\log 2$ and $\log 3$. **Their first fluctuations have the same source.** To first order the entire probability distribution changes as though just one number, its Poisson parameter, had moved. Measuring any fixed layer over increasing $x$ recovers every frequency of the nontrivial zeta zeros, including its multiplicity.

Write $d=2,3$ respectively for these cases, $F_d(N)=\Pr(S=0)$ and
$$
 M(x)=\prod_{p\le x}(1-1/p)^{-1},\qquad
 E_M(x)=\sqrt x\log x\big(\log M(x)-\gamma_E-\log\log x\big).
$$
Here $\gamma_E$ is Euler's constant. For integer $x\to\infty$ put $p_{d,j}=(\log d)^j/(d\,j!)$. The proposed statement in the norm of absolutely summable sequences is
$$
 \sum_{j\ge0}\left|
 \sqrt x\log x\left(\Pr_{N=x^d}(S=j)-p_{d,j}\right)
 - p_{d,j}\left(1-\frac{j}{\log d}\right)E_M(x)\right|=o(1).
 \tag{1}
$$
The coefficient is nonzero for each integer $j\ge0$. For a cutoff that allows $h-j-1$ readings per term, the missing fraction is $\Pr(S\le j)$. Its fluctuation has coefficient exactly $p_{d,j}$ by telescoping. This is also the fluctuation in the optimal relative squared error on a single pulse.

## 2. Independent coordinates to higher precision

Recall $Q_p=p^{e_p}$, the largest power through $N$, and the random local order $r_p$ from [the exact count](how-many-readings-make-a-wave.md#2-exact-counts). These orders are independent. In case 2 the number saved is exactly $T_2=\#\{p:r_p=1\}$. In case 3 put $T_3=\#\{p:r_p\le\sqrt N\}$. Both are sums of independent indicators with probabilities
$$
 b_{2,p}=p^{-e_p},\qquad b_{3,p}=p^{-\lceil e_p/2\rceil}.
$$
The two coordinates here index the cases, not the bases. Put $P_d=\prod_p(1-b_{d,p})$ and $\lambda_d=\sum_p b_{d,p}$ over primes through $N$.

There can be no saving beyond $T_3$ since two local orders above $\sqrt N$ cannot share a period. Conversely, match every active order at or below $\sqrt N$ to a different active prime just above $\sqrt N$. To make this precise let $K=\lceil\log N\rceil$ and let $q_K$ be the $K$th prime above $\sqrt N$. By [Baker, Harman and Pintz, Theorem 1](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf#page=1), applied in consecutive intervals, $q_K-\sqrt N\ll K N^{0.525/2}$. This estimate is independent of RH. All these primes lie below $N$ for large $N$.

The mean $\lambda_3$ is bounded, by the estimates below and Mertens' theorem. The probability $T_3>K$ is at most $\lambda_3^K/K!$ by a union bound over $K$-sets. The probability any of the first $K$ possible partners has order 1 is at most $K/\sqrt N$. If a local order $r=p^a$ lies in $(N/q_K,\sqrt N]$, then $Q_p\ge r^2$ and the probability of that order is $\varphi(r)/Q_p\le1/r$. This interval contains $O(1+K N^{0.525/2})$ integers. Outside the three exceptions there are enough active primes and every pairing fits. Hence
$$
 \Pr(S\ne T_3)\ll N^{-19/80}\log N . \tag{2}
$$
This is a coupling of the full distributions. For the top layer alone the correction in [formula (1) of the counting note](how-many-readings-make-a-wave.md#2-exact-counts) already gives the bound with $K=1$ and no logarithm.

For $p>N^{1/d}$ we have $b_{d,p}=1/p$. For smaller primes the sums of $b_{d,p}$ are
$$
 \sum_{p\le N^{1/d}}b_{d,p}
 =\begin{cases}
 (3+o(1))N^{-1/3}/\log N& d=2,\\
 (5+o(1))N^{-1/5}/\log N& d=3 .
 \end{cases} \tag{3}
$$
In case 2 the leading contribution is $e_p=2$, in case 3 it is $e_p=3,4$. Use $\sum_{p>y}p^{-2}\sim 1/(y\log y)$ by partial summation. In case 2 the remaining $e\ge3$ sum to $O(N^{-1/2}\log N)$ by bounding the sum of $n^{-e}$ over integers $n>N^{1/(e+1)}$ for each $e$. In case 3 the corresponding $e\ge5$ total is $O(N^{-2/7}\log N)$ by [the same integral bound](how-many-readings-make-a-wave.md#a-high-probability-event). In both cases the maximum $b_{d,p}$ in the smaller range tends to zero. For example $Q_p>\sqrt N$ gives $b_{3,p}\le Q_p^{-1/2}<N^{-1/4}$.

Consequently, with $R_d(N)$ equal to the right-hand side of (3),
$$
 \log F_d(N)=\log M(N^{1/d})-\log M(N)-R_d(N).
 \tag{4}
$$
The use of $o(1)$ in $R_d$ absorbs the difference between $F_d$ and $P_d$ by (2), as well as the quadratic terms. The logarithms of $F_d$ and $P_d$ are well defined and bounded for large $N$ by Mertens' theorem and (3).

## 3. Two formulations of RH and a smaller difference

Each of the following statements, separately for $d=2$ or $d=3$, is equivalent to RH.
$$
 \boxed{F_d(N)=1/d+O_\epsilon(N^{-1/(2d)+\epsilon})\quad
 \text{for every }\epsilon>0.} \tag{5}
$$
For the forward implication $\theta(x)=x+O(\sqrt x\log^2 x)$ gives $\log M(x)-\gamma_E-\log\log x=O(x^{-1/2}\log x)$ by partial summation and Mertens' theorem. Apply (4).

Conversely let $B(x)=\log M(x)-\gamma_E-\log\log x$. Apply (4) and (5) at $N=x^d$ for integer $x$. They give $B(x)-B(x^d)=O_\epsilon(x^{-1/2+\epsilon})$. Telescoping at $x,x^d,x^{d^2},\ldots$ uses only $B(v)\to0$ from Mertens' theorem and gives the same bound for $B(x)$, also valid between integers. The terms beyond first degree in $-\log(1-1/p)$ have tail $O(1/x)$. Thus $\sum_{p\le x}1/p=\log\log x+C+O_\epsilon(x^{-1/2+\epsilon})$. Partial summation against $v\log v$ gives $\theta(x)=x+O_\epsilon(x^{1/2+\epsilon})$ after decreasing $\epsilon$ in the input. Adding higher powers gives the corresponding bound on $\psi(x)$. Its Mellin integral continues $-\zeta'/\zeta$ to $\Re s>1/2$ with no pole there except at 1. The functional equation gives RH.

The ratio of the two fractions at their respective scales loses the first wave completely. By (4), RH at the larger arguments, and cancellation at $x$,
$$
 \log\frac{3F_3(x^3)}{2F_2(x^2)}
 =-\left(\frac53+o(1)\right)\frac{x^{-3/5}}{\log x}. \tag{6}
$$
The small power separating $3/5$ from $1/2$ warns that these asymptotics can be slow at numerical sizes.

## 4. From one layer to the whole histogram

The probability law of $T_d$ differs in total variation from $\operatorname{Pois}(\lambda_d)$ by $O(\sum b_{d,p}^2)$, using the independent Bernoulli comparisons in [the earlier calculation](how-many-readings-make-a-wave.md#a-matching-attaining-the-bound). The sum over $p>N^{1/d}$ is $O(N^{-1/d})$. Over the smaller primes it is at most the maximum probability times (3). Thus this error and the error in (2) are $o(1/(\sqrt x\log x))$ when $N=x^d$.

Also $-\lambda_d=\log P_d+O(\sum b_{d,p}^2)$. By (4) and the RH estimate for $B(x^d)$,
$$
 \lambda_d=\log d-\frac{E_M(x)+o(1)}{\sqrt x\log x}.
$$
The derivative of Poisson mass at $j$ is the mass at $j-1$ minus that at $j$, interpreting negative indices as zero. The second derivative therefore has sum of absolute values at most four, uniformly. Since $E_M(x)=O(\log^2 x)$, Taylor expansion in this norm proves (1).

## 5. Identifying the waves

Set $E_d(x)=\sqrt x\log x\log(dF_d(x^d))$ for integer $x\ge2$. Equations (3)–(4) give $E_d(x)=E_M(x)+o(1)$. Let the nontrivial zeros be $\rho=1/2+i\gamma$ with multiplicity, and let $m_\omega$ count those with $\gamma=\omega$. Then for every real $\omega$,
$$
 \boxed{\lim_{X\to\infty}\frac1{\log X}
 \sum_{2\le n\le X}\frac{E_d(n)}{n^{1+i\omega}}
 ={\bf1}_{\omega=0}+\frac{m_\omega}{1/2-i\omega}.} \tag{7}
$$
By (1), replacing $E_d$ by the normalized error in any single layer and dividing by its coefficient gives the same limit.

Here is a derivation keeping the complex phase. Use $E(t)=\theta(t)-t$ and
$$
 K(x)=\int_x^\infty E(t)t^{-2}\left(\frac1{\log t}+\frac1{\log^2 t}\right)dt,\qquad
 W(x)=\sum_\rho\frac{x^{i\gamma}}{1/4+\gamma^2}.
$$
Integration by parts on $(x,\infty)$ for the prime reciprocal sum, using the tail $O(1/x)$ for higher terms, gives
$$
 E_M(x)=\frac{E(x)}{\sqrt x}-\sqrt x\log x\,K(x)+O(\log x/\sqrt x).
$$
By [the integrated explicit formula from Nicolas, detailed in (8) of the analytic appendix](a-local-formula-for-smooth-numbers.md#4-the-endpoint-and-the-waves), $\sqrt x\log x\,K(x)=-2-W(x)+O(1/\log x)$. The series for $W$ converges absolutely. Passing to $\psi$ adds the prime-square contribution $\sqrt x+O(x^{1/3}\log^2 x)$ to $\theta(x)$. Thus
$$
 E_M(x)=\frac{\psi(x)-x}{\sqrt x}+1+W(x)+O(1/\log x).
$$

For a direct check of (7) write $U(t)=e^{t/2}t K(e^t)$. This is locally absolutely continuous, bounded and $-2-W(e^t)+O(1/t)$ for large $t$. Almost everywhere
$$
 E_M(e^t)=\frac{-U'(t)-U(t)/2}{1+1/t}+O(te^{-t/2}).
$$
Multiply by $e^{-i\omega t}$ and average over $\log 2\le t\le\log X$. On integrating by parts, the boundary terms and the contribution of the derivative of $1/(1+1/t)$ tend to zero after division by $\log X$. The result is $-(1/2+i\omega)$ times the mean coefficient of $U$. The term $-2$ supplies 1 at frequency zero, and $-W$ supplies $(1/2+i\omega)m_\omega/(1/4+\omega^2)$ after the multiplier. There is no real zero at $1/2$, for example by the alternating zeta series. Between consecutive integers $\log M$ is constant, and $E_M$ changes by $O(1/\sqrt n+\log^2 n/n)$ on $[n,n+1)$. Thus the integral has the discrete average (7), with error tending to zero.

For background compare [Lamzouri on the bias in Mertens' product](https://arxiv.org/abs/1410.3777). We used the tail integral to fix the sign in our convention. In particular the contribution of the prime-count wave $-1/\rho$ combines with $1/(\rho(1-\rho))$ to give **$1/(1-\rho)$**. A distribution alone would not fix that phase.

## 6. What the conclusion requires

The frequencies in (7) are in the logarithm of the **size of the experiment**. The frequencies used to construct each histogram are waves in the **tick of a single cycle**. These are distinct variables. No physical vibration with a frequency of 14.13 hertz has been inferred. Equation (7) uses exact fractions at unbounded sizes and a limiting average. It gives neither a finite resolution guarantee nor a faster algorithm for finding zeta zeros.

There is a [separate route using only differences between optimal design sizes](four-design-costs-and-the-prime-count.md). That route allows a finite test of how quickly such a reconstruction becomes useful.
