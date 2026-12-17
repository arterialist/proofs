# Concentration for even readings of a correlated Gaussian vector

**17 December 2026 · Lemma for review.** The application is a [one-bit observation](one-bit-per-bend.md) of a random projection of the zeta rotations. The proof needs neither arithmetic nor independent samples. The point is to keep the covariance's squared entries in the bound even for discontinuous functions, such as a product of signs. We do not claim priority.

## 1. A bounded-block estimate

Let $X=(X_1,\ldots,X_N)$ be a centered Gaussian vector in blocks of size at most $d$ with covariance matrix $\Gamma$. The full matrix can be singular. Suppose the covariance of each block is at least $cI$ for some $c>0$. Define
$$
 K=\max\left(1,\max_i\sum_j|\Gamma_{ij}|^2\right),\qquad
 R=\|\Gamma\|_{\rm op}
$$
where the indices in $K$ refer to scalar coordinates. Let $g_i$ be any measurable functions bounded in absolute value by one and **even under simultaneous negation of their own block**, so $g_i(-x)=g_i(x)$. Define $S=\sum_i g_i(X_i)$. For every real $p\ge2$,
$$
 \boxed{\quad
 \|S-\mathbb E S\|_{L^p}\le C_{c,d}\left(\sqrt{p N K}+pR\right).
 \quad} \tag{1}
$$
Thus the chance of exceeding $e$ times the displayed bound is at most $e^{-p}$ by Markov's inequality. The functions can be different in every block. A variable may be used in several blocks as long as the resulting covariance satisfies the hypotheses. In particular blocks can include different pairs from a single time series.

The term $\sqrt{p N K}$ can improve on using a single Gaussian Hölder bound with parameter proportional to $R$ when $K$ stays bounded and $R$ grows with $N$. Evenness is essential for this improvement in general. A common Gaussian component of variance $N^{-1/2}$ added to independent unit Gaussians keeps $K$ bounded while the sum of their individual signs has variance of order $N^{3/2}$ by the arcsine identity.

### Step 1. Separate eigenvalues temporarily

Set $a=2dK/c$. Split $\Gamma=\Gamma_0+\Gamma_1$ spectrally, keeping eigenvalues $\le a$ in the first matrix and those $>a$ in the second. Write $X=V+W$ in law with independent Gaussian components of these covariances. Since
$$
 0\preceq\Gamma_1\preceq\Gamma^2/a ,
$$
the trace of every diagonal block of $\Gamma_1$ is at most $dK/a=c/2$. Every diagonal block $D_i$ of $\Gamma_0$ is therefore at least $(c/2)I$. This gives
$$
 \Gamma_0\preceq q\,\operatorname{diag}(D_i),\qquad q=2a/c\ge1.
$$
For the last inequality use $K\ge c^2$. We can apply [Chen, Dafnis and Paouris, Theorem 1(i)](https://arxiv.org/pdf/1306.2410#page=2), a Gaussian Hölder inequality,
$$
 \mathbb E\prod_i b_i(V_i)\le\prod_i(\mathbb E b_i(V_i)^q)^{1/q}
$$
for nonnegative bounded functions. Singularity causes no problem. One can add independent Gaussian noise of variance $\eta$ to every coordinate on both sides, pass to the limit for bounded continuous functions, then approximate in the nondegenerate block marginals for bounded measurable ones.

For clarity, the equal-$q$ inequality also follows directly by Gaussian smoothing. First take smooth bounded functions with bounded derivatives, bounded below by a positive constant. Put
$u_i(t,x)=(\mathbb E b_i(x+\sqrt{1-t}\,V_i)^q)^{1/q}$. Differentiate $\mathbb E\prod_i u_i(t,\sqrt t\,V_i)$ using the Gaussian heat equation. The derivative is half the expectation of the product times
$v^T(\Gamma_0-q\operatorname{diag}(D_i))v$, with $v_i=\nabla\log u_i$ evaluated at the indicated points. Indeed the diagonal second derivatives of $u_i$ cancel, leaving $-(q-1)v_i^TD_iv_i$ and the cross-block terms. The derivative is nonpositive. The two endpoints give the stated inequality. Bounded approximation gives the required form.

Condition on $W$ and apply the inequality to exponentials of the centered block readings. A centered variable with range of length at most two has exponential moment at parameter $u$ at most $e^{u^2/2}$. This follows from the bound of one on the variance under each exponential tilt, by integrating the second derivative of the log moment function. Hence
$$
 \mathbb E[e^{u(S-\mathbb E[S\mid W])}\mid W]\le e^{q N u^2/2}.
$$
Integrating its two-sided Gaussian tail gives
$$
 \|S-\mathbb E[S\mid W]\|_{L^p}\ll_{c,d}\sqrt{p N K}. \tag{2}
$$

### Step 2. The conditional mean is smooth

Put $b_i(x)=\mathbb E g_i(x+V_i)$. These are even, smooth functions even for discontinuous $g_i$. Their Hessians have operator norm at most $4/c$. In a unit direction $v$, twice differentiating the Gaussian density inserts
$$
 (v^T D_i^{-1}V_i)^2-v^TD_i^{-1}v .
$$
Its absolute expectation is at most $2v^TD_i^{-1}v\le4/c$.

Let $Z$ be a standard Gaussian vector and $B=\Gamma_1^{1/2}$. Then $\mathbb E[S\mid W]$ has the law of $G(Z)=\sum_i b_i((BZ)_i)$. Its Hessian is $B A B$ with $A$ block diagonal and $\|A\|_{\rm op}\le 4/c$. Consequently
$$
 \|\nabla^2G\|_{\rm op}\ll_c R,\qquad
 \|\nabla^2G\|_{\rm F}^2\ll_c\operatorname{tr}(\Gamma_1^2)
                   \le C_c d N K .
$$
Here $\|\cdot\|_{\rm F}$ is the Frobenius norm, the square root of the sum of squares of the entries. In an eigenbasis of $\Gamma_1$ the squared norm is $\sum_{i,j}\lambda_i\lambda_j |A_{ij}|^2$. Use $2\lambda_i\lambda_j\le\lambda_i^2+\lambda_j^2$ and the row and column norm bounds to get the second estimate.

### Step 3. Apply Gaussian integration twice

For a smooth scalar function $G$ of a standard Gaussian vector,
$$
 \|G-\mathbb E G\|_{L^p}\le C\sqrt p\,\|\ |\nabla G|\ \|_{L^p}.
$$
One short proof uses an independent copy $Z'$. Subtract $G(Z')$ by Jensen's inequality and integrate the derivative of $G(Z\cos t+Z'\sin t)$ over $0\le t\le\pi/2$. At each point the velocity is an independent standard Gaussian, whose scalar product with a fixed vector has $L^p$ norm at most $C\sqrt p$ times its length. Minkowski's inequality gives the bound.

Use this first with $p=2$ on the individual partial derivatives, whose means vanish by evenness. Summing gives $\mathbb E|\nabla G|^2\ll_{c,d} NK$. Use it again on $|\nabla G|$ with exponent $p$, by regularizing the norm at zero. The gradient of this norm is bounded by the Hessian operator norm. Thus
$$
 \|\ |\nabla G|\ \|_{L^p}\ll_{c,d}\sqrt{NK}+\sqrt p R .
$$
Applying the scalar inequality to $G$ proves (1) for the conditional mean. Add (2) to finish.

## 2. A shift bound that avoids long-range estimates

Suppose $r(t)$ is the covariance of a real stationary process on the real line. For every $h>0$, $u\in\mathbb R$ and integer $N\ge1$,
$$
 \boxed{\quad \sum_{j=0}^{N-1}|r(u+jh)|^2
   \le 2\sum_{|j|<N}(1-|j|/N)|r(jh)|^2 .\quad} \tag{3}
$$
The same holds for a complex covariance. The function $|r(t)|^2$ is positive definite by the tensor product of a Gram representation and its conjugate. The triangular average
$$
 T(v)=\sum_{|j|<N}(1-|j|/N)|r(v+jh)|^2
$$
is also positive definite. It is the covariance of sums of $N$ consecutive shifts of that tensor representation divided by $\sqrt N$. Thus $T(v)\le T(0)$. Taking $v=u+\lfloor N/2\rfloor h$ puts every term in the desired interval at weight at least one half. All terms are nonnegative, proving (3).

In particular estimates of the row sums of squared covariances on a single segment suffice for (1) on pairs of such segments at **arbitrary separation**. The operator norm of the joint covariance of two segments is at most twice the norm on one segment, since the variance of a sum of two linear forms is at most twice the sum of their variances. These two facts let a short local estimate control many distant lags of the same random trace.
