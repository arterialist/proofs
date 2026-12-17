# The short gap between wide windows

**17 December 2026 · A proposed exact recovery theorem with a sharp limit for noisy readings.**

Can a device using 128-microsecond counting windows measure how often two pulses are just two microseconds apart? **Yes, if the edges of the windows still move in two-microsecond steps.** In one design four sums of products suffice. A one-tick increase in the longest available window can be the difference between complete ambiguity and exact recovery.

This is a statement about the information in averaged counts. We make no speed, photon sensitivity or hardware claim. A stored stream of nonoverlapping 128-microsecond bins does not contain the measurements we use.

## 1. Four readings

Use a two-microsecond tick. Place two equal-width windows one after the other, optionally leaving a small gap. Multiply the number of marked events in the first by the number of all events in the second. Slide both windows forward together **one tick at a time** through the recording and sum the products. Extend a finite record with zeros on both sides. Let $C_n(g)$ denote this sum at width $n$ ticks with $g$ unused ticks between windows.

For each gap $g\ge0$, let $P_{g+1}$ be the number of ordered pairs of a marked event followed by an event exactly $g+1$ ticks later. Then
$$
 \boxed{\ P_{g+1}=2C_{65}(g)-2C_{64}(g+1)-C_{129}(g)+C_{128}(g+2).\ } \tag{1}
$$
For example, for a two-microsecond separation use these four products.

| Window length | Unused gap | Multiply the sum by |
| ---: | ---: | ---: |
| 130 microseconds | 0 | 2 |
| 128 microseconds | 2 microseconds | −2 |
| 258 microseconds | 0 | −1 |
| 256 microseconds | 4 microseconds | 1 |

The broad averages contain many counts of pairs farther apart. Every such pair cancels. The answer is a **count of pairs at one separation**, without their individual timestamps.

Suppose instead the allowed widths run from 64 to **128** ticks, and the only gaps are 0, 1 and 2 ticks. There are 195 readings, more than four. Even taken together, they do not determine the number of pairs one tick apart. Adding the width **129** changes the answer. This is a precise example of a new observation becoming possible at a single step.

## 2. The threshold and the exact cost of errors

The two streams $x_t,y_t$ can be arbitrary finitely supported nonnegative sequences. Write
$$
 P_d=\sum_t x_ty_{t+d},\qquad
 C_n(g)=\sum_t\left(\sum_{i=0}^{n-1}x_{t+i}\right)
             \left(\sum_{i=0}^{n-1}y_{t+n+g+i}\right).
$$
Fix $H\ge3$. Allow every width $H\le n\le W$, with $g=0,1,2$. All windows in one product must be the same width. Assume no known upper bound on the recording length or on the counts.

* If $H\le W\le2H$, even noise-free readings leave $P_1$ undetermined. Two integer records can agree on every observation and differ arbitrarily at lag 1.
* If $2^rH<W\le2^{r+1}H$ for an integer $r\ge1$, then $2r+2$ readings suffice for exact recovery. Moreover if each reading can be wrong by at most $\epsilon$ in either direction, the smallest possible worst-case absolute error for $P_1$ on **real** nonnegative data is
$$
 \boxed{\qquad \left(4+\frac{2}{2^r-1}\right)\epsilon .\qquad} \tag{2}
$$

This is a limit on all estimators, including nonlinear ones using every allowed reading. The errors are bounded separately in the raw sums and could align in an unfavorable way. A model of independent random noise or a relative-error specification could give a different answer. Integer outputs may also be rounded when the guaranteed uncertainty is less than half.

| Minimum width | Longest allowed width | Sharp error factor | Readings used by construction |
| ---: | ---: | ---: | ---: |
| 64 | 64–128 | Unidentifiable | — |
| 64 | 129–256 | 6 | 4 |
| 64 | 257–512 | $14/3$ | 6 |
| 64 | 513–1,024 | $30/7$ | 8 |
| 64 | 1,025–2,048 | $62/15$ | 10 |

The same theorem holds for $P_j$ when all three allowed gaps are translated to $j-1,j,j+1$. In that case replace $P_1,P_2,\ldots$ throughout by $P_j,P_{j+1},\ldots$. Observing multiple gap triples at once can give extra information. Each lower bound is for the specified triple alone.

### A small ambiguity one can check by hand

Take $H=3$ and $W=6$. Put a marked event at zero. The following two rows say how many unmarked events there are at each later tick. All other counts are zero.

| Lag | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 4 | 0 | 0 | 1 | 0 | 0 | 0 | 4 | 0 | 4 | 0 | 4 | 0 | 12 | 0 |
| B | 0 | 3 | 0 | 0 | 0 | 0 | 2 | 0 | 4 | 0 | 4 | 0 | 8 | 0 | 6 |

The four triples of readings for **either** record are $(6,3,2)$, $(8,7,10)$, $(16,19,26)$ and $(32,39,50)$ in increasing order of width. Yet the first lag has counts four and zero. With width 7 one can tell which answer is right by the version of (1) using widths 3, 4, 6 and 7.

## 3. Why the cancellation works

Write $[n]=1+z+\cdots+z^{n-1}$. A polynomial $\sum a_i z^i$ will stand for the reading $\sum a_i P_{i+1}$. Counting the possible positions of a pair in the two windows shows that
$$
 C_n(g)\quad\longleftrightarrow\quad z^g[n]^2.
$$
Indeed the lag is $1+g+i+j$ when the first event is $i$ places back from the end of the first window and the second event $j$ places after the start of the second. These are the familiar triangular weights of [binned photon correlations](https://pmc.ncbi.nlm.nih.gov/articles/PMC4185060/).

The two identities
$$
 [h+1]^2-z[h]^2=[2h+1],\qquad
 [h+1]^2-z^2[h]^2=2[h+1]-1
$$
follow from the geometric series. Double the first at $h=H$ and subtract the second at $h=2H$. This leaves precisely 1, which reads $P_1$. Multiplying by $z^g$ proves (1) at any $H$, including 64.

For the refinement set $A_i=[2^{i+1}H+1]$. For $i\ge1$ and $n=2^iH$,
$$
 (z-z^2)[n]^2=2A_{i-1}-A_i-1 .
$$
Substituting repeatedly, or telescoping, gives the reading of $(2^r-1)P_1$ as
$$
\begin{aligned}
  &2^r\big(C_{H+1}(0)-C_H(1)\big)\\
  &\quad+\sum_{i=1}^{r-1}2^{r-i}\big(C_{2^iH}(2)-C_{2^iH}(1)\big)\\
  &\quad+C_{2^rH}(2)-C_{2^rH+1}(0).
\end{aligned}\tag{3}
$$
The absolute coefficients add up to $4(2^r-1)+2$, proving the upper bound in (2).

An implementation using wrapping integer counters can do the whole calculation modulo a power of two. The divisor $2^r-1$ is odd, hence has an inverse for that modulus. To turn the final residue into a full count requires a separate upper bound on the count. The [earlier merge experiment](what-division-can-recover-about-time.md) illustrates this requirement.

## 4. Why no method can do better

Here is an explicit pair of alternative records. The same construction handles both the exact obstruction and the sharp error factor. Set $r=0$ when $W\le2H$ and otherwise take $r$ as in §2. Let $L=2^r-1$. Define a finite integer list $u$ by
$$
 u_0=u_2=2(L+1),\qquad u_1=-2L,\qquad u_H=1 .
$$
For $H<s\le2W+2$ choose the unique $j\ge0$ with $2^jH<s\le2^{j+1}H$. If $s$ is even put $u_s=-2(2^j-1)$. Set every unassigned entry to zero. Define the signed perturbation
$$
 p_d=u_{d-1}-2u_d+u_{d+1}\qquad(d\ge1).
$$
It gives $p_1=8L+4$. Summing against the triangular weights, or multiplying by $(1-z)^2$, gives for every allowed reading
$$
 C_n(g;p)=u_g-2u_{n+g}+u_{2n+g}. \tag{4}
$$
We claim the absolute value of (4) is at most $2L$. To see the cancellations, write $c_s=-u_s/2$ for $s\ge H$. Thus $c_H=-1/2$ and for later indices $c_s$ is zero at odd indices and $2^j-1$ at even ones in the specified range.

* For $g=1$, the last index is odd and bigger than $H$. An even $n+1$ is at most $2^{r+1}H$ because that endpoint is even. Thus $0\le c_{n+1}\le L$ and (4) is $-2L+4c_{n+1}$.
* For $g=0,2$ we need $1\le c_{2n+g}-2c_{n+g}\le 2L+1$. At $n=H,g=0$ the difference is exactly 1. When $n$ is odd and $n+g>H$ the second term vanishes. The first index is even, strictly greater than $2H$ and at most $2^{r+2}H$, giving the required bounds.
* For even $n$ with $s=n+g>H$, the even index $2n+g$ has level exactly one higher than $s$. For $g=0$ this is doubling. For $g=2$ it is $2s-2$. If $2^jH<s\le2^{j+1}H$, the even $s$ is at least $2^jH+2$ when $j\ge1$. For $j=0$ use $s=n+2\ge H+2$. These give $2^{j+1}H<2s-2\le2^{j+2}H$. Consequently the difference is again 1.

This proves the claim. Any nonnegative finite lag list can be realized with one marked event at zero and other events of the required weights later. The mark itself contributes no positive-lag self-pair. Use the positive and negative parts of $p$ for two records.

When $L=0$, all readings agree and the first counts differ by four. Replicate the unmarked counts to make the ambiguity arbitrarily large. When $L>0$, multiply both lists by $\epsilon/L$. Their readings differ by at most $2\epsilon$ and the midpoint of the two readings is an admissible observation for either list. The two answers differ by $(8+4/L)\epsilon$, so some error must be at least half this large. This proves (2).

## 5. Changing the measurement rules changes the answer

**Only two possible gaps.** Even with arbitrarily many widths $n\ge H$, gaps 0 and 1 cannot suffice. The perturbation $(1,-2,1,0,\ldots)$ of the lag list has zero reading at both gaps for every $n\ge3$. Its first entry is one. This shows why the third gap matters.

**Allow unequal widths.** Write $C_{n,m}(g)$ for the sum with windows of widths $n,m$. Its polynomial is $z^g[n][m]$. Then
$$
 P_1=C_{H+1,H+1}(0)-2C_{H+1,H}(1)+C_{H,H}(2)
$$
by squaring $[H+1]-z[H]=1$. The sharp error factor is now **4**, even against a method using all unequal or equal widths at least $H$ and every nonnegative gap. For the lower bound use $(4,-3,1,0,\ldots)$ as the signed difference. Each width is at least three, so the only possible readings of that difference are $1,-1,1$ at gaps 0, 1, 2 and zero after that. Apply the midpoint argument to its positive and negative parts scaled by $2\epsilon$.

These changes show why the threshold should be interpreted narrowly. Access to products of unequal windows, a known bound on signal length or individually available fine timestamps can change the design. The common divisor obstruction for [merging nested bins](what-division-can-recover-about-time.md) is a different one.

## 6. Checks

The [integer checker](../../certificates/prime-birth/window_threshold.py) verifies the finite identities for 1,775 choices of $H,r$, including extremely large widths by a sparse polynomial calculation. It tests the lower-bound witnesses for every $3\le H\le73$ and $H\le W\le700$, a total of 47,073 cases. It directly compares both nonnegative records for smaller widths and verifies 500 additional synthetic lists, including modular arithmetic and unequal windows. Use Python 3.10 or later with assertions enabled.

~~~sh
python3 certificates/prime-birth/window_threshold.py
~~~

The [prospective test](predicting-the-recovery-edge.md) applies the $H=64$, $r=1$ formula to a fourth set of public detector files. The [results](a-fourth-burst-and-a-timing-prediction.md) compare it with direct enumeration and test two predictions for the shape of the lag counts. This mathematical argument and the code are for review, with no priority claim.
