# Repeated prime factors under addition

**16 December 2026. Written mathematics.** Sections 1–3 are unconditional identities and equivalences. Section 4 uses the ordinary integer abc inequality for its upper bound. The construction attaining the bound is elementary. Section 5 uses its fixed-polynomial consequence and explicitly identifies the stronger input needed for moving offsets. No local Lean proof, priority claim or independent proof of RH or abc is asserted. See the [source review](../../reviews/literature/alpoge-openai-arithmetic-2026-12.md) and [finite checks](../../certificates/prime-birth/successor_repetitions.py).

For a positive integer $n$, put
$$
R(n)=\log\frac{n}{\operatorname{rad}(n)}
=\sum_p (v_p(n)-1)_+\log p,\qquad \operatorname{rad}(n)=\prod_{p\mid n}p.
$$
Use natural logarithms and the empty product $1$. Give each distinct prime one copy for free. Then $R$ measures the logarithmic size of the remaining copies. For example $72=2^3 3^2$ has one copy each of $2,3$ and repeats worth $\log 12$. A prime and a squarefree composite both have $R=0$.

This quantity connects three questions in the [original idea](../../ORIGINAL_IDEA.md). Which steps are new under division? What persists from one step to the next? How much repetition can occur in the same short interval?

## 1. Recovering prime powers exactly

For any arithmetic function $f$, let $Df(n)=f(n)-\sum_{d\mid n,\ d<n}Df(d)$, computed in increasing order. Equivalently $D$ is Dirichlet convolution with the Möbius function. Then
$$
\begin{array}{c|c}
f(n)&Df(n)\\ \hline
\log n & \Lambda(n)\\
\log\operatorname{rad}(n)&\mathbf1_{n\text{ prime}}\log n\\
R(n)&\mathbf1_{n=p^j,\ j\ge2}\log p .
\end{array}
$$
Each row follows by summing the right side over divisors of $n$. In particular
$$
\boxed{DR(m^2)=\Lambda(m)},\qquad
\sum_{m\le x}DR(m^2)=\psi(x).
$$
Indeed $m^2$ is a power of one prime exactly when $m$ is, for $m>1$. Thus the repetitions alone recover both the first occurrence of a prime and all its powers. For $m=6$, $R(36)=\log 6$ is used up by $DR(4)+DR(9)$, so $DR(36)=0$. For $m=8$, $DR(64)=\log 2$.

It follows by the classical [von Koch criterion](https://doi.org/10.1007/BF02403071) for the prime error, equivalently by partial summation between the prime-counting function and $\psi$, that RH is equivalent to
$$
\sum_{m\le x}DR(m^2)=x+O(\sqrt{x}\log^2 x)\qquad (x\to\infty).
$$
This is an exact change of observable. Computing it to $x$ requires information at indices as large as $x^2$. The inversion gives no error bound.

## 2. What survives an additive shift

Define the mean $M$ and the centered covariance $C(h)$ by ordinary averages over $1\le n\le X$ as $X\to\infty$, with a fixed integer $h\ge1$. Thus $C(h)$ is the limit of the average of $(R(n)-M)(R(n+h)-M)$. Then
$$
M=\sum_p\frac{\log p}{p(p-1)},\qquad
C(1)=-\sum_p\left(\frac{\log p}{p(p-1)}\right)^2,
$$
$$
\boxed{C(h)-C(1)=
\sum_{\substack{p^j\mid h\\j\ge2}}
\frac{p+1}{p-1}\frac{(\log p)^2}{p^j}.}\tag{1}
$$

**Proof.** Expand $R(n)=\sum_{p\ \mathrm{prime}}\sum_{j\ge2}\log p\,\mathbf1_{p^j\mid n}$. First restrict to finitely many prime powers. Each indicator has mean $p^{-j}$. For different primes the shifted indicators have product mean equal to the product of their means, by the Chinese remainder theorem. For the same prime at depths $a,b\ge2$ the congruences are compatible exactly when $p^{\min(a,b)}\mid h$. In that case their joint density is $p^{-\max(a,b)}$. At $h=1$ every such joint density vanishes. The new contribution for $\min(a,b)=j$ is
$$
(\log p)^2\left(p^{-j}+2\sum_{b>j}p^{-b}\right)
=\frac{p+1}{p-1}\frac{(\log p)^2}{p^j}.
$$

To remove the cutoff, the mean square of the unshifted discarded sum is bounded by the tail over discarded pairs $p^a,q^b$ of
$$
\sum_{p,q}\sum_{a,b\ge2}\frac{\log p\log q}{\operatorname{lcm}(p^a,q^b)} .
$$
This follows by counting multiples up to $X$. The different-prime part is bounded by $M^2$, and the same-prime part by $\sum_p(\log p)^2\sum_{j\ge2}(2j-3)p^{-j}<\infty$. For the shifted sum use the same bound up to $X+h$, with the factor $(X+h)/X$. Cauchy–Schwarz gives convergence of the means and products, proving (1).

**Consequences.** Every squarefree positive shift gives exactly the minimum covariance. The covariance is higher at every other positive shift, though it can remain negative, as at $25$. The shift $4$ adds $3(\log 2)^2/4$ to the minimum. At $8$ another $3(\log 2)^2/8$ appears. In particular the shift $1$ is special as a generator of counting, but the minimum does not single it out. Two consecutive integers can both have large repeated factors, such as $8$ and $9$, provided different primes supply them.

## 3. Recovering the RH scale from the lag averages

There is a second route if only the function of the shift in (1) is kept. Put $B=D(C-C(1))$, meaning $D$ applied to $h\mapsto C(h)-C(1)$. By (1),
$$
B(p^j)=\frac{p+1}{p-1}\frac{(\log p)^2}{p^j}\quad(j\ge2),
\qquad B(h)=0\text{ otherwise}.
$$
Consequently $m\sqrt{B(m^2)}$ equals $\Lambda(m)\sqrt{(p+1)/(p-1)}$ for $m=p^a$, $a\ge1$, and vanishes elsewhere. For $x\ge2$,
$$
0\le \sum_{m\le x}m\sqrt{B(m^2)}-\psi(x)
\le \sum_{p\le x}\frac{\log p}{p-1}\left\lfloor\frac{\log x}{\log p}\right\rfloor
\le \log x\,(1+\log x).
$$
Here $\sqrt{1+2/(p-1)}-1\le1/(p-1)$. Thus the same RH criterion holds with $\sum_{m\le x}m\sqrt{B(m^2)}$ in place of $\psi(x)$. This uses exact limiting covariances at each lag. The proof gives no uniform estimate for replacing them by finite samples as $x$ grows. Near a prime square the signal is only of order $(\log p)^2/p^2$.

## 4. A sharp two-point law, assuming integer abc

Assume that for every $\varepsilon>0$ there is a constant $K_\varepsilon$ with $c\le K_\varepsilon\operatorname{rad}(abc)^{1+\varepsilon}$ whenever $a,b$ are positive coprime integers and $a+b=c$. Then, for every real $0\le\delta\le1$,
$$
\boxed{\limsup_{n\to\infty}\ \max_{1\le h\le n^\delta}
\frac{R(n)+R(n+h)}{\log n}=1+\delta.}\tag{2}
$$
The maximum is over integers $h$. This measures the largest combined repetitions relative to the size of one number, while allowing the gap to grow. It concerns exceptional pairs, whereas (1) concerns averages.

**What abc measures.** For $\gcd(n,h)=1$, exact cancellation gives
$$
R(n)+R(h)+R(n+h)-\log(nh)
=\log\frac{n+h}{\operatorname{rad}(nh(n+h))}.
$$
Thus integer abc is equivalent to a uniform upper bound of $\varepsilon\log(n+h)+O_\varepsilon(1)$ on the left for every $\varepsilon>0$. To see equivalence in both directions, divide the logarithmic form of abc by $1+\eta$ and take $\varepsilon=\eta/(1+\eta)$. The gap has its own prime factors. Its repetitions reduce the upper bound available to the endpoints.

**Upper bound for all pairs.** For $1\le h\le n$, write $g=\gcd(n,h)$ and apply abc to $n/g+h/g=(n+h)/g$. The radical of the product is at most $\operatorname{rad}(n)\operatorname{rad}(n+h)\,h/g$, since the middle factor is $h/g$. Thus
$$
R(n)+R(n+h)\le \log n+\log h+
\frac{\varepsilon}{1+\varepsilon}\log\frac{n+h}{g}
+\frac{\log K_\varepsilon}{1+\varepsilon}.
\tag{3}
$$
In particular the remainder after the first two terms is bounded above by $o(\log n)$ uniformly for these $h$, by taking $\varepsilon$ arbitrarily small. This gives the upper bound, even for pairs with a large common factor.

**Attainment without abc.** Take $n=2^r$ with $r\ge1$. In fact, allow any integer window length $1\le H\le n$. Choose the largest power $Q=3^j\le H$, allowing $j=0$, and take the first multiple of $Q$ strictly above $n$. Call it $n+h$. Then $1\le h\le Q\le H$ and $Q>H/3$. Consequently
$$
R(n)+R(n+h)\ge\log(n/2)+\log(Q/3)>\log(nH)-\log18.
$$
This also holds for $Q=1$ since $R(n+h)\ge0$. Take $H=\lfloor n^\delta\rfloor$ to get the matching lower bound in (2) for every $\delta$, including both endpoints.

For example, start at $4096=2^{12}$. Within $\sqrt{4096}=64$ steps one can force a multiple of $27$. Just eight steps suffice, since $4104=2^3\cdot3^3\cdot19$. The construction uses only the regular spacing of multiples. The hard part is excluding substantially better pairs at arbitrarily large scales.

Thus the largest possible limiting total for an adjacent pair is one, and it is $3/2$ for a gap of at most $\sqrt n$. These are limits superior. Even $8,9$ exceed one at their finite scale.

**What follows a power of two?** Subtract $R(n)=\log(n/2)$ from both bounds. For $n=2^r$ as $r\to\infty$, assuming abc,
$$
\boxed{\max_{1\le h\le H}R(2^r+h)=\log H+o(r)
\quad\text{uniformly for }1\le H\le2^r.}
$$
The lower bound is within $\log 9$ of $\log H$ unconditionally. In particular $R(2^r+1)=o(r)$ under abc. Almost all of the logarithmic size of $2^r+1$ must then come from distinct primes. This allows repeated factors, and says nothing about whether $2^r+1$ is prime.

## 5. Every limiting pattern in a fixed window

For distinct fixed integer offsets $h_1,\ldots,h_k$ with $k\ge1$, the subsequential limits of
$$
\left(\frac{R(n+h_i)}{\log n}\right)_{i=1}^k
$$
are precisely the vectors $t_i\ge0$ with $\sum_i t_i\le1$, assuming integer abc. This extends the repository's [fixed-prime result](fixed-prime-successor-depth.md) by allowing the primes responsible for the repetitions to vary without a cutoff. Each first copy has to be removed. Counting the first copies too would make the sum tend to $k$.

**Upper bound for fixed offsets.** Use the classical polynomial consequence of abc for the squarefree polynomial $F(X)=\prod_i(X+h_i)$ of degree $k$,
$$
\log\operatorname{rad}(|F(n)|)\ge(k-1-\varepsilon)\log n-O_{F,\varepsilon}(1).
\tag{4}
$$
For completeness, here is a proof for these split polynomials. For $k=1$ the bound is trivial. Otherwise map the smallest and largest roots affinely to $0,1$, so all marked values are rational in $[0,1]$. While an interior value $t=a/(a+b)$ remains, with $a,b$ positive integers, compose with
$$
z\longmapsto \frac{z^a(1-z)^b}{t^a(1-t)^b}.
$$
This sends both endpoints to $0$ and $t$ to $1$, with all values still in $[0,1]$. The number of distinct marked values drops. The resulting polynomial $f$ of degree $d$ has rational coefficients, sends every root of $F$ to $0$ or $1$, and has every finite critical value in $\{0,1\}$ by the chain rule. Thus $f(1-f)$ has exactly $d+1$ distinct complex roots, since its degree is $2d$ and the total excess multiplicity is $\deg f'=d-1$.

Write $f=A/L$ with $A\in\mathbb Z[X]$, $L$ a fixed positive integer. The distinct factors of $A(L-A)$ outside $F$ have a product of degree $d+1-k$. Hence $\operatorname{rad}(|LA(n)(L-A(n))|)\ll_f\operatorname{rad}(|F(n)|)n^{d+1-k}$, absorbing fixed contents into the constant. Reorder the signed identity $A(n)+(L-A(n))=L$ as a sum of positive terms and divide by their gcd, at most $L$. For large $n$ the largest reduced term is $\gg_f n^d$. Applying abc with exponent $1+\eta$ gives (4) upon taking $d\eta/(1+\eta)\le\varepsilon$.

Since the radical of the product is at most the product of the radicals, (4) gives $\sum_i R(n+h_i)\le (1+o(1))\log n$. No pairwise coprimality of the shifted numbers is required.

**Attainment.** Add a spare distinct fixed offset with target $1-\sum_i t_i$. Now the targets sum to one. Choose distinct fixed primes $p_i$, one per offset, and for $X\to\infty$ impose
$$
n\equiv-h_i\pmod{p_i^{\lfloor t_i\log X/\log p_i\rfloor}}.
$$
The product of the moduli is at most $X$, so the Chinese remainder theorem gives $X\le n<2X$. Each coordinate is at least $t_i-O(1/\log X)$ after normalization, since only the first copy is lost. The upper bound on the enlarged window forces every coordinate to converge to its target. Forget the spare coordinate. This extra offset is important when the displayed targets leave room for unprescribed prime factors.

**Moving offsets, with an additional input.** If the number $k\ge2$ is fixed but the distinct integer offsets vary with $n$, the same upper bound holds for $\max_i |h_i|=n^{o(1)}$ (equivalently use $\log(2+\max_i|h_i|)=o(\log n)$). Here use [OpenAI, *The abc conjecture*, Theorem B](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-abc-conjecture-December-11-2026/paper.pdf) as a separate input. Apply it over $\mathbb Q$ to $Y\prod_i(X+h_iY)$ at $(n:1)$. The coefficient height is $O_k(1+\log(2+\max|h_i|))$, the form is primitive, and the truncated count is exactly $\log\operatorname{rad}(|F(n)|)$. Its degree $k+1$ gives the coefficient $k-1-\varepsilon$ in (4). The implied constant must be uniform in the form. The fixed-polynomial proof above does not give that uniformity.

Thus even the sum of the largest **fixed number** of normalized repetitions in a window of subpolynomial length has limit superior at most one. The pair result (2) shows why a window of any positive power length changes the answer. Summing over *all* positions of a growing window would be different. For instance, every fourth integer contributes at least $\log 2$.

## Finite checks

Run `python3 certificates/prime-birth/successor_repetitions.py` from the repository root. For depths through $2^5,3^3,5^2$ the script tests the finite version of the covariance difference for all nine ordered prime pairs and lags $1$ to $101$ over the full period $21600$ using exact rational coefficients. For $n\le10^6$ it checks the divisor inversion by exact integer division and separately illustrates the covariance with floating-point averages.

| Shift | Empirical covariance | Formula with baseline summed over primes through 1,000,036 |
|---:|---:|---:|
| 1 | −0.162347 | −0.163290 |
| 2 | −0.162097 | −0.163290 |
| 4 | +0.196823 | +0.197050 |
| 8 | +0.376239 | +0.377220 |
| 9 | +0.104742 | +0.104921 |
| 25 | −0.007711 | −0.007872 |
| 36 | +0.463819 | +0.465261 |

These tests verify finite identities and illustrate slow or fast convergence at selected cutoffs. They cannot establish the asymptotic bounds.
