# How many bits to test zero statistics?

**17 December 2026 · Sampling bound for review.** This is a consequence of [the one-recording argument](reflecting-a-one-bit-recording.md) using the same Gaussian projection, RH and deterministic covariance estimates. No claim of optimality. It addresses how much information an observer can retain from a trace at specified times. It does not bound the work needed to generate the trace, the timing accuracy of a device, or the work of the reader.

## 1. Statement

Let $T=c\log(1/h)$ with $c>0$ fixed and put $N=T/h$. Take an even integer $Q\to\infty$ as slowly as desired, and a grid of step $\delta=h/Q$ as in the [reflection experiment](reflecting-a-one-bit-recording.md#1-the-observable). There is a randomized schedule using
$$
 \boxed{\qquad O(N^{3/4}\sqrt Q)\ \text{one-bit bend readings}\qquad}   \tag{1}
$$
on the same single trajectory whose output differs from the full-grid statistic $D_h(c)$ by $o_{\mathbb P}(1)$. For example, one may take $Q$ of order $\log\log N$. More generally the multiplier of $N^{3/4}$ can diverge arbitrarily slowly. The error probability here includes both the random direction and the independent schedule. All observation times can be chosen before looking at the signal.

Thus the [equivalence with pair correlation](reflecting-a-one-bit-recording.md) still holds for a record of this size. The result concerns one aggregate at each chosen $c$, a different problem from [recovering the whole prime list](one-bit-per-bend.md). A bit means a sign of a second difference. If the reader does not know the schedule, the locations themselves also need to be transmitted.

## 2. Four lists of times

Write $m=|I|_{\rm count}$ for the number of grid points in $[-T/2,T/2]$, so $m\sim NQ$. A reflected score is
$$
 U_x=d\sum_{t\in I} S(x+t)S(x-t),\qquad d=\frac{\delta}{\sqrt{Th}}
           =\frac1{Q\sqrt N}.
$$
Choose four independent Bernoulli masks on the full grid of possible observation sites $[-T,T+h/2]$, each with retention probability
$$
 p=N^{-1/4} Q^{-1/2}.
$$
Read a sign only if its site occurs on at least one list. At a repeated site the same sign is used every time. The two masks for each of two estimates are independent of each other and of the trajectory. For each pair of masks $(M_+,M_-)$ form
$$
 \widehat U_x=d\sum_{t\in I} S(x+t)S(x-t)
             \frac{M_+(x+t)}{p}\frac{M_-(x-t)}{p},\qquad
 \widehat V_x=10\widehat U_x+3\widehat U_{x+h/2}.
$$
Unobserved products contribute zero. Write superscripts $1,2$ for the two estimates. Return
$$
 \widehat D_h(c)=\frac{\pi^2\kappa^2}{8}
  \left(\overline{\widehat V_x^1\widehat V_x^2}
   -\overline{\widehat V_x^1}\ \overline{\widehat V_x^2}\right).
$$
Conditionally on the signs, each score is unbiased, and the two estimates are independent. This cross product removes the upward bias from squaring a noisy estimate.

The total length of the four lists has mean $O(N^{3/4}\sqrt Q)$ and variance at most its mean. For a strict budget, return zero without sampling if the schedule exceeds twice the mean. The probability of this event tends to zero by Chebyshev's inequality. In what follows omit this cap.

## 3. Dependence from reused samples

Fix the signs temporarily. Let $C$ be the conditional covariance of the vector $\widehat V$ indexed by the $m$ centers. We show
$$
 \mathbb E\frac{\|C\|_{\rm F}^2}{m^2}
   \ll_c \frac{1}{p^2 Q^2 N}+\frac{1}{p^4 Q^2 m}=o(1),               \tag{2}
$$
where the expectation here is over the trajectory. The Frobenius norm squared is the sum of squared entries. This estimate includes all cross terms due to sharing the masks. Treat the two weights by expanding and using the squared sum inequality. We need only compare two unweighted scores centered at $a=x+\epsilon$ and $b=y+\epsilon'$ with $\epsilon,\epsilon'\in\{0,h/2\}$.

Expand each mask divided by $p$ as one plus an independent centered noise of variance $\lambda=(1-p)/p$. The conditional covariance has a term for a shared plus site, one for a shared minus site and one for sharing both. Sharing both in the same orientation requires $a=b$. Its contribution is $d^2 m\lambda^2{\bf1}_{a=b}$. There are at most $m$ such entries at fixed shifts. Their mean square is $O(1/(p^4 Q^2 m))$.

For the shared plus site, write $i=a+t=b+s$. The contribution is exactly
$$
 d^2\lambda\sum_{i\in(a+I)\cap(b+I)}S(2a-i)S(2b-i).                 \tag{3}
$$
The other orientation is identical after reflecting the interval. Put $u=2(a-b)$. The expected square of the sum in (3) **divided by $m$ before squaring** is
$$
 O_c\left(\rho(u)^2+1/N\right),                                    \tag{4}
$$
where $\rho$ is the normalized bend correlation. Indeed its mean is bounded by $|\rho(u)|$ by the arcsine formula. If $|\rho(u)|>1/2$ the trivial bound one suffices. Otherwise use [the even-block covariance inequality](reflecting-a-one-bit-recording.md#3-gaussian-tools-and-notation) for the products of signs. The variance is bounded by a constant times the sum of squared correlations of the component samples divided by $m^2$. Each row sums to $O_c(h/\delta)$ by [the grid bound](zero-spacings-and-the-power-of-bends.md#3-what-the-arithmetic-gives-directly), giving $O_c(1/N)$.

Averaging $\rho(2(a-b))^2$ over $x,y\in I$ also gives $O_c(1/N)$ by the same bound on the grid of step $2\delta$. Since $d^2m=O(1/Q)$, this proves the first term of (2). The two terms on its right are respectively $O(1/(Q\sqrt N))$ and $O(1/Q)$. The second term is the reason for the slowly growing factor in (1).

## 4. Completing the estimate

Let $P$ be the orthogonal projection subtracting the sample mean on $\mathbb R^m$ and $E^j=\widehat V^j-V$. Apart from the constant multiplier, the difference between the sparse and full answers is
$$
 m^{-1}\left(V^T P E^1+V^T P E^2+(E^1)^T P E^2\right).
$$
The conditional second moment of the last term after normalization is at most $\|C\|_{\rm F}^2/m^2$ by independence and the trace inequality. For each linear term it is at most
$$
 \frac{\|C\|_{\rm F}}{m}\,\frac{\|PV\|^2}{m}.
$$
The first factor tends to zero in probability by (2). The second factor is bounded in probability by the uniform variance estimate in [Section 3 of the reflection proof](reflecting-a-one-bit-recording.md#3-gaussian-tools-and-notation). Thus the conditional second moments tend to zero in probability. Applying conditional Chebyshev with the bound truncated at one and taking expectations proves (1)'s error assertion.

In particular a vanishing fraction of the grid suffices in this specific limiting problem. The four lists are an observation design. No additional zeta frequencies, random directions or independent copies of the input signal are used.
