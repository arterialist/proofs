# All local spacings from one-bit observations

**17 December 2026 · Proposed single-projection equivalence for review.** We use [RH](https://math.mit.edu/~drew/shortgrh/), the [arithmetic covariance](the-primes-in-one-random-projection.md) and the [half-band uniqueness theorem proposed here](the-half-band-for-point-patterns.md). This is a conditional characterization of the full GUE prediction. It does not prove GUE. No priority, finite performance or hardware claim.

## 1. What the observer has to do

Take the [same single scalar projection](the-primes-in-one-random-projection.md) as in the experiment that recovered prime labels. Choose one direction at random and keep it fixed. At a selected time compare two consecutive changes of the signal, recording one bit for which was larger. This is a sign of a bend. A single recording can serve the entire family of tests described below.

Each test listens to a range of frequencies through a smooth window. It uses one weighted sum of bits per frequency, followed by a cosine and a known correction. The correction accounts for both discarded amplitudes and sparse sampling. Its formula uses no zero or prime list. The prediction is that averaging these readings over higher and higher frequencies gives a specific answer from random matrix theory. The **collection** of limiting answers is equivalent to the GUE hypothesis about all local arrangements of zeta zeros.

This concerns an idealized observation model at increasing resolution. The required number of recorded signs is of order $R\log R$, comparable to the number of frequencies up to height $R$. The time schedule must also be known. The method neither produces the input signal cheaply nor establishes any statement about an arbitrary set of waves.

## 2. The schedule and the statistic

Fix $1/2<b<1$ and $R\to\infty$. Let $L=\log R$, $h=1/R$, $Q=\lceil L\rceil$, $\delta=h/Q$. On the fine grid
$$
 t_j=j\delta,\qquad |t_j|\le bL/2 ,
$$
retain each site independently with probability $p=1/Q$. Write $m_j$ for its retention indicator, chosen independently of the projection. At a retained site read
$$
 S_j=\operatorname{sign}\big(Z(t_j+2h)-2Z(t_j+h)+Z(t_j)\big).
$$
The expected number of bits is $bRL+O(1)$ and the variance of the count is at most its mean. A cap of twice the mean, aborting a larger schedule before any measurement, changes the probability limits by $o(1)$. A fresh schedule can be drawn at each $R$. The same schedule and direction serve all filters at that resolution. Three high-precision scalar readings, spaced by $h$, suffice per requested sign.

Use any complex $w\in C_c^\infty((-b/2,b/2))$. With continuous values at zero define
$$
\begin{split}
 g(y)&=(2\sin(y/2)/y)^4,\qquad \alpha=\sqrt{2/\pi},\qquad \kappa=2/3,\\
 K&=\tau*\tau,\qquad \tau(u)=(1-|u|)_+,\qquad
 e(r)=\frac2\pi(\arcsin r-r),\\
 f_x(t)&=\frac{\Re\{w(t/L)e^{-ixt}\}}{\sqrt{g(hx)}},\qquad
 \beta=\frac{2\sqrt{\kappa}}{\alpha\sqrt{hL}} .
\end{split}
$$
We use only $R\le x\le2R$, so $g(hx)$ stays bounded below by a positive constant. Form
$$
\begin{split}
 M_R(w,x)&=\beta h\sum_j m_j S_j f_x(t_j),\\
 D_w(y)&=\frac{2\kappa\|w\|_2^2}{\alpha^2g(y)}
       \left[1+\int_{-2}^2 e(K(u)/\kappa)\cos(yu)\,du\right],\\
 \mathcal A_R(w)&=\frac1R\int_R^{2R} \exp\!\left(D_w(hx)/2\right)
                       \cos M_R(w,x)\,dx.                            \tag{1}
\end{split}
$$
The integral is a readout of the finite set of bits. We give no complexity bound for evaluating it over a continuum. It can also be estimated by independent uniform draws of $x$, with the number of draws tending to infinity, since the integrand is bounded for each fixed $w$. No additional bits from the signal are needed.

**Main approximation.** With $\phi=\widehat w$ in the cycles-per-unit convention,
$$
 V_R(w,x)=\sum_{\gamma>0}|\phi((x-\gamma)L/(2\pi))|^2 ,
$$
counting multiplicity. For every fixed $w$,
$$
 \boxed{\quad \mathcal A_R(w)-\frac1R\int_R^{2R} e^{-V_R(w,x)}\,dx
                        \ \longrightarrow\ 0\quad\text{in }L^2 .\quad} \tag{2}
$$
This assertion uses no pair correlation or GUE assumption. By [the prime-sum equivalence and its proof](all-local-spacings-from-short-prime-sums.md), it follows that
$$
 \mathrm{GUE}\quad\Longleftrightarrow\quad
 \mathcal A_R(w)\ \xrightarrow{\ \mathbb P\ }\ \mathcal D(w)
      \quad\text{for every fixed }w\in C_c^\infty((-b/2,b/2)),          \tag{3}
$$
where $\mathcal D$ is the sine-process Laplace functional of the previous note. Indeed (2) approximates a deterministic quantity. In the reverse direction a constant probability limit for the statistic forces the same limit for that quantity.

The proof of (2) works for any $0<b\le1$. The lower restriction on $b$ enters when using the band to identify the whole point pattern. In contrast, the earlier [mirror measurement](reflecting-a-one-bit-recording.md) tests only pairs but uses a simple variance at a family of observation lengths. These are different observables.

## 3. Two covariance facts from arithmetic

Write $G(t)=Y_h(t)/\sqrt{hL\kappa_h}$ for the normalized Gaussian bend before taking signs, with $\kappa_h=\mathbb E Y_h(0)^2/(hL)\to\kappa$. Its correlation $\rho(v)$ is $q_h(v)/\kappa_h$ in the [power calculation](zero-spacings-and-the-power-of-bends.md). For the grid in Section 2 we use
$$
\begin{split}
 &\sup_i\sum_j |\rho(t_i-t_j)|^2\ll Q,\\
 &\rho(hu)=K(u)/\kappa+o(1) \ \text{uniformly for bounded }u,\qquad
 \sup_{2h\le|v|\le bL}|\rho(v)|=o(1).
\end{split}                                                         \tag{4}
$$
These follow from [the arithmetic and grid estimates](zero-spacings-and-the-power-of-bends.md#3-what-the-arithmetic-gives-directly). Near $2h$ use the uniform expansion and the support of $K$. Beyond $4h$ the smooth term has size $O((h/L)(1/|v|+e^{|v|/2}))$, and the compact prime-power terms have bounded overlap through $L$, each $O(1/L)$. This is where the upper restriction $b\le1$ matters.

For a standard normal $G$ the coefficient of $G$ in its sign is $\mathbb E|G|=\alpha$. Decompose
$$
 S_j=\alpha G(t_j)+B_j .
$$
The remainder has only odd Hermite degrees starting at three, is orthogonal to every Gaussian linear term, and has covariance $e(\rho)$ by the arcsine formula. In particular $|e(r)|\ll |r|^3$ on $[-1,1]$. From (4),
$$
 \frac1Q \sum_{|k|\delta\le bL}
 \left| e(\rho(k\delta))-e(K(k/Q)/\kappa)\right|\to0.                 \tag{5}
$$
Inside $|k|\le2Q$ use uniform convergence. Outside, multiply the supremum in (4) by a squared sum. The row bound for all positive and negative differences follows also by taking a row at the left endpoint and reflecting it.

## 4. Discarding most sample times

Condition on the entire sign sequence temporarily. For any real coefficients of the form $f=f_x$ or $f_x\pm f_y$ write $M(f)=\beta h\sum m_j S_j f(t_j)$. The logarithm of each independent centered mask characteristic function, at a real argument $u$ sufficiently small, is $-p(1-p)u^2/2+O(p|u|^3)$. This follows by Taylor expansion uniformly for $0\le p\le1$. Here $u=\beta h S_j f(t_j)=O_w(\sqrt{h/L})$. Thus
$$
 \mathbb E_m e^{iM(f)}
 =\exp\left(i\beta\delta\sum_j S_j f(t_j)
             -\tfrac12 P_R(f)\right)+o(1),\qquad
 P_R(f)=\beta^2 h(1-p)\delta\sum_j f(t_j)^2 .                        \tag{6}
$$
The summed cubic remainder is $O_w(\sqrt{h/L})$ uniformly, and $S_j^2=1$ removes the signs from the variance.

Put $d_0(y)=2\kappa\|w\|_2^2/(\alpha^2g(y))$. Uniformly in $x$, $P_R(f_x)=d_0(hx)+o(1)$. For $|x-y|\ge1$ the cross term in $P_R(f_x\pm f_y)$ is $o(1)$ uniformly. Indeed, for the averaged products $\delta\sum f_x f_y/L$, replacing the sum by an integral has error $O_w(1/Q)$ by a derivative bound. The nonconstant frequencies $x+y$ and $x-y$ integrate against smooth scaled windows and tend to zero for these separated pairs. For $x=y$ the surviving term is $\|w\|_2^2/(2g(hx))$.

## 5. The linear Gaussian part resolves local frequencies

Write $C_\gamma=(A_\gamma-iB_\gamma)/\sqrt2$ in the notation of the original projection. These are independent circular complex normals with $\mathbb E|C_\gamma|^2=1$. The exponential form of the bend is
$$
 G(t)=-\sqrt{\frac h{L\kappa_h}}
   \sum_{\gamma>0}\sqrt{g(h\gamma)}
       \left(C_\gamma e^{i\gamma(t+h)}+\overline C_\gamma e^{-i\gamma(t+h)}\right).
$$
For $U_x=\beta\delta\alpha\sum_j f_x(t_j)G(t_j)$, insertion gives
$$
 U_x=-2\sqrt{\frac{\kappa}{\kappa_h}}\,
         \Re\sum_{\gamma>0} C_\gamma e^{i\gamma h} b_x(\gamma),\qquad
 b_x(\gamma)=\sqrt{\frac{g(h\gamma)}{g(hx)}}\,
 \frac{2\delta}L\sum_j \Re\{w(t_j/L)e^{-ixt_j}\} e^{i\gamma t_j} .
$$
We claim the uniform squared error
$$
 \sup_{R\le x\le2R}\ \sum_{\gamma>0}
 \left|b_x(\gamma)-\phi((x-\gamma)L/(2\pi))\right|^2=o(1).             \tag{7}
$$
Here is a check including aliasing, since the original series has arbitrarily high frequencies.

By Poisson summation the inner grid transform consists of the values of $\phi$ at
$$
 ((x-\gamma)+2\pi k/\delta)L/(2\pi),\qquad k\in\mathbb Z ,
$$
and the conjugates of its values at $((x+\gamma)+2\pi k/\delta)L/(2\pi)$. The second term for $k=0$ is negligible by rapid decay. At the main center $\gamma=x$ replacing the multiplier by one costs $o(1)$ in squared sum. Its difference from one is $O(h|\gamma-x|)$ by bounded derivative of $\sqrt g$ and the denominator bound. For example, summing the squared difference times the squared transform in unit intervals about $x$ gives $O_w(h^2 L)$ by rapid decay and the unit-interval count $O(\log(2+t))$.

For $k\ne0$ a center is at $\lambda=\pm x+2\pi k/\delta$ after changing an index if needed, with $|\lambda|\asymp |k|QR$ for large $R$. For a positive center and $|\gamma-\lambda|\le|\lambda|/2$ the multiplier is $O((Q|k|)^{-2})$. Thus the $\ell^2$ norm of this term is at most
$$
 C_w(Q|k|)^{-2}\sqrt{\log(2+|k|QR)}
$$
by the unit-interval count and rapid decay of the transform. On the complement, and for negative centers, the bound is $O_{w,m}((|k|QR)^{-m})$ for any fixed $m$, by using sufficiently many powers of decay before summation. Summing these **norms** gives $O_w(Q^{-2}\sqrt{L+\log Q})+o(1)=o(1)$, proving (7).

It follows that on $V_R(w,x)\le M$ for fixed $M$, uniformly,
$$
 \operatorname{Var}(U_x)=2V_R(w,x)+o_M(1).                            \tag{8}
$$
The factor two uses $\operatorname{Var}(\Re C_\gamma)=1/2$. On the same bounded-variance sets for $x$ and $y$, if $|x-y|\ge1$, $\mathbb E U_xU_y=o_M(1)$. Indeed at each ordinate at least one of the two transforms in (7) is evaluated at distance $\gg L$ from zero. Its squared sum over that portion is $o(1)$ by the same unit-interval estimate and rapid decay. Cauchy–Schwarz handles the other factor. The set omitted by the cutoff $M$ has relative length $O_w(1/M)$ by the average local count in [Section 4 of the prime-sum note](all-local-spacings-from-short-prime-sums.md#4-passing-to-random-local-patterns).

## 6. The nonlinear part has a known limiting variance

For $W_x=\beta\delta\sum_j f_x(t_j)B_j$, equation (5) and the boundedness of the weights give
$$
 \operatorname{Var}(W_x)=d_0(hx)
   \int_{-2}^2 e(K(u)/\kappa)\cos(hxu)\,du+o(1).                     \tag{9}
$$
In detail, replace each covariance by $e(K(k/Q)/\kappa)$ in the sum grouped by lag $k$. The total error is at most a constant times the left side of (5), since $\beta^2\delta L=O(1/Q)$. For $|k|\le2Q$ the averaged inner product
$$
 \frac{\delta}L\sum_j f_x(t_j) f_x(t_j+k\delta)
     =\frac{\|w\|_2^2}{2g(hx)}\cos(xk\delta)+o(1)
$$
follows by moving the smooth window by at most $2h/L$, then using Section 4 on the oscillation. Extend by zero outside the window. The remaining Riemann sum on $k/Q$ yields (9), uniformly for $hx\in[1,2]$. Replacing the second weight by $f_y$ with $|x-y|\ge1$ gives $o(1)$ for the inner product, uniformly in that lag range, hence $\mathbb E W_xW_y=o(1)$. Equations (6) and (9) account for the two terms of $D_w$ in (1).

## 7. Gaussian approximation of a nonlinear reading

We justify the use of a Gaussian characteristic function in (9). This step cannot be inferred just from the covariance. For $f=f_x$ or $f_x\pm f_y$ consider the corresponding real sum of the linear part and the nonlinear part, before adding the mask error of (6). We work where each participating $V_R$ is at most $M$. In this range the linear variance is bounded. We claim, uniformly for these choices, the characteristic function at one differs by $o_M(1)$ from that of a centered Gaussian of the same variance.

Expand $\operatorname{sign}(u)-\alpha u$ in Hermite polynomials for a standard normal. Truncate first at a fixed degree. The remainder's contribution to the variance is bounded by a constant times its scalar Gaussian $L^2$ error squared. Indeed its covariance is bounded by this error squared times $|\rho|^3$ by Hermite orthogonality, and $\beta^2\delta^2 n Q=O(1)$ for $n$ grid sites by (4).

Here are details of the moment argument for a fixed truncation. Represent the $G(t_j)$ by unit vectors $e_j$ of a real Gaussian Hilbert space, so $\langle e_i,e_j\rangle=\rho(t_i-t_j)$. Such a representation follows by taking a square root of the covariance matrix. For degree $k\ge3$ the relevant symmetric tensor, omitting its fixed scalar Hermite coefficient, is
$$
 T_k=\beta\delta\sum_j f(t_j)e_j^{\otimes k}.
$$
Its norm is bounded by (4), as is that of the degree-one tensor including the linear coefficient, by (8). Contracting $r$ indices of $T_k$ with itself, for $1\le r<k$, gives
$$
 \|T_k\otimes_r T_k\|^2
 \ll_{k,w}(\beta\delta)^4
 \sum_{i,j,l,m}|\rho_{ij}|^r|\rho_{lm}|^r
                |\rho_{il}|^{k-r}|\rho_{jm}|^{k-r}
 \ll_{k,w} Q/n=o(1),                                                \tag{10}
$$
where $\rho_{ij}=\rho(t_i-t_j)$. For the last inequality read the sum as a trace around a four-cycle. One of $r,k-r$ is at least two. Use the operator norm $O(Q)$ for the two opposite matrices of that power by absolute row sums, and the Hilbert–Schmidt norm $O(\sqrt{nQ})$ for the other two. Finally $(\beta\delta)^2=O(1/(nQ))$.

By the Gaussian exponential generating function, each fixed moment is a sum of pairings of tensor legs, with no pairing within a vertex corresponding to one Hermite polynomial. In a connected component with at least three vertices choose two adjacent vertices of degrees $k,l$ sharing exactly $r$ edges. At least one uses only a proper subset of its legs on these edges and therefore has degree at least three. The norm of the first contraction tends to zero, since
$$
 \|T_k\otimes_r T_l\|^2
 \le\|T_k\otimes_{k-r}T_k\|\,\|T_l\otimes_{l-r}T_l\| .
$$
This is Cauchy–Schwarz after writing the squared norm in coordinates, with contraction of zero indices understood as a tensor product. One factor is small by (10) and both are bounded. Contract all shared legs whenever merging the remaining vertices. The norm at each merge is at most the product of norms. The entire component is negligible. Isolated two-vertex components give precisely the moments of a Gaussian with the variance of the truncated sum.

For a fixed truncation the variance may vary with $x,y,R$. Every sequence has a subsequence where it converges, and along that subsequence the Gaussian moments determine the weak limit, including zero variance. This proves the uniform characteristic-function assertion by contradiction. Removing the truncation uses the uniform $L^2$ tail bound above and the Lipschitz bound on the complex exponential of a real argument. Different Hermite degrees are orthogonal, so the linear and nonlinear variances add.

## 8. Averaging over the frequency interval

Write $Z_x=\exp(D_w(hx)/2)\cos M_R(w,x)$. The multiplier is uniformly bounded by a constant depending on $w$. Equations (6), (8), (9) and Section 7 give
$$
 \mathbb E Z_x=e^{-V_R(w,x)}+o_M(1)
$$
on the bounded-variance set. For two such frequencies separated by at least one, use $2\cos a\cos b=\cos(a+b)+\cos(a-b)$. For each sign the three variance contributions add across the two frequencies with a cross term $o_M(1)$ by the preceding estimates. Therefore
$$
 \mathbb E Z_xZ_y=e^{-V_R(w,x)-V_R(w,y)}+o_M(1)
$$
uniformly on those pairs. Pairs at distance less than one occupy relative area $O(1/R)$ in the square. The rest of the exceptional set has relative area $O_w(1/M)$. Integrating the first two moments of $Z_x-e^{-V_R(w,x)}$ over the square, letting $R\to\infty$ and then $M\to\infty$, proves (2).

The randomization of the **times** is independent of the one projection. It lets us work with a fine nominal grid, where the aliases in (7) are negligible, while retaining only $O(R\log R)$ bits. Replacing it by taking every $Q$th site changes both the alias and the variance calculations. Keeping a common list of independent directions for every frequency would be a different model.

## 9. What information the statement uses

The power test for pairs in [the reflection note](reflecting-a-one-bit-recording.md) combines four signs at a time. An average of the cosine in (1) mixes **all even orders** of a weighted reading. Tensor contractions appear in the proof because higher products reuse the same random direction. That reuse is precisely what Section 7 controls.

The family in (3) contains an unbounded choice of filters and amplitudes. Neither the sampling count nor convergence for each fixed window supplies an efficient finite test of all of GUE. The correction factor can be very large for strong filters. The identifiability theorem also has no numerical condition bound. The claim is that these observations characterize a limiting mathematical law. It supplies no evidence for a hidden physical dimension in which the integers literally reside.
