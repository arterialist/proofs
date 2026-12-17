# When almost every prime is invisible to the raw dial

**17 December 2026 · A conditional result and general criteria for review.** The [35% lower bound](how-many-primes-the-raw-dial-skips.md) uses externally verified RH and a finite calculation. Here we ask when the hidden share reaches 100% in the same logarithmically weighted sense. Unlike the [Brownian limit argument](the-prime-dial-at-high-magnification.md), this route needs very little information about most frequencies. The extra arithmetic hypotheses below remain unverified.

## 1. A weaker route than full independence

The dial measures the location of the highest value of
$$
 F(x)-\tfrac12\beta x^2+t x,\qquad x\ge\log2,
 \qquad F(x)=2\sum_{\gamma>0}\frac{1-\cos(\gamma x)}{\gamma^2}
$$
for any tilt $t$. Fix $\beta>0$. The original raw dial uses $\beta=1$ and restricts the tilt further. A prime power is visible if its logarithm can win, even in a tie. The [rotation identity](where-the-rotations-change-direction.md) uses the [externally checked RH](https://math.mit.edu/~drew/shortgrh/).

Here are two sufficient assumptions. Work with distinct positive ordinates and keep the multiplicity $m_\gamma$ of each as a coefficient.

* Infinitely many distinct ordinates each lie outside the rational span of all the other distinct positive ordinates.
* More generally, there are infinitely many disjoint nonempty finite groups of ordinates of bounded size, each with rational span intersecting the span of its complement only at zero.

The first condition is a version of [Martin and Ng's self-sufficiency, Definition 1.3](https://arxiv.org/pdf/1710.00088#page=3). We group coincident entries before testing it, so in our version a multiple zero can provide a single direction. The second condition permits relations even inside every chosen group. For a model example take infinitely many pairs $\lambda_j,2\lambda_j$ with rationally independent positive $\lambda_j$ and no other frequencies. Every frequency is dependent on another, yet each pair supplies a separate random phase. This example concerns the hypotheses, not actual zeta zeros.

**Claim.** Under the second condition, for every fixed positive integer $k$,
$$
 \lim_{X\to\infty}\frac{1}{\log X}
 \sum_{\substack{p\le X\\p^k\ {\rm visible}}}\frac{\log p}{p}=0.\tag{1}
$$
In particular, when $\beta=1$ almost all knob positions on a long sweep of the raw dial nevertheless select a prime. This follows by [bounding the length taken by visible squares and higher powers](the-raw-readout.md#6-which-settings-return-primes). No density, growth rate or divergent reciprocal sum is required of the selected groups.

This result concerns visibility. We still use full linear independence in the separate argument that small-scale fluctuations converge to a Brownian model. Neither result says that the corrected dial loses prime powers.

## 2. The space of possible phases

Write $K$ for the closure in the product of circles of
$$
 s\longmapsto (\gamma s\bmod 2\pi)_{\gamma>0}.
$$
It is a compact metric group with Haar probability. Denote translation by this vector by $R_s$. For a random point $\theta$ of $K$ put
$$
 F_\theta(v)=2\sum_{\gamma>0}m_\gamma
       \frac{1-\cos(\theta_\gamma+\gamma v)}{\gamma^2}.
$$
Here and below a sum with $m_\gamma$ uses distinct positive heights. The series is uniformly absolutely convergent. The map from $\theta$ to the full path in the uniform norm is continuous. All its values lie between 0 and a fixed $C$, for example $0.094$.

A character given by a finite integer combination of phases has integral zero unless the corresponding combination of frequencies vanishes, in which case it is identically one. This follows by translation invariance and density of the orbit. Approximating continuous functions by finite trigonometric polynomials and using [weighted partial summation](the-raw-readout.md#3-from-a-time-average-to-a-count-of-primes) proves convergence to Haar probability for $R_{k\log p}0$ with the normalized prime weights. This works regardless of rational relations.

Let $E$ denote the event that the origin can win on the entire real line. Equivalently for some $\alpha$,
$$
 F_\theta(v)-F_\theta(0)\le\alpha v+\beta v^2/2\qquad(v\in\mathbb R).
$$
Testing $v=\pm1$ bounds $|\alpha|$ by $C+\beta/2$. Thus $E$ is closed, by compactness of the allowed slopes. A sufficiently far-out winning point of the half-line dial gives such a contact after translation. Its two unit comparisons are available, and outside a fixed large interval the quadratic term makes the comparison automatic for every bounded slope in this range. The initial bounded segment has negligible weight. Therefore the upper limiting share in (1) is at most $p_*= \Pr(E)$ by the closed-set bound for weak convergence.

## 3. A finite budget for curvature

Set $g_\theta(v)=\beta v^2/2-F_\theta(v)$ and let $G_\theta$ be the greatest convex function below it, equivalently the supremum of affine minorants. Both are between $\beta v^2/2-C$ and $\beta v^2/2$. The envelope depends continuously on the phase since a uniform change of the obstacle by at most $\eta$ changes its envelope by at most $\eta$. At a point the two coincide exactly when the obstacle has an affine support there, by existence of a supporting slope of a finite convex function on the line.

Translating $g_\theta$ by $s$ adds the affine function $\beta sv+\beta s^2/2$ to $g_{R_s\theta}(v)$. The same holds for the envelopes. Hence
$$
 G_\theta(s)=\beta s^2/2+G_{R_s\theta}(0),\qquad
 Q_h=\frac{G_\theta(h)+G_\theta(-h)-2G_\theta(0)}{h^2}\ge0,\qquad
 \mathbb E Q_h=\beta . \tag{2}
$$
Let $E_h$ require $\theta,R_h\theta,R_{-h}\theta$ all to belong to $E$. Its probability tends to $p_*$ as $h\downarrow0$, by continuity of translations in $L^1(K)$, which follows by approximating indicators with continuous functions. At these three contacts the envelope may be replaced by the original obstacle. Thus on $E_h$,
$$
 Q_h=\beta-2 Z_h,\quad
 Z_h=\frac{F_\theta(h)+F_\theta(-h)-2F_\theta(0)}{2h^2}
     =\sum_\gamma m_\gamma
       \left(\frac{\sin(\gamma h/2)}{\gamma h/2}\right)^2\cos\theta_\gamma .
$$
No pathwise differentiation of this series is needed.

For every $D>0$, (2) and Markov's inequality give the following **unconditional criterion** for these phases.
$$
 \boxed{\ p_*\le\frac{\beta}{D}+
       \liminf_{h\downarrow0}
       \Pr\{(\beta-D)/2\le Z_h\le\beta/2\}.\ } \tag{3}
$$
If the probability of landing in any fixed bounded interval tends to zero even along one sequence of scales, $p_*=0$. A large variance alone cannot establish this. It can be generated by extremely rare peaks.

## 4. Independent groups spread out the measurement

Take any finite number $q$ of the groups in §1, each of size at most $B$. Their phase vectors are mutually independent and jointly independent of all the remaining phases under Haar probability. Indeed the expectation of a product of characters factors, because any vanishing integer combination must vanish separately in each group and in the remainder. Approximate by trigonometric polynomials for the general statement.

For all sufficiently small $h$, every selected sine quotient squared is at least $1/2$. For one group let $Y$ be its contribution to $Z_h$ and $\sigma^2$ its variance. The distinct cosine coordinates within the group are orthogonal with mean zero and variance $1/2$, regardless of other dependencies. Thus
$$
 \sigma\ge1/\sqrt8,\qquad |Y|\le\sqrt{2B}\,\sigma .
$$
For $W=Y/\sigma$ and $b=\sqrt{2B}$, $1=\mathbb E W^2\le b\mathbb E|W|$, so $\mathbb E W_+=\mathbb E W_-\ge1/(2b)$. By $|W|\le b$ each of the two tails $W\ge1/(4b)$ and $W\le-1/(4b)$ has probability at least $\rho=1/(4b^2)$.

Represent the group law as a mixture. With probability $2\rho$ choose a fair coin between its two tail laws, and otherwise use the residual probability distribution obtained by removing mass $\rho$ from each tail proportionally. Do this independently for all groups. For the chosen coins sample both potential values first, then flip. Each positive choice increases the sum by at least $c=1/(2b\sqrt8)$ compared to its negative choice.

With probability tending to one as $q\to\infty$, at least $\rho q$ fair coins are available, by the binomial variance bound. Condition on everything except those coin flips. For $l$ coins, the sign subsets giving a sum in any interval of length $L$ meet every maximal inclusion chain in at most $1+\lfloor L/c\rfloor$ members. A uniformly random ordering of the coins gives such a chain. Each subset of size $a$ occurs with probability $1/\binom{l}{a}$. Hence the probability for fair coin flips is at most
$$
 (1+\lfloor L/c\rfloor)\binom{l}{\lfloor l/2\rfloor}2^{-l}
    \ll_B (1+L)/\sqrt l .
$$
For every fixed $D$ this proves that the probability in (3) tends to zero, by first choosing arbitrarily many groups and then taking $h$ sufficiently small. Now let $D$ increase. This proves (1).

The proof only uses the uniform two-tail property of the independent contributions. It also works with unbounded group sizes if there are common positive lower bounds on the two tail probabilities and their separation, for any finite selection and all sufficiently small $h$. Independence of arbitrary coordinates **inside** a group was never required.

## 5. Limitations

No finite list of zeros can certify that a chosen group has no relation to any ordinate outside the list. This is why the [finite 35% result](how-many-primes-the-raw-dial-skips.md) has a different status. A second route using only four-term frequency relations is given in [a separate argument](what-four-frequencies-can-tell-us.md). Neither weaker criterion is asserted to hold for the actual zeta spectrum.
