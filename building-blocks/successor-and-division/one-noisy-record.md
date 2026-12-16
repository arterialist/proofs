# Reading the building blocks from one noisy record

**17 December 2026 · Research draft for review.** In this model one can recover hidden replacements of primes even from incorrect counts taken only at whole numbers. Each replacement leaves many related signals, one for every suitable product it participates in. The arithmetic supplies redundancy without a separate encoding step. The [finite tests](when-products-correct-errors.md) are synthetic. No independent review, formal verification, priority claim or general performance guarantee for physical sensors is intended.

## 1. Two ways to use the same data

The [two-scale experiment](the-tensor-in-the-counting-errors.md) compared a count at $x$ with the same count at $t x$. Fixed rational magnifications cannot tell which primes were replaced by square roots in the model below. Does this mean that a counter recording only at integers loses the information?

No. Keep the **order** of the readings. Remove the main linear trend. Compare the remaining sequence with a sine and a cosine of a chosen frequency. A square root replacement at 7 makes a signal at frequency $1/\sqrt7$ cycles per reading. If 11 is also replaced, there is another at $1/\sqrt{77}$. Either replacement on its own fails to produce that last signal. Deleting a prime produces a different signature. Only the analysis uses irrational numbers. The counter takes readings at $1,2,3,\ldots$.

This is a distinction between two summaries of a record. A distribution of pairs at fixed rational magnifications can lose the timing of the fluctuations. A Fourier coefficient measures timing against a reference wave. As in [diffraction mathematics](https://arxiv.org/abs/1606.08831), frequency information can reveal structure behind a one-dimensional observation. No assumption about the geometry of material objects is needed.

## 2. Model and theorem

Take a finite set $D$ of ordinary primes and delete them. Take a disjoint finite or infinite set $R$ of primes and replace each $r\in R$ by $\sqrt r$. Keep all others. Write
$$
 d=\prod_{p\in D}p,\qquad \alpha=\varphi(d)/d,\qquad
 \mathcal U=\left\{\sqrt{\prod_{p\in S}p}:S\subseteq R,\ S\text{ finite}\right\}.
$$
Assume consecutive members of $\mathcal U$ in increasing order have ratio at least a fixed $\kappa>1$. This includes finite examples and the infinite systems in [the branching construction](many-arithmetics-with-one-count.md). In particular
$$
 M(x)=\#(\mathcal U\cap[1,x])\ll1+\log x,\qquad
 \sum_{u>U,\,u\in\mathcal U}1/u\ll1/U\quad(U\ge1).
$$
The count of formal products is $N(x)$, the density is $a=\alpha\sum_{u\in\mathcal U}1/u$, and $E(x)=N(x)-a x$. Use $e(t)=\exp(2\pi i t)$.

**Theorem 1 (frequencies in a finite record).** For $T$ a large positive integer write
$$
 L=\log T,\qquad W=T^{2/3}/L^6,\qquad
 A_T(w)=\frac1T\sum_{n=1}^T E(n)e(-n/\sqrt w).
$$
Uniformly for **all nonsquare integers** $1<w\le W$, write $w=b^2v$ with $v>1$ squarefree. Then
$$
 A_T(w)=\frac{\alpha}{2\pi i}\,
 {\bf1}_{\sqrt v\in\mathcal U}\,
 {\bf1}_{b\mid d}\frac{\mu(b)b}{\varphi(b)}
 +O(1/L). \tag{1}
$$
Here $\mu$ is the Möbius function and $\varphi$ Euler's totient. For any fixed prime $p$ there is also a rational-frequency limit
$$
 \lim_{T\to\infty} A_T(p^2)
 =-\frac{\alpha\,{\bf1}_{p\mid d}}{(p-1)(1-e(-1/p))}. \tag{2}
$$
Thus without noise it suffices to test $p$ and $p^2$ at each prime. In (1) with $b=1$, the prediction is the same nonzero complex number for **every nonempty product of different replaced primes**. The indicator of a product is the product of its indicators. With $b$ a deleted prime the sign reverses and the size increases by $b/(b-1)$. This is the source of the error correction.

**Theorem 2 (errors in the observations).** Now let $R$ be infinite. Observe $Y_n=N(n)+z_n$ for $1\le n\le T$. The errors can be deterministic, correlated and selected with knowledge of the system. Let $V=V(T)\to\infty$ with $V=o(W)$, and put
$$
 K=M(\sqrt V)-1,\qquad
 B_T=\left(\frac1T\sum_{n\le T}|z_n|^2\right)^{1/2}.
$$
If $B_T=o(\sqrt K)$, the rule in §5, given only the readings and $V$, recovers **simultaneously**, for every sufficiently large $T$,

* whether $p\in R$ for each prime $p\le W/V$,
* whether $p\in D$ for each prime $p\le\sqrt{W/V}$.

In particular every fixed prime is eventually classified correctly. Neither the slope nor the deletion set, the number of changes or the noise level is an input. The threshold for “sufficiently large” can depend on the system and on the noise. There is no assertion of exact finite identification at a universally prescribed sample size.

For the [systems with $\beta=0.84067168\ldots$](many-arithmetics-with-one-count.md), take $V=T^\eta$ for any fixed $0<\eta<2/3$. Then $K\asymp(\log T)^\beta$. The rule tolerates root mean square errors $o((\log T)^{\beta/2})$, in particular any bounded root mean square. Section 6 explains the limit of this order. These inverse calculations do not use RH. The construction of the particular systems uses RH.

## 3. The source of each frequency

By separating even and odd exponents we have
$$
 E(x)=\sum_{u\in\mathcal U}f(x/u),\qquad
 f(y)=\#\{1\le m\le y:(m,d)=1\}-\alpha y,\quad y\ge0.
$$
The function $f$ is periodic with period $d$, bounded and of bounded variation per period. The equality includes the terms with $u>x$, for which $f(x/u)=-\alpha x/u$. In particular $E(x)=O(1+\log(2+x))$.

For $g(t)=f(dt)$ the nonconstant Fourier coefficients are
$$
 \widehat g(h)=\frac{c_d(h)}{2\pi i h},\qquad
 c_d(h)=\sum_{1\le j\le d,\,(j,d)=1} e(-hj/d).
$$
This follows by differentiating the sawtooth as a signed measure. For squarefree $d$ the Ramanujan sum is the product of factors $p-1$ for $p\mid h$ and $-1$ otherwise, one for each $p\mid d$, by the Chinese remainder theorem. The constant term need not be zero when $d=1$.

The term $u=1$ is periodic at integer samples. It gives (2) on taking the first difference, whose nonconstant Fourier coefficient at $1/p$ is $-\alpha/(p-1)$ for $p\mid d$ and zero otherwise. The first difference multiplies the coefficient by $1-e(-1/p)$. Every other $u$ is irrational, and no nonconstant harmonic $h/(du)$ equals a rational frequency modulo one. This gives zero for each such term at $1/p$, by trigonometric approximation and equidistribution of $n/(du)$ modulo one. The tail estimate below justifies summation.

For a nonsquare $w$ the term $u=1$ has no match. For $u>1$ write $u=\sqrt{v'}$ with $v'$ squarefree. A match requires
$$
 \frac{h}{d\sqrt{v'}}=\frac{1}{b\sqrt v}+j,\qquad j\in\mathbb Z.
$$
Squaring shows $j=0$ since otherwise the right side squared is irrational. Comparing squarefree parts now forces $v=v'$ and $h=d/b$. The coefficient from this unique possible match is exactly (1). We next justify the calculation while allowing $w$ to increase with $T$.

## 4. Uniform estimates

Set $U=T^{1/3}/L^2$ and $H=\lceil L^4\rceil$. Write $\|t\|$ for distance to the nearest integer and $\xi=1/\sqrt w$. The absolute value of a normalized geometric sum at a nonintegral frequency $t$ is at most $\min(1,1/(T\|t\|))$.

**Tail.** The total variation of $f(x/u)$ over $0\le x\le T$ is at most $2T/u$ by counting jumps and adding the linear variation. Its initial value is zero. Summation by parts bounds the total contribution from $u>U$ by
$$
 O\!\left(\frac1{\|\xi\|}\sum_{u>U}\frac1u\right)
 =O(\sqrt W/U)=O(1/L).
$$
For a fixed rational probe the same bound with $1/\|\xi\|$ fixed works as well. The potential match in (1) has $u\le\sqrt W<U$. The periodic term $u=1$ at nonsquare $w$ costs $O_d(\sqrt W/T)$ by summing by residue class, since $\|d/\sqrt w\|\gg_d1/\sqrt w$.

**Approximation at the sample points.** For $1<u\le U$, put $\theta=1/(du)$ and take the Fejér polynomial $g_H$ with multipliers $(1-|h|/H)_+$. We claim
$$
 T^{-1}\sum_{n\le T}|g(n\theta)-g_H(n\theta)|\ll_d H^{-1/2}+o(1/L^2) \tag{3}
$$
uniformly. Outside distance $H^{-1/2}$ of the finitely many jumps the convolution error is $O_d(H^{-1/2})$, using the bounded slope and the bound $\min(H,1/(4H\|t\|^2))$ for the Fejér kernel. Within that distance of a jump $x_0$, the Fejér kernel of order $J=\lfloor\sqrt H/3\rfloor$ centered at $x_0$ is $\gg J$ by its sine formula. Its empirical average is bounded by
$$
 1+O\!\left(\sum_{1\le h<J}\frac1{T\|h\theta\|}\right).
$$
For $u>4H$, $\|h\theta\|\gg_d 1/u$ for $1\le h\le H$. For smaller $u$ the reciprocal is bounded by a fixed power of $H$ by rationalizing $|h/(d\sqrt{v'})-j|$ at a nearest integer $j$. The error in the last display is therefore $o(1)$ uniformly. This proves (3).

**Nonmatching harmonics.** We use three elementary bounds for $|h|\le H$.

* For $u>4H$, $|h/(du)|\le1/4$ and $\xi\le1/\sqrt2$. For a nonmatch the distance of $h/(du)-\xi$ from the integers is $\gg_d 1/(U^2\sqrt W)$. Indeed nonzero integers are a fixed distance away. Near zero with positive $h$, either $h/(du)$ is outside $[\xi/2,2\xi]$, or we subtract the squares using $|h^2w-d^2v'|\ge1$ and divide by the sum. The case $h\le0$ is immediate.
* For $u\le4H$ and $w>H^{12}$, a nonzero $h$ satisfies $\|h/(du)\|\gg_d H^{-3}$ by the same rationalization. The perturbation by $\xi$ is at most $H^{-6}$. At $h=0$ use $\|\xi\|\gg1/\sqrt W$.
* For $u\le4H$ and $w\le H^{12}$ every nonzero distance is at least an inverse fixed power of $H$. Multiply $h/(du)-1/\sqrt w-j$ for a nearest integer $j$ by $du\sqrt w$. The result is an algebraic integer of degree at most four, and its conjugates are polynomially bounded in $H$. If nonzero its norm has magnitude at least one.

The sum of the absolute Fourier coefficients of $g_H$ is $O_d(\log(2H))$. Hence the total contribution of all nonmatches per $u$ is
$$
 O_d\big(\log(2H)(U^2\sqrt W+H^{C_d})/T\big)
$$
for a fixed $C_d$, with $U^2\sqrt W/T=L^{-7}$. A matched harmonic has $h\le d$, so its Fejér multiplier costs $O_d(1/H)$. Summing (3) and these errors over $O(L)$ terms proves (1).

## 5. Recovering the lists

Use the observations to set
$$
 \widehat a=\frac{\sum_{n\le T}Y_n}{\sum_{n\le T}n},\qquad
 F(w)=\frac1T\sum_{n\le T}(Y_n-\widehat a n)e(-n/\sqrt w).
$$
For each nonsquare $w\le W$ retain $F(w)$ if its absolute value exceeds $L^{-1/2}$, and otherwise put it equal to zero. Call the result $G(w)$.

Let $\mathcal V$ consist of the squarefree integers $1<v\le V$. Calculate the following sums, using the indicated ranges for $p$ in Theorem 2.
$$
 S=\sum_{v\in\mathcal V}|G(v)|^2,\qquad
 S_p=\sum_{v\in\mathcal V,\,p\nmid v}|G(pv)|^2,\qquad
 D_p=\sum_{v\in\mathcal V}|G(p^2v)|^2.
$$
When $S>0$, report $p\in R$ if $S_p>S/4$ and $p\in D$ if $D_p>S/4$. For the ranges where both are tested, neither means retained. Zero reference energy or contradictory decisions can be reported as inconclusive. Neither occurs eventually.

To prove this, first $\widehat a-a=O((L+B_T)/T)$ by Cauchy–Schwarz, so the slope fit affects each frequency by $O((L+B_T)\sqrt W/T)=o(1/L)$ by summation by parts. The remaining errors have Fourier amplitudes
$$
 Z(w)=T^{-1}\sum_{n\le T} z_n e(-n/\sqrt w),\qquad
 \sum_{\substack{1<w\le W\\w\text{ nonsquare}}}|Z(w)|^2\le (1+o(1))B_T^2. \tag{4}
$$
Indeed the frequencies have circular spacing at least a constant times $W^{-3/2}$. The Gram matrix of the normalized waves has diagonal one and absolute off-diagonal row sums $O(W^{3/2}\log(2W)/T)=O(L^{-8})$. The quadratic form bound and its dual give (4).

Denote the main term of (1) by $A(w)$. Where it vanishes, a retained $G(w)$ has $|G(w)|\le2|Z(w)|$ eventually since the deterministic error is smaller than half the cutoff. Where it is nonzero,
$$
 |G(w)-A(w)|\le |Z(w)|+O(L^{-1/2}).
$$
Each of the three sums involves distinct frequencies within that sum and at most $K$ nonzero main terms. Thus on **each** of the lists, uniformly in $p$, the Euclidean norm of the difference from the main-term vector is $O(B_T+\sqrt{K/L})=o(\sqrt K)$.

The main term for $S$ is $(\alpha/(2\pi))^2K$. For $S_p$ it is zero unless $p\in R$. If $p\in R$, at least $(K-1)/2$ of the $K$ reference products avoid $p$, because deleting $p$ from any one containing it gives a different allowed product avoiding it, possibly 1. Each of the avoiding products gives the full contribution. For $D_p$ the main term is zero unless $p\in D$, in which case it is $(p/(p-1))^2$ times the reference main term. These comparisons prove Theorem 2.

The same estimates tolerate $B_T\le c_0\sqrt K$ with $c_0>0$ sufficiently small depending on a positive lower bound for $\alpha$. Also, if such a lower bound is available, using a sufficiently small fixed positive amplitude cutoff and counting hits in place of energies works for $B_T=o(\sqrt K)$. At most $o(K)$ hard decisions can be corrupted by (4).

## 6. Why the error scale matters

In the branching construction fix a sufficiently large starting deletion $p$. The [fluctuation result](the-size-and-distribution-of-counting-errors.md), with the growth modification in [§7 of that construction](many-arithmetics-with-one-count.md#7-what-an-observer-sees), gives a continuous mean square of order $M(T)$ on $[T,2T]$. For the upper bound on integer samples there is a simple transfer. If $E(n)>2a$, then $E(x)\ge E(n)/2$ on $[n,n+1]$ by monotonicity of $N$. If $E(n)<-2a$, use $[n-1,n]$ instead. Consequently
$$
 \frac1T\sum_{n\le T}|E(n)|^2
 \ll a^2+\frac1T\int_0^{T+1}|E(x)|^2\,dx.
$$
On this family $a=1$. By dyadic summation of the continuous bound, and $M(T)\ll (\log T/\log p)^\beta$ for large $T$, the limsup of the integer root mean square divided by $(\log T)^{\beta/2}$ is $O((\log p)^{-\beta/2})$ with an absolute constant. Here the continuous asymptotic constant $2(1-1/p)/12$ is bounded uniformly, and the bound for $M$ follows from the uniform scale growth (11) in that construction. The onset of the asymptotic may depend on the particular path.

Thus **for any prescribed positive coefficient**, choosing $p$ sufficiently large makes the record $Y_n=n$ admissible for every one of a continuum of systems, with root mean square errors eventually at most that coefficient times $(\log T)^{\beta/2}$. At this order no single positive coefficient works for recovery uniformly over all starting deletions. For each fixed system the smaller-order error condition suffices. This is a statement about the amplitude of corruption over time. The calculations assume known integer cutoff locations, and do not correct arbitrary timing errors.

The [finite comparison](when-products-correct-errors.md) uses a small set of frequencies and a hard threshold to assess performance at specific sizes. Its finite systems and noise cases are distinct from Theorem 2. The theorem controls an infinite set of replacements at increasing horizons.
