# A test of the same pitch from different primes

**17 December 2026 · Set before evaluating these product comparisons.** We have seen the [previous test with prime pairs](when-two-prime-products-nearly-agree.md). We have calculated theoretical integrals and counts of input primes and products for planning. The purpose here is to try to break the more specific prediction in [Section 6 of the derivation](what-changes-at-each-product-length.md#6-a-tensor-test-that-can-fail). We will report all the named settings, including any failures.

## Three ways to split the same total

Keep the definitions of $L$, $B_W$ and the smooth bump $F$ from the [first plan](a-test-of-close-prime-products.md). Use the time density proportional to $\sin^{16}(\pi(t/R-1))$ on $[R,2R]$ throughout this test, normalized to total mass one. Put
$$
 W_h(u)=F((u-0.65-h)/0.06),\qquad
 C_h=B_{W_{-h}}B_{W_h},\qquad h\in\{0,0.13,0.26\}.
$$
These choices use **disjoint sets of primes** for the three products. Each product has the same sum of its band centers and the same continuous convolution $W_{-h}*W_h=W_0*W_0$. At $R=2^j$, $j=18,20,22$, measure the real symmetric matrix
$$
 M_{hl}=\frac{\operatorname{Re}\{\mathbb E_{\rm ind} C_h\overline{C_l}
                         -\langle C_h\overline{C_l}\rangle\}}{V_*^2},
 \qquad V_*=\int u W_0(u)^2\,du .
$$
The independent phase average is diagonal by disjointness. Its diagonal is the exact squared norm of the product coefficients, counting repetitions. The limiting prediction is the same number in every entry,
$$
 D=\int(s-1)_+|(W_0*W_0)(s)|^2\,ds/V_*^2\approx 0.04556.
$$
At the largest height predict that (i) all six distinct entries are closer to $D$ than to zero, (ii) for each pair the absolute difference-mode deficit $|M_{hh}+M_{ll}-2M_{hl}|$ is less than $D/2$, and (iii) the largest eigenvalue divided by three lies between $0.6D$ and $1.4D$. Also report the three eigenvalues at each height, and the density adjustment replacing one in the ramp by $1+\log(t/R)/L$ and averaging over the same time weight. The adjustment is heuristic.

## More than two factors

For each row use the same single smooth bump on $(a,b)$ as in the first plan and form $B_W^k$. Report the independent prediction using the exact finite coefficient formula, and
$$
 D_{k,R}=\frac{\mathbb E_{\rm ind}|B_W|^{2k}-\langle|B_W|^{2k}\rangle}
                   {(\sum_p |c_p|^2)^k},\qquad
 D_k=\frac{\int (s-1)_+|W^{*k}(s)|^2\,ds}{(\int u W(u)^2\,du)^k}.
$$

| Factors $k$ | Lower $a$ | Upper $b$ | Powers $j$ in $R=2^j$ |
|---:|---:|---:|---|
| 3 | 0.25 | 0.495 | 18, 20, 22, 24, 26, 28 |
| 4 | 0.20 | 0.332 | 26, 28, 30, 32, 34 |
| 5 | 0.16 | 0.249 | 34, 36, 38, 40 |
| 6 | 0.14 | 0.199 | 42, 44, 46 |

For $k=3,4$ predict that the last value in each row is closer to $D_k$ than to zero. We will compare with the density adjustment as well. Treat $k=5,6$ as exploratory because relatively few primes carry substantial weight and the predicted relative differences are extremely small. In every row, moments with fewer than $k$ factors on each side are in the direct separation range.

## Calculation and checks

Use explicit integer products and the integrated time kernel, including only nearby pairs with a bound on the omitted sum. Verify the exact-product part by a separate coefficient calculation, compare to direct time sampling at a small feasible setting, and check sensitivity to the kernel cutoff. Use no zeta zeros. These tests have no implication of a uniform bound at greater heights.
