# From inexact zeros to nearly every prime

**17 December 2026 · Research draft for review.** Classical RH is a proved input. See the [MIT verification record](https://math.mit.edu/~drew/shortgrh/) and [the independent development for Dedekind zeta functions](https://math.mit.edu/~drew/erh/). This note uses the [contour multiplier](when-the-prime-waves-identify-the-primes.md#4-moving-the-contour-despite-imperfect-agreement) from a companion argument. No formalization, independent refereeing or priority claim is intended.

## 1. The question and the result

Could a small, persistent change in a few prime frequencies be invisible except at those frequencies? We allow arbitrary new real building blocks and we assume very regular counting of all their products. In this setting sufficiently accurate agreement at high frequencies forces **exact** agreement of all the zeros, including those at low heights. It also controls the actual building blocks. The two conclusions have different strengths.

Use discrete Beurling systems as follows. $P$ denotes ordinary primes. The labels $q$ of $Q$ are real numbers greater than one, with finitely many up to each cutoff. Count every finite exponent vector once, including the empty one, giving the product measure $\mathcal N_Q$ with cumulative count $N_Q(x)$. Take $a>0$, $E(x)=N_Q(x)-ax$. The zeta function $Z_Q(s)=\int x^{-s}d\mathcal N_Q(x)$ has the Euler product over $Q$ in $\Re s>1$. In both cases below it continues to $\Re s>0$ by
$$
Z_Q(s)=\frac{as}{s-1}+s\int_1^\infty E(x)x^{-s-1}\,dx. \tag{1}
$$

For positive heights $0<\gamma\le T$, pair ordinary nontrivial zeta zeros $\rho=1/2+i\gamma$ with zeros $\rho'$ of $Z_Q$ in $\Re s>0$. Use each occurrence at most once. A match costs $\min(1,|\rho-\rho'|)$ and an unmatched ordinary zero costs 1. Extra zeros are free. Write $D(T)$ for the infimum total cost, counting multiplicity. We do not assume a functional equation for $Z_Q$.

Choose once and for all the following partial one-to-one matching of labels. At each ordinary prime $p$, take the closest $q$ within ordinary distance $1/4$ if one exists, breaking ties in a fixed order. Let $M_K(X)$ count all unmatched labels of either list through $X$ and all matched **pairs** with smaller entry at most $X$ and ordinary distance greater than $X^{-K}$. Distances here are absolute, even for entries near $X$.

**Theorem.** Each of the following rows of assumptions gives the indicated bound for every fixed $K>0$ and $\epsilon>0$.

| Error in the product count | Error in matching zeros | Bound on $M_K(X)$ |
|---|---|---|
| $E(x)=O_\eta(x^\eta)$ for every $\eta>0$ | $D(T)=O(T^{1-\delta})$ for some $\delta>0$ | $O_{K,\epsilon}(X^\epsilon)$ |
| $E(x)=O((1+\log x)^B)$ for fixed $B\ge0$ | $D(T)=O(T\exp(-c(\log T)^\delta))$ for some $c>0,\ 0<\delta\le1$ | $O_{K,\epsilon}((1+\log X)^{2B+\epsilon})$ |

In **both** rows, $Z_Q/\zeta$ extends holomorphically and without zeros to $\Re s>0$. Thus no extra, missing or displaced zeros are actually possible there. The hypotheses allow mistakes at every bounded range of heights. Their force lies in the accuracy required as the range grows.

* When $B=0$ there is an [exact classification under a weaker spectral hypothesis](when-the-prime-waves-identify-the-primes.md).
* For every $B\ge0$, [a second argument using relative entropy](how-many-changed-primes-can-stay-hidden.md) improves the logarithmic row to $O(1+\log\log X)$, even at much finer resolution. A published construction shows this order is sharp in general.
* These statements control detectable differences. They do not count arbitrarily small nonzero movements. The [examples with two running counts](what-the-two-counts-determine.md) illustrate why the distinction matters.

## 2. A short list of signed corrections

Divide out the ordinary integers by multiplicative convolution. With $\mu$ the ordinary Möbius function, put
$$
\mathcal A=\mathcal N_Q *_\times\sum_{n\ge1}\mu(n)\delta_n,
\qquad H(s)=Z_Q(s)/\zeta(s).
$$
Thus $\mathcal N_Q=\mathcal A *_\times\mathcal N_P$, and $\mathcal A$ has transform $H$ on $\Re s>1$. Its masses are integers, its mass at 1 is one and all other locations are at least some fixed $b>1$. Total variation through $Y$ is $O(Y\log(2Y))$ by $N_Q(x)\ll x$. Write $A$ for the measure transported to the log axis.

**Lemma 1.** Divide the log axis into bins of a common width $h$ and translate the grid by a suitable offset. Count a bin if its net mass for $A$ is nonzero and it meets $[0,\log Y]$. For each large $Y$ one can achieve the following.

1. Under the first row, for any fixed $L>0$ and $\eta>0$ one can take $h\le Y^{-L}$ with $O_{L,\eta}(Y^\eta)$ bins counted.
2. Under the second row, for any fixed $L>0$ one can take $h\le\exp(-(\log Y)^L)$ with at most $(\log Y)^{O_L(1)}$ bins counted.
3. Under the second row with all ordinary zeros included exactly, one can take $h\le Y^{-L}$ with $O_{L,\eta}((\log Y)^{2B+\eta})$ bins counted for any $L,\eta>0$.

Constants can depend on the system and the stated hypotheses. The proof of the lemma is given in §§5–7. We first show why it is useful.

## 3. Why a prime cannot reuse too many corrections

Collapse each bin meeting $[0,\log(4X)]$ to a single point inside it. Use exactly 0 for the unit and keep only nonzero net masses. Write $\lambda_0=1,\lambda_1,\ldots,\lambda_{m-1}$ for the exponentials of the surviving log positions. The nonunit ones exceed a fixed $b_0>1$. Take $h\le X^{-L-4}$, and put $w=X^{-L}$ for a fixed large $L$.

Two consequences hold with errors measured on the log scale.

* Every product $u$ of $Q$ through $2X$ lies within $w$ of a location $\lambda_i n$, $n$ an ordinary positive integer.
* At each ordinary prime $p\le X$, either a product of $Q$ lies within $w$ of it, or $\lambda_i n$ does for some $i\ne0$.

For the first assertion test $\mathcal N_Q$ against the triangular function $\max(0,1-|v-\log u|/w)$ on the log axis. Its integral is at least one. For the second assertion use the same test at $\log p$. If the product measure gives zero, the positive contribution of the unit correction at $p$ has to be canceled. In either test replacing the correction bins by their representatives in $\mathcal A *_\times\mathcal N_P$ costs at most
$$
C(h/w)\sum_{n\le4X} |\mathcal A|([1,4X/n])
\ll (h/w) X\log^2(2X)=o(1).
$$
Only products up to $4X$ can affect the comparison, including movements across the edges of the tent. This proves both assertions.

Call $p\le X$ bad if no single $q$ lies within log distance $w$. For each bad $p$ we obtain
$$
p=\lambda_i\lambda_j n_p\exp(O(w)),\qquad 1\le n_p<p,\qquad (i,j)\ne(0,0). \tag{2}
$$
Indeed if the second assertion supplies a nonunit correction, take $j=0$. Otherwise factor the nearby product into two nonunit products of $Q$ and use the first assertion twice. If both indices were zero the two ordinary factors would each exceed one, since nonunit products have a fixed minimum greater than one. Their integer product would differ from $p$ by less than $1/2$ and would have to equal it. This is impossible. A nonunit correction guarantees $n_p<p$ for large $X$.

Put one copy of the list of indices on each side of a bipartite graph. Use an edge $(i,j)$ for each bad prime, with label $p$. If $g\ge2$ is fixed and $L>2g+2$, there is no cycle of length $2r\le2g$, including a pair of parallel edges. Multiply (2) on alternate edges and cancel all $\lambda$ factors. The ratio of two positive integers at most $X^{2r}$ is $1+O_g(w)$, so they are equal. But the largest prime label on that cycle divides one side and cannot divide the other. All other primes there are smaller, and *every* $n_p$ is smaller than the largest prime.

Consequently the number of bad primes is $O_g(m^{1+1/g})$. For completeness, if the graph has $v=2m$ vertices and $e$ edges, deleting vertices of degree less than $e/(2v)$ leaves a nonempty subgraph when $e>0$. If this threshold exceeds two, breadth-first expansion for $g$ steps from a vertex gives at least $(e/(2v)-1)^g$ vertices. A collision in the tree would give a forbidden cycle. The case of smaller threshold is immediate.

Choose also $L>K+3$. For every good prime through $X$ the fixed matching then has ordinary error at most $2Xw<X^{-K}$. For the first row use Lemma 1(1) with arbitrarily small $\eta$. For the second row use Lemma 1(2) with a sufficiently narrow grid, for instance with exponent 2. We have therefore bounded all missing or visibly displaced **ordinary** primes by $O_\eta(X^\eta)$ in the first row and a fixed power of $\log X$ in the second.

## 4. Why extra generators are controlled too

Let $D_0$ be the ordinary primes left unmatched under the fixed matching and $B_0$ the multiset of unused $q$. In $\Re s>1$ we have
$$
H(s)=J(s)\prod_{p\in D_0}(1-p^{-s})\ Z_{B_0}(s),\qquad
J(s)=\prod_{\text{matched }p,q}\frac{1-p^{-s}}{1-q^{-s}}. \tag{3}
$$
The first two factors have absolutely converging logarithms locally on $\Re s>0$. For $J$ use the fixed bound $|p-q|\le1/4$ and the mean value estimate for the logarithms on compact sets. For $D_0$ use §3. The left side is analytic near each positive real $s$ by (1) since $\zeta$ has no zeros there and the two poles cancel. Thus $Z_{B_0}$ is analytic along this entire real interval. Its coefficients are nonnegative, so its series converges for every real $s>0$ by the [positivity argument for Dirichlet series](what-a-finite-change-costs.md#3-why-finitely-many-missing-primes-suffice). In particular the sum of $q^{-s}$ over $B_0$ converges there. This proves holomorphy and nonvanishing of (3) throughout $\Re s>0$, and the required $O_\eta(X^\eta)$ bound for extra labels.

In the logarithmic case ordinary zeros are now included exactly. Repeat §3 with Lemma 1(3), taking $g$ sufficiently large and $\eta$ small, to obtain $O_{K,\epsilon}((\log X)^{2B+\epsilon})$ missing or visibly displaced ordinary primes. For small real $s>0$, (1) gives $|H(s)|\ll s^{-B}$ using $\zeta(0)\ne0$. Also $|\log J(s)|=O(1)$ uniformly. Indeed the derivative of $\log(1-u^{-s})$ with respect to $\log u$ is $s/(u^s-1)\le1/\log u$, and $\sum_p 1/(p\log p)<\infty$ by the elementary prime-count upper bound.

For any $b'>2B$ we have $\sum_{p\in D_0}p^{-t}\ll_{b'} t^{-b'}$ for all $t>0$ by integrating the log-count bound, with exponential decay at infinity. Consequently
$$
\log Z_{B_0}(s)
\le O(1+B\log(1/s))+\sum_{j\ge1}\frac1j\sum_{p\in D_0}p^{-js}
\ll_{b'} s^{-b'} .
$$
At $s=1/\log X$ each extra label through $X$ contributes at least $e^{-1}$ to the left side. This proves the second row. A matched pair straddling $X$ creates no issue since the ordinary member lies at most $1/4$ above it. One can also run §3 with cutoff $2X$.

## 5. Proof of Lemma 1, the contour comparison

We give the smoothing details to distinguish integral estimates from actual whole entries in the bins. The Fourier transform is $\widehat f(t)=\int f(u)e^{-itu}\,du$. Take a large parameter $T$ and use a vertical line at $0<\sigma<1/8$. In the first row choose $\sigma$ fixed and very small. In the second row and part 3 take $\sigma=1/\log T$.

Take a pairing through height $2T$ within 1 of the infimum, discard matches farther than $1/8$ and include the conjugate pairing. In the case of exact inclusion take the exact matches. Let $\Delta$ be the resulting total cost. It is $O(1+D(2T))$, and zero in the exact case. Use the finite multiplier $R(s)$ of [§4 of the companion proof](when-the-prime-waves-identify-the-primes.md#4-moving-the-contour-despite-imperfect-agreement), now for all included heights on both sides of the real axis. Its factors use the present $\sigma$. Exactly as there,
$$
|R(\sigma+it)|\le1,\qquad
\int_{\mathbb R}|1-R(2+it)|^2\,dt\ll \Delta. \tag{4}
$$
The product $R(s)H(s)$ is analytic on the closed rectangle $\sigma\le\Re s\le2$, $|\Im s|\le T$ and polynomially bounded on its two horizontal edges, say by $C T^{C_1}$. For clarity, on either edge the sum of $(1+|t-\gamma|^2)^{-1}$ over all included zeros is $O(\log T)$ by local zero counting. In $\sigma\le\Re s\le1/4$ the inverse reflected factors are a fixed distance from their poles and the classical functional equation bounds $1/\zeta$ polynomially using RH. In $1/4\le\Re s\le2$ use the circular log bound in the companion proof, choosing the outer discs to stay strictly to the right of $\sigma$. The bound on $Z_Q$ follows from (1) with $\sigma$ fixed in the first case and costs at most powers of $\log T$ in addition to the linear height bound in the second. These are all the estimates required for the horizontal sides.

For a bin of width $0<h<1$, put
$$
K_h(s)=\frac{e^{hs}-1}{s},\qquad W_T(s)=(1+s^2/T^2)^k,
$$
with continuous interpretation at zero and fixed integer $k>C_1+8$. The inverse transform for $H(2+it)K_h(2+it)$ is $e^{-2u} A((u,u+h])$ almost everywhere. Indeed one convolves the tilted measure with $e^{-2v}\mathbf 1_{[-h,0)}(v)$. Restrict the transform to $|t|\le T$ and multiply by $W_T(2+it)$. There are two errors in doing so, which we estimate separately.

Here is a proof of this approximation bound. The inverse transform of $(1-t^2/T^2)^k\mathbf1_{|t|\le T}$ is a rescaled integrable kernel of mass one with first absolute moment $O_k(1/T)$, by integration by parts. Convolution with the finite tilted measure bounds the variation of the tilted bin function independently of $h$. The translation inequality for functions of bounded variation gives an $L^1$ error of $O_k(1/T)$ for this real multiplier. To estimate the change to the complex multiplier, on $|t|\le T$ we have $|W_T(2+it)-(1-t^2/T^2)^k|\ll_k 1/T$. By Plancherel, $H(2+it)=O(1)$ and $|K_h(2+it)|\ll\min(h,1/|t|)$, this second change has **squared** $L^2$ error $O_k(h/T^2)$. In what follows we keep the first error in $L^1$ and the second in $L^2$ separately.

Replace $H$ by $R H$ on the right edge. By (4) the additional squared $L^2$ error is $O(h^2\Delta)$. Shift the resulting finite integral to the line $\sigma$. After untilting at $u$ the new expression is
$$
G_h(u)=\frac{e^{\sigma u}}{2\pi}\int_{-T}^T
R(\sigma+it)H(\sigma+it) K_h(\sigma+it) W_T(\sigma+it)e^{itu}\,dt . \tag{5}
$$
Throughout $-1\le u\le\log Y+1$ the two horizontal segments together cost $O(Y^2 h T^{C_1-k})$, since $|W_T|\ll_k T^{-k}$ there. In particular in that interval
$$
A((u,u+h])=G_h(u)+e_1(u)+e_2(u),
$$
where, using the interval norms and allowing constants depending on $k$,
$$
h^{-1}\|e_1\|_1\ll Y^2/(Th),\qquad
h^{-1}\|e_2\|_2^2\ll
Y^4\left(T^{-2}+h\Delta+(1+\log Y)h T^{2C_1-2k}\right). \tag{6}
$$
Only the real smoothing error is assigned to $e_1$. The rest is in $e_2$.

On a uniformly translated grid, the expectation of a sum over the bin left endpoints in this interval equals the corresponding integral divided by $h$. Because $A((u,u+h])$ is an integer, its nonzero indicator is bounded by a constant times $|e_1|+|e_2|^2+|G_h|^2$. All bins meeting $[0,\log Y]$ have left endpoints in the chosen interval. By Plancherel and (4)–(5),
$$
h^{-1}\|G_h\|_2^2
\ll Y^{2\sigma}\int_{-T}^T |H(\sigma+it)|^2
         \min(h,1/(ht^2))\,dt. \tag{7}
$$
It remains to choose $T,h$ to bound (6) and (7).

## 6. The two estimates on the left edge

By Plancherel applied to $E(e^u)e^{-\sigma u}$ on $u\ge0$ in (1),
$$
\int_{|t|\ge1}\frac{|Z_Q(\sigma+it)|^2}{t^2}\,dt
\ll\begin{cases}
 C_\sigma &\text{in the first row},\\
 (\log T)^{2B+1} &\text{in the second row}.
\end{cases} \tag{8}
$$
The square-integrable pole term after division by $s$ is harmless. The classical functional equation and RH give
$$
\frac1{|\zeta(\sigma+it)|}\ll
 |t|^{-1/2+\sigma}
 \begin{cases}
 C_\sigma T^{C_2\sigma}&\text{in the first row},\\
 (\log\log T)^{C_3}&\text{in the second row}
 \end{cases}
 \qquad (1\le|t|\le T). \tag{9}
$$
Here $C_2,C_3$ can be taken absolute. In the first row, use $|\zeta'/\zeta|\ll\log(2+|t|)$ on $7/8\le v\le2$ for $|t|\ge4$ as in [the band estimate](when-the-prime-waves-identify-the-primes.md#3-a-band-on-which-both-tests-are-good). Compare the reciprocal at $1-\sigma$ with its absolutely convergent series at $1+\sigma$. For the second row we give a sharper estimate to keep the log exponent.

For $4\le |t|\le T$ apply the three-circles theorem to $\log\zeta$ about $2+it$ with the branch from the Euler product. RH permits the disc of radius $5/4$. On its boundary the maximum modulus of the logarithm is $O(\log T)$ by Borel–Carathéodory on a slightly larger disc and (1) for ordinary integers. At radius $1-1/\log\log T$ the maximum is $O(1+\log\log\log T)$ by absolute convergence and the elementary bound $\zeta(1+v)\le 1+1/v$. In interpolation at radius $1+1/\log T$, the exponent of the outer maximum is $O(1/\log\log T)$. Thus the logarithm is $O(1+\log\log\log T)$ there too. Exponentiating proves (9). Compact heights use that zeta has no zeros in $0\le\Re s\le1/8$ including at zero.

By (8) and (9),
$$
\int_{1\le |t|\le T}|H(\sigma+it)|^2\frac{dt}{|t|}
\ll\begin{cases}
 C_\sigma T^{C_4\sigma}&\text{in the first row},\\
 (\log T)^{2B+1+o(1)}&\text{in the second row}.
\end{cases} \tag{10}
$$
On $|t|\le1$ the integral of $|H|^2$ against $dt$ is bounded for fixed $\sigma$ in the first row, and $O((\log T)^{2B+2})$ in the second row by (1). Its contribution to (7) has the small factor $h$.

## 7. Choosing the resolution

In the first row decrease $\delta$ if necessary so $0<\delta\le1$. Choose $T=Y^A$ with $A$ a sufficiently large fixed constant in terms of $L,\delta$. Take $h=T^{-1+\delta/2}$. Then (6) is $o(1)$, and $h\le Y^{-L}$. In (7) use $\min(h,1/(ht^2))\le1/|t|$ for $|t|\ge1$ and take $\sigma$ so small that $(2+C_4 A)\sigma<\eta$. This proves part 1 of Lemma 1.

In the second row take $\log T=(\log Y)^A$ with $A>\max(L,2/\delta,2)$. We have $\Delta\ll T\exp(-c'(\log T)^\delta)$ for some $0<c'\le1/2$. Set $h=T^{-1}\exp((c'/2)(\log T)^\delta)$. Again (6) is $o(1)$. Now $Y^{2\sigma}=O(1)$, so (10) gives a fixed power of $\log Y$ in (7). This proves part 2.

With exact inclusion take $T=Y^A$ for $A$ sufficiently large in terms of $L$. Average over $T^{-3/4}\le h\le T^{-1/2}$ with measure $dh/h$. The bounds (6) are $o(1)$ uniformly since $\Delta=0$. For $|t|\ge1$,
$$
\int_0^\infty \min(h,1/(ht^2))\,\frac{dh}{h}=\frac2{|t|}.
$$
Dividing by the length $(\log T)/4$ of the averaging interval on the log scale saves one logarithm in (10). The small heights again cost $o(1)$. Some $h$ therefore gives $O((\log Y)^{2B+o(1)})$ in (7). In each case some offset attains the bound for the expected bin count. This proves Lemma 1 and completes the theorem.

## 8. Which part came from arithmetic?

The analytic input turned the error measurements into a short list of corrections. Two elementary facts then did different jobs. Whole counts allowed us to pay for a bin as soon as it was nonzero. Primality ruled out reusing pairs of corrections around a short loop. The second step would be false for arbitrary large integers, which can have the same factors rearranged on both sides of the loop. This is one way the interaction between the order of counting and the rules for building products can make an inverse problem much more rigid.
