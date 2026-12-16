# Power separation of disjoint blocks with the same prime divisors

**Research draft, 16 December 2026. Written proof using the truncated Vojta inequality as an external input.** The application to equal-degree polynomial maps, especially §5, is the part to scrutinize. Neither that application nor this deduction has been machine-checked or independently refereed here. The result concerns the separation question in Erdős problem 931. It does not prove finiteness without a separation restriction.

## 1. Statement

Let $k\ge l\ge3$ be fixed. Write $F_j(x)=\prod_{i=1}^j(x+i)$ and let $\operatorname{rad}$ denote the product of distinct prime divisors. Call a pair of nonnegative integers admissible if
$$
x+k\le y,\qquad \operatorname{rad}F_k(x)=\operatorname{rad}F_l(y).
$$

**Theorem.** Using the input below, there is $\delta=\delta(k,l)>0$ such that all but finitely many admissible pairs satisfy
$$
\boxed{\,y>(x+k)^{1+\delta}.\,}
$$
In particular, for each fixed $C>0$ there are only finitely many with $y\le C(x+k)$. This includes $C=2$ in [the additional-condition variant of problem 931](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/931.lean). The finitely many exceptions cannot simply be dropped. For instance the blocks $1,\ldots,10$ and $14,15,16$ both have prime set $\{2,3,5,7\}$.

**Background and input.** [Sunay Venkat, *Equal prime divisors in disjoint blocks of consecutive integers*](https://hexagonmath.org/2611.00599v1), §§3.1, 3.5 and 4.8, gives the reduction to curves under truncated Vojta, the unmatched-point restriction, and a trace method for two poles, including equal orders. The preprint also treats exact agreement for equal-degree polynomials via common composites. The case left by those arguments at comparable sizes is one polynomial pole and a **single unmatched parameter**. We give the reduction again to fix the exact hypotheses of the polynomial argument. The transfer from arithmetic to geometry uses [OpenAI, *Vojta's conjecture and strong Bombieri–Lang*, Theorem A](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf), over $\mathbb Q$ for rational points only. See the [scope](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/383.md) and [MIT's verification of the external formal statements](https://math.mit.edu/~drew/vojta/).

Specifically, on a smooth projective variety with reduced normal-crossings divisor $D$, for ample $A$ and any positive rational $\varepsilon$ we use
$$
h_{K+D}(P)\le N^{(1)}(D,P)+\varepsilon h_A(P)+O(1)
\tag{V}
$$
off a fixed proper closed subset. Each prime of contact is counted **once**, even where two components meet. No effective computation of the exceptional set is needed. The curve use of (V) below can equivalently be replaced by Siegel's theorem on integral points.

## 2. Why the comparable-size question is a question about equal degrees

Apply (V) on $\mathbb P^1\times\mathbb P^1$ to the union of the vertical lines at $-1,\ldots,-k,\infty$ and the horizontal lines at $-1,\ldots,-l,\infty$. These meet with normal crossings, $K+D$ has bidegree $(k-1,l-1)$, and we take $A$ of bidegree $(1,1)$. For integral admissible pairs the truncated count is at most $k h(x)+O_k(1)$, since it counts precisely the primes of the common radical up to fixed exclusions. Thus
$$
(l-1-\varepsilon)h(y)\le(1+\varepsilon)h(x)+O(1).
$$
Choose $\varepsilon=1/4$. As $y\ge x+k$ and $l\ge3$, the points off the exceptional set are bounded. The others lie on finitely many curves and points. On a vertical line $x$ is fixed and the prime support is fixed. Applying (V) to the $y$-line with its $l+1$ marks bounds $y$. Horizontal lines give only finitely many pairs by ordering.

Consider a curve carrying infinitely many admissible pairs. It may be taken geometrically irreducible over $\mathbb Q$, since distinct conjugate components intersect in finitely many points. On its smooth projective normalization $C$ there are two nonconstant rational functions $f=x,\ g=y$. Ignore the finitely many singular or boundary points. The remaining rational points lift to rational points. Put
$$
V=\{-1,\ldots,-k\},\qquad H=\{-1,\ldots,-l\}.
$$
Mark on $C$ every pole of either function, and every other geometric point where exactly one of $f\in V$, $g\in H$ holds. Call a point of the second kind unmatched. Outside a fixed finite set of primes the reductions of all these rational lifts avoid the marks. Indeed the maps extend to morphisms on a good model after finitely many exclusions. An integral coordinate cannot reduce to infinity. At an unmatched point one coordinate reduces to a target and the other reduces outside its target set, contrary to equality of prime supports. The finitely many exclusions can be chosen once, by separating the finitely many marks and their images over a splitting field.

Apply (V) on $C$ with this reduced divisor of degree $s$ and bounded counting term. If $2g(C)-2+s>0$, then $K_C+D$ is ample. Taking it for $A$ and $\varepsilon=1/2$ bounds the height, contradicting infinitude. Thus $g(C)=0$ and $s\le2$ since there is at least one pole. There is a rational point, so $C\simeq\mathbb P^1$.

* With one pole, put it at infinity. Both maps are polynomials, and their two marked preimage sets differ by at most one point.
* With two poles, no point is unmatched. The poles cannot both be rational. If they were, put them at $0,\infty$. Both coordinates are Laurent polynomials with rational coefficients. For a reduced parameter $a/b$, integrality of a map with nonzero highest positive exponent bounds $b$ by a fixed leading coefficient after clearing denominators. The map with a pole at zero similarly bounds $|a|$. This leaves only finitely many parameters. Thus the poles are conjugate. They are real because the integral coordinates are unbounded on a real sequence. Each function has the same order at both poles by conjugation.

For clarity, on a sequence with $x\to\infty$, pass to a limit of the parameters in the real projective line. It is a common pole since $y\ge x+k$. If the pole orders of $f,g$ there are $d,e$, respectively, then
$$
y\sim c_0 x^{e/d}\qquad(c_0>0)
$$
on a suitable subsequence, by the local expansions. Thus $e\ge d$. We now exclude $e=d$. Once that is done, take $\delta$ smaller than all positive $e/d-1$ in the finite list of common poles of the curves (choose any positive value if the list is empty). An infinite sequence violating the theorem would contradict the displayed local asymptotic.

## 3. Trace facts and the two-pole case

A trace over a fibre is the average over that fibre **with local multiplicities**, normalized by the map degree. A polynomial in $g$ averaged over $f=X$ is a polynomial in $X$ when $g$ has poles only over $f=\infty$. This follows by taking the field trace, which is regular over the finite line, or by continuity of the symmetric sum over the sheets. When the pole orders agree, the trace of $g^j$ has degree at most $j$. For one pole the coefficient of $X^j$ is $\lambda^j$ with $\lambda=\lim g/f$ at that pole. For two equal-order conjugate poles it is $(\lambda_+^j+\lambda_-^j)/2$, since half the sheets approach each. In the reverse direction the ratios are inverted. All these formulas follow by dividing by $X^j$ and passing to infinity.

For two poles let $S$ be the trace over $f$ and $T$ that over $g$. These give averaging operators from real functions on $H$ to functions on $V$ and conversely, since the marked preimages agree. The leading coefficient rule for quadratics and contraction of the sup norm suffice. On a grid of $h$ consecutive integers the smallest possible sup norm of a monic real quadratic is
$$
M_h=\tfrac12\lfloor(h-1)^2/4\rfloor.
$$
In fact after centering the grid, average the quadratic with its reflection to remove its linear part. The optimal constant term puts the maximum and minimum of the squared coordinates symmetrically about zero. The minimizer is unique, since the two endpoints attain the maximum and adding a nonzero linear term increases at least one endpoint.

Translate both grids to their midpoints for this argument. Applying $S,T$ to the minimizing quadratics gives
$$
\tfrac12(\lambda_+^2+\lambda_-^2) M_k\le M_l,\qquad
\tfrac12(\lambda_+^{-2}+\lambda_-^{-2})M_l\le M_k .
$$
The product of the two leading coefficients is at least one, so equality holds and $|\lambda_+|=|\lambda_-|$. One ratio is at least one from the ordered unbounded sequence. Since $M_h$ strictly increases for $h\ge3$, we have $k=l$ and both absolute ratios equal one. Uniqueness of the minimizer gives $S(g_c^2)=f_c^2$ and $T(f_c^2)=g_c^2$ on the grids, with subscripts denoting centering.

On the finite bipartite graph of marked values, each lift gives an edge with positive averaging weight in each direction. The squared centered coordinate is harmonic at every vertex, hence constant on each connected component by the maximum principle. Therefore $f_c^2-g_c^2$ vanishes at every marked lift. There are at least $2d(k-1)\ge4d$ distinct lifts. Indeed $f$ has degree $2d$ and total ramification $4d-2$, of which $2(d-1)$ occurs at the poles. Yet the difference of squares has pole order at most $2d-1$ at each pole by leading cancellation. It vanishes identically. The only possibilities $f=g$ or $f_c=-g_c$ contradict disjointness or unbounded positive coordinates.

## 4. One pole and a possible mismatch

Let $f,g$ now be polynomials of equal degree $d$ and leading coefficient ratio $\lambda\ge1$. The next argument also covers exact agreement. Translate the grids to $0,\ldots,k-1$ and $0,\ldots,l-1$ and translate the maps by the same amounts. If the lengths agree these translations are identical.

On every full row $f=i$, meaning that all its lifts have $g$ in the second grid, the average of $g$ is $\lambda i+u$ for a fixed real $u$. If both endpoint rows are full, their separation implies $\lambda(k-1)\le l-1$. This forces $k=l$ and $\lambda=1$. Both rows then have deterministic endpoint values. We use repeatedly the following observation.

**Endpoint observation.** If on two distinct full rows all the points have $g=\lambda f+b$ for a common $b$, the fibre average of $(g-\lambda f-b)^2$ is a polynomial of degree at most one (its argument has degree below $2d$). It vanishes at those rows and so everywhere. On any full row the squares are real and nonnegative. Thus $g-\lambda f-b$ vanishes at all preimages of the two rows, at least $2d-(d-1)>d-1$ distinct points by the derivative bound. The relation is identical. This also works with the roles reversed.

Consequently the case of two full endpoint rows gives $g=f$ and is impossible. The only remaining case has a unique unmatched parameter over an endpoint of the first grid. Its other coordinate is real, since a nonreal parameter would bring its conjugate too. Reflect both grids and maps if necessary so the exceptional row is the top one. The leading ratio does not change. Now every column is full and the first $k-1$ rows are full. Hence
$$
\lambda(k-2)\le l-1.
$$
If $k>l$ this forces $k=l+1,\lambda=1$ and equality. The extreme full rows give an affine identity by the endpoint observation. Their image fills the later grid, so at least one pair of original marked values corresponds under a translation $y=x+b_0$. Necessarily $b_0=i-j\le k-1$ for some $1\le i\le k,1\le j\le l$, contradicting disjointness. If $k=l$ and $\lambda=1$ use the full columns in reverse to get identity. It remains to handle
$$
k=l,\qquad 1<\lambda\le (k-1)/(k-2).
$$

Average over $g=j$ to obtain the $k$-by-$k$ matrix of distributions of $f$ at these levels. The trace as a matrix on functions on the grid equals
$$
1+\lambda^{-1}+\cdots+\lambda^{-(k-1)}.
$$
Indeed in the basis of polynomial restrictions of degrees $0,\ldots,k-1$ the matrix is triangular with these diagonal entries. In the basis of point masses the same trace is at most $(d+d-1)/d<2$. The distinct parameters counted on the diagonal are zeros of $f-g$, at most $d$, and extra multiplicities cost at most $\deg g'=d-1$. For $k\ge4$ the first three terms already sum to at least $1+2/3+4/9>2$. For $k=3$ this yields
$$
\phi=\tfrac12(1+\sqrt5)<\lambda\le2. \tag{4}
$$

## 5. The three-by-three calculation

In the remaining case use targets $0,1,2$ on both sides. Let $S_i$ average over $f=i$ and $T_j$ average over $g=j$. Put $B(z)=z(z-1)/2$. The trace formulas give
$$
S_i(g)=\lambda i+u,\qquad T_j(f)=j/\lambda+v,
$$
$$
S_0(B(g))-2S_1(B(g))+S_2(B(g))=\lambda^2,\quad
T_0(B(f))-2T_1(B(f))+T_2(B(f))=\lambda^{-2}. \tag{5}
$$
In particular $u\ge0$. Let $b$ be the value of $g$ at the unmatched parameter over $f=2$. All other values on that row are in $\{0,1,2\}$. The mean $2\lambda+u>2$ forces $b>2$. Since $0\le S_i(B(g))\le1$ for $i=0,1$, (5) gives
$$
S_2((g-2)^2)=2S_2(B(g))-3S_2(g)+4\le 2\lambda^2+8-6\lambda.
$$
On the same fibre $(g-2)^2\ge(b-2)(g-2)$ at each point. Hence
$$
(b-2)(2\lambda-2)\le 2\lambda^2+8-6\lambda\le3(2\lambda-2),
$$
the last inequality following from $\lambda^2-6\lambda+7\le0$ on (4). Thus $2<b\le5$.

We count the distinct common parameters using six quadratic weights. The rows and columns below list the functions to average, with $z$ the other coordinate.

| Index | Row weight $s_i(z)$ | Column weight $t_i(z)$ |
|---|---|---|
| 0 | $2/5+3z/5+B(z)/15$ | $z/3-2B(z)/3$ |
| 1 | $2/3-4z/15-2B(z)/15$ | $4B(z)/3$ |
| 2 | $1-z/3+B(z)/15$ | $4/3-z/3-2B(z)/3$ |

Their values $s_i(j)$ and $t_j(i)$, displayed with $i$ as row and $j$ as column, are
$$
\begin{pmatrix}2/5&1&5/3\\2/3&2/5&0\\1&2/3&2/5\end{pmatrix},
\qquad
\begin{pmatrix}0&0&4/3\\1/3&0&1\\0&4/3&0\end{pmatrix}.
$$
Both are nonnegative. At the unmatched point $s_2(b)=(b-5)(b-6)/30\ge0$. Off the diagonal the two weights sum to at least one, on it they sum to $2/5$.

Let $N$ be the number of distinct common parameters. All three columns are full, so $N\ge3d-(d-1)=2d+1$. At most $d$ distinct parameters lie on the diagonal. Each has multiplicity at least one in each fibre. Nonnegativity therefore gives
$$
2<\frac Nd\le\frac35+\sum_{i=0}^2 S_i(s_i(g))+
\sum_{j=0}^2 T_j(t_j(f)).
$$
Using (5) cancels both unknown intercepts and the affine parts of the quadratic traces. The right-hand side is
$$
P(\lambda)=4-\lambda+\frac{\lambda+\lambda^2}{15}
-\frac23(\lambda^{-1}+\lambda^{-2}).
$$
On $[\phi,2]$, $P'(\lambda)<0$, since $(1+2\lambda)/15\le1/3$ and $\lambda^{-2}+2\lambda^{-3}<1$. But
$$
P(\phi)=\frac{51-13\phi}{15}<2
$$
since $\phi>21/13$. This is a contradiction and finishes the theorem.

## Checks, limitations and interpretation

The [rational certificate](../../certificates/prime-birth/three_grid_trace.py) checks the table, the cancellation of free parameters, the endpoint estimates and small arithmetic examples. An exploratory linear program suggested weights for the three-term case. The rational table and the displayed inequalities suffice without an optimizer.

The role of addition is particularly explicit here. A sequence of $k$ consecutive integers corresponds to an equally spaced grid of $k$ targets. Equal prime sets force simultaneous visits to two such grids on the remaining curves. The polynomial trace preserves the leading coefficients of consecutive powers in a way that is incompatible with trying to reuse almost all the same preimages at comparable heights.

This argument still permits common poles of different orders, with $y$ growing as a higher rational power of $x$. It gives neither an absolute list of exceptions nor the assertion that a prime must lie in $[x,y]$ for every admissible pair. Also the length order is essential, as illustrated by [Venkat's reverse-order example](https://hexagonmath.org/2611.00599v1).
