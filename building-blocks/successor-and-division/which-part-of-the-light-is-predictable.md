# Which part of the light is predictable?

**17 December 2026 · Mathematical draft for review.** Consider an ideal row of scattering sites on a line. Open the sites at the primes. Illuminate the row with a slowly varying wave. Some directions receive far more power than others. The bright spots look complicated, yet their sizes have a simple counting rule. Double the brightness required, and the total width of the very bright regions is approximately halved. The absolute constant is predictable too.

The derivation below connects the local rules of division, an intensity distribution and a finite band of zeta zeros. It uses the [verified RH and Dirichlet GRH results](https://math.mit.edu/~drew/shortgrh/). It needs no hypothesis about spacings of zeros or pairs of primes. Our new arguments are written for review, without a claim of priority or a formal verification. [Finite data](the-brightest-peaks-in-the-data.md) and [what is still missing for twin primes](what-the-fainter-half-still-hides.md) are separate.

## 1. The intensity law

Write $e(x)=\exp(2\pi i x)$. Let $g$ be a fixed complex $C^7$ function on the real line supported in $[1,2]$, with energy $E=\int |g(u)|^2du>0$. Define

$$
 A_X(v)=\frac{1}{\sqrt X}\sum_n\Lambda(n) g(n/X)e(-nv),
 \qquad I_X(v)=|A_X(v)|^2,
 \qquad \widehat g(t)=\int g(u)e(-tu)\,du .
$$

The von Mangoldt weight is $\log p$ at $p,p^2,\ldots$, and zero elsewhere. Angles here are dimensionless frequencies, taken modulo one. Length of a subset of a period is denoted by $|\cdot|$. We use unnormalized energy, so the total brightness over a period is $E\log X+O_g(1)$.

**Tail formula.** As $X\to\infty$, suppose $\sqrt X(\log X)^2=o(\lambda)$ and $\lambda=o(X)$. Then

$$
 \boxed{\displaystyle
 \lambda\,|\{v:I_X(v)>\lambda\}|\longrightarrow E/2.}                 \tag{1}
$$

The same conclusion holds for a binary pattern with identical openings at the primes, replacing $\Lambda(n)$ by $(\log X){\bf1}_{n\ {\rm prime}}$ or by $X/P$ on the primes, with $P$ the number in the interval. The proof also works for a fixed finite vector of windows, replacing absolute values by Euclidean norms. The [matrix version](measuring-overlap-with-a-brightness-threshold.md) describes the information this retains.

For a related statement with no threshold tuning, set $Q=\lfloor\sqrt X/(\log X)^4\rfloor$. Take all reduced fractions modulo one with denominator $q\le Q$, and mark a region of radius $(\log X)/X$ around each. The total marked length goes to zero. The marked fraction of the power tends to **one half**. This is a specified set of directions. We do not claim that no other small set can hold more.

### Prior work and scope

* [Torquato, Zhang and de Courcy-Ireland](https://arxiv.org/abs/1804.06279) examined the many rational peaks in prime scattering, their intensities and the pair conjecture. [Humeniuk, Ramsey and Strungaru](https://arxiv.org/abs/2406.13687) proved a continuous counting diffraction limit. Here a fixed-width average and a shrinking search can see different things. Section 5 shows that both behaviors occur for a single normalization.
* The estimates start from the circle method and the explicit formula. See [Soundararajan's notes, pages 19–21](https://math.stanford.edu/~ksound/Notes.pdf#page=19) for the character decomposition and [Ramaré](https://arxiv.org/abs/2109.10180) on restriction estimates. The smooth estimate below keeps the square root of the distance parameter. That dependence matters for (1).
* The [zeta wave calculation](what-the-fainter-half-still-hides.md) is in the tradition of Fujii, Gonek and [Banks, especially Corollary 3.3](https://arxiv.org/pdf/2309.03817#page=9). It is possible to read these bright directions from zeros of the ordinary zeta function. The uniform estimates *across different denominators* below use Dirichlet GRH as well.

## 2. What happens near a fraction

For coprime $a,q$ with $1\le q\le\sqrt X$ and $|t|\le 2\sqrt X/q$, write

$$
 A_X(a/q+t/X)=\frac{\mu(q)\sqrt X}{\varphi(q)}\widehat g(t)+R_{q,a}(t).
                                                                    \tag{2}
$$

Here $\mu$ vanishes when a prime is repeated and equals $(-1)^k$ for a product of $k$ different primes. The number of reduced residues is $\varphi(q)$. Both functions have value one at 1. We will use

$$
\begin{aligned}
 |R_{q,a}(t)|&\ll_g \sqrt{q(1+|t|)}\log X,\\
 \sum_{a\bmod q}^{*}|R_{q,a}(t)|^2&\ll_g\varphi(q)(1+|t|)\log^2 X .
\end{aligned}                                                        \tag{3}
$$

The second estimate also holds for $|t|\le \log X$ without the other restriction. The star denotes coprime residues.

**Reason.** For each character $\chi$ modulo $q$, the sum with $\chi(n)$ in place of $e(-an/q)$ in (2) is

$$
 {\bf1}_{\chi\ {\rm principal}}\sqrt X\widehat g(t)
          + O_g\big(\sqrt{1+|t|}\log X\big).                          \tag{4}
$$

For clarity, this sum still contains $e(-tn/X)$ and the factor $X^{-1/2}$. Inducing from a primitive character only removes prime powers with prime dividing $q$. Their unnormalized total in the interval is at most $O_g(\log(2q))$. To see (4) for a primitive character apply the smoothed explicit formula to $w(u)=g(u)e(-tu)$. The pole at one gives the stated main term. Each nontrivial zero contributes, up to a sign, $X^{i\gamma}M_t(\gamma)$ where

$$
 M_t(r)=\int g(u)e(-tu)u^{-1/2+ir}\,du .
$$

The pure phase uses GRH. The explicit formula here follows by integrating the negative logarithmic derivative times the Mellin transform of $w(n/X)$ and moving left. Zeros at nonpositive integers contribute $O_g(X^{-1/2})$ in total after normalization, including a possible zero at zero. For a contour justification use the usual truncated explicit formula for a primitive character and integrate against $w$ by parts, or move past finitely many trivial zeros and then let the left line tend to minus infinity. On left lines a fixed distance from the trivial zeros the functional equation and the series to the right of one give a logarithmic bound for the logarithmic derivative. The Mellin transform on those lines costs at most a polynomial in the distance moved and in $1+|t|$ after integration by parts, while $X$ to that real part decays geometrically. Horizontal lines can be chosen between zero ordinates. See [Kedlaya on the formula for characters](https://kskedlaya.org/ant/chap-errorbounds2.html).

Put $T=1+|t|$. On every unit interval $J$ we have
$$
 \sup_J |M_t|^2\ll\int_J (|M_t|^2+|M_t'|^2)\,dr.
$$
Summed over disjoint unit intervals this is bounded independently of $t$ by Plancherel in $\log u$. Differentiation just inserts $i\log u$. There are $O(T)$ intervals up to height $40T$, each containing $O(\log(2q(T+2)))$ zeros with multiplicity by the local zero count. Cauchy–Schwarz gives $O_g(\sqrt T\log X)$ for the sum of absolute contributions there. At $|r|>40T$, the derivative of $r\log u-2\pi tu$ has size comparable to $|r|$ throughout the support. Four integrations by parts give $O_g(|r|^{-4})$. The tail satisfies the same bound. This proves (4).

On the units modulo $q$, expand $e(-an/q)$ in characters. The principal coefficient is $\mu(q)/\varphi(q)$ by inclusion-exclusion. For fixed $a$ the sum of the squared absolute coefficients is one. Moreover the coefficients for varying $a$ are those for $a=1$ multiplied by character phases. Cauchy–Schwarz gives the first estimate in (3) and orthogonality in $a$ gives the second. Terms at nonunits are covered by the same prime-power bound as above.

## 3. Counting denominators by how dim they are

For a squarefree denominator with $\varphi(q)=m$, there are $m$ spots, each with intensity proportional to $1/m^2$. Count them with multiplicity. The required elementary asymptotic is

$$
 N(y)=\sum_{\varphi(q)\le y}\mu(q)^2\sim y,\qquad
 D(y)=\sum_{\varphi(q)\le y}\mu(q)^2\varphi(q)\sim y^2/2 .             \tag{5}
$$

A useful way to see the constant in the first formula is to put $r(n)=n/\varphi(n)$ and first use only the primes up to a fixed $B$ to define $r_B$ and the squarefree test. The condition becomes $n\le y r_B(n)$. Split by the divisibility conditions at those primes. The number divided by $y$ has limit

$$
 \prod_{p\le B}\left((1-1/p)+(1/p-1/p^2)\frac{p}{p-1}\right)=1 .
$$

The gain in the upper bound exactly compensates for the loss from the divisibility test, at every prime.

Here are details for the tails. Expanding the nonnegative factors over squarefree divisors gives $\sum_{n\le t} r(n)^2\ll t$, since $\prod_p(1+((p/(p-1))^2-1)/p)$ converges. Similarly $\sum_{n\le t}(r(n)-r_B(n))\ll t/B$ by summing over divisors containing a prime exceeding $B$. Dyadic intervals beyond $Ky$ therefore contribute $O(y/K)$ to the count, including its truncated version. Among $n\le Ky$, the exceptions from a larger prime square or from $r-r_B>\epsilon$ cost $O(Ky/(B\epsilon))$ for $0<\epsilon<1$. For the remaining numbers enlarge the finite cutoff to $y(r_B(n)+\epsilon)$. In the limit the extra count divided by $y$ is at most $\epsilon$, by the same finite split. Take $y$ to infinity first, then $B$, then $K$ to infinity and $\epsilon$ to zero. Partial summation gives $D$. In particular $D(y)\ll y^2$ for all $y>0$. Strict inequalities have the same asymptotic by squeezing.

## 4. Proof of the tail formula

Dirichlet approximation gives a reduced fraction with $q\le\sqrt X$ and $|t|\le2\sqrt X/q$ for every $v$ on the circle. By (3) the remainder is uniformly $O_g(X^{1/4}\log X)=o(\sqrt\lambda)$. Thus it suffices to count the main terms in (2) exceeding $(1\pm o(1))\sqrt\lambda$ in magnitude.

Write $Y=\sqrt{X/\lambda}$. A main term can qualify only for squarefree $q$ with $\varphi(q)\le (1+o(1))Y|\widehat g(t)|$. The bound $q\le2\varphi(q)^2$ follows prime by prime. Since $(1+|t|)|\widehat g(t)|^2$ is bounded,

$$
 q(1+|t|)\ll_g Y^2=o(\sqrt X).
$$

All qualifying points therefore lie in the intervals $|v-a/q|<1/(4q\sqrt X)$ for large $X$. These are disjoint for denominators up to $\sqrt X$, because fractions with different reduced representations are at least $1/(qq')$ apart on the circle. Conversely every formal qualifying term occurs in the range of (2). There is no loss from overlapping copies.

Up to squeezing the argument by $1+o(1)$, the measure is now
$$
 \frac1X\int_{\mathbb R}D(Y|\widehat g(t)|)\,dt .
$$
Multiplication by $\lambda$ leaves a factor $1/Y^2$. Apply (5), dominated convergence and Plancherel. This proves (1). Boundaries at which $\widehat g$ vanishes contribute nothing.

For the binary form replace $g$ by $g_X(u)=g(u)\log X/\log(Xu)$ in the von Mangoldt sum and remove higher powers. The family converges in $C^7$ to $g$. The normalized contribution of higher powers is $O_g(\log^2 X)$ even by counting integer bases, which is $o(\sqrt\lambda)$. The prime number theorem gives $X/P\sim\log X$. All estimates used in this proof remain uniform for these windows. Fixed finite vector sums follow from (3) componentwise and the triangle inequality.

## 5. Half the power and a uniform weak limit

Orthogonality gives total power $X^{-1}\sum\Lambda(n)^2|g(n/X)|^2$. The prime number theorem with the RH error and partial summation yield
$$
 \int_0^1 I_X(v)\,dv=E\log X+\int |g(u)|^2\log u\,du+o(1).
$$
Higher powers have total integrated squared contribution $O_g(X^{-1/2}\log^3 X)$. They are disjoint from primes in coefficient space. The pointwise change in amplitude for a binary mask need not be small at every angle, but the integrated squared change after the window adjustment in Section 4 is this small.

Let $\Omega$ consist of the reduced rational neighborhoods with $q\le Q$ and $|t|\le B$ in (2), where $B=\log X$ and $Q=\lfloor\sqrt X/(\log X)^4\rfloor$. Their total length is $O(BQ^2/X)$ and they are disjoint. The second estimate in (3) gives
$$
 \int_{\Omega}|R|^2\,dv \ll_g Q^2 B^2\log^2 X/X\ll_g(\log X)^{-4}.
$$
The integrated squared main term is
$$
 \left(\int_{-B}^B|\widehat g(t)|^2\,dt\right)
 \sum_{q\le Q}\frac{\mu(q)^2}{\varphi(q)}
 = E\log Q+O_g(1).                                                    \tag{6}
$$
For the last step, the Dirichlet series of the denominator weights is $\zeta(1+s)$ times
$$
 \prod_p(1+p^{-s}/(p-1))(1-p^{-1-s}).
$$
The product has value one at zero and its expanded coefficients converge absolutely with a small positive power of their index. Indeed the two nonconstant terms have coefficients $1/(p(p-1))$ and $-1/(p(p-1))$. Convolve with the harmonic sum to obtain $\log Q+C+o(1)$. The Fourier tail is negligible by the smoothness of $g$.

By Cauchy–Schwarz the integrated absolute difference of the two **intensities** on $\Omega$ is $o(1)$. Dividing (6) by total power proves the half claim. The proof also applies to $Q=\lfloor X^\alpha\rfloor$, $0<\alpha<1/2$, yielding $\alpha$ of the total. For the binary pattern use $g_X$ as above with the corresponding normalization and the integrated bound on higher powers. The leading fractions are unchanged.

In the [finite test](what-the-brightest-prime-waves-should-do.md), $B=6$ and $Q=\lfloor\sqrt X/\log X\rfloor$. Then the integrated squared remainder is only bounded, which still suffices for a limiting **fraction** of $\int_{-6}^6|\widehat g|^2/(2E)$. This choice provides no general $o(1)$ control of an absolute Fourier coefficient. That distinction matters for the [gap-two problem](what-the-fainter-half-still-hides.md).

For a fixed integer $h\ne0$ the full Fourier coefficient of the intensity is a weighted count of gaps of length $|h|$. Its ratio to total power tends to zero. For a short proof remove higher powers by the squared bound above. For primes $p,p+h$ in the window, $p$ avoids $-h$ modulo each fixed small prime $\ell\nmid h$ once $X$ is large. Among the nonzero residues this excludes a fraction $1/(\ell-1)$. The prime number theorem in fixed arithmetic progressions bounds the upper limiting proportion of such $p$ by the product of $1-1/(\ell-1)$ over any finite set of those primes. This can be made arbitrarily small. Thus the number of pairs is $o(X/\log X)$, enough after weighting and division by the total. Trigonometric approximation gives **weak convergence to uniform length measure** for the normalized power.

There is no conflict. First fixing the angular resolution and then taking $X$ large gives the uniform limit. Following the appropriate shrinking intervals as $X$ grows detects a finite fraction of the energy on a set of vanishing length.

## 6. How much power can the brightest regions hold?

There is a partial extremal consequence of (1). For fixed $1/2<\delta<1$ let $E_X$ range over arbitrary measurable sets of length at most $X^{-\delta}$. Then
$$
 \lim_{X\to\infty}\sup_{E_X}
 \frac{\int_{E_X} I_X(v)\,dv}{\int_0^1 I_X(v)\,dv}
 =\frac{1-\delta}{2}.                                                \tag{7}
$$

Indeed the energy above $\lambda=X^\delta$ is asymptotic to $E(1-\delta)\log X/2$. Use integration of the tail, with the endpoint term $\lambda|\{I_X>\lambda\}|=O(1)$. Formula (1) is uniform on $[X^\delta,X/\log X]$ by the sequential criterion. The measure bound $O_g(1/t)$ at higher levels $t\le C_g X$ follows by the same argument using $D(y)\ll y^2$, and the trivial maximum is $O_g(X)$ by the prime number theorem. The final range contributes $O_g(\log\log X)$. For the upper bound on any set, the part below $X^\delta$ contributes at most one. For the lower bound use the set above $cX^\delta$ for fixed $c>E/2$. It has the permitted length eventually and the same leading energy. The same proof works for binary openings.

Equation (7) is sharp in its stated range. Extending it to much larger sets requires better control of moderately bright directions. In particular, the proof does not classify the whole intensity distribution at the scale of the mean.
