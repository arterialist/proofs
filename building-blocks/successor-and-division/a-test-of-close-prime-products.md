# A test of close prime products

**17 December 2026 · Set before computing the prime-wave fourth moments.** The [full spacing criterion](all-local-spacings-from-short-prime-sums.md) predicts laws for all orders. Here we test one fourth-order consequence. It asks what happens when the products of two primes are very close, even though the products are unequal. The input consists of ordinary primes only. We have evaluated the smooth theoretical integrals to select the bands and have worked with other prime sums. We have not evaluated this comparison.

## Measurement

Take heights $R=2^j$, $j=12,14,16,18,20,22$ and let $L=\log(R/(2\pi))$. The constant shift from $\log R$ does not affect the limiting statement. For each of four intervals $(a,b)$, define $W(s)=F((2s-a-b)/(b-a))$ with $F(u)=\exp(-u^2/(1-u^2))$ for $|u|<1$ and zero otherwise. Put
$$
 B(t)=\sum_p c_p e^{-it\log p},\qquad
 c_p=\frac{\log p}{L\sqrt p}W(\log p/L),\qquad
 V=\sum_p c_p^2 .
$$
Integrate with probability density $\frac8{3R}\sin^4(\pi(t/R-1))$ on $[R,2R]$, writing $\langle\cdot\rangle$ for this average. Record both the normalized second moment $\langle|B|^2\rangle/V$ and the fourth-moment difference
$$
 D_R=\frac{2V^2-\sum_p c_p^4-\langle|B|^4\rangle}{V^2}.
$$
The first two terms in the numerator give the exact expected fourth moment for independent uniform phases, or equivalently the contribution from $pq=rs$. Subtracting the measured fourth moment isolates the total signed contribution from unequal products.

Use intervals $(0.10,0.49)$, $(0.30,0.70)$, $(0.40,0.80)$ and **$(0.40,0.98)$**, the primary one. If a small height has no nonzero coefficient, report the setting as undefined. At every defined setting compare with zero and
$$
 D=\frac{\int_1^{2} (s-1)|(W*W)(s)|^2\,ds}
         {(\int sW(s)^2\,ds)^2}.
$$
We predict $D_R$ at the primary band and highest height is closer to $D$ (about 0.248) than to zero. As a secondary check, compare with the average of the same integral with $(s-1)_+$ replaced by $(s-1-\log(t/R)/L)_+$. This correction models varying local density. We have no finite bound guaranteeing this approximation.

For a scrambled comparison use the primary band at $R=2^{18}$ and 16 independent sets of phases, uniform on $[0,2\pi)$ from NumPy PCG64 seeds 610800 through 610815 in increasing order of active primes. Multiply each $c_p$ by its own phase factor and keep it fixed throughout integration. Report the mean and spread of $D_R$ and the rank of the original measurement among those values. Use no fitted coefficients.

Check the exponential sums against direct evaluations and check numerical quadrature by refinement, including an explicit four-prime sum at a small feasible setting. Report the values across every band and height. This test cannot prove a limiting identity.
