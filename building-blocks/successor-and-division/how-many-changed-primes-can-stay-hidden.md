# How many changed primes can stay hidden?

**17 December 2026 · Research draft for review.** We obtain a bound of order $\log\log X$ on the combined number of detectable differences between two generator lists. A construction of Pavlenkov attains this order. This note builds on [From inexact zeros to nearly every prime](from-inexact-zeros-to-nearly-every-prime.md), which uses the proved Riemann hypothesis as recorded in [the MIT verification files](https://math.mit.edu/~drew/shortgrh/). No independent refereeing, formalization or priority claim is intended.

## 1. Result

A discrete Beurling system $Q$ is a locally finite list of real generators greater than one tending to infinity. The count $N_Q(x)$ includes all formal products through $x$, with distinct exponent vectors counted separately, including 1. Write $P$ for the ordinary primes. Suppose
$$
N_Q(x)=ax+O((1+\log x)^B),\qquad a>0,\quad 0\le B<\infty . \tag{1}
$$
Suppose also that **one** of these conditions holds.

1. The ordinary nontrivial zeta zeros can be matched, one-sidedly, with the zeros of $Z_Q$ at the [accuracy in the logarithmic row](from-inexact-zeros-to-nearly-every-prime.md#1-the-question-and-the-result). In particular, exact inclusion with multiplicities suffices.
2. $\pi_Q(x)-\pi(x)=O(x^\theta)$ for some $0\le\theta<1/2$.

The first condition gives equality of zeros with multiplicity throughout $\Re s>0$ by the preceding result. The second implies the first by partial summation of the log Euler products and RH. Neither prescribes a functional equation for $Q$.

**Theorem.** Match each ordinary prime to the nearest label within absolute distance $1/4$, breaking ties in a fixed order. For every fixed $K>0$, the following combined count is
$$
\boxed{O_K(1+\log\log X)} \qquad (X\ge3). \tag{2}
$$

* Count the unpaired labels of both systems through $X$.
* Count the matched pairs with smaller member at most $X$ and ordinary distance greater than $\exp(-(\log X)^K)$.

Constants can depend on the system and hypotheses. The *same* matching works at all cutoffs and resolutions. This includes every fixed inverse-polynomial resolution by increasing $K$. It bounds $\left|\pi_Q(x)-\pi(x)\right|$ by $O(1+\log\log x)$ as well, since at most one matched pair can straddle a cutoff.

The scale of the estimate is the logarithm of the number of digits. The [exact classification](when-the-prime-waves-identify-the-primes.md) is stronger for bounded errors, even permitting weaker spectral accuracy. An error smaller than a logarithm can already allow infinitely many changes, as §6 explains.

### Idea

Give more weight to times when a selected group of suspect ordinary primes all contribute in the direction we want. This makes a missing prime register in the log ratio of the two zeta functions. The average of that ratio bounds the reading only after accounting for how selective we have been. A new label might imitate the effect of a missing prime by one of its higher powers, or by interfering with several primes at once. Both forms of imitation incur a discount. Too many such imitations would place too many formal products of the new labels at nearly identical sizes. This last constraint makes the comparison work even with real and repeated generators.

## 2. A bound on the cost of giving some times more weight

Put $H=Z_Q/\zeta$ and take the holomorphic logarithm on $\Re s>0$ fixed by the Euler products. We use two consequences of the preceding proof.

* $H$ is holomorphic and nonzero in that half-plane. On each fixed half-plane $\Re s\ge\sigma>0$, $\log H(s)=O_\sigma(\log(2+|\Im s|))$ by [the circular log estimate for the two counts](what-the-two-counts-determine.md#3-how-two-different-counts-force-local-agreement).
* With $\sigma=1/\log T$ and $T$ large,
$$
\int_{1\le |t|\le T^2}|H(\sigma+it)|^2\,\frac{dt}{|t|}
\ll (\log T)^{2B+1+o(1)}. \tag{3}
$$
This is [(8)–(10) of the preceding proof](from-inexact-zeros-to-nearly-every-prime.md#6-the-two-estimates-on-the-left-edge) with the same $\sigma$ and twice the log height. The estimate there only requires $\sigma\log |t|=O(1)$ in this range. On $|t|\le1$ the squared bound $O((\log T)^{2B+2})$ suffices. For $|t|>T^2$, a bound $|H(\sigma+it)|\ll(1+|t|)^{C}(\log T)^{B+1}$ with absolute $C$ suffices and follows from the functional equation for $\zeta$, its polynomial reciprocal bound to the right of $3/4$ at large heights and (1).

Use the Fourier convention $\widehat W(v)=\int W(t)e^{-itv}\,dt$. Choose $W$ real, even, nonnegative and Schwartz with integral one and Fourier support in $[-1,1]$, by squaring the inverse transform of a real even smooth bump supported in $[-1/2,1/2]$ and normalizing. Let $d\nu=T^{-1}W(t/T)dt$. Then
$$
\int |H(\sigma+it)|^2\,d\nu\ll(\log T)^{2B+1+o(1)} \tag{4}
$$
by (3) and rapid decay of the weight.

If $R$ is a positive trigonometric polynomial with $\int R\,d\nu=1$, Jensen's inequality twice gives
$$
\begin{aligned}
\int R\,\log|H|\,d\nu
&\le \tfrac12\log\int |H|^2\,d\nu+\tfrac12\int R\log R\,d\nu\\
&\le \tfrac12\log\int |H|^2\,d\nu+\tfrac12\log\int R^2\,d\nu. \tag{5}
\end{aligned}
$$
First apply Jensen to $|H|^2/R$ under $R\,d\nu$, then to $R$ under the same measure. The term involving $R\log R$ is the relative entropy of the selected observations compared with the original weighting.

## 3. Test simultaneously for many missing primes

Write $L=\log X$, $z=\log L$. Take $A>\max(4,K+2)$ fixed,
$$
T=\exp(L^A),\qquad \sigma=L^{-A}.
$$
Select $n\le\lceil z^2\rceil$ distinct ordinary primes $p_i\le 2X$ for which no label of $Q$ is within **log** distance $1/T$. Use
$$
R(t)=\prod_{i=1}^n (1-\tfrac12\cos(t\log p_i)).
$$
For $\mathbf e\in\{-1,0,1\}^n$ put $r_{\mathbf e}=\prod p_i^{e_i}$. The frequency $\log r_{\mathbf e}$ has coefficient $(-1/4)^{|\mathbf e|_1}$. In $R^2$ the exponents range from $-2$ to 2. All nonconstant frequencies in either case are separated from zero by more than $2/T$ for large $X$. Indeed their rational products differ from one and their numerators and denominators have log size $O(nL)$. Thus
$$
\int R\,d\nu=1,\qquad \int R^2\,d\nu=(1+1/8)^n. \tag{6}
$$

We calculate the left side of (5) using the real part of the log Euler series. A prime power $v^j$ from either list, with sign $+$ for $Q$ and $-$ for $P$, contributes
$$
\pm \frac{(v^j)^{-\sigma}}{j}
\sum_{\mathbf e}(-1/4)^{|\mathbf e|_1}
 \widehat W\big(T(\log(v^j)-\log r_{\mathbf e})\big). \tag{7}
$$
To justify this beyond absolute convergence, the signed measure on the log axis with atoms $\pm1/j$ at $\log(v^j)$, tilted by $e^{-\sigma u}$, has Fourier transform $\log H(\sigma+it)$ in distributions. Test first against a smooth compactly supported function of $u$, invert on the line 2, and shift to $\sigma$ using the logarithmic growth bound in §2 and rapid vertical decay. This identifies the tilted measure on compact tests, which is all that is needed since the Fourier transform of $R(t)W(t/T)$ is smooth and compactly supported. The calculation is made for each fixed $T$ and uses no uniform bound for the implied constant in the contour shift. Formula (7) involves only finitely many locations.

An ordinary prime power contributes only when it is one of the $p_i$ themselves, since an integer within log distance $1/T$ of $r_{\mathbf e}$ must equal it by rational separation. Thus the total ordinary contribution is
$$
\frac14\sum_i p_i^{-\sigma}=(1/4-o(1))n. \tag{8}
$$
For a label $q$ of $Q$, a term can contribute only at
$$
|\log(q^j)-\log r_{\mathbf e}|\le1/T . \tag{9}
$$
The zero vector is excluded by the fixed minimum $q_{\min}>1$. For a singleton vector, necessarily $j\ge2$ by our selection of missing primes, so the absolute contribution for this match is at most $1/8$. For larger vectors the bound is $1/16$ even for $j=1$. We used $|\widehat W|\le1$.

## 4. How many labels can imitate the selected primes?

Each individual label has at most one match $(j,\mathbf e)$ in (9). Indeed $j\ll nL$ by the minimum label. Two matches would put $r_{\mathbf e}^{j'}$ and $r_{\mathbf e'}^j$ within log distance $O(nL/T)$. Their rational heights have logarithms $O((nL)^2)$, so they are equal. Unique factorization gives $j'\mathbf e=j\mathbf e'$, forcing $j=j'$ and $\mathbf e=\mathbf e'$. Equal labels, if present, are still counted separately.

Select $m$ distinct occurrences having matches, with $m\le \lceil 3z^2\rceil$. For each match choose an integer coefficient $0\le c_i\le J=\lfloor L\rfloor$. There are $(J+1)^m$ choices. The sums $\sum_i c_i\mathbf e_i$ have at most $(2mJ+1)^n$ possible values. For each common sum the different formal products $\prod_i q_i^{j_i c_i}$ lie within log distance $2mJ/T$ of one another and have log size $O(mJnL)=O(z^4 L^2)$. Thus they lie in an ordinary interval of length less than one. By (1) there can be at most $O((1+z^4L^2)^B)$ such formal products per sum. Hence
$$
(J+1)^m\ll (2mJ+1)^n(1+z^4L^2)^B,
\qquad
m\le(1+o(1))n+O_B(1). \tag{10}
$$
Here $\log J\sim z$ and $\log(2m+1)=O(\log(2+z))$. The bound is uniform over the selected labels and primes. If more than $\lceil3z^2\rceil$ matches existed, selecting that many would already contradict (10). So (10) holds for their total.

Combining (5)–(10) gives
$$
(1/8-o(1))n-O_B(1)
\le\int R\,\log|H|\,d\nu
\le (B+1/2+o(1))\log\log T+\tfrac n2\log(9/8).
$$
Since $\tfrac12\log(9/8)<1/16$ and $\log\log T=A z$, this implies $n=O_{A,B}(z)$. In particular the initial cap $\lceil z^2\rceil$ cannot be reached. Every other ordinary prime through $2X$ has a partner within ordinary distance $4X/T<\exp(-L^K)$, hence so close under the fixed matching as well.

## 5. Extra labels and the exact scale of the conclusion

Let $D_0$ be the unmatched ordinary primes and $B_0$ the extra labels of $Q$. As in [§4 of the preceding proof](from-inexact-zeros-to-nearly-every-prime.md#4-why-extra-generators-are-controlled-too), we have for real $0<s<1/2$,
$$
\log Z_{B_0}(s)
\le O(1+B\log(1/s))+\sum_{p\in D_0}\log(1-p^{-s})^{-1}.
$$
Here the contribution of all matched movements is bounded uniformly by $\sum_p O(1/(p\log p))<\infty$. The count bound of §4 gives $\sum_{p\in D_0}p^{-t}\ll 1+\log(1/t)$ for $0<t\le1$ by partial summation, with exponential decay as $t\to\infty$. Expanding the last sum in powers and summing with weights $1/j$ thus gives $O((1+\log(1/s))^2)$. Now take $s=L^{-2}$. Each extra $q\le X$ contributes at least $\log L$ to $\log Z_{B_0}(s)$ since $1-q^{-s}\le s\log q$. This proves (2).

**A separate consequence of repeating recipes.** For $B<1$, fix $b>(b+1)B$ and $A'>b+1$. Any two distinct recipes with products at most $X$ must have log distance exceeding $\exp(-L^{A'})$ for large $X$. Otherwise mix $i$ copies of one with $m-i$ copies of the other, $0\le i\le m=\lceil L^b\rceil$. The $m+1$ recipes are distinct and lie in an ordinary interval of length at most $X^m m\exp(-L^{A'})<1$. The count bound there is $O((1+mL)^B)=o(m)$, impossible. In particular all products are distinct. For $B\ge1$ one cannot use this simple separation argument. The aggregate count in (10) still works.

## 6. Sharpness in order

[Pavlenkov, Theorem 1.1 and equation (4.3)](https://arxiv.org/pdf/2611.37453) gives ordinary primes $r_i$ with
$$
r_{i+1}\asymp r_i^\lambda,\qquad \lambda=201/100 .
$$
Delete 2, 3 and 5, and replace each $r_i$ by $\sqrt{r_i}$. The particular choice in that paper gives $a=1$ and error $O((\log x)^{\log 2/\log\lambda})$. The difference of the generator counts stays bounded, so the hypotheses hold. Also $\log r_i\asymp\lambda^i$ by iteration starting sufficiently far along the sequence. Thus
$$
\#\{i:r_i\le X\}=\frac{\log\log X}{\log\lambda}+O(1).
$$
For large $i$ the preceding roots are far below $r_i$, and the next root is far above it because $\lambda>2$. Hence every such $r_i$ is unmatched. In particular the $\log\log X$ in (2) cannot be replaced by a smaller order uniformly over systems satisfying (1), even with density one, $B<1$, and exact agreement of all the zeros in the open right half-plane.

This is sharpness of the **order of the number of visible changes**. The best constant, the smallest allowable error for a nonordinary system of density one and the possibility of arbitrarily tiny movements are distinct questions.
