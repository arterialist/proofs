# Can a detector report where events happened with fewer requests?

**17 December 2026 · A proposed instrument model, a proof and a software replay.** A routine that [read the prime staircase](a-reading-for-each-new-direction.md) used the size of each jump to tell where it happened. This raises a design question. If we control the size of the jump in a counter, can we recover every timestamp, even when two events occur at the same time?

## 1. Result in plain terms

In a replay of three Fermi detector files, a simulated reader recovered the full list of **872,114 time slots including repeated entries**. It needed 872,114 requests for weighted running totals. A reader using ordinary counts and binary subdivision needed 7,800,052 requests. Each weighted answer is richer.

| Replies for the same times | Requests | Bits in replies per event |
| --- | ---: | ---: |
| Weighted running total, fixed 28-bit words | 872,114 | 28.000 |
| Ordinary running count, fixed 8-bit words | 7,800,052 | 71.551 |
| Weighted, send only the rank among possible replies | 872,114 | 11.625 |
| Ordinary, adjust the reply width to the possible counts | 7,800,052 | 11.255 |
| Send the 14-bit slots directly with a count per frame | One list per frame | 14.220 |

The weighted method used **8.94 times fewer requests** than binary subdivision. Its shorter reply format still took 3.29% more bits than the shorter count format. Addresses, synchronization, computation, buffering, noise mitigation and energy are outside the bit comparison. More sophisticated coding could change the result.

**Where could this help?** A device might provide random access to accumulated measurements, with a high fixed cost per access. The time budget may then favor a small number of richer answers. A cheap local event logger that can send a list already solves a different, easier problem. Given actual archived timestamps, just use them. This replay creates a test input for a possible reader. It did not make a better observation of a burst or improve a spacecraft.

## 2. A counter that remembers position

Take $n\ge2$ slots numbered $0$ through $n-1$ and at most $M\ge1$ events. There may be several at one slot. Instead of adding one unit at every event, add
$$
 C+j\quad\text{at slot }j,\qquad C=(M-1)(n-1)+1.
$$
A query returns the accumulated weight through any chosen slot. Each reply may be in error by strictly less than **one quarter of one weight unit** in either direction. The starting value is zero.

For example, take eight slots and capacity three. Then $C=15$. Events at 1, 5 and 6 give a total of $57=3\cdot15+12$. The answer tells us there were three events and their mean position was 4. Ask for the running total through 4. The answer 16 locates the first event at 1. The remaining two total 41, with mean 5.5. One more request through 5 separates the last two events.

### Why this always works

The difference of the two measured endpoint totals is within half a unit of the exact interval weight. Round that difference to the nearest integer $D$. If $r$ events in the interval have position sum $S$ then $D=rC+S$. Hence
$$
 r=\min(M,\lfloor D/C\rfloor),\qquad S=D-rC.
$$
For $r<M$ we have $S\le(M-1)(n-1)<C$. For $r=M$ the cap is essential.

* Ask for the whole frame total. If an interval has no events, stop. One event is already located by $S$.
* For two or more, put $p=\lfloor S/r\rfloor$. When the average equals an endpoint, all events are there. Otherwise request the prefix through $p$.
* At least one event is at or to the left of the cut. If none are to the right, all must equal $p$ because the mean is at least $p$. In every other case both sides contain events, and we recurse using their endpoint readings.

Let $k$ be the number of distinct occupied slots, $r$ the count with repeats. A nonempty frame needs one initial request, $k-1$ cuts with two nonempty children and at most one final test per multiply occupied slot. This is at most $r$ requests, with equality for distinct slots. An empty frame costs one request. The included code allows equal timestamps.

There is a matching worst case when $3(M-1)\le n-1$. Exactly as in the [unknown-event lower bound](a-reading-for-each-new-direction.md#when-is-one-per-event-necessary), place $M$ events three slots apart. Moving two adjacent ones inward by one slot each preserves their combined weight **exactly**. Without a query ending between them the two patterns are indistinguishable. The $M-1$ disjoint gaps and the possibility of deleting the last event require $M$ requests in total. This lower bound applies to this linear response and prefix access. It does not apply to arbitrary readout designs.

### What the precision costs

For $n=16{,}384$, $M=128$, the offset is 2,080,642 and full scale is 268,419,200. The clean total fits in 28 bits. A quarter-unit error is less than a billionth of full scale. An exact digital accumulator can meet the arithmetic requirement subject to capacity. Assuming that precision of an analog detector would be unjustified. An error bound on each running total is stronger than a bound on each individual contribution. Errors that accumulate can violate it.

The high precision has an elementary explanation. Normalize weights to the interval $[1,2]$. Suppose one wants the following two margins to be at least $\delta$ for an interval decoder.

* Distinct positions have weights at least $\delta$ apart.
* For consecutive counts $r,r+1$ up to $M$, the largest total for $r$ is at least $\delta$ below the smallest total for $r+1$, allowing repeats.

Writing $a,b$ for the smallest and largest weights gives $b-a\ge(n-1)\delta$ and $Ma-(M-1)b\ge\delta$. Therefore
$$
 \delta\le \min\left(\frac1{n-1},\frac{2}{M(n-1)+1}\right).
$$
For $M\ge2$ scaling our weights so the largest is 2 attains this bound. The smallest is at least 1, and the last count gap is exactly one scaled unit. For $M=1$, equally spaced weights from 1 to 2 suffice. These are limits for this requirement on interval margins. They leave room for other decoding rules.

## 3. How reply widths were counted

For ordinary counts we ask for the total, then bisect any nonempty interval until it is a single slot or empty. If the parent has $r$ events the count at left can take $r+1$ values. Charge $\lceil\log_2(r+1)\rceil$ bits. For the initial total use $M$ in place of $r$. This is the power-of-two subdivision of the [ordered search](division-and-the-cost-of-a-reading.md), allowing several events at one position.

For the weighted counter assume both ends of the communication link know the previous exact replies, as they would with an exact accumulator or with local rounding. A parent with $r$ events, moment $S$ and bounds $[l,u]$ splits at $p=\lfloor S/r\rfloor$. If $a$ events land on the left, the possible sums of their positions form the integer interval
$$
 \left[\max(la,S-u(r-a)),\ \min(pa,S-(p+1)(r-a))\right].
$$
Indeed every integer between the extreme sums of repeated positions in a consecutive interval is attainable, by distributing increments starting at the left endpoint. Intersecting the two sides gives this range. Include only nonempty ranges for $1\le a\le r$. Order the pairs first by count then by sum. With $Q$ possibilities send the rank in $\lceil\log_2 Q\rceil$ bits. The root has $\sum_{r=0}^M(1+r(n-1))$ possibilities. The program actually forms and decodes the ranks and totals these lengths. It does not transmit a bitstream. This accounting assumes that the device can compute the rank. It changes how many bits an interface could return, not the precision of the accumulator.

The primary run gives 10,138,629 bits with weighted ranks and 9,815,703 bits with variable-width ordinary counts. In a simplified cost model with one common fixed charge per request plus one charge per bit, the break-even fixed charge equals the cost of $322{,}926/6{,}927{,}938=0.04661$ bits. This tiny number is a consequence of a large difference in access counts. A more expensive weighted circuit, access in parallel or a local computation of the whole list would change the comparison. No latency or energy was measured.

## 4. The replay

The [NASA detection notice](https://gcn.nasa.gov/circulars/21520) identifies GRB 170817A with trigger 170817529. The [public archive](https://heasarc.gsfc.nasa.gov/FTP/fermi/data/gbm/bursts/2017/bn170817529/current/) contains [Fermi Gamma-ray Burst Monitor time-tagged events](https://fermi.gsfc.nasa.gov/ssc/data/access/gbm/gbm_data_products.html). We use all rows of three version 00 files, detectors n1, n2 and n5. These include background. They cannot all be attributed to the astrophysical source.

The FITS time column has zero point equal to the trigger. Round its stored offset to the nearest two microseconds. The largest departure is below 0.042 of a tick. Sort within detector by the given time order, preserving every row. The target is the resulting integer multiset per detector. Energy channels and sub-tick offsets are excluded. Divide the ticks into equal frames aligned at zero, including partially covered first and last frames. The frame sizes and capacities were chosen **after inspecting occupancy**. This is a replay, with no fitted prediction of new data.

Simulate requested running sums using the file as the source of truth. Add $+0.24$ or $-0.24$ unit according to the parity of the requested index, using integer hundredths. Compare the reconstruction with the exact list in every frame. The ordinary baseline gets perfect counts. No windows are censored. A capacity violation would stop the program.

| Slots per frame | Capacity | Frames | Empty | Largest count | Weighted reads | Ordinary reads | Ranked bits/event | Variable count bits/event |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4,096 | 64 | 96,003 | 19 | 52 | 872,133 | 7,800,046 | 11.867 | 11.388 |
| 16,384 | 128 | 24,003 | 0 | 116 | 872,114 | 7,800,052 | 11.625 | 11.255 |
| 65,536 | 256 | 6,003 | 0 | 247 | 872,114 | 7,800,058 | 11.608 | 11.244 |

Each setting uses the same 287,786, 273,583 and 310,745 rows. Two pairs share ticks in their respective detectors. All three runs retrieved every tick including the ties. They are three partitions of the same source records, not three independent data sets.

### Reproduction

The [program](../../certificates/prime-birth/time_tag_readout.py) uses Python 3.10 or later and the standard library. It checks file digests and the FITS layout. The optional small test checks all timestamp multisets in two to nine slots at capacities 1, 2, 3 and 6, for both signs of the alternating error pattern, totaling 24,820 runs. The [per-detector table](../../certificates/prime-birth/time_tag_scores.csv) includes every configuration.

~~~sh
python3 certificates/prime-birth/time_tag_readout.py /tmp/fermi --fetch --self-check > /tmp/tags.csv
cmp /tmp/tags.csv certificates/prime-birth/time_tag_scores.csv
~~~

The relevant traditions include [sparse signal sampling](https://bigwww.epfl.ch/publications/vetterli0201.html), [counting by nested tests](https://arxiv.org/pdf/1407.2283#page=4) and [centroid calculations in photon detectors](https://pubmed.ncbi.nlm.nih.gov/41885595/). The experiment is a proposed application of the elementary readout principle. The physical instrument, its error budget and its performance relative to actual event loggers remain untested.
