# Two experiments and the largest allowed part

**17 December 2026 · Numerical plan.** We know of a curve that describes how often a random permutation has no long cycles and how often an integer has no large prime factor. It also gives the size of [a measurable drop in an ideal quantum ring](counting-a-fermion-ring-from-coarse-waves.md). Does it describe how many bright spots a filter makes? This plan follows a theoretical calculation and the [partial sieve tests](how-ordinary-gratings-compared.md) on nine known fields. It precedes the numerical comparisons below.

## The two measurements

1. A repeating strip has period $P_z=\prod_{p\le z}p$, with openings at the residues relatively prime to that period. Normalize the central intensity to one. Count the discrete directions $k/P_z$, $0\le k<P_z$, at least as bright as $Y^{-2}$, including ties. A direction with reduced denominator $q$ has intensity $1/\varphi(q)^2$. Test that prediction against direct Fourier transforms for $z=2,3,5,7,11,13,17$. At larger sizes use exact integer counts $D_z(Y)=\sum_{q\mid P_z,\ \varphi(q)\le Y}\varphi(q)$ and report $F_z=2D_z(Y)/Y^2$.
2. In the ring let $B=z$ be the highest observed mode. At $m=uz=N+1$ use the square root of the population drop in coefficient power. This equals the fraction of permutations of $m$ objects with no cycle longer than $B$. Compute it by the recurrence $mP_m=\sum_{j=1}^{\min(m,B)}P_{m-j}$, $P_0=1$. This checks a population formula. There is no sampling or added noise here.

Take $z=16,64,256,1024,4096,16384$ and $u=1/2,1,3/2,2$ with $Y=z^u$ exactly. Also test $u=5/2$ through $z=1024$. Use a separate check by enumerating all divisors through $z=31$.

## Predictions

Both quantities should approach the Dickman function $\rho(u)$, equal to one through $u=1$, then given by $u\rho'(u)=-\rho(u-1)$. They should approach it very differently. In particular the optical count need not be a probability and may exceed one. For fixed $u>1$ the first correction predicted for it is

$$
 F_z(z^u) \simeq \rho(u)+\frac{b_1}{\log z}\rho'(u),\qquad
 b_1=\gamma_{\rm E}-\frac12+
 \sum_p\left(\frac{\log p}{p-1}-\frac{\log(p-1)}p\right)
 \simeq 1.41264 .
$$

Here $\gamma_{\rm E}$ is Euler's constant and logs are natural. No coefficient is fitted to these counts. At $u=1$ use the derivative from the left, hence zero. Below one the derivative is also zero.

For $u>1$ I expect the first correction to reduce absolute error in at least **12 of the 16** comparisons, including the largest tested $z$ for each $u$. I expect the permutation fraction to lie closer to the limit than the uncorrected optical count at all three of those largest sizes. Report all discrepancies including any failures. More terms, different sizes and performance as a practical estimator will count as follow-up analyses.
