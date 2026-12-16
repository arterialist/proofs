# Division gives the cost of measuring a staircase

**17 December 2026 · A minimax argument for review.** How many readings does it take to recover a hidden quantity that only goes up? Here the answer can be counted by dividing integers. The arithmetic is forced by what a single measurement can separate. The proof does not use RH.

## 1. An example with no formulas

Imagine a counter with 1,023 entries. Its value can rise from 0 to 2, in any number of jumps at any positions. A reading of any chosen entry is accurate to within 0.1 in either direction. We want a range at each position that definitely contains its value. Even a range of width 1.1 would tell us something.

* Choose all positions in advance and you need 1,023 readings. One jump could have happened just before, or just after, any position you skipped.
* Choose each position after seeing earlier answers and **ten readings suffice**. Start in the middle. A reading at least 1 puts the entire right half in $[0.9,2]$. A reading at most 1 puts the entire left half in $[0,1.1]$. Keep going in the remaining half. Ten readings are necessary even if the counter just jumps from 0 to 2. There are 1,024 possible cut positions, and exact answers in this subclass are binary.
* Want width 0.8 instead? The answer is **19**. Strip all factors of two from each index. Count those that finish at 1 or 3. They are the ten powers of two starting at 1 and the nine numbers $3,6,\ldots,768$ obtained by successive doubling.

The counting rule gives a **cost**, not the list of places to read. For instance, the first example can finish in the far right part of the record. Its queries then include many indices that are not powers of two. The fact that the rule uses two comes from splitting a line into a left and a right piece at each reading.

## 2. The precise question

Let $0\le h_1\le\cdots\le h_n\le A$. At each request for position $i$ receive a real $y$ with $|h_i-y|\le\tau$. There is no probability law. Repeated errors may be identical. A transcript consists of the positions chosen and the replies. Its width is the largest, over all positions, of the difference between the largest and smallest compatible values.

Compute the lower band at $i$ by taking the maximum of 0 and all $y-\tau$ from positions at or to the left of $i$. Compute the upper band by taking the minimum of $A$ and all $y+\tau$ at or to its right. On any consistent transcript these are two compatible sequences and give the exact width. Their midpoint is compatible and minimizes worst-case maximum absolute error, which is half the width.

We require width at most $w$ for every possible transcript. If $w\ge A$ the cost is zero. If $w<\min(A,2\tau)$ the task is impossible even with unlimited repetitions. Two constant sequences at distance $\min(A,2\tau)$ can return their common midpoint forever. For $2\tau\le w<A$ and positions chosen in advance the cost is $n$. It suffices to read every position. If any one is missed, two step functions with values 0 and $A$ can differ at just that position.

### Adaptive formula

Suppose $2\tau<w<A$. Write
$$
 k=\left\lceil\frac{A-w}{w-2\tau}\right\rceil,\qquad
 \operatorname{odd}(j)=j/2^{v_2(j)} .
$$

The optimal worst-case number of sequential readings is
$$
 \boxed{\ V(n,k)=\#\{1\le j\le n:\operatorname{odd}(j)<2k\}
       =\min_{t=0,1,\ldots}\left(kt+\left\lfloor n/2^t\right\rfloor\right).\ } \tag{1}
$$
Set $V(0,k)=V(n,0)=0$. For $w=2\tau<A$ the answer is $n$, including when $w=\tau=0$. The real-valued model matters here. If both the possible counters and replies are restricted to a coarse grid, some adversarial replies used below can be unavailable.

## 3. A splitting identity

For $i\ge1$ let $d_i(n)$ count the numbers $(2i-1)2^s\le n$, $s\ge0$. These counts decrease weakly with $i$. The first expression in (1) sums the largest $k$ counts. For a decreasing list of nonnegative integers with only finitely many positive terms, that sum equals
$$
 \min_{t\ge0,\ t\ \mathrm{integer}}\left(kt+\sum_i(d_i-t)_+\right).
$$
Every choice of $t$ gives an upper bound. Take $t$ between the $k$th and $(k+1)$st entries for equality. Removing the first $t$ elements of each doubling sequence leaves exactly the multiples of $2^t$. This gives the last expression in (1).

Place a query at relative position $p$ with $L=p-1$ entries to the left and $R=n-p$ to the right. Apply the same formula to the union of the two lists of counts. The best way to take $k$ entries from their union gives
$$
 \max_{0\le r\le k}\{V(L,r)+V(R,k-r)\}
 =\min_{t\ge0,\ t\ \mathrm{integer}}\left(kt+\lfloor L/2^t\rfloor+\lfloor R/2^t\rfloor\right).
$$
Since $L+R=n-1$, the floors sum to at least $\lfloor n/2^t\rfloor-1$. For $p$ the largest power of two at most $n$, equality holds whenever $2^t\le p$. A minimizer in (1) exists in that range when $n,k\ge1$. Indeed going from $t=\lfloor\log_2 n\rfloor$ to the next larger integer increases the objective by $k-1\ge0$, and later increases are positive. Consequently
$$
 V(n,k)=1+\min_{1\le p\le n}\max_{0\le r\le k}
 \{V(p-1,r)+V(n-p,k-r)\}. \tag{2}
$$
The indicated power of two is an optimal pivot for every $k\ge1$.

## 4. Why the noisy problem has this cost

For a gap of still unmeasured positions enclosed in a value range $[a,b]$, use its length $B=b-a$ and set
$$
 d=w-2\tau,\qquad k(B)=\max(0,\lceil(B-w)/d\rceil).
$$
A position already read has uncertainty at most $2\tau$.

**Upper bound.** Split a gap with $B>w$ at the power of two from §3. On reply $y$, use $[a,\min(b,y+\tau)]$ for its left subgap and $[\max(a,y-\tau),b]$ for the right. They contain all possibilities even when two valid noisy readings appear in the wrong order. Put $x=(y-a-\tau)/d$ and $z=(B-2\tau)/d$. The two new difficulties sum to at most $k(B)=\lceil z\rceil-1$. Indeed, when both are positive their sum is at most $\lceil x\rceil-1+\lceil z-x\rceil-1\le\lceil z\rceil-1$. If one is zero, the other cannot exceed the old difficulty by containment. By (2) and monotonicity in $k$, the sum of the costs over unfinished gaps drops by at least one per reading. Continue until all gaps have width at most $w$.

**Lower bound.** Even a strategy that chooses positions in arbitrary order can be forced to spend that many readings. Maintain an increasing list of replies in position order, with virtual endpoint replies $\tau,A-\tau$. Repeat an earlier reply if asked again. For a gap between replies $y_-,y_+$ the exact range for any unmeasured position there is $[a,b]=[y_--\tau,y_++\tau]$. Both extremes follow from the band formulas. Different positions need not attain their extremes together.

On splitting a positive-cost gap let $k=k(B)$, so $k<z\le k+1$. For any integer $r$ between 0 and $k$ the adversary can choose
$$
 r<x<z-k+r,\qquad y=a+\tau+dx .
$$
The new answer lies strictly between the old replies. The left and right gaps have difficulties exactly $r,k-r$ because $r<x<r+1$ and $k-r<z-x<k-r+1$. Choose $r$ to maximize their total cost in (2). The sum of costs drops by at most one, whatever the query. In a zero-cost gap any intermediate reply works. The entire transcript remains feasible, as seen for example by filling in monotonically through the replies. As long as the sum is positive some unmeasured position has width greater than $w$. This proves the lower bound. At $w=2\tau<A$ any strictly ordered replies between the virtual endpoints suffice to keep **every** unmeasured position above the target.

## 5. One strategy works at every stopping time

Keep a list of gaps with the inherited ranges from the upper bound. Choose a gap of largest range length, breaking ties arbitrarily, and use the pivot just proved optimal. The sequence of queries uses neither $k$ nor $w$. For each fixed $w>2\tau$, while any gap exceeds that target, the selected gap has positive cost for it. Ranges never increase. Thus the same running strategy meets every guarantee, including when the budget is chosen after measurements begin.

For $A>2\tau$ and integer budget $0\le m<n$ let
$$
 K_m=\max_{1\le t\le \lfloor\log_2 n\rfloor+1}
       \left\lfloor\frac{m-\lfloor n/2^t\rfloor}{t}\right\rfloor.
$$
From (1) this is the largest integer $k$ with $V(n,k)\le m$. The $t=0$ term would cost $n$, and a larger $t$ cannot help. Solving $k(A)\le K_m$ gives the exact minimax width
$$
 \boxed{\ W_m=2\tau+\frac{A-2\tau}{K_m+1}.\ } \tag{3}
$$
At $m=n$ the width is $2\tau$. If $A\le2\tau$ it is always $A$. A particular transcript can do better. The guarantee and matching lower bound at each budget need not use the same worst input at all budgets.

## 6. How this relates to known work

There is a close precedent for the number in (1). [Wang, Zhao and Chuah, Lemma 1](https://arxiv.org/pdf/1407.2283#page=4), using [Aigner and Schughart (1985)](https://www.sciencedirect.com/science/article/pii/0378375885900849), give the cost of nested exact tests for a known number of defective items. For $1\le k\le (n+1)/2$ their count on $n+1$ items with $k$ defects is exactly (1). In their notation put $\ell=\lceil\log_2((n+1)/k)\rceil-1$. They obtain $\ell k+\lceil(n+1)/2^\ell\rceil-1=\ell k+\lfloor n/2^\ell\rfloor$. To see that this minimizes (1), use $k2^\ell\le n<(2k)2^\ell$. The fall in the floor term on advancing one exponent is $\lceil\lfloor n/2^t\rfloor/2\rceil$, which crosses $k$ there.

In that problem counts are exact integers and each item has at most one defect. Our problem permits arbitrary real jumps, a continuous range of adversarial replies and a specified tolerance on every coordinate. The arguments of interest here are the two bounds for noisy readings, the interpretation by stripping factors, and the simultaneous stopping guarantee. No priority is claimed for these or for the shared numerical result. [Gaillard, Gerchinovitz and de Montbrun](https://arxiv.org/abs/2309.07530) study adaptive approximation for monotone functions with integrated loss. A single missed jump at one point matters in our worst-coordinate criterion.

## 7. Verification and limits

Run `python3 certificates/prime-birth/ordered_uncertainty.py`. The [standard-library program](../../certificates/prime-birth/ordered_uncertainty.py) includes a usable query schedule and the following checks.

* It exhausts every pivot and split of (2) for $1\le n\le120$, $1\le k\le24$. All 2,880 entries agree with the count by division, the minimum in (1) and the cost at the power-of-two pivot.
* A different game engine enumerates possible integer-valued signals and branches on all possible integer sensor replies. It uses no assumption that the replies are ordered. At $n=5,A=14,\tau=1,w=6$ it searches 23,905 states for 11,628 signals. The exact answer is four readings, as in the continuous problem. At $n=6,A=3,\tau=1,w=2$ the grid needs three while the continuous problem needs six. Restricting both the underlying levels and replies can make a real difference.
* It checks 73,920 prefixes of actual query paths on all 462 nondecreasing integer sequences of length five from 0 through 6 with all 32 assignments of noise $\pm1$. The exact bands always include the truth and meet (3). The proof covers continuous values and errors.

A use case would be querying a stored cumulative measurement where each read is expensive. A physical process that changes during the reads, permits only forward access, or violates the stated monotonicity needs a separate model. A standard raster scan already in memory becomes no cheaper to acquire by inspecting fewer entries afterward. The prime staircase has more structure than an arbitrary increasing record, and RH alone does not supply a cheap query device.
