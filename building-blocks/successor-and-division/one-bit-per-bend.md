# One bit per bend

**17 December 2026 · Proposed recovery theorem for review.** Start with [one random view of the zeta rotations](the-primes-in-one-random-projection.md). At each tick, compare the latest change of the trace with the previous change. Keep one bit telling which change was greater. Discard the trace, the sizes of the changes and the random viewing direction. How much can one recover?

## 1. The observation and the answer

Use the model of the [scalar theorem](the-primes-in-one-random-projection.md). Let $h$ be the grid spacing, $L=\log(1/h)$ and $J=\lfloor L/h\rfloor$. Supply just
$$
 s_i=\operatorname{sign}(Z((i+2)h)-2Z((i+1)h)+Z(ih)) .
$$
Use $+1$ at a tie, a null event in the model. One **bit per second difference** is enough. A device must resolve enough of each analog input to compare these changes. Taking one bit per raw value would be a different experiment.

For each integer $n\ge2$ take $k$ nearest to $\log(n)/h$, and $u=k-\log(n)/h$. Define
$$
\begin{aligned}
 r_k&=\frac1J\sum_{i=0}^{J-1}s_i s_{i+k},\\
 K(u)&=2/3-u^2+|u|^3/2\qquad(|u|\le1/2),\\
 c(h)&=\tfrac23 L+\tfrac{11}9-\tfrac23\big(\log(2\pi)+2\log2+\gamma_{\rm E}\big),\\
 R_n^{\rm bit}&=-\frac{\sqrt n}{\log n}
              \frac{c(h)}{K(u)}\sin\left(\frac\pi2 r_k\right).
\end{aligned} \tag{1}
$$
Here $\gamma_{\rm E}$ is Euler's constant. The first line can be computed by shifting a bit string, counting disagreements and subtracting twice their fraction from one.

**Theorem.** Given $b>0$ there is a fixed $A=A(b)$ such that at $h=1/(AM)$, for all sufficiently large $M$, with probability at least $1-O_b(M^{-b})$ over the one viewing direction,
$$
 \max_{2\le n\le M}\left|R_n^{\rm bit}-\frac{\Lambda(n)}{\log n}\right|<1/4 .\tag{2}
$$
Thus the threshold $3/4$ recovers every prime label from $O_b(M\log M)$ bits of this type. One can also mark higher powers of each earlier declared prime and apply threshold $1/2$ at all unmarked numbers. This works on the event (2) by induction.

The [standalone reader](../../certificates/prime-birth/read_bends.py) and [16 KiB example](../../certificates/prime-birth/one_bit_trace.bin) give a finite illustration. The [separate experimental report](the-one-bit-projection-experiment.md) includes errors. The asymptotic statement does not guarantee success for those parameters.

## 2. Calibrating a sign without knowing the amplitude

Use $Y_h,C_h,V_h$ of the scalar theorem. For any two centered Gaussian variables of correlation $\rho$, their expected product of signs is $(2/\pi)\arcsin\rho$. Represent them as projections onto two unit directions making angle $\arccos\rho$ in a plane with a rotationally symmetric Gaussian. The angular fraction giving opposite signs is $\arccos(\rho)/\pi$. This gives the formula, also used in [one-bit covariance estimation](https://arxiv.org/abs/2104.01280). In particular
$$
 \sin\left(\frac\pi2\mathbb E r_k\right)=C_h(kh)/V_h .
$$
No independence across starting times enters this identity.

For the theorem any $c(h)=\tfrac23 L+O(1)$ would suffice. The constant in (1) improves the finite approximation. In the notation of (1) of the scalar theorem, for $0<t<\log2$ differentiate the background to obtain
$$
 F'(t)=2(e^{t/2}-e^{-t/2})+\tfrac12(\psi_0(1/4)-\log\pi)
             +\tfrac12\sum_{j\ge0}\frac{e^{-2t(j+1/4)}}{j+1/4},
$$
where $\psi_0$ is the digamma function. For fixed $a>0$,
$$
 \sum_{j\ge0} e^{-y(j+a)}/(j+a)
       =-\log y-\gamma_{\rm E}-\psi_0(a)+O_a(y).
$$
Indeed subtract the series for $a=1$, use the convergent digamma difference at zero, and note that the derivative of the difference is $(e^{-y}-e^{-ay})/(1-e^{-y})$, bounded near zero. The difference at zero follows by integrating this derivative from infinity, or by the standard digamma integral. Hence
$$
 F(t)=\frac t2(\log(1/t)+1-\log(2\pi)-\gamma_{\rm E})+O(t^2).
$$
Insert this into the covariance formula (3) of the scalar theorem. The remaining integral is
$$
 \int_0^1(1-v)\big((1+v)\log(1+v)+(1-v)\log(1-v)-2v\log v\big)\,dv
   =-\frac59+\frac43\log2 .
$$
As a result $V_h/h=c(h)+O(h)$.

## 3. One dependent record suffices

For each selected lag put the standardized $Y_h$ samples into $J$ two-component blocks. Block $i$ consists of the readings at $ih$ and $(i+k)h$, each divided by $\sqrt{V_h}$. Its covariance has ones on the diagonal. The off-diagonal entry is $O(1/L)$ uniformly over the selected lags. In fact the support separation in [the scalar theorem](the-primes-in-one-random-projection.md#6-how-many-samples-to-read-all-primes-through-a-limit) gives $|C_h(kh)|/h\ll 1+h\sqrt M$ since $\Lambda(n)/\sqrt n$ is bounded. Each block thus has covariance at least $I/2$ for sufficiently small $h$.

Let $\Gamma$ denote the covariance of all the standardized blocks, allowing coordinates to occur repeatedly. By (6) of the scalar theorem and the [shift bound](concentration-for-even-gaussian-readings.md#2-a-shift-bound-that-avoids-long-range-estimates),
$$
 \max_i\sum_j|\Gamma_{ij}|^2\ll1,\qquad
 \|\Gamma\|_{\rm op}\ll 1/(\sqrt h L).
$$
Here $i,j$ are individual coordinates. For the cross-rows in the first bound the shift argument is useful because the two segments together may extend well beyond $L$. For the second, use that the variance of a sum of two forms is bounded by twice the sum of their variances.

The product of two signs is bounded by one and even under simultaneous sign reversal. The [concentration estimate for even blocks](concentration-for-even-gaussian-readings.md) therefore gives for $p\ge2$
$$
 \|r_k-\mathbb E r_k\|_{L^p}
       \ll \sqrt{p/J}+\frac{p}{J\sqrt h L}.
$$
At $p=(b+4)L$ this is $O_b(\sqrt h)$. Markov's inequality at $e$ times this bound and a union bound over the lags give, with the prescribed probability,
$$
 \max_{2\le n\le M}
 \left|c(h)\sin\left(\tfrac\pi2 r_k\right)-C_h(kh)/h\right|
     \ll_b \sqrt h L .
$$
We used the Lipschitz bound for sine and $V_h/h=c(h)+O(h)$. This is exactly the estimation error needed in the last step of the scalar theorem, proving (2).

## 4. How robust is one bit?

Any change of sign of the entire recording leaves the answer unchanged. So does a nonzero constant change of gain, or the addition of an affine function of time before taking the second differences.

If at most $e$ individual bits are changed arbitrarily, each affects at most two products per lag. Thus $r_k$ changes by at most $4e/J$. From (1) the uniform change in the scores through $M$ is at most
$$
 \max_{2\le n\le M}\frac{\sqrt n}{\log n}
 \frac{2\pi |c(h)|}{23/48}\frac eJ=O_A(\sqrt M\,e/J).
$$
Taking $e=o(J/\sqrt M)$ preserves the guarantee with slack by first choosing $A$ a little larger. Independent random flips have a different effect. If their known probability is $q<1/2$, the correlation mean is multiplied by $(1-2q)^2$. Divide the observed sign correlation by this factor before applying the sine. Conditional on the original signs, changing one flip variable changes $r_k$ by at most $4/J$, with at most $2J$ relevant variables. The bounded-differences inequality therefore gives deviations $O_b(\sqrt{L/J})$ simultaneously at the stated probability. For each fixed $q<1/2$ the same asymptotic conclusion holds after this correction with a larger constant. The finite stress experiment deliberately leaves the decoder **uncorrected**.

These are information bounds for the specified statistical model. A real comparator may have its own drift, thresholds and correlated errors. They require separate testing.
