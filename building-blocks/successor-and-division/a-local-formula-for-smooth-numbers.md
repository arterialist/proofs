# A local formula for smooth numbers at a power of the ceiling

**17 December 2026 · Analytic appendix, draft for review.** This supplies the error term used in [the clock calculation](the-waves-in-a-damaged-remainder-clock.md). It uses RH as an input. See [Sutherland's independent Lean checks](https://math.mit.edu/~drew/shortgrh/). The arguments here have not been formally checked.

## 1. Statement and context

Let $N$ be a positive integer and $y$ a real number growing with $N$. Keep $u=\log N/\log y$ in a compact subinterval of $(1,\infty)$. In particular, $u$ may cross an integer. Let $\Psi(N,y)$ count the $y$-smooth integers through $N$, including 1. Write
$$
 E(t)=\theta(t)-t,\qquad \theta(t)=\sum_{p\le t}\log p,\qquad
 W(t)=\sum_\lambda\frac{t^{i\operatorname{Im}\lambda}}{\lambda(1-\lambda)},
$$
where $\lambda$ runs over all nontrivial zeta zeros with multiplicities and both signs. Write $B(x,y)$ for de Bruijn's continuous-prime approximation, often denoted $\Lambda(x,y)$. We keep the floors of ordinary counts. Put
$$
 B(x,y)=\lfloor x\rfloor+
 x\int_1^{\log x/\log y}\rho'(w)
       \frac{\lfloor x/y^w\rfloor}{x/y^w}\,dw , \tag{1}
$$
with integral zero for $x\le y$. Here $\rho$ is Dickman's function. This convention makes $B$ right-continuous in $x$. Set $B(x,y)=0$ for $0\le x<1$.

**Local formula.** Uniformly in the range just given,
$$
 \boxed{\Psi(N,y)-B(N,y)
 =\frac{B(N/y,y)}{\log y}
 \left(E(y)+(2+W(y))\sqrt y+O\left(\frac{\sqrt y}{\log y}\right)\right).} \tag{2}
$$
The exact multiplier at the lower endpoint matters. The pointwise RH bound $E(y)=O(\sqrt y\log^2 y)$ is too large to justify replacing that multiplier by its leading asymptotic.

The main comparison in the literature is [Gorodetsky, *Smooth integers and de Bruijn's approximation*, especially Corollary 1.3](https://arxiv.org/pdf/2212.01949#page=3), which treats a much larger range of $u$. Its displayed error involving $1/u$ does not in itself separate the two terms in (2) at fixed $u$. Our argument specializes to $N$ polynomially related to $y$. It uses [Nicolas's integrated explicit formula](https://arxiv.org/pdf/1202.0729#page=8) for the oscillation. We give the details to make the precision and the treatment of the floor checkable. This is a proposed derivation, with no priority claim.

## 2. A prime discrepancy and its convolution with the floor

Use the signed measure
$$
 d\nu(t)=\frac{dE(t)}{\log t}=\sum_p\delta_p-\frac{dt}{\log t}
 \quad(t\ge2),\qquad
 D_y(s)=\int_{(y,\infty)} t^{-s}d\nu(t).
$$
The prime at $y$, if present, is excluded. The integral is absolutely convergent for $\operatorname{Re}s>1$ and converges by partial summation for $\operatorname{Re}s>1/2$ under RH.

We will use the bounds
$$
 \begin{split}
 |D_y(\sigma+i\tau)| &\ll_\eta
   y^{1/2-\sigma}\log^3(2y(2+|\tau|)),\qquad
   1/2+\eta\le\sigma\le2,\\
 \int_{(y,\infty)}\lfloor N/t\rfloor\,d\nu(t)
      &=N D_y(1)+O_\epsilon(N^{1/2+\epsilon})
      \qquad(2\le y\le N).
 \end{split} \tag{3}
$$
All positive $\eta,\epsilon$ here can be fixed arbitrarily small.

**Twisted estimate.** For real $\tau$ and $X\ge2$ one has
$$
 \sum_{p\le X}(\log p)p^{-i\tau}
   -\int_1^X v^{-i\tau}\,dv
 \ll\sqrt X\log^3(2X(2+|\tau|)).
$$
Here is a contour justification. First use von Mangoldt weights including prime powers. In truncated Perron inversion use the half-integer $x=\lfloor X\rfloor+1/2$, the initial line $c=1+1/\log x$ and height $H=(10x+10|\tau|+10)^3$. The integrand is
$$
 -\frac{\zeta'}{\zeta}(s+i\tau)\frac{x^s}{s}.
$$
The truncation error is $O(x\log^2(2x)/H)$, by bounding the terms near $x$ by $\log(2x)\,x/(H|x-n|)$ and using absolute convergence away from $x$. Move to $\sigma=1/2+1/\log x$ for large $x$. The pole at $1-i\tau$ contributes $x^{1-i\tau}/(1-i\tau)$. By RH, the local partial fractions for the logarithmic derivative and the zero count per unit interval give $O(\log x\log(2H))$ on the new line and horizontal edges. On the bounded-height part of the new line the shifted pole is a fixed distance away for large $x$. The integral costs $O(\sqrt x\log^3(2H))$, with smaller horizontal contributions. Changing the main term to the indicated integral costs $O(1)$. Removing powers with exponent at least two costs $O(\sqrt X\log^2(2X))$. Bounded $X$ are immediate. Partial summation with $t^{-\sigma}/\log t$ now proves the first part of (3).

For the standard contour inputs see Titchmarsh, *The Theory of the Riemann Zeta-function*, [§3.12](https://sites.math.rutgers.edu/~zeilberg/EM18/TitchmarshZeta.pdf#page=37), [§§9.2 and 9.6(A)](https://sites.math.rutgers.edu/~zeilberg/EM18/TitchmarshZeta.pdf#page=113) and [§14.2 under RH](https://sites.math.rutgers.edu/~zeilberg/EM18/TitchmarshZeta.pdf#page=173).

**Averaging over one tick.** For a Mellin transform of a counting measure, use the Perron kernel averaged from $N$ to $N+1$,
$$
 Q_N(s)=\frac{(N+1)^{s+1}-N^{s+1}}{s(s+1)},\qquad
 |Q_N(s)|\ll \frac{N^\sigma}{1+|\tau|}
                 \min\left(1,\frac N{1+|\tau|}\right)
$$
on the strips used here. On $c=1+1/\log N$ the integral of $\zeta(s)D_y(s)Q_N(s)$ divided by $2\pi i$ gives the average of the left side of the second part of (3) with $N$ replaced by $x\in[N,N+1]$. This follows by expanding the absolutely convergent measures and applying the averaged step kernel. The prime count with floor is constant for $N\le x<N+1$. The continuous term moves by $O(\log(2N))$, since each integer multiplier $m\le(N+1)/y$ contributes at most $1/(m\log y)$ to its change.

Shift to $1/2+\eta$. The only pole is at 1, contributing $(N+1/2)D_y(1)$. Under RH, $|\zeta(\sigma+i\tau)|\ll_{\eta,\eta'} (2+|\tau|)^{\eta'}$ on this strip for $|\tau|\ge2$ and every $\eta'>0$. The first bound of (3) and the kernel bound make the integral $O_\epsilon(N^{1/2+\epsilon})$ by choosing $\eta,\eta'$ small enough. The horizontal integrals vanish. This proves (3), since $D_y(1)=O(1)$.

The averaging in this step is useful. Bounding the fractional part of $N/t$ by 1 before summing over primes could consume the entire correction we seek.

## 3. Replacing just one prime at a time

On $\operatorname{Re}s>1$ set
$$
 I_y(s)=\int_y^\infty t^{-s}\frac{dt}{\log t},
 \qquad F_y(s)=\zeta(s)e^{-I_y(s)} .
$$
The count associated with $F_y$ is
$$
 \sum_{h\ge0}\frac{(-1)^h}{h!}
 \int_{t_1,\ldots,t_h>y}
 \left\lfloor\frac{x}{t_1\cdots t_h}\right\rfloor
 \prod_{i=1}^h\frac{dt_i}{\log t_i}. \tag{4}
$$
There are only finitely many nonzero terms for each $x$. This is (1). Indeed set $t_i=y^{v_i}$ and take the factor $x/(t_1\cdots t_h)$ out of the floor, retaining the corresponding ratio inside. The signed sum of the measures $\prod dv_i/v_i$ on $\{v_i>1,\sum v_i\le v\}$ with the coefficients in (4) equals $\rho(v)$. To see this, write $C_h$ for the unsigned integral before division by $h!$, with $C_0(v)=1$ on $v\ge0$. Differentiation along $\sum v_i=v$, multiplying by $v=\sum v_i$ and using symmetry gives $vC_h'(v)=h C_{h-1}(v-1)$ for $v>1$, away from endpoints. The signed sum therefore has the Dickman equation and the initial value 1. Its distributional derivative includes a unit mass at 0. This proves the formula and also identifies it with de Bruijn's expression by integration by parts.

Write $L=\log y$ and
$$
 b_y(v)=1+\int_1^v \rho'(w)h_y(v-w)\,dw,\qquad
 h_y(a)=\lfloor y^a\rfloor/y^a \quad(a\ge0)
$$
with $b_y(v)=1$ for $v\le1$. Thus $B(x,y)=x b_y(\log x/L)-\{x\}$, where braces denote the fractional part. On bounded intervals of $v$,
$$
 b_y(v)=\rho(v)+O(1/L)\quad(v\ge0),\qquad
 |b_y'(v)|\ll 1\quad\text{a.e.} \tag{5}
$$
For the first bound use $1-h_y(a)\le e^{-La}$. For the second differentiate the convolution on the $\rho'$ side. On $v>1$ the derivative is $\rho'(1+)h_y(v-1)+\int_1^v\rho''(w)h_y(v-w)\,dw$. The second derivative on the open pieces is bounded on compact intervals, and $\rho'$ is continuous for $v>1$. In particular $b_y$ is uniformly Lipschitz there and across 1.

Now the actual smooth count has Dirichlet series
$$
 \zeta(s)\prod_{p>y}(1-p^{-s})
 = F_y(s)\exp\left(-D_y(s)-\sum_{p>y,\ h\ge2}\frac{p^{-hs}}{h}\right).
$$
On the same line $c=1+1/\log N$, $|I_y(s)|\ll 1$ and $|D_y(s)|\ll 1$ by absolute values, the prime number theorem and bounded $u$. The double sum is $O(1/y)$. By (3) the exponential differs from $1-D_y(s)$ by
$$
 O\left(y^{-1}\log^6(2y(2+|\tau|))\right).
$$
This estimate holds for all heights, including where the simpler constant bound is better. Integrating with $Q_N$, using $|\zeta(c+i\tau)|\le\zeta(c)\ll\log N$, costs $O(N(\log N)^8/y)$ in the count.

The three averaged counts can be evaluated at $N$ itself. The smooth count is constant on $[N,N+1)$. By (5) the continuous part $x(b_y(\log x/L)-1)$ has bounded derivative almost everywhere and is locally Lipschitz. Its change in the linear term is bounded by a constant times $\int_{(y,N+1]}|d\nu(t)|/t\ll\log N$. The floor component was treated in (3). We obtain
$$
 \Psi(N,y)-B(N,y)=
 -\int_{(y,\infty)} B(N/t,y)d\nu(t)
 +O(N(\log N)^8/y+\log N). \tag{6}
$$
At this precision all terms with two prime discrepancies have disappeared. This is an analytic estimate of a signed difference, with no independence assumption on the primes.

## 4. The endpoint and the waves

Replace the floor component of $B(N/t,y)$ by $N/t$ in (6), now integrating to infinity. The extra error is $O_\epsilon(N^{1/2+\epsilon})$ by (3). Both this and the previous errors are $o(N/(\sqrt y L^2))$ for a sufficiently small fixed $\epsilon$, since $u$ is bounded away from 1. Define
$$
 v(t)=\frac{\log(N/t)}{L},\qquad b_0=b_y(v(y)),\qquad
 k(t)=\frac1{t^2}\left(\frac1{\log t}+\frac1{\log^2 t}\right).
$$
Integration by parts of $-N\int_{(y,\infty)} b_y(v(t))\,dE(t)/(t\log t)$ gives
$$
 \frac{N b_0 E(y)}{yL}
 -N\int_y^\infty E(t) k(t)
 \left[b_y(v(t))+\frac{b_y'(v(t))}{L(1+1/\log t)}\right]dt . \tag{7}
$$
The endpoint uses the right-hand value $E(y)$. The integral is ordinary and the derivative can be defined arbitrarily on the null set of jumps.

By [Nicolas, equations (1.15)–(1.19), Lemmas 2.2, 2.4 and 2.5](https://arxiv.org/pdf/1202.0729#page=4),
$$
 K(X):=\int_X^\infty E(t) k(t)dt
 =-\frac{2+W(X)}{\sqrt X\log X}
   +O\left(\frac1{\sqrt X\log^2 X}\right). \tag{8}
$$
In detail, the integral with $\psi(t)-t$ has leading term $-W(X)/(\sqrt X\log X)$. Passing to $\theta(t)-t$ removes the prime squares, contributing $-2/(\sqrt X\log X)$ by integrating $\sqrt t$ against $k(t)$. The error from estimating $\theta(\sqrt t)$ by $\sqrt t$ and the remaining higher powers is smaller, by RH and the elementary sum over exponents. The series for $W$ converges absolutely and
$$
 |W(X)|\le\sum_\lambda\frac{1}{\lambda(1-\lambda)}
 =2+\gamma_E-\log(4\pi)=0.0461914\ldots .
$$
Here $\gamma_E$ is Euler's constant.

It remains to justify replacing the bracket in (7) by $b_0$ without losing the scale in (8). On $[2^j y,2^{j+1}y]$ the first difference $b_y(v(t))-b_0$ has supremum $O((j+1)/L)$ and variation $O(1/L)$ by (5). The second term has supremum and variation $O(1/L)$. For the variation, extend $h_y$ by zero to negative arguments. On **any** interval of length $(\log 2)/L$ its total variation is bounded uniformly. The smooth pieces contribute at most $\log 2$, and the jumps contribute a sum of $1/n$ over a factor-of-two interval plus the possible jump at 0. The derivative representation in (5), extended using this $h_y$, is a sum of a translate and a convolution against a bounded, integrable kernel on the relevant compact interval. It inherits that local variation bound. Multiplication by the displayed slow factor preserves the estimate.

Use $-K'(t)=E(t)k(t)$ almost everywhere and integrate by parts on each of those intervals. The total error in the integral in (7) before multiplication by $N$ is
$$
 \ll \frac1{\sqrt y L^2}\sum_{j\ge0}(j+1)2^{-j/2}.
$$
Now (8) gives (2) with $Nb_0/y$ instead of $B(N/y,y)$. These differ by at most 1. By (5) they are $\asymp N/y$ in the stated range. Since $N/y$ grows at least as a fixed positive power of $y$, the RH bound on $E$ absorbs that last change in the asserted error.

## 5. Differentiation for the inverse problem

For fixed $x$, differentiating the lower limit in (4) gives
$$
 \partial_y B(x,y)=B(x/y,y)/\log y \quad\text{almost everywhere}. \tag{9}
$$
The function is locally absolutely continuous in $y>1$. For $x=N$ the right side is positive in the compact range for large $N$, by (5).

Here is a quantitative detail used when inverting. Let $|z-y|\le y/2$. The ratio of the derivatives in (9) at $z$ and $y$, using the displayed representatives, is
$$
 1+O\left(\frac{|z-y|}{y}+\frac yN\right).
$$
Indeed $B(N/y,y)=(N/y)b_y(u-1)+O(1)$. For $v>1$ write
$$
 b_y(v)-1=\frac1L\int_0^{(v-1)L}
    \rho'(v-s/L)\frac{\lfloor e^s\rfloor}{e^s}\,ds.
$$
Truncate the upper endpoint at zero from below. When $\log y$ changes by $\Delta$, the endpoint for $v=\log N/\log y-1$ changes by $O(|\Delta|)$. On the common interval the argument changes by $O(|\Delta|/L)$. The right-hand version of $\rho'$ is Lipschitz on compact intervals starting at 1. This proves the asserted ratio, including at the transition $N=y^2$. No differentiation of an arithmetic jump has been used.
