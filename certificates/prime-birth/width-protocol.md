# Does a unit of error change how many measurements become ambiguous?

**17 December 2026 · Predictions before the Monte Carlo test.** This is a simulated model, separate from [the HTRU2 experiment](pulse-cutoff-protocol.md). The purpose is to check numerical behavior of proposed limits. There is no threshold for declaring an asymptotic theorem true on the basis of finite data.

Draw a uniform score $U$ from 0 to 1. Given $U=u$, draw a positive label with probability $u$. Predict positive for high scores. Fix unit cost for a false positive, and missed-positive cost $b=1,3/2,\sqrt2$ in turn. Fit the empirical minimum-cost cutoff.

For each allowance $s=0,1/4,1/2,1,2$ in **total cost**, include every cutoff whose cost is at most the minimum plus $s$. The first outcome $W$ counts sample rows whose predictions differ between the extreme included cutoffs. The second $V$ is the probability a new independent score would get different predictions under those two cutoffs. Cutoffs can lie anywhere between consecutive sample values, including up to the next observed score with the appropriate tie convention.

Put $A=0.99619301992836(b^2/(1+b))^{1/3}$. The predictions for the means of $W/n^{1/3}$ and $Vn^{2/3}$ have the same limit $4A L(s)/(3b)$, where
$$
 L(s)=
 \begin{cases}
 2\lfloor s\rfloor+1& b=1,\\
 (2\lfloor2s\rfloor+1)/2& b=3/2,\\
 2s& b=\sqrt2 .
 \end{cases}
$$
In particular the first case predicts limiting ratios 1, 3, 5 at allowances 0, 1, 2. The third case has exactly one winning rank and zero training ambiguity at zero allowance.

Also compare $n^{2/3}$ times the average training gain over the population-optimal threshold $1/(1+b)$ with $A$. Compare $n^{2/3}$ times the average true excess risk of the two extreme empirical choices with $A/3$. The population loss above its optimum is exactly $(1+b)(t-1/(1+b))^2/2$ at a threshold $t$.

Use 32,768 independent simulated samples at each size 512, 4,096, 32,768, with the same rows for all costs and tolerances per sample. The [program](near_best_widths.cpp) uses a fixed generator seed, normalized exponential spacings for the ordered uniforms and integer comparisons even for the square root. Report the means and Monte Carlo standard errors for each quantity. The widths can have large variance. The standard errors measure simulation noise, excluding differences between finite sizes and the limiting predictions.

~~~sh
d=$(mktemp -d)
c++ -O3 -std=c++17 -Wall -Wextra certificates/prime-birth/near_best_widths.cpp -o "$d/widths"
"$d/widths" > "$d/widths.csv"
~~~
