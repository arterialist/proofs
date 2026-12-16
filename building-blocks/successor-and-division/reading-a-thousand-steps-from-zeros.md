# Reading a thousand steps from zeros

**17 December 2026 · A finite test with a proof of its error budget.** Uses [Suzuki's formula](https://arxiv.org/pdf/2206.03682#page=1), the [externally verified RH](https://math.mit.edu/~drew/shortgrh/) and interval arithmetic. The derivation and code here are proposed for review. No claim of a new explicit formula or an independent proof of RH.

## 1. The experiment

Start with a list of frequencies. How precisely do we need to know them to recover each change in the clock that records the remainders of division by every number seen so far?

The input is [Andrew Odlyzko's first 100,000 positive ordinates](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/). We independently check their locations and number. Then we **round** them, filter the waves, and read the change at each whole number from 2 to 1,024. The target at $n$ is the factor by which the least common multiple grows. There is a separate check against direct arithmetic only after the two reconstructions are finished.

| Measurement | What can be certified | Result |
| --- | --- | --- |
| Seven decimal places | Exponentiating the log-gain interval leaves one possible integer | 1,023 of 1,023 gains recovered |
| Four decimal places | Each log-gain error is below 0.074 | All changes detectable by one fixed threshold, by the bound alone |
| Three decimal places, plus 152 missing entries | Use previously identified repeats and a threshold that grows with the step number | 1,023 of 1,023 gains recovered, tested with the 152 lowest entries missing |

Both full runs give 172 primes, 26 higher powers and 825 unchanged steps. The final clock period needs 1,479 bits. The four-place row uses only an error estimate, with no separate sweep. Each missing entry in the last row removes both signs of one ordinate. This is an intentionally challenging test of a very redundant signal. An ordinary sieve gets the answer far faster.

The [rounded outputs](../../certificates/prime-birth/zeros_to_clock.csv) show why using the arithmetic matters. With the lowest 152 frequencies removed the estimated log gains at 869 and 870 are 0.3555 and 0.3605. A fixed threshold of $\log(2)/2=0.3466\ldots$ would report two false changes. Both are far below half the log of their own step number. That higher threshold works for **new** directions only. At 529 the damaged estimate is above the higher threshold, but we already know to expect a repeat of 23 there.

## 2. The test function

Use the notation of [the rotation model](where-the-rotations-change-direction.md). The signed frequencies satisfy
$$
 \sum_{\gamma}\frac1{\gamma^2}
 \le \left(1+\frac1{784}\right)
        (2+\gamma_{\mathrm E}-\log(4\pi))<0.047 .
 \tag{1}
$$
Indeed $|\gamma|>14$ as checked below. The [classical identity used by Nicolas](https://arxiv.org/pdf/1202.0729#page=4) gives the sum with denominator $1/4+\gamma^2$ under RH. Here $\gamma_{\mathrm E}$ is Euler's constant.

Set
$$
 N=1024,\quad h=\frac1{N+1},\quad m=26,\quad T=74921.
$$
Convolve $m$ copies of the uniform probability density on $[-h/m,h/m]$, calling the result $K$. Its support is $[-h,h]$ and it is even. Its angular Fourier transform and central value are
$$
 w(y)=\left(\frac{\sin(yh/m)}{yh/m}\right)^m,\qquad
 K_0=K(0)=\frac{m}{2h(m-1)!}
  \sum_{j=0}^{m/2}(-1)^j\binom mj(m/2-j)^{m-1}.
$$
The sine quotient is 1 at zero. For the second formula, the probability that $m$ independent unit uniforms sum to at most $z$ is
$\sum_j(-1)^j\binom mj(z-j)_+^m/m!$ by subtracting the translated simplices in the unit cube by inclusion and exclusion. Differentiate and rescale at $z=m/2$. Here $K_0=3590.55\ldots$.

Each window of radius $h$ around $\log n$ for $2\le n\le N$ misses all other logs of positive integers since $\log(1+1/N)>h$. For
$$
 D(t)=B''(t)=e^{t/2}-\frac{e^{-t/2}}{e^{2t}-1}
$$
the second derivative of $\Phi=B-F$ tested against this window gives
$$
 \boxed{\ \Lambda(n)=\frac{\sqrt n}{K_0}
 \left[\int K(v)D(\log n+v)\,dv
        -2\sum_{\gamma>0} w(\gamma)\cos(\gamma\log n)\right].\ } \tag{2}
$$
Indeed a hinge contributes its slope change multiplied by $K(0)$. To evaluate the spectral side integrate $F$ against the translated $K''$. Its absolutely uniformly convergent series permits termwise integration. Two integrations by parts on each term give the displayed transform. The smoothed series is absolutely convergent. This avoids assuming that a raw finite sum of cosines has a discontinuous derivative.

## 3. Total uncertainty

Every bound below is in the units **inside** the brackets of (2). Multiply their sum by $\sqrt n/K_0$ at the end.

**Smooth term.** Replacing the integral by $D(\log n)$ costs at most $10h^2/(3m)$. The window has mean zero and variance $h^2/(3m)$. Throughout the needed range $e^{-2t}<1/3$ and
$$
 |D''(t)|\le \frac{\sqrt{Ne^h}}4
       +\frac{25}{4}\sum_{j\ge1}j^2\,3^{-j}<20 .
$$
Use the geometric series of the second term of $D$ and $2j+1/2\le(5/2)j$ for $j\ge1$. Taylor's formula gives the bound. After multiplication by $\sqrt n$ the replacement is $n-1/(n^2-1)$.

**Unobserved tail.** Since $w(\gamma)\le(m/(h|\gamma|))^m$, (1) bounds the sum over both signs above the cutoff by
$$
 0.047\,T^2\left(\frac{m}{hT}\right)^m .
$$

**Frequency uncertainty.** Let $y_i$ be the decimal-rounded observations, and $\delta=4\cdot10^{-9}+1/(2\cdot10^d)$ for $d$ places. Write $S=2\sum_i w(y_i)$. The total error from replacing all measured frequencies is at most
$$
 \delta\, (200000h+S\log N).
$$
Indeed $|w'|\le h$ by the support of the probability density. First change the coefficient, then change the cosine using the rounded coefficient. Here $S$ is about 23,807.14. No independent-error or cancellation assumption enters the bound.

**Very small terms.** For speed the code skips all terms with $2w(y_i)<2\cdot10^{-10}$ and charges their entire absolute weights to the bound. This leaves 71,975 terms before any intentional damage.

**Deliberate deletions.** Removing any further $r$ entries costs at most $2r$ inside the brackets. One arbitrary replacement costs at most 4 by the triangle inequality if the inserted term is also evaluated by the filter. This concerns damage to a fixed rounded list. The code verifies the complete source list **before** testing damage.

[Arb](https://python-flint.readthedocs.io/en/stable/arb.html) encloses the operations in intervals. The largest radii allowed for the analytic errors alone, rounded outwards, are 0.000084524 at seven places, 0.073633 at four and 0.736227 at three, all before deliberate damage. The numerical radius of each seven- and three-place center was separately checked to be less than $10^{-15}$.

## 4. Decoding with fewer digits

For detecting any change, a uniform error strictly less than $\log2/2$ suffices since the smallest positive gain in log units is $\log2$. For recovering the actual gain from the fine signal, use the unique integer inside the exponential of the interval. The code checks uniqueness at each step, including on unchanged steps where the integer is 1.

For the damaged signal there is a simpler decision. Suppose all earlier new directions have been identified. Mark their powers by repeated multiplication. If $n$ is marked we already know its gain, including its label. If $n$ is unmarked its log gain must be 0 or $\log n$. The two possibilities are separated by a growing distance. The error including 152 arbitrary deletions satisfies
$$
 \text{error at }n \le \frac{\sqrt n}{32}
 \left(0.736227+\frac{304\cdot32}{3590.55}\right)+10^{-15}
 <\frac{\log n}{2}.
$$
The parenthesis is below 3.46. For the last inequality, the minimum of $\log n/\sqrt n$ on $[2,1024]$ is at 1,024, as seen by differentiating and checking the endpoints. More precisely the displayed numerical allowance covers the tested centers. For other deletion patterns the same analytic bound leaves a numerical margin exceeding $10^{-5}$, so one can increase working precision if necessary.

Compare with half the log of $n$ and proceed by induction starting with no marks. This uses neither a primality test nor division by earlier primes. It uses the arithmetic fact that repeating a single direction creates a predictable echo. We retain this fact explicitly when changing how the waves are measured.

## 5. Checking the source and reproducing the run

The [program](../../certificates/prime-birth/zeros_to_clock.py) checks the compressed bytes by SHA-256, verifies the 100,000 intervals about the supplied decimal numbers are disjoint, and checks a change of sign across each interval of radius $4\cdot10^{-9}$. It uses the real Hardy function
$$
 Z(t)=e^{i\vartheta(t)}\zeta(1/2+it),\qquad
 \vartheta(t)=\Im\log\Gamma(1/4+it/2)-\tfrac12t\log\pi.
$$
The functional equation makes $Z$ real and continuous. Branch differences by $2\pi$ do not affect the exponential. The endpoints lie above 14 and below 74,921. A separate call to [the zero-count function](https://python-flint.readthedocs.io/en/stable/arb.html#flint.arb.zeta_nzeros) at 74,921 gives exactly 100,000, counting multiplicity. Hence every interval contains exactly one positive ordinate and none are missing below the cutoff. This finite check is independent of taking the printed positions on trust. Both checks rely on the same arithmetic library.

Run from the repository root with Python 3.10 or later in an environment with `python-flint==0.9.0`. No remote calls are made by the program itself.

```sh
curl -fsSLo /tmp/zeros1.gz https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros1.gz
python3 certificates/prime-birth/zeros_to_clock.py /tmp/zeros1.gz --csv /tmp/gains.csv
cmp /tmp/gains.csv certificates/prime-birth/zeros_to_clock.csv
```

For a quicker replay `--trust-table` skips the independent sign and count checks. The recorded run used the full path at 96-bit working precision. The CSV stores display centers rounded to ten decimal places. The decisions use the in-memory enclosures before export.

## 6. How the required precision scales

There is a general sufficient budget behind this small run. Take $h=1/(N+1)$, $m=2\lceil3\log(N+1)\rceil$ and $T=em/h$. Use all ordinates through $T$ and assume each is known to within $\delta$, with no deliberate damage. The peak $K_0\ge1/(2h)$ since $K$ is symmetric unimodal with mass 1. Convolving a symmetric decreasing density with a centered uniform preserves this property by comparing the moving intervals. The zero count up to $T$ is $O(T\log T)$. With the same smooth replacement and the estimates above this gives uniform analytic error
$$
 O\left(\frac{N^{-2}}{\log N}+N^{-9/2}\log^2 N+
                  \delta\sqrt N\,\log^3 N\right).
$$
Indeed the second derivative in the smoothing bound is $O(\sqrt N)$, the omitted tail inside brackets is $O(T^2e^{-m})$, and $S$ is bounded even by twice the number of entries. Thus $\delta=o(N^{-3/2}/\log^3 N)$ suffices to isolate every integer gain by exponentiation for large $N$, since the gain never exceeds $N$. The threshold with repeats only needs $\delta=o(N^{-1/2}/\log^2 N)$, because the pointwise bound carries a factor $\sqrt{n/N}$ and the least ratio $\log n/\sqrt n$ is at $N$ for large $N$. Up to a sufficiently small constant times $\sqrt N\log N$ additional arbitrary deletions fit this last budget as well. Numerical errors must be made smaller than the remaining margin.

These are sufficient conditions. They do not give a lower bound on the information needed by other methods. The experiment answers a recoverability question in a special model with an exact background, a known clock and an externally established spectral identity. Its ability to survive controlled damage does not imply a corresponding tolerance for a physical device.
