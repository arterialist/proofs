# How two remainders locate two events

**17 December 2026 · An arithmetic design and a second replay on NASA data.** We are testing a restriction on the measuring instrument. It can supply a running total up to any requested time. A different device that can send a stored event list has a substantial advantage.

## What happened on the second burst?

We [fixed the prediction, controls and overflow rule](https://github.com/arterialist/proofs/blob/568ee5bbfc7d152c1856578d67a9a6a88d9030fb/building-blocks/successor-and-division/a-second-test-of-the-event-counter.md) after developing the method on GRB 170817A and before reading event times for GRB 090510. We predicted fewer than 80 requests to the new counter for every 100 requests to the [linear one](an-instrument-for-sparse-events.md) on the second sample. We needed **72.11**. Both use one 28-bit word per answer.

| Result across detectors n1, n2 and n5 | GRB 170817A, development | GRB 090510, second sample |
| --- | ---: | ---: |
| 32.768 ms frames | 24,003 | 29,703 |
| Time tags, including background | 872,114 | 1,327,927 |
| Repeated ticks beyond the first | 2 | 3 |
| Peak occupancy of a frame | 116 | 95 |
| Frames exceeding capacity 128 | 0 | 0 |
| Missed, moved or extra tags | 0 | 0 |
| Ordinary count requests, 8 bits each | 7,800,052 | 11,492,787 |
| Linear requests | 872,114 | 1,327,927 |
| Two-remainder requests | 634,523 | 957,604 |
| New method used fewer / equal / more requests than linear, in frames | 23,959 / 26 / 18 | 29,695 / 3 / 5 |
| Longest chain of dependent rounds, new / linear | 14 / 10 | 14 / 10 |

The two-remainder method took **27.89% fewer requests** than the linear method on the second sample. It can still take longer if many addresses can be queried in parallel. Splitting a frame into two known groups lets us request the two next partitions simultaneously. The longest chain counts such dependent rounds, including the root. It was longer with two remainders. A complete binary split by ordinary counts takes 15 rounds on any nonempty frame here.

## Why two remainders work

Time advances by one tick. Divide the tick number by $q$ and write $j=qb+x$, where $b$ is a block number and $x$ the position within the block. Use an odd prime $q$ and at most $q$ blocks, with the final block possibly short. A prefix stores three numbers
$$
 (r,A,B)=\left(\text{event count},\ \sum x\bmod q,\ \sum(x^2+b)\bmod q\right).
$$
Subtract two prefixes component by component to get an interval. Reduce the last two differences modulo $q$. Only one word needs to be read at a cut since both outer endpoints are known.

* **One event anywhere.** Its position within its block is $A$. Its block number is the remainder of $B-A^2$ on division by $q$. This recovers a singleton even across many blocks.
* **Two events in one known block.** Write their positions as $x,y$. We know $x+y$ and $x^2+y^2$ modulo $q$, so we know
  $$
  (x-y)^2\equiv 2(B-2b)-A^2\pmod q.
  $$
  A table of the squares of $0$ through $(q-1)/2$ gives the difference up to sign. The half-sum and half-difference modulo $q$ give the two positions in some order. Division by two here is multiplication by $(q+1)/2$ followed by taking a remainder. A zero difference recovers a repeated timestamp.
* **Many events.** Start by querying the whole frame. Split a group of several blocks in half by number of blocks, rounding the left size down. Split a single block in half by number of slots. Stop whenever the previous rules apply or the interval is empty or down to a single slot. Every subdivision reduces length, proving termination and exact recovery by induction. Storage and decoding are digital. A bit error is outside the guarantee.

For example take $q=7$. In block 1 the two slots 8 and 12 have local positions 1 and 5. We get $A=6$ and $B=0$. The squared difference has remainder 2. The two differences are 3 and 4 modulo 7, each the negative of the other. Combining either with 6 recovers 1 and 5 up to order. Holding the count and the position sum alone would also allow slots 9 and 11.

An extra constraint has disappeared because we chose the modulus carefully. Over a prime modulus, equal squares imply equality up to sign, since a product can vanish only if one factor vanishes. Over modulus 8, pairs $(0,4)$ and $(2,2)$ have the same count and both of the same remainders. This design would fail.

In the replay $q=1367$, with 12 blocks covering 16,384 slots. Pack the numbers as $(rq+A)q+B$. There are at most $129q^2=241{,}060{,}881$ possible words, below $2^{28}-1$. Reserve the all-ones word for an overflow. The completed count at the end of the frame is tested first. These guarantees address the capacity of the counter. They do not rule out losses before an event reaches the archived files.

## What is optimal about the arithmetic?

One useful limit concerns **the two remainder fields**, which together have $q^2$ states. We assume that event labels are added in an abelian group of this size, with a separate count. Identifying any singleton needs a different label per slot. The displayed rule attains all $q^2$ different labels if we take a full grid of $q$ blocks of size $q$.

For a known block, suppose a set $S$ of $s$ labels identifies all unordered pairs, allowing repetitions. All $s(s-1)$ ordered differences of distinct labels have to be different. Indeed $x-y=z-w$ implies $x+w=z+y$, and pair identification forces $(x,y)=(z,w)$ for nonzero differences. Hence $s(s-1)\le q^2-1$, which gives $s\le q$. The rule attains this second limit at the same time.

There is also a structural explanation for the block shift. Suppose we use a block of size $q$ satisfying the pair condition, and require $q$ translates of it to fill the whole group without overlap. There are exactly $q$ elements in
$$
 D=\{0\}\cup\big(G\setminus(S-S)\big).
$$
All differences of the translations $T$ must be in $D$. After a common shift of $T$ we may assume $0\in T$. Then $T\subseteq T-T\subseteq D$ and all three sets agree by size. So $D$ must be a subgroup. Conversely, if $D$ is a subgroup, translating $S$ by all of $D$ gives disjoint copies and therefore fills $G$. For the parabola $(x,x^2)$ the missing nonzero differences are exactly those with first coordinate zero. The block number in the second coordinate makes use of all of them.

This is the classical [Sidon set construction over a finite field](https://arxiv.org/pdf/1003.3576#page=2) with a block label and an adaptive prefix protocol. Related work studies [sparse summaries of data streams](https://www.cse.iitk.ac.in/users/sganguly/podsrevision.pdf) and [compressed timing measurements in lidar](https://arxiv.org/abs/2102.08732). Our counts do not prove fewest possible queries over all protocols, or optimality across all 28-bit formats. The linear method's worst-case lower bound is specific to its own response.

## Is it worth building?

| Bits per event | Development | Second sample |
| --- | ---: | ---: |
| Ordinary count, fixed 8-bit words | 71.551 | 69.237 |
| Linear, fixed 28-bit words | 28.000 | 28.000 |
| Two remainders, fixed 28-bit words | 20.372 | 20.192 |
| Ordinary count plus 14-bit request address | 196.765 | 190.403 |
| Linear plus address | 42.000 | 42.000 |
| Two remainders plus address | 30.558 | 30.287 |
| Ordinary count, reply width adjusted to the parent count | 11.255 | 10.946 |
| Linear, rank among possible replies | 11.625 | 11.317 |
| Stored list of 14-bit ticks and 8-bit frame count | 14.220 | 14.179 |
| Stored list of gaps, Rice code | 10.574 | 10.224 |
| Same compressed list, rounding each frame up to 28-bit words | 10.952 | 10.528 |

Only the rows labeled with addresses charge for requests. Codes with adjusted widths use the [earlier rules](an-instrument-for-sparse-events.md#3-how-reply-widths-were-counted). A Rice code stores a gap $d$ by dividing it by $2^k$, writing the quotient as that many ones followed by a zero, then the remainder in $k$ bits. Each frame begins with an 8-bit count. If nonempty it has a 4-bit choice of $k$ minimizing the total across $0,\dots,14$. Each first gap starts at zero and the rest are the differences between successive times. This handles ties. The program forms and decodes the actual bit strings.

The compressed list takes 341,126 and 499,301 words respectively, including padding. Even an uncompressed list uses fewer bits than fixed-width two-remainder replies. If the device already stores each time tag and can send the list, **use a list**. A naive memory of 16,384 independent 28-bit prefixes would cost 458,752 bits per frame, compared with 1,800 bits for a capacity-128 list plus count. The arithmetic alone cannot justify such a memory. A reasonable use would require a running-total interface for other reasons, relatively expensive serial accesses, and a way to maintain the richer sums at modest additional cost. We have not established those engineering conditions.

This experiment grew out of [measuring changes in a prime count](a-reading-for-each-new-direction.md). The application uses remainders, squaring and addition. It requires no Riemann hypothesis. We tested neither power use nor speed on an actual detector, and inferred no new property of the bursts.

## Reproduction

The files are in the [2009](https://heasarc.gsfc.nasa.gov/FTP/fermi/data/gbm/bursts/2009/bn090510016/current/) and [2017](https://heasarc.gsfc.nasa.gov/FTP/fermi/data/gbm/bursts/2017/bn170817529/current/) NASA archives. See the discovery notices for [GRB 090510](https://gcn.nasa.gov/circulars/9336) and [GRB 170817A](https://gcn.nasa.gov/circulars/21520). All six TTE files are version 00. The [reader](../../certificates/prime-birth/paired_time_tags.py) checks their digests, FITS time conventions and ordering. It rounds offsets from trigger to ticks of two microseconds, keeping all rows for each detector. It compares the sorted multisets exactly. Neither the energy channels nor fractions of a tick are in the target. The maximum distance to a tick is under 0.042 tick in the first sample and 0.013 tick in the second.

Use Python 3.10 or later without optimization. No third-party modules are required.

~~~sh
python3 certificates/prime-birth/paired_time_tags.py /tmp/fermi --fetch --check > /tmp/paired.csv
cmp /tmp/paired.csv certificates/prime-birth/paired_time_tags.csv
~~~

The [six score rows](../../certificates/prime-birth/paired_time_tags.csv) include all the measures in the [plan](a-second-test-of-the-event-counter.md). The hybrid fallback charges one overflow signal, a 32-bit count and 14 bits per time in each overflowing frame. These charges were zero on the two samples. The optional checks cover 157,301 small multisets, all 935,028 pairs in a full block, all 16,384 singleton positions and seven boundary cases. The first replay also reproduced byte for byte after the FITS reader was extended. This is a software check and a small, self-administered prediction test, without independent review.
