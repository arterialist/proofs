# What division can recover about time

**17 December 2026 · A proposed inverse problem and a replay on public detector records.** We want to know how often a pulse of one kind occurs, say, four ticks after a pulse of another kind. We can count events inside time bins and form products when the bins are merged. How much of the timing pattern can survive?

Here is the short answer. If we can shift the bin boundaries through **all** their starting positions, each merger measures a difference between two numbers, one associated with each bin width. Connecting the widths gives back the counts of pairs at every short separation. A missing prime width can break the chain. On three public Fermi files, a program recovered all **378** requested counts exactly from these differences.

There is an important cost. This example uses 2,079 placements of the bin boundaries per file. One coarse stream recorded at one alignment does not give these readings. This is an experiment in what the summaries retain. It need not beat direct counting when the timestamps are available.

## 1. What is measured

Use two finite, nonnegative integer sequences $x_t,y_t$ on whole-number ticks $t$, zero outside the recording. They can overlap. The example uses pulses in one energy channel and all pulses in the same detector. The target is
$$
 P_d=\sum_t x_t y_{t+d},\qquad 1\le d<D.
$$
It counts ordered pairs at a positive lag. Interchange the streams to count the other direction. Multiple events per tick are allowed. There is no stationarity or independence assumption.

For an edge $h\mid k$, $h<k\le D$, form bins of width $k$, each partitioned into $k/h$ children of width $h$. Inside each parent do the following.

* Keep the counts of $x$ and $y$ events in every child.
* Multiply the $x$ count of each child by the $y$ count of every **later** child and add all the products.
* Sum over parents and average over the $k$ offsets of the common bin origin, including partial bins at both ends with zeros outside the record.

Call this average $A_{h,k}$. No order within a child enters. We use the integer $N_{h,k}=kA_{h,k}$ as well.

For one pair of events three ticks apart, consider a two-bin merge from width 3 to width 6. Of six possible alignments, three put the events in the same parent. They always occupy different children there. Thus the contribution is $3/6$. For a pair one tick apart the contribution is $5/6-2/3=1/6$. A pair simultaneous on the recorded clock contributes zero.

## 2. Exact inversion

Let $F_0=F_1=0$ and for $j\ge1$ put
$$
 F_j=\sum_{1\le d<j}(j-d)P_d,\qquad U_j=F_j/j.
$$
Counting placements for each individual pair gives
$$
 \boxed{\ A_{h,k}=U_k-U_h,\quad
 N_{h,k}=F_k-(k/h)F_h,\quad
 P_j=F_{j+1}-2F_j+F_{j-1}.\ } \tag{1}
$$
Indeed the fraction of placements putting both in a bin of width $k$ is $(1-d/k)_+$. The fraction in the same child is $(1-d/h)_+$ since the child alignment cycles uniformly. One event is earlier, so being in the same parent and different children gives the directed product precisely. Summing the difference proves the first two formulas. Each ramp $(j-d)_+$ has second difference one at $j=d$ and zero elsewhere, giving the last formula.

A fixed weighted sum at each width losing its individual lag labels is familiar from [triangular averaging in photon correlators](https://pmc.ncbi.nlm.nih.gov/articles/PMC4185060/#sec2). Our question concerns recovering exact finite-record counts from a particular collection of such sums. A standard multi-tau instrument does not in general supply the whole collection.

### Which measurements suffice?

Draw an undirected graph on widths $1,\ldots,D$ with the available edges. We observe the differences in (1) with known signs. The following assertions hold for unrestricted records.

1. Every lag is recoverable exactly if and only if the graph is connected.
2. Lag $j$ alone is recoverable if and only if the positive members of $\{j-1,j,j+1\}$ lie together in one component.
3. Suppose we can merge at most $R$ children at once and have every such edge. The component label of $k$ is what remains after removing all its prime factors at most $R$, including repetitions. A lag is identifiable exactly when all its positive neighboring indices above have **only** prime factors at most $R$. All lags require $R$ at least the largest prime through $D$.

For the first two statements differences determine $U$ up to an added constant on each disconnected component, with $U_1$ fixed. Adding a common constant cancels from $(j-1)U_{j-1}-2jU_j+(j+1)U_{j+1}$. For $j=1$ omit the zero term. No nonempty proper subset of these coefficients sums to zero. Hence splitting the positive indices gives a nonzero change by shifting some component away from 1.

Such changes are real ambiguities even with counts. Take integer constants, multiply by the indices to get integer changes in $F$ and use (1) to get signed integer changes in $P$. Its positive and negative parts give two nonnegative histograms. Either can be realized with one $x$ event at zero and $P_j$ events of type $y$ at each $j$. Alternatively, use separate isolated pairs spaced more than $2D$ apart so that each tick has at most one event. Thus there is no hidden consistency condition rescuing the missing measurement.

For the third statement, dividing by any allowed ratio preserves the label. Repeated divisions by small primes connect each vertex to its label. If the consecutive indices have the same label it divides two consecutive positive integers, so is 1. For example, merging only in pairs connects 1, 2, 4, 8 and so on. It leaves 3, 6, 12 and so on in a different component. At upper limit $D$, a prime $p>D/2$ can attach only by the direct merge $1\to p$.

This is how multiplication and division reappear inside an experiment about addition of counts. There are other measurements that do not impose this graph. A prime is indispensable **under the specified rules**.

## 3. Precision, erasures and the common period

### Integer arithmetic can avoid a large denominator

For integer data, $A_{h,k}$ is on the grid $1/k$. A common denominator representing every possible reading exactly must be a multiple of $L=\operatorname{lcm}(1,\ldots,D)$ on the full graph. In fact one pair at lag $k-1$ gives the reading $1/k$ on any edge ending at $k$. A tree with one such edge at every $k$ is enough. The log of $L$ is the prime-power count $\psi(D)$, whose deviation from $D$ is controlled by [RH](https://math.mit.edu/~drew/shortgrh/).

There are two cheaper options for **decoding**.

* Round each reading to the nearest multiple of $1/D$. Multiplication by $k$ and nearest-integer rounding give $N_{h,k}$ back exactly. For $k<D$ the error before this last rounding is less than half. For $k=D$ the original reading is on the grid. More generally, unknown errors strictly less than $1/(2D)$ are harmless. This worst-case radius is sharp. One extra pair at lag $D-1$ changes only edges ending at $D$, each by $1/D$. Their midpoint could correspond to either record. A fixed nearest-rounding grid with integer denominator less than $D$ also fails on some number of such pairs, by counting how many different grid points are available over long intervals.
* For a tree with one incoming edge at each $k>1$, keep $N_{h,k}$ **modulo** an integer $B$. Compute $F_k=N_{h,k}+(k/h)F_h$ in increasing order and take the second differences, all modulo $B$. This recovers every $P_d$ modulo $B$ with no coprimality condition. If the counts are known to be in $[0,B-1]$ the recovery is exact. Without that promise a count and that count plus $B$ are indistinguishable. A saturating counter that stops at its maximum is different.

### What the fractional parts remember

On the full graph or any connected subgraph, the possible vectors of fractional parts, under addition modulo one, form a group isomorphic to
$$
 \bigoplus_{j=2}^D \mathbb Z/j\mathbb Z .
$$
Indeed the map from $(P_1,\ldots,P_{D-1})$ to $(F_2,\ldots,F_D)$ is integer triangular with diagonal ones and integer inverse. Each $U_j$ modulo one can take any of $j$ values independently. Negative inputs can be made nonnegative by adding suitable multiples of $L$ to individual counts without changing the fractional parts. Differences on a connected graph preserve the entire vector because $U_1=0$.

Thus the number of distinct fractional records is $D!$ and the smallest common multiple killing the group is $L$. The number of records grows at **every** step, while the common period increases only at a prime power. On a disconnected graph divide the group size by
$$
 \prod_{\text{components }C}\gcd\{j:j\in C\}.
$$
This is the size of the kernel. Each invisible common shift on $C$ must belong to every grid of denominators $j\in C$, giving precisely that many choices. This can leave all fractional data identifiable even as whole counts remain ambiguous.

### Loss or corruption of individual edges

For a connected graph let $\lambda$ be the smallest number of edges whose removal disconnects it. The minimum number of **exact readings** in which two different histograms can differ is $\lambda$. Indeed the difference of potentials must be nonconstant. The edges leaving any one level set all change. Conversely a constant shift on one side of a minimum cut away from 1 changes exactly that cut, and can be realized by the preceding integer construction. Therefore $f$ arbitrary substitutions and $s$ known erasures are uniquely correctable in every case exactly when $2f+s<\lambda$. This follows by comparing two possible records, or by hiding up to $s$ differing entries and splitting the rest between two possible corruptions. The full graph has leaves at primes above $D/2$, so its minimum distance is only one.

### A sharp bound on a single real-valued answer

Allow real nonnegative pair weights instead. Suppose the independent error limits for readings are $\tau_e\ge0$. Let $d$ be shortest-path distance in the connected graph using these lengths. The worst-case absolute error of an optimal estimate of $P_j$ is exactly
$$
 (j-1)d(j,j-1)+(j+1)d(j,j+1), \tag{2}
$$
omitting the first term for $j=1$. To attain the upper bound sum the signed readings on shortest paths out of $j$ to the neighboring indices and combine the two differences with the displayed weights. For sharpness, use the potential $v_i=d(j,i)-d(j,1)$. Its edge differences have size at most $\tau_e$, it vanishes at 1 and its second difference after multiplying by the indices gives (2). Add and subtract this perturbation from a large positive histogram and report the midpoint readings. No estimator can tell the two possibilities apart. Real nonnegative histograms are realized by weighted events as above.

## 4. What survives for groups of three or more?

Pick distinct events in an unordered group with any prescribed counts of different labels. For each parent count eligible groups inside it and subtract those wholly inside any one child. This can be done using products of binomial coefficients of label counts. A group is seen by its **span**, the latest tick minus the earliest. For a fixed group of span $d>0$, the same fraction $(1-d/k)_+-(1-d/h)_+$ applies. Thus (1) recovers the entire histogram of positive spans for each label composition. Groups of span zero cancel.

These are higher-order arrays of measurements, or tensors. Their limitation is visible with three events. The configurations $(0,1,5)$ and $(0,4,5)$ have the same span. No amount of refining this particular span statistic tells where the middle event lay. Ordered measurements or further information are needed to recover that detail.

## 5. Replay on GRB 211211A

We reused the three files from the [test of recording direction](a-test-of-time-direction-in-detector-records.md) and the previously identified channel 127. This additional experiment has no unseen-data claim. Each file contains all recorded events, including background. One tick is two microseconds.

For each parent $k=2,\ldots,64$ use the child width $h=k/p$ for the smallest prime factor $p$ of $k$. The [encoder](../../certificates/prime-birth/merge_bins.cpp) actually forms child counts for every offset. It sums both orders of the product. A [separate decoder](../../certificates/prime-birth/pair_merge.py) sees only 63 numbers per direction. The script reconstructs from exact sums, from averages rounded to $1/64$, and from the low eight bits of each sum. It compares all three answers with direct enumeration of event pairs.

| File | Pairs after a channel 127 pulse, lags 1–63 | Pairs before | Largest one-lag count | Largest integer sum over offsets |
| --- | ---: | ---: | ---: | ---: |
| n1 | 8,539 | 8,982 | 172 | 256,861 |
| n2 | 9,713 | 10,295 | 197 | 297,350 |
| n5 | 3,132 | 3,542 | 77 | 104,115 |

All **378** one-lag counts agreed. In 352 of the 378 input sums the value was at least 256. The eight-bit reconstruction worked because the **outputs** were all below 256. We checked this after examining the data. There is no guarantee for a new, brighter recording. A direct array of eight-bit lag counters would also suffice on these data.

| Recorded separation in microseconds | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before | 48 | 310 | 366 | 392 | 384 | 400 | 385 | 375 |
| After | 0 | 0 | 0 | 0 | 52 | 336 | 379 | 363 |

Across all files there were 1,116 directed pairs before and none after at lags of 2 to 8 microseconds. The first populated lag after was 10 microseconds. The [Fermi instrument study](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2009JA015242) describes a nominal 10.4 microsecond dead time after overflow pulses. Recorded ticks round time. This table alone does not measure the exact electronic delay or a property of the burst source. The earlier 519 figure used a different question, whether a particular adjacent four-microsecond bin was occupied, with only one fixed alignment.

The [complete table](../../certificates/prime-birth/merge_averages.csv) attaches to output lag $j$ the reading at parent $j+1$. The decoder also uses earlier readings. To reproduce with Python 3.10 or later and a C++17 compiler, use assertions and the [NASA archive](https://heasarc.gsfc.nasa.gov/FTP/fermi/data/gbm/bursts/2021/bn211211549/current/).

~~~sh
clang++ -O3 -std=c++17 certificates/prime-birth/merge_bins.cpp -o /tmp/mergebins
python3 certificates/prime-birth/pair_merge.py /tmp/fermi --exe /tmp/mergebins --fetch > /tmp/merges.csv
cmp /tmp/merges.csv certificates/prime-birth/merge_averages.csv
~~~

Without arguments the Python program checks literal bin counts on 729 short records, including tied and negative times, 1,800 synthetic integer vectors, all 4,096 subgraphs through 8 and every merger cap through 64. The replay adds ten comparisons of the C++ encoder with separate literal Python histograms. The algebra and interpretation are offered for review. No hardware benchmark or priority claim is intended.
