# A size law for merged waves

**17 December 2026 · Proposed strengthening, for independent scrutiny.** This proof uses two earlier drafts, [the contact estimates](how-often-a-wave-can-touch-the-ruler.md) and [conditional covariance on a logarithmic time axis](how-fast-persistence-settles.md). It concerns the continuum model. A scaling limit of arithmetic can inherit it in a specified order of limits. No statement about arbitrary physical turbulence or a claim of priority is intended.

## 1. A prediction about ratios

Take a one-dimensional medium initially filled at uniform density with velocity given by fractional Brownian motion. Use the inviscid Burgers model at time 1. Count shocks by the length of the interval of starting positions that has merged. Count per unit length **in the starting coordinates**. We call that length of merged material the size of the shock.

Suppose we can see all shocks larger than some small cutoff. What happens to the expected count as the cutoff is divided by 16? The proposed answer in the limit is $16^H$, where $H$ is the exponent of the initial velocity fluctuations. It is 2 at $H=1/4$ and 4 at $H=1/2$. This comparison of two resolutions removes the unknown normalization.

Here is the precise statement. Put $D=1-H$, $\kappa=1+H$, $0<H<1$. In the [whole-line model](how-often-a-wave-can-touch-the-ruler.md#2-statements) let $S$ be all the contact locations of $I(x)-x^2/2$ over all linear tilts, where $I(x)=\int_0^x B(v)\,dv$ and $B$ is standard two-sided fractional Brownian motion. Let
$$
 P(r)=\Pr\{S\cap[-r,r]\ne\varnothing\}.
$$
Write $\rho((r,\infty))$ for the expected number of gaps of $S$ of length greater than $r$ whose left endpoint is in $[0,1)$. Then for some positive $C,\eta$ depending on $H$ we propose
$$
 \begin{aligned}
 P(r)&=C r^D(1+O(r^\eta)),\\
 \rho((r,\infty))&=C D\,2^{-D}r^{-H}(1+O(r^{\eta/2})).
 \end{aligned} \tag{1}
$$
This is a claim about an integral tail. It does not assume the existence of a density for $\rho$. For comparison see [Molchan on the dimension](https://arxiv.org/abs/1611.02521) and [Valageas on the Brownian case](https://arxiv.org/abs/0810.4332). The distinction between the two sampling coordinates matters in comparing constants.

## 2. Why a flat middle interval appears

We already have $P(r)\asymp r^D$ and stationarity of $S$. Fix a large $L$ and any $0\le h\le1$. In all comparisons below take $\ell=L$ or $\ell=L+h$. By scaling $x=e^{-\ell}v$ and allowing arbitrary tilts, $P(e^{-\ell})$ is the probability of a winner in $[-1,1]$ on the full line for some score
$$
 I(v)-\tfrac12 e^{-D\ell}v^2-tv,\qquad t\in\mathbb R. \tag{2}
$$
Call this event $A(\ell)$, and write $F_\ell(v)=I(v)-e^{-D\ell}v^2/2$. Define the stationary pair and the rescaled quadratic term by
$$
 Y_\pm(s)=e^{-\kappa s} I(\pm e^s),\qquad
 W_\ell(s)=\tfrac12 e^{D(s-\ell)} .
$$
When comparing a core point $|v|\le1$ with $u=\pm e^s$, divide the score by $|u|^\kappa$. The quadratic term becomes $W_\ell(s)$, small far from the right end. The linear term becomes $\pm t e^{-Hs}$, small far from the left end. Over a long middle interval the natural constraint on $Y$ is therefore very close to zero.

We will make this approximation with a **relative** error. An absolute error tending to zero would be insufficient, since $A(\ell)$ itself is exponentially unlikely in $\ell$.

Use a fixed $b$ with $0<b<\min(H,D)/4$, then a sufficiently small constant $0<a<1/4$ to be chosen in §5. Set
$$
 m=aL,\quad \epsilon=e^{-bm},\quad K=e^{bm},\quad z=\epsilon^{1/8}.
$$
Keep these same parameters for both values of $\ell$. Let $U_\epsilon(x)$ be 1 at $x\le0$, zero at $x\ge\epsilon$, with linear interpolation between. Define
$$
 \begin{aligned}
 f_m(Y)&=U_\epsilon\left(
 \min_{\substack{|v|\le1\\ |t|\le K}}
 \max_{1\le |u|\le e^m}
 \frac{I(u)-tu-I(v)+tv}{|u|^\kappa}\right),\\
 M_\ell&=\{Y(s)\le0\text{ for }m\le s\le\ell-m\},\\
 g_{m,\ell}(Y)&=U_\epsilon\left(
 \max_{\substack{\pm\\\ell-m\le s\le\ell+m}}
             (Y_\pm(s)-W_\ell(s))\right).
 \end{aligned} \tag{3}
$$
The left function uses only $s\le m$ and the right function only $s\ge\ell-m$. The first is unchanged between the two choices of $\ell$ and the last is simply translated. In the sup norm of the $Y$ coordinates the two functions have Lipschitz constants at most $2/\epsilon$ and $1/\epsilon$. Indeed $I(u)=|u|^\kappa Y_\pm(\log|u|)$ for $u\ne0$ and $I(0)=0$. Each finite-grid version has the same bound. Including arbitrarily small $|v|$ is justified by finite grids in $v$ including zero, then continuity of $I$. We do not need $Y$ to be bounded on the whole negative half-line.

## 3. Approximating the event from below

We claim, uniformly over the two lengths,
$$
 Z_\ell:=\mathbb E[f_m{\bf1}_{M_\ell}g_{m,\ell}]
 =P(e^{-\ell})(1+O(e^{-c m})) \tag{4}
$$
for a positive $c$, which may decrease in different bounds.

We use two consequences of [the spectral estimate](how-fast-persistence-settles.md#7-checking-the-spectra). A deterministic smooth shift $\phi$ of both components of $Y$ has Gaussian shift norm bounded by a constant times
$$
 \left(\sum_{j=0}^3\int_{\mathbb R}|\phi^{(j)}(s)|^2\,ds\right)^{1/2},
$$
since the reciprocal spectral eigenvalues grow as $(1+|\omega|)^{3+2H}$, with $3+2H<5$. This follows by division by the spectral square root and Plancherel as in the proof of (4) of the persistence note. If this norm is $O(e^{-c m})$, translating an event of probability at least $e^{-C_0 L}$ changes its probability by a relative $O(e^{-c' m})$. Indeed use the Gaussian Hölder bound preceding (5) there with exponent $e^{c m/2}$. For the reverse inequality apply the same bound with the opposite shift and rearrange. Polynomial factors in $L$ can be absorbed by decreasing $c'$ since $a$ is fixed.

On $A(\ell)$ assume also $\sup_{|v|\le1}(|B(v)|+|I(v)|)\le K/2$. The excluded probability is at most $C e^{-c K^2}$ by Gaussian tails. At a winning point $v$ inside the core the derivative in (2) gives $|t|\le K$ for large $L$. For $s\ge m$ the winning inequality implies
$$
 Y_\pm(s)\le W_\ell(s)+C K e^{-Hs}.
 \tag{5}
$$
The error is $o(\epsilon)$ uniformly. On $[m,\ell-m]$ also $W_\ell\le e^{-Dm}/2=o(\epsilon)$.

Apply to both components the sum of two shifts.

* Subtract $W_\ell(s)$ up to $s=m$, multiplying it by a smooth nonnegative cutoff equal to 1 up to $m$ and zero after $m+1$.
* Subtract $4\epsilon$ throughout $[m,\ell+m]$, with a smooth nonnegative plateau tapering to zero within one unit at each end and unchanged height on the indicated interval.

The first has norm $O(e^{-D(\ell-m)})$ by exponential decay to the left. The second has norm $O(\epsilon\sqrt L)$. On the core the translated integrated process agrees exactly with $F_\ell$ and on the comparison points of the left test it is at most $F_\ell$. Thus $f_m=1$. Equation (5) gives $M_\ell$ and $g_{m,\ell}=1$ as well. This maps the restricted $A(\ell)$ inside the event that the whole product equals 1. The translation estimate, $P(e^{-\ell})\asymp e^{-D\ell}$ and the negligible exception prove the lower bound in (4).

## 4. The reverse comparison

Suppose the product in (4) is positive. Restrict also to $\sup_{|v|\le1}|I(v)|\le K$ and to $Y_\pm(s)\le W_\ell(s)/2$ for $s\ge\ell+m$. The two exclusions together cost at most $C\exp(-c e^{c'm})$ in probability. For the remote part use a Gaussian tail for the supremum on each unit block and sum over the exponentially increasing thresholds.

Now subtract from both components $4\epsilon$ on $[\log(1+z),\ell+m]$, with a smooth nonnegative cutoff equal to zero on $s\le0$ and beyond $\ell+m+1$. For the short rising transition use a fixed smooth cutoff rescaled to the width $\log(1+z)$. The norm is $O(\epsilon\sqrt L\,z^{-3})=O(e^{-c m})$. Write $\widetilde I$ and $\widetilde F_\ell$ for the processes after this translation. The core is unchanged.

Choose witnesses $v,t$ from the left test, with $|v|\le1$ and $|t|\le K$. For $1+z\le|u|\le e^m$ the possible excess in that test is at most $\epsilon|u|^\kappa$, absorbed by the translation. Subtracting the quadratic penalty also favors $v$ since $|u|\ge|v|$. Hence
$$
 \widetilde F_\ell(u)-tu\le\widetilde F_\ell(v)-tv .
$$
For $s\in[m,\ell+m]$ the middle and right tests give $\widetilde Y_\pm(s)-W_\ell(s)\le-3\epsilon$. This also holds farther out by the restriction above. Since $K e^{-Hm}=o(\epsilon)$ and $|\widetilde F_\ell(v)-tv|\le 2K+1$, the same winning comparison holds for every $|u|\ge e^m$. All remaining competitors lie inside $[-1-z,1+z]$. Thus some global winner for the chosen tilt is inside that enlarged interval.

The translated event therefore has probability at most $P((1+z)e^{-\ell})$. By stationarity of the contact set, adding the two narrow boundary intervals costs at most $2P(z e^{-\ell})$. The constant-factor bounds give
$$
 P((1+z)e^{-\ell})\le P(e^{-\ell})(1+O(z^D)).
$$
The translation estimate applies in either direction. The positive-product event already has probability at least the lower bound in §3, before the negligible restrictions. This proves the upper bound in (4). Allowing a small increase in radius here avoids presuming a density for near ties at the boundary of the core.

## 5. Comparing two resolutions

Let $q(t)=\Pr\{Y\le0\text{ throughout }[0,t]\}$. By [the persistence estimate](how-fast-persistence-settles.md#2-a-stationary-estimate) and its identification for the two-sided integrated process,
$$
 q(t)=c_q e^{-Dt}(1+O(e^{-c t})).
$$
Let $t_\ell=\ell-2m$. The [conditional covariance estimate](how-fast-persistence-settles.md#4-dependence-across-an-interval-with-constraints) gives
$$
 \frac{Z_\ell}{q(t_\ell)}=
   \mathbb E[f_m\mid M_\ell]\,
   \mathbb E[g_{m,\ell}\mid M_\ell]+O(\epsilon^{-2}e^{-\alpha t_\ell}). \tag{6}
$$
The functions can first be approximated on finite grids as in §2. The conditioning event is a flat limit on the intervening interval.

When $\ell$ increases by $h\le1$ the first conditional mean changes by $O(\epsilon^{-1}e^{-c t_L})$. In fact one is adding a flat constraint on a block of length at most 1 at the **far** end. Its conditional probability is $q(t_L+h)/q(t_L)$, bounded below. To bound its conditional covariance with $f_m$, approximate the block indicator from above by the linear ramp of width $e^{-\alpha t_L/3}$ used in the persistence estimate. The probability error is $O((t_L+1)e^{-\alpha t_L/3})$ by (5) there. The covariance bound applies across the entire old middle interval with the Lipschitz factor $2/\epsilon$ for $f_m$. Divide by the block's conditional probability. The second conditional mean satisfies the same bound after translating its right endpoint back by $h$ and adding a block at the left. All constants in these bounds are independent of $a$ for $a<1/4$.

It follows that the difference between the two left sides of (6) is $O(\epsilon^{-2}e^{-c t_L})$ for some fixed $c>0$. By (4), each left side is comparable to $e^{-2Dm}$. Choose $a$ so small that $c(1-2a)>(2b+2D)a$. The error in this comparison is then exponentially small even **relative** to the quantities being compared. Restoring the flat probabilities and using (4) again gives
$$
 \frac{P(e^{-L-h})}{P(e^{-L})}=e^{-Dh}(1+O(e^{-c_0 L}))
$$
uniformly for $0\le h\le1$. Sum the logarithmic errors at integer $L$, which are absolutely summable with exponentially decaying tails, and then use the bound for the fractional part. This proves the first line of (1).

## 6. Reading off the shock count

By [the gap calculation](how-often-a-wave-can-touch-the-ruler.md#8-gaps-and-shocks),
$$
 A(s):=P(s/2)=\int\min(s,l)\,\rho(dl)
 =C2^{-D}s^D(1+O(s^\eta)).
$$
This function is concave. Its right derivative is $\rho((s,\infty))$ by dominated convergence on lengths above $s$. Squeeze that derivative between the forward and backward secants with steps $s^{1+\eta/2}$. Taylor expansion of the leading term costs relative $O(s^{\eta/2})$, and division of the remainder by the step costs the same. This proves the second line of (1), without differentiating an uncontrolled error term.

In particular the expected number of occupied cells in a unit horizontal window made of cells of length $r=1/n$ is exactly $nP(r/2)$ by stationarity. Its leading constant is $C2^{-D}$, while the leading constant of the count of gaps longer than $r$ is $D$ times as large. Their ratio tends to $1-H$. This is a second check on the predicted scaling that does not require fitting $C$.

The results concern averages. A particular finite record can miss many small shocks. A physical instrument with a noise floor comparable to the separation between two candidate readings needs a separate stability analysis.
