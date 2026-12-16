# Which measurement can withstand the largest error?

**17 December 2026 · Exact calculation on eight published tables, and a proof for review.** Two levels of a molecule can almost coincide even when the underlying motions differ. In the [rotation test](which-vibration-repeats.md) we used a change in one vibration to predict the change in another. One rotational group gave the most robust comparison on every table. In ordinary water its tolerance was about 24 times that of the weakest group and 17% above the tolerance from giving all three comparisons equal weight.

Here **robust** has a specific meaning. Allow an independent unknown perturbation of at most $r$ to every tabulated energy except the ground-state zero, which stays zero. There is no independence assumption in the probabilistic sense. The errors may be coordinated to make the answer as misleading as possible. How large can $r$ be before the correct level at rest ceases to be the unique best match? An exact threshold of $0.04$ would guarantee success for every allowed perturbation strictly below that size. This is stability of a decision on a table. It does not certify the original spectroscopic assignment.

## 1. The result

Use the ordinary spectroscopy labels $(J,K_a,K_c)$. The [rotational spectrum of an asymmetric top](https://spin.astro.uni-koeln.de/chapter/AsymmetricTop/) has three such labels for $J=1$, written below as 101, 110, 111. These are group labels throughout this note. The numbers in the four right-hand columns are exact thresholds rounded to six decimal places in inverse centimetres. The second column gives the correct rank among positive levels at rest and a competitor that can force a tie at the 110 threshold.

| Energy table | Rank / competitor | 101 | **110** | 111 | All three, equal weight |
|---|---:|---:|---:|---:|---:|
| W2024 H₂¹⁶O | 2 / 3 | 0.019915 | **0.469506** | 0.421787 | 0.402249 |
| VTT HD¹⁶O | 3 / 2 | 0.013974 | **0.307657** | 0.271343 | 0.258126 |
| CATS SiH₂ | 2 / 4 | 0.009419 | **0.044770** | 0.025327 | 0.026505 |
| AYT2 H₂S | 2 / 3 | 0.028749 | **0.098023** | 0.057003 | 0.062789 |
| AYT2 H₂S, Ma | 2 / 3 | 0.028749 | **0.098023** | 0.057003 | 0.062789 |
| HotWat78 H₂¹⁷O | 2 / 3 | 0.018966 | **0.465555** | 0.418325 | 0.398879 |
| HotWat78 H₂¹⁸O | 2 / 3 | 0.018103 | **0.462031** | 0.415200 | 0.395833 |
| SM3 HD¹⁶O | 3 / 2 | 0.014050 | **0.307618** | 0.271306 | 0.258106 |

**A stronger conclusion for these data.** Even choosing arbitrary nonnegative weights on the three absolute misses, adding them and choosing the lowest total cannot improve the guaranteed threshold of the fixed 110 group. At least one weight must be positive. We give perturbations just above that threshold that make the same rival strictly better in **every** coordinate at once. This covers weights chosen after seeing the energies and any common comparison respecting strict improvement in every coordinate. It leaves open other physical information, prior probabilities, candidate-specific biases and other rules.

The 110 choice in this table is fixed in advance of the perturbations. On the original tables it is also the group with the largest shift of the first bend. Reselecting the group after perturbation is a different rule. Taking more data need never hurt if one is free to ignore it. Equal weighting can hurt because one less informative group can favor the wrong level.

## 2. A single comparison

Write $Y_{gk}$ for the $k$th tabulated energy in increasing order within group $g$, counting from $k=0$. Use group $0$ for $(0,0,0)$ and $Y_{00}=0$. The first bend has index 1. The candidate ranks at rest are $i=2,3,4$. If rank $i$ represents two bends, we predict that its energy above the group origin will change by about twice the change of the bend. The miss, allowing rank $j$ in group $g$, is

$$
Z_{gij}=Y_{gj}-2Y_{g1}+Y_{g0}-Y_{0i}+2Y_{01},\qquad
d_{gi}=\min_{j=2,3,4}|Z_{gij}|.
$$

Choose the smallest $d_{gi}$. The observed winner $i$ is the reference rank on all the tables for each of these three groups. Denote $z_{gi}=Z_{gii}$. On these data the nearest rank to $i$ is always $i$ in the full region of errors used below, so $d_{gi}=|z_{gi}|$ there. We check that stability separately.

For one group let $a=z_{gi}$ and $b=z_{gj}$ with $j$ a rival. The scores tie when either $a-b=0$ or $a+b=0$. Raw energy errors bounded by $r$ change the difference by at most $4r$ and the sum by at most $14r$. These constants are sharp. For the difference, only the two candidates at rest and the two rotated candidates contribute. For the sum, every term in a single residual has the same sign as its counterpart in the other residual when shared, giving twice the coefficient sum $1+2+1+1+2=7$. Assign each raw error a sign to drive the desired linear combination toward zero. The exact distance to a tie with this rival is therefore

$$
r_{ij}=\min\left\{\frac{|a-b|}{4},\ \frac{|a+b|}{14}\right\}.
$$

Minimize this over rivals. The distinction between 4 and 14 matters. The measured first bend and the group origin disappear in the difference. Treating the two scores as subject to unrelated errors would miss this cancellation.

**Example.** In SiH₂ for 110 the signed residuals for ranks two and four are approximately $-0.40773$ and $-0.58681$. The change of sign between their absolute scores can be forced through the difference. The exact radius is $179079/4000000=0.04476975$. Keeping the common terms fixed, shift the two rotated candidates in opposite directions, and their entries at rest in the reverse directions, to move the residuals toward each other.

## 3. An exact formula for combining the groups

Use $m$ fixed rotated groups and sum their absolute misses. Assume throughout the error range in question that the nearest rotated rank stays equal to the original rank. Preserving rank here refers to the matching calculation, regardless of whether the physical assignments agree. Use vectors $u=(z_{gi})_g$, $v=(z_{gj})_g$ for the current winner and one rival. For any two vectors write

$$
D(w,s)=\|w\|_1+|\textstyle\sum w|+\|s\|_1+|\textstyle\sum s|
       +3\|w-s\|_1+2|\textstyle\sum(w-s)|.
$$

**Claim.** In this fixed-matching model the distance to a tie or a loss against this rival is

$$
\min_{s\in\{-1,1\}^m}\ \max_{w\in\{-1,0,1\}^m}
\frac{w\cdot v-s\cdot u}{D(w,s)}.
\tag{1}
$$

The expression gives a general lower certificate just by substituting signs. The converse explains why the search is exact even though every raw error ranges over a continuous interval.

**Proof.** Use primes on vectors to denote their perturbed versions. The rival can tie or win if some feasible perturbation and some sign vector $s$ give $\|v'\|_1\le s\cdot u'$, since the largest possible right side is $\|u'\|_1$. For fixed $s$, feasibility is equivalent to

$$
\min_{\text{errors in the box}}\max_{w\in[-1,1]^m}
(w\cdot v'-s\cdot u')\le0.
$$

Interchange the min and max. This is finite linear minimax on two boxes. To see it directly at the threshold zero, form the vector of expressions at all vertices $w$ as the errors vary. Its range is compact and convex. If it misses the closed negative orthant, strict separation provides a nonzero nonnegative linear combination that is positive for every error. Normalize the coefficients to sum to one. This gives a single $w$ in the box that certifies infeasibility. The converse follows by substitution.

For fixed $w,s$, the minimum over the errors is $w\cdot v-s\cdot u-rD(w,s)$. Indeed, in each rotated group the two rival and winner entries have coefficients $w_g,-s_g$. Each of the two entries at rest is shared over all groups, contributing the absolute sums. The rotated origin and bend together give $3|w_g-s_g|$. The bend at rest contributes $2|\sum(w-s)|$. The ground-state zero is fixed. Every one of these is an independent coordinate of the error box.

It remains to maximize this minimum over $w$. On each orthant of the cube, also cut at $\sum w=0$ and $\sum w=\sum s$. The objective is affine on every resulting cell, since $s_g$ is a sign. Its maximum occurs at a vertex. At a vertex all but possibly one coordinate are already in $\{-1,0,1\}$ since the two cutting hyperplanes are parallel. If there is one remaining coordinate, an integral sum forces it to be integral too. Thus checking the ternary vectors suffices. Divide by $D(w,s)>0$, take the indicated maximum, then minimize over $s$. This proves (1).

## 4. Direct checks of the upper bounds

The [integer and fraction verifier](../../certificates/prime-birth/rotation_radius.py) checks (1) and independently tests actual perturbations. It can therefore verify the displayed thresholds without using the converse minimax argument.

* First require every adjacent gap among the first six entries when available, including the origin, to exceed twice the largest radius tested in that table. This suffices to preserve the first five ranks including their separation from all later levels. Check for every off-diagonal match that $|Z_{gij}|-|Z_{gii}|$ exceeds 14 times this radius. The triangle inequality now keeps the nearest match fixed. Both checks have strict slack.
* For a given rival the verifier tries both signs of three perturbations. In the first, move every residual by $7r$ in the same direction by assigning the raw errors with the corresponding signs. In the second, reverse just the rotated rival's raw error in group 101. In the third, change only the two candidates in opposite directions, at rest and oppositely under every rotation. This moves their residuals by $2r$ and $-2r$.
* At each computed bound it checks equality of the two total scores and the strict sign of the right derivative of their difference. For the stronger conclusion in §1 it checks that a single perturbation at the 110 bound puts that same rival ahead or tied in each of the three coordinates, with negative right derivative of rival minus winner wherever tied. Absolute values of affine functions are piecewise linear. Together with strict slack for matching and order this verifies strict defeat everywhere for arbitrarily small increases past the stated radius.

The [comparison log](../../certificates/prime-birth/rotation-comparisons.txt) gives the exact fractions. See [sources and reproduction](which-vibration-repeats.md#reproduction). These are tolerances about the reported values, conditional on a closed list with the given grouping. A missing entry or an incorrect rotational label can change the answer even at zero measurement error. Real uncertainties differ from one entry to another. A common worst-case radius does not represent those uncertainties or predict the performance of a particular instrument.
