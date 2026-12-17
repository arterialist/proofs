# Far beyond the last grid

**17 December 2026 · Numerical inversion and analytic error estimates for review.** The [short trace](what-the-integer-grids-revealed.md) in four dimensions was computed using exact integers up to 65,659,969. The [wave calculation](the-waves-predicted-the-misses-too.md) then forecast that a much longer log range would improve the four-dimensional score from three to nine of the first ten zero heights. Here we evaluate the filtered count far outside the integer table by a third method.

This calculation takes no zero table, zero derivative or previously measured count as an input. It uses ordinary complex values of zeta, so it is independent of the residue calculation in its numerical procedure, while sharing the same transform. It can be justified without assuming any theorem about zeros in the critical strip. This is a numerical value of the normalized difference. We do not recover every digit of the huge integer numerator.

## 1. Periodize the inverse integral

Use [the transform $T_4$](an-exact-expansion-of-the-grid-count.md#1-statement). With $v=\log M$ the measured quantity is
$$
 Y(v)=F_4(e^v)e^{-v/8}.
$$
Inversion on the line $\sigma=3/8$ is legitimate. To get there from the starting line to the right of four, one crosses only canceled poles, and $4\sigma>1$ keeps the denominator in absolute convergence. The integrand is integrable with vanishing horizontal sides by the elementary estimates in [the expansion proof](an-exact-expansion-of-the-grid-count.md#3-first-move-the-contour-to-a-fixed-negative-line). We may also use $a=13/50$.

The function $f(v)=F_4(e^v)e^{-\sigma v}$ vanishes on $v<0$. It is continuous and decays at least as fast as $e^{-(\sigma-a)v}$ by inversion on $a$. Its ordinary Fourier transform in angular frequency $t$ is $T_4(\sigma+it)$ by inversion and uniqueness. Set $P=720$ and $h=2\pi/P$. Periodizing $f$ gives the absolutely converging Fourier series
$$
 \sum_{\ell\in\mathbb Z} f(v+\ell P)
 =\frac1P\sum_{k\in\mathbb Z} T_4(\sigma+ikh)e^{ikhv}.              \tag{1}
$$
Indeed each coefficient is the defining integral divided by $P$, and the bounds below give uniform convergence. For $0\le v<61$ the negative translates vanish. Multiply by $e^{v/4}$ to get $Y(v)$ plus the positive translates.

## 2. An explicit bound on those translates

Here are details of conservative bounds to make the computation checkable. Write $s=u+it$, $a\le u\le3/8$, $t\ge0$ and $w=\max(1,t)$. The fractional part integral for zeta gives
$$
 |\zeta(s)|\le |s|\left(\frac1{|1-s|}+\frac1u\right)\le6|s|,
 \qquad \left|\frac1{\zeta(4s)}\right|\le1+\frac1{4a-1}=26 .
$$
In the first bound use $\zeta(s)=s/(s-1)-s\int_1^\infty\{x\}x^{-1-s}\,dx$. In the second use the absolutely convergent reciprocal series. For $j=1,2,3$ the functional equation gives
$$
 |\zeta(s-j)|\le
 4\,6^{3/8-j-1}\sqrt{2.6}\,(1+j)^j
 \left(1+\frac1{j-3/8}\right)w^{j+1/2}.
$$
To verify it, the beta integral gives $|\Gamma(1-u-it)|\le\Gamma(1-u)|\Gamma(1-it)|$ and $\Gamma(1-u)\le2$ by log convexity on $[1/2,1]$. Each of the $j$ recurrence factors is at most $(1+j)w$. Bound the sine by $\cosh(\pi t/2)$ and use
$$
 |\Gamma(1-it)|^2\cosh^2(\pi t/2)
 =(\pi t/2)\coth(\pi t/2)\le1+\pi t/2\le 2.6w,
$$
including the limiting value at zero. Use $2\pi>6$ for the negative exponent and bound the right-side zeta by its series.

Multiplying these constants and $\prod_{j=0}^4(1+2^{j-a})$ gives less than $5\times10^5$, after canceling $|s|$ in the kernel. The remaining reciprocal denominator $16!/\prod_{j=1}^{16}|s+j|$ is at most one, and also at most $10! t^{-10}$ for $t\ge1$ by bounding its first ten factors by $t$ from below. Thus
$$
 \frac1{2\pi}\int_{\mathbb R}|T_4(a+it)|\,dt
 \le\frac{5\times10^5}\pi(1+10!/(3/2))<10^{14}.
$$
After normalization the error from positive translates in (1) is at most
$$
 \frac{10^{14}e^{61/4}}{e^{(\sigma-a)P}-1}<4.61\times10^{-16}.
$$

## 3. Cut the frequency sum

A sharper estimate at $\sigma=3/8$ controls the truncation. For $t\ge64$ and $j=1,2,3$,
$$
 |\zeta(s-j)|\le
 1.03\,6^{\sigma-j-1/2}(1+1/(j-\sigma))t^{j+1/2-\sigma}.
$$
To see this, let $b=1-\sigma+j$. In the logarithmic Stirling formula for $z=b-it$ the first omitted term has absolute error multiplier at most two by [NIST DLMF 5.11(ii)](https://dlmf.nist.gov/5.11#ii). Thus the error in the logarithm is at most $1/(6t)$. Using $t\arctan(b/t)\le b$ and $\log(1+b^2/t^2)\le b^2/t^2$, the gamma factor is at most
$$
 \sqrt{2\pi}\,t^{b-1/2}e^{-\pi t/2}
 \exp\left((b-1/2)b^2/(2t^2)+1/(6t)\right).
$$
Combining the last exponential with $1+e^{-\pi t}$ from the sine costs less than 1.03. The functional equation gives the displayed bound. On this line the reciprocal denominator costs at most 3. Using $6|s|$ for the one remaining zeta, the polynomial bound at $\sigma$ and $16!t^{-16}$ for the rest of the kernel yields
$$
 |T_4(3/8+it)|\le 5\times10^{13}t^{-77/8}.
$$
Keep $|k|\le N=16\cdot720\cdot32=368640$. Bounding the remaining decreasing majorant by its integral gives total omitted magnitude at most
$$
 \frac{5\times10^{13} e^{61/4}}{\pi(69/8)(Nh)^{69/8}}
 <4.34\times10^{-12}.                                               \tag{2}
$$

## 4. Rounded indices and arithmetic

We want $M=\lfloor e^y+1/2\rfloor$ at $y=j/32$ between 12 and 60. With $\Delta=\log M-y$, compute the first nine Taylor terms of $e^{ikh\Delta}$, including the constant. Collect the weighted coefficients modulo $32P$ and apply nine complex discrete Fourier transforms. The conjugate symmetry of (1) permits doubling the positive-index terms and taking the real part, with the zero term counted once. Since the phase is real, the Taylor remainder after normalization is at most
$$
 e^{v/4}\frac{(Nh|\Delta|)^9}{9!}
 \frac1P\sum_{|k|\le N}|T_4(\sigma+ikh)|.
$$
The [inversion program](../../certificates/prime-birth/invert_grid_count.py) uses 160-bit ball arithmetic via python-flint for these estimates, transforms, rounded indices and reported decimal values. It checks the combined analytic and arithmetic error against $5\times10^{-12}$ separately at every retained reading. The analytic derivation requires review and we rely on the arithmetic library. This is not a formally verified calculation.

## 5. Results

The [1,537 readings](../../certificates/prime-birth/grid_long_range.csv) run from nominal log index 12 through 60. The last uses the integer $114200738981568428366295718$. It gives $-0.114310646086243653$ with absolute error bounded as above. At run time the coefficient mass in Section 4 was about 0.192931 and the largest Taylor error bound was $1.33\times10^{-24}$. All **193** rounded indices overlapping the exact table agreed, with largest absolute difference below $5.0\times10^{-19}$. The larger $5\times10^{-12}$ allowance applies everywhere, including beyond the overlap.

We then compared the independent readings with the waves and real correction on this new interval. The 100-positive-zero approximation had relative Euclidean error $5.53\times10^{-7}$, and the 300-positive-zero approximation gave $5.24\times10^{-10}$. These are observed errors at reported central values on a finite grid. We combined the inversion output with the earlier exact readings below log index 12 to repeat the 32-per-unit experiment.

| Interval | Matched zero numbers in descending peak order | Other peaks | Count |
|---|---|---|---:|
| 4 to 18 | 2, 1, 3 | seven as in [the first test](what-the-integer-grids-revealed.md) | 3 |
| 4 to 32 | 2, 3, 1, 4, 9, 10, 8, 7, 5 | 23.04653 | 9 |
| 4 to 60 | 2, 3, 1, 4, 9, 10, 8, 7, 5 | 19.96016 | 9 |

All three rows reproduce the predictions. The sixth zero remains absent from the top ten in both longer intervals. The [validation program](../../certificates/prime-birth/score_grid_inversion.py) finds the maxima with the original peak finder, then checks their order using interval arithmetic. It bounds the uncertainty of each Fourier amplitude by twice the weighted mean input radius for a nonnegative Hann window. It retains every bin that might be a local maximum, checks each selected bin strictly dominates both neighbors and all other still-eligible candidates, then applies the separation rule. This also verifies that the height-matching decisions are stable under the stated numerical tolerances. The comparisons with zero data occur only after computing the trace.

## 6. Reproduce

From `certificates/prime-birth` with NumPy and python-flint 0.9.0, run

```sh
python3 invert_grid_count.py > /tmp/grid_long_range.csv
diff -u grid_long_range.csv /tmp/grid_long_range.csv
python3 score_grid_inversion.py
```

The first command took about seven minutes on the test machine. The score reads the committed input tables. This particular procedure relies on very strong smoothing in four dimensions. It says nothing about cheaply evaluating an unsmoothed sublattice count by the same integral.
