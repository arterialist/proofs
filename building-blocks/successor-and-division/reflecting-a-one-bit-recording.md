# Reflecting a one-bit recording

**17 December 2026 · Proposed single-recording equivalence for review.** The input here is synthetic. It is the [Gaussian projection of the zeta rotations](the-primes-in-one-random-projection.md). We use [RH](https://math.mit.edu/~drew/shortgrh/). Our conclusion is a reformulation of [pair correlation](zero-spacings-and-the-power-of-bends.md#2-the-precise-statements) and a proof of a restricted range of the reformulation. We have no proof of the full prediction. We make no priority claim.

## 1. The observable

A bend means the difference between two successive changes of a signal, for example the change from Tuesday to Wednesday minus the change from Monday to Tuesday. Write down just whether the bend is positive or negative. Now play a piece of that binary sequence forward and backward at once. Each match scores $+1$ and each mismatch $-1$. Repeat after moving the mirror by half a tick. Give the first score weight ten and the second weight three.

Do this at many centers in **one** recording. How much does the combined score fluctuate from one center to another? The proposed answer has a bend of its own. The entire predicted curve is equivalent to a famous conjecture about the distances between the zeta zeros. This statement is about a limiting distribution of pair differences, including pairs with intervening zeros. It does not imply that every physical system with a similar curve is built out of primes.

### Precise recording instructions

Use $h=1/R$, $L=\log R$, $T=cL$ for a fixed $c>0$, and the bend $Y_h(t)$ of the [previous note](zero-spacings-and-the-power-of-bends.md). Set
$$
 S(t)=\operatorname{sign}Y_h(t),\qquad
 U_x=\frac{1}{\sqrt{Th}}\int_{-T/2}^{T/2} S(x+t)S(x-t)\,dt,
 \qquad V_x=10U_x+3U_{x+h/2}.
$$
Either sign at zero works. Use all centers $x\in[-T/2,T/2]$. Denote the uniform average over these centers by an overline. With $\kappa=2/3$, measure
$$
 \boxed{\quad D_h(c)=\frac{\pi^2\kappa^2}{8}
                \big(\overline{V_x^2}-\overline{V_x}^{\,2}\big).\quad}  \tag{1}
$$
No zero list or direction coefficients are needed by this reader. The input itself depends on the zeros.

There is a discrete option. Fix any even integer $Q=Q(h)\ge2$ tending to infinity, take $\delta=h/Q$ and replace both intervals by $I=[-T/2,T/2]\cap\delta\mathbb Z$. The integral is then a sum with mass $\delta$ on each site. The average is the ordinary finite average, and the normalization in $U_x$ stays unchanged. All the signs come from one grid in $[-T,T+h/2]$. A bend is still computed at stride $h$, spanning $2Q$ of these fine steps. Section 6 of this note is the reason the centers may be highly overlapping. The [sparse version](how-many-bits-to-test-zero-statistics.md) uses far fewer bits.

Use the constants $K=\tau*\tau$, $A=83701/1260$ and the curve $\mathcal V$ of the previous note. Put
$$
 P(x)=\kappa\arcsin(K(x)/\kappa),\qquad
 B=\int_{\mathbb R}[10P(x)+3P(x+1)]^2\,dx .
$$
Numerically $A\simeq66.42937$ and $B\simeq102.17113$. The definition by an integral is exact.

**Claim.** For every fixed $0<c\le1$,
$$
 D_h(c)\ \xrightarrow{\ \mathbb P\ }\ B+A c^2/3 .
$$
For either recording option, with limits in probability over the choice of the one random direction,
$$
 \boxed{\quad \mathrm{PC}\quad\Longleftrightarrow\quad
  D_h(c)\ \xrightarrow{\ \mathbb P\ }\
 B+A\big(\mathcal V(c)-1\big)\quad\text{for every fixed }c>0 .\quad}    \tag{2}
$$
Here $\mathcal V(c)-1=c^2/3$ for $c\le1$ and $c-1+1/(3c)$ for $c\ge1$. One may use a common random direction across all resolutions. We assert convergence in probability, with no almost sure rate. The curve at any finite resolution can differ materially from this prediction.

The proof separates three concerns. First we determine precisely what losing the magnitudes does to the curve. Next we relate the curve to the variance of a reflected score. Finally we show that the sample variance in one recording estimates that variance, despite the overlap.

## 2. What keeping only signs changes

Write $q=q_h$ as in the [power calculation](zero-spacings-and-the-power-of-bends.md#2-the-precise-statements), $\kappa_h=q(0)$, $\rho=q/\kappa_h$ and $p=\kappa_h\arcsin(\rho)$. Define
$$
 J(f,c)=\frac1h\int \tau(v/T)[10f(v)+3f(v+h)]^2\,dv .
$$
Here and below we take $h$ small enough that $\kappa_h$ stays bounded above and away from zero. For $c\le1$, on $3h<|v|\le T$ both $\rho(v)$ and $\rho(v+h)$ tend uniformly to zero. Indeed outside the central part this follows from (8) in the [arithmetic estimate](zero-spacings-and-the-power-of-bends.md#3-what-the-arithmetic-gives-directly), bounded overlap and $\sup_n\Lambda(n)/\sqrt n<\infty$. At the joining edge use the uniform expansion $q(hx)=K(x)+O(1/L)$ for bounded $x$ and $K(x)=0$ for $|x|\ge2$. The bound $\int_{-T-h}^{T+h}\rho^2\ll_c h$ then yields
$$
 J(p,c)=J(q,c)+B-A+o(1)\quad(0<c\le1).                               \tag{3}
$$
The constant comes from $|v|\le3h$ by rescaling and continuity of the arcsine. For larger $c$ assuming that the correlations always stay small away from the origin might discard part of the conjecture. We prove the needed fact in both directions.

Suppose either $J(q,c)\to A\mathcal V(c)$ for all $c>0$, or $J(p,c)\to B+A(\mathcal V(c)-1)$ for all $c>0$. For the corresponding $f$ form the measures
$$
 \frac Lh [10 f(Ls)+3f(Ls+h)]^2\,ds
$$
and symmetrize by averaging with their reflections. They have uniformly bounded mass on compact intervals by the [local squared bounds](zero-spacings-and-the-power-of-bends.md#3-what-the-arithmetic-gives-directly) and $|p|\le(\pi/2)|q|$. Their integrals against $\tau(s/c)$ specify every vague limit uniquely. In fact multiplying the integral by $c$ gives $\int(c-|s|)_+\,d\mu(s)$, whose right derivative is the mass of $[-c,c]$. Thus the limiting measure is
$$
 C\delta_0 + A\min(|s|,1)\,ds,
 \qquad C=A\text{ for }q,\quad C=B\text{ for }p .                    \tag{4}
$$
In particular there are no atoms away from zero. For any nonnegative continuous compactly supported test, apply
$$
 (10a+3b)^2\ge 70a^2-21b^2
$$
and move the test in the second term by $h/L$. This costs $o(1)$ by uniform continuity. Because $f$ is even, every limit of $(L/h) f(Ls)^2\,ds$ is dominated by (4) divided by $49$. The same is true of $(L/h)q(Ls)^2\,ds$ since $|q|\le|p|$.

On each compact set separated from zero, $\sup_s |q(Ls)|\to0$. Otherwise the derivative bound $|q'|\ll1/h$ gives a fixed amount of squared mass in a shrinking interval around some nonzero limit point, forcing an atom. Therefore the two $J$ integrals have the same limiting contributions on that region. To handle the origin, the core $|s|\le 3h/L$ in the measure for the assumed limit already supplies the whole atom by the rescaling used for (3). Equivalently we can use (3) and the arithmetic bound at $c=1$ to control both measures directly within $|s|<1/2$. In either case there is no further limiting mass between the core and a neighborhood shrinking to zero. This proves (3) for every fixed $c>0$ under **either** full family of limits. Consequently
$$
 \mathrm{PC}\quad\Longleftrightarrow\quad
 J(p,c)\longrightarrow B+A(\mathcal V(c)-1)
       \quad\text{for every fixed }c>0,                               \tag{5}
$$
by [both directions of the power calculation](zero-spacings-and-the-power-of-bends.md#7-undoing-both-smoothings).

## 3. Gaussian tools and notation

In the rest of the proof integrals in $x,t$ and their differences may also denote sums with measure $\delta$. We allow $h/2$ as a translation on the grid. The length $|I|$ means its mass, $T+O(\delta)$ on the grid. On intervals of length $O_c(L)$ [the previous estimates](zero-spacings-and-the-power-of-bends.md#3-what-the-arithmetic-gives-directly) give
$$
 \int \rho^2\ll_c h,\qquad
 \|\text{convolution by }\rho\|_{\rm op}\ll_c \sqrt h/L .              \tag{6}
$$
We use the first bound on arbitrary shifts in the working range, also for grid steps $2\delta\le h$. The operator bound applies between two subintervals of one such interval, also after translation or reflection of coordinates. For an integer $k\ge2$ the convolution bound holds for $\rho^k$ too, by absolute row and column sums $O_c(h)$.

Let $G_t=Y_h(t)/\sqrt{hL\kappa_h}$. It is a unit-variance Gaussian process with correlation $\rho$. For a centered even function of a standard Gaussian block and another centered even function of a second such block, the covariance is bounded by their two $L^2$ norms times the squared operator norm of the cross-correlation matrix. To see this, rotate the two standardized blocks by a singular value decomposition. Products of normalized Hermite polynomials in independent coordinates are an orthonormal basis. In degree $k$ the cross factors are products of $k$ singular values, by the Gaussian exponential generating function. The constant and linear parts vanish. If each original block covariance is at least $I/2$, the resulting squared operator norm is bounded by four times the sum of the original squared cross entries.

We first work with any fixed odd polynomial $b$ in place of the sign. These polynomials approximate the sign in Gaussian $L^4$. For example a dual $L^{4/3}$ function annihilating all polynomials would have an entire Gaussian-weighted exponential transform with every derivative zero at zero, hence would vanish by uniqueness of Fourier transforms. Symmetrizing gives odd approximants. In all variance calculations the **centered** reflected scores change by arbitrarily little in $L^2$, uniformly in small $h$, as the approximation improves. Indeed on the exceptional set $|\rho(2t)|>1/2$ of mass $O_c(h)$, the integrand error has norm at most $C\|\operatorname{sign}-b\|_4$ by Hölder for bounded approximant norms. Divide its integral by $\sqrt{Th}$. On the rest, apply the even-block covariance bound to the centered error products at $t,s$. Each squared cross entry integrates to $O_c(h)$ in $s$ for fixed $t$. The squared norm of the normalized integral is thus $O_c(\|\operatorname{sign}-b\|_4^2)$. The same reasoning bounds the variance of the score itself by $O_c(1)$.

This reduction is uniform in the center $x$. Thus it applies to the mean over centers of squared errors by Fubini, and to sample variances by Cauchy–Schwarz. Subtracting an expectation independent of $x$ has no effect on a sample variance.

## 4. Reflection and ensemble variance

For a polynomial $b$ define $C_b(r)=\mathbb E[b(G)b(H)]$ for standard normals of correlation $r$. This is an odd polynomial in $r$. For the sign it is $C_{\rm s}(r)=(2/\pi)\arcsin r$, since the two half-plane tests on independent standard normals disagree on a fraction $\arccos r/\pi$ of the circle. By Hermite expansion and Cauchy–Schwarz, for odd approximants
$$
 |C_b(r)-C_{\rm s}(r)|\le C\,|r|\,\|b-\operatorname{sign}\|_2
 \qquad(|r|\le1).
$$

Expand $b(G_{x+t})b(G_{x-t})$ in Hermite polynomials of the individual variables. A joint Wick product means the coefficient of the corresponding powers in
$\exp(\sum z_i G_i-\tfrac12\mathbb E(\sum z_i G_i)^2)$, with the exponential generating function convention. Expectations of products of such blocks are sums over pairings between blocks, each edge contributing the corresponding correlation. This follows by multiplying the generating functions and taking expectation, which leaves just the exponential of cross terms.

In each uncentered product, replacing the two separate Hermite factors by one joint Wick product leaves terms with at least one internal contraction, each carrying a factor $\rho(2t)$. The constant term is removed by centering. Every remaining term has even degree at least two. Its contribution to the variance of the normalized integral is $O_{b,c}(h/T)$. In fact the absolute cross product of any two or more correlation factors is bounded by a sum of squares of cross entries, with row and column integrals $O_c(h)$. The two internal factors give a function of $L^2$ norm $O_c(\sqrt h)$ on each side. The Schur bound followed by division by $Th$ proves the assertion. It therefore suffices to retain the joint Wick products, with **odd positive degree at each of the two legs**.

Consider two such scores centered at $x,y$ and write $d=x-y$. In their covariance, all contractions that pair the two plus legs to one another and the minus legs to one another sum to
$$
 C_b(\rho(d+t-s))C_b(\rho(d-t+s)).
$$
Pairing plus to minus and minus to plus gives the identical integral with $s$ replaced by $-s$. In a mixed contraction the $2$ by $2$ count matrix has odd row and column sums. Thus the two diagonal entries are odd and the others even, or conversely. It contains both factors from one of these orientations and at least one from the other. In variables $t-s,t+s$, the pair integrates in absolute value to $O_c(h)$ by (6), the extra factor to $O_c(\sqrt{Th})$. For grids bound the sum by the entire product grid, ignoring the parity restriction. Division by $Th$ gives $O_{b,c}(\sqrt{h/T})$. This estimate is uniform in the two centers.

For $d=0$ and $d=h/2$, using evenness of $\rho$, translating the triangular weight by at most $h$ and combining the two orientations gives
$$
 \operatorname{Var}(V_x)=
 \frac2h\int \tau(v/T)
       [10 C_b(\rho(v))+3 C_b(\rho(v+h))]^2\,dv+o_{b,c}(1).          \tag{7}
$$
In the grid case the triangular weight initially has $|I|$ in place of $T$ and a factor $|I|/T$. Both changes cost $O_c(\delta/T)$ by (6). For fixed $b$, the grid sum on the right differs from its continuous integral by $O_{b,c}(\delta/h)$. Indeed a function of bounded variation has a Riemann sum error at most the mesh times its total variation. Before the outside factor $1/h$, this variation is bounded by Cauchy–Schwarz using $\int \rho^2\ll_c h$ and $\int|\rho'|^2\ll_c1/h$ from the previous note. We pass to signs after taking the limit for fixed polynomials, using Section 3 and the displayed bound on $C_b-C_{\rm s}$. Finally $\kappa_h\to\kappa$ gives
$$
 \frac{\pi^2\kappa^2}{8}\operatorname{Var}(V_x)=J(p,c)+o_c(1).
                                                                         \tag{8}
$$

## 5. Correlations between centers

For the retained joint Wick scores $W_x$ (including the two weights) we claim
$$
 \frac1{|I|^2}\int_I\int_I |\mathbb E W_xW_y|^2\,dx\,dy=o_{b,c}(1).    \tag{9}
$$
All mixed terms were bounded uniformly in Section 4. For the other terms it suffices to bound expressions of the form
$$
 F(d)=\frac1h\int \tau(v/|I|)\rho(v+d)^j \rho(v-d)^k\,dv,\qquad
 j,k\ge1 ,
$$
on $|d|\le T+h$, including the fixed shifts by $h/2$. The triangle is an average of characters against a probability measure by $\widehat\tau=H\ge0$, including its restriction to a grid. Insert one character $e^{i\xi v}$, truncate the first factor to $|v+d|\le 3T$ (which does not change the original integral for small $h$), and substitute $w=v+d$. Apart from a unit phase, the integral is convolution of
$$
 {\bf1}_{|w|\le 3T}e^{i\xi w}\rho(w)^j
$$
with $\rho^k$ at $2d$, divided by $h$. The input has $L^2$ norm $O_c(\sqrt h)$ and the convolution has operator bound $O_c(\sqrt h/L)$ on the working intervals by (6). The $L^2$ norm in $d$ is therefore $O_c(1/L)$. On a grid evaluating at $2d$ just omits some sites. Averaging the characters preserves this bound. Taking the mean square in $x,y$ adds a factor $O(1/T)$ to the squared bound, proving (9). No independence of overlapping pieces was used.

## 6. Why one recording suffices

We show that the fourth cumulant
$$
 \mathbb E[W_x^2 W_y^2]-\mathbb E[W_x^2]\mathbb E[W_y^2]
                          -2(\mathbb E[W_xW_y])^2
$$
tends to zero uniformly in these centers. Apply the pairing rule of Section 4. The three subtractions cancel all disconnected diagrams. The remaining graphs have four vertices, no loops and even degree at least two at every vertex. Each edge contributes a factor
$\rho(a+\epsilon t_i+\epsilon' t_j)$ with $\epsilon,\epsilon'=\pm1$ and bounded center offsets $a=O_c(L)$. Each vertex has a variable in $I$. Normalize by $(Th)^2$.

If the graph is just a four-cycle, integrate around it as the trace of four integral operators. Two have Hilbert–Schmidt norm $O_c(\sqrt{Th})$ by the squared row bound. The other two have operator norm $O_c(\sqrt h/L)$ by (6), since translations and reflections preserve the norms on the corresponding intervals. Cauchy–Schwarz for the trace gives a normalized bound $O_c(1/(TL^2))$. Keeping the signs of the kernels matters in this case.

Otherwise there is a cycle of length two or three, allowing parallel edges. Indeed any additional edge on a four-cycle produces one. No edge of a connected even graph is a bridge, since every cut has even size. Start with the shorter cycle and add paths with endpoints in the included vertices, possibly the same endpoint, and all interior vertices new, until all four vertices occur. Such a path exists because each remaining connected component has at least two edges to the included set. Ignore any unused edges by the bound one. From now on take absolute values.

Integrate the added paths in reverse order. A path with $m\ge1$ new vertices contributes at most $C_c h(\sqrt{Th})^{m-1}$ uniformly in its endpoints. This follows by applying the $L^2$ row bound to the two end edges and the Hilbert–Schmidt bound to the intervening operators. The initial cycle of length $k$ contributes at most $C_c(Th)^{k/2}$ by the Hilbert–Schmidt bounds. After normalization there is a gain $\sqrt{h/T}$ for each added path, of which there is at least one. For fixed $b$ the pairing sum is finite. This proves the cumulant bound.

By (9), the sample mean of $W_x$ tends to zero in $L^2$. The variance of its sample second moment tends to zero by the cumulant estimate and (9). Its expected sample second moment is the same as its ensemble variance by stationarity. The omitted internal terms are negligible in mean square by Section 4. The $L^4$ approximation of the sign in Section 3 now gives, for the actual sign scores, convergence in $L^1$ of the difference
$$
 D_h(c)-\frac{\pi^2\kappa^2}{8}\operatorname{Var}(V_0)\ \longrightarrow\ 0 .
$$
Together with (8), this proves $D_h(c)-J(p,c)\to0$ in probability for **each** fixed $c>0$, with no pair correlation assumption. Conversely a deterministic sequence at distance tending to zero in probability from a statistic with a constant probability limit must converge to that same constant. Equations (3), (5) and the [separate-prime calculation](zero-spacings-and-the-power-of-bends.md#3-what-the-arithmetic-gives-directly) prove (2) and its restricted range.

## 7. What this does and does not test

The random direction is a way to observe the spectrum. The law under test concerns the fixed, deterministic zeta zeros. The no-overlap calculation through $c=1$ uses prime powers. Extending it beyond one involves information about pairs. Under PC the growth after subtracting the baseline changes from $A c^2/3$ to $A(c-1+1/(3c))$. These functions and their first two derivatives agree at one. Even good-looking small-scale data could have little power to tell them apart.

The record consists of signs of bends. Obtaining one such sign can require high precision before quantization. The proof does not cover coarsely rounded input samples, unknown clock drift, or arbitrary binary data. A [separate sparsity result](how-many-bits-to-test-zero-statistics.md) concerns how many **of these signs** must be observed.
