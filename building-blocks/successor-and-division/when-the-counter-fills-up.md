# When the event counter fills up

**17 December 2026 · A retrospective stress test.** The earlier [two-remainder counter](how-two-remainders-locate-two-events.md) succeeded on two triggers. The [third burst](a-test-of-time-direction-in-detector-records.md) exposed a problem. A large fraction of the recorded events occurred during short intervals where the original device could not give a complete answer. We use the original time slots, frame duration and three detector IDs throughout.

## 1. What the original reader would lose

| GRB 211211A detector | Frames | Peak count | Frames over 128 | Events in those frames |
| --- | ---: | ---: | ---: | ---: |
| n1 | 18,751 | 778 | 271 | 71,052 |
| n2 | 18,751 | 1,587 | 916 | 286,992 |
| n5 | 18,751 | 416 | 108 | 23,332 |
| Combined | 56,253 | 1,587 | 1,295 | 381,376 |

Only 2.30% of the frames exceeded the original capacity, but they contain **14.12% of the events**. The first design flags the full frame as unreliable. The table counts all events affected by this rejection, including those arriving before the limit. A system that simply drops the excess would have a different loss. Neither policy was applied by the spacecraft. The counts come from a simulation on files that already exist.

## 2. Two fixes with 28-bit replies

**Allow a higher count every time.** Take $q=359$ and capacity 2,048. Then $2049 q^2<2^{28}-1$, and $q^2$ exceeds 16,384. The [same argument](how-two-remainders-locate-two-events.md#why-two-remainders-work) for locating one event anywhere and two within a block still works. But there are many more blocks. This is a direct alternative if no extra storage or query type is available.

**Keep a short record of wraps.** Keep $q=1367$ and the two remainder sums $A,B$ of the original design. In the main word count modulo 129. Write down the position of each 129th event, including repeated positions if necessary. The device can now answer two distinct questions about a prefix.

* The main answer is $((r\bmod129)q+A)q+B$, where $r$ is the true prefix count.
* An extra answer, available when requested, is the number of wraps in the prefix, $\lfloor r/129\rfloor$. This is the number of stored wrap positions before the requested endpoint, using half-open intervals.

For the initial query only, counts of at least 129 return $129 q^2+r$ in the unused part of the 28-bit range. In that case ask for the main word too. This fits for $r\le65{,}535$. A larger count returns the reserved all-ones word. This new capacity is a design choice.

At any cut, suppose adjacent known prefix counts are $l,u$. The smaller answer determines $r$ modulo 129. The least possible value is
$$
 r_0=l+\left(((r\bmod129)-l)\bmod129\right),
$$
where the expression means the least nonnegative residue of the difference added to $l$. If $r_0+129>u$, it is the only possible count. Otherwise request the number of wraps. Thus the decoder always obtains the exact count and both sums. The previous recursion applies even if several wraps happen at a single tick.

This method preserves all the old costs in frames with at most 128 events. It changes what the device must store and the questions it can answer. In a full tree with $r$ events, any additional wrap queries below the root can be charged to internal nodes with at least 129 events. At a given depth their intervals are disjoint, so there are at most $\lfloor r/129\rfloor$ such requests. With at most four levels between blocks and eleven within a block, the number of additional words is at most
$$
 {\bf1}_{r\ge129}+15\lfloor r/129\rfloor .
$$
This is an upper bound. Narrower ranges of possible counts often save further requests.

## 3. Replaying all the files

Both variants recovered all the integer timestamps including ties. All tuning here used the third sample. There is no fresh prediction claim.

| Counts across all three detectors | GRB 170817A | GRB 090510 | GRB 211211A |
| --- | ---: | ---: | ---: |
| Recorded tags | 872,114 | 1,327,927 | 2,700,805 |
| 2,048-capacity requests | 852,700 | 1,221,672 | 2,433,901 |
| Positions requested with wrap record | 634,523 | 957,604 | 1,942,761 |
| Additional 28-bit replies | 0 | 0 | 2,471 |
| Total requests with wrap record | 634,523 | 957,604 | 1,945,232 |
| Bits per tag with wrap record | 20.372 | 20.192 | 20.167 |
| Original counter with fallback to a raw archive, bits per tag | 20.372 | 20.192 | 19.381 |
| Stored list of gaps with a 16-bit frame count, bits per tag | 10.794 | 10.403 | 10.000 |

On the third trigger the extra 2,471 replies cost about 0.13% over an idealized wider word at each of the same positions, counting words. The method needed **20.08% fewer requests** than the higher fixed capacity. The added directory contains 2,449 positions in total across the third sample, at most 12 per frame. A design provisioning its full capacity needs room for up to 508 wrap positions per frame, or 7,112 bits using 14 bits each, plus indexing and the primary memory. This is extra storage and logic, not a free improvement.

The original fallback from the [comparison plan](a-second-test-of-the-event-counter.md) charges a flag, a 32-bit count and 14 bits per event in a rejected frame. It requires access to an independent raw list. Simply using a compressed list throughout again has the lowest bit cost of these choices. All bit totals omit address, framing and computation costs. The comparison says nothing about latency or battery life.

## 4. Reproduction

Run with Python 3.10 or later without optimization. The [program](../../certificates/prime-birth/busy_time_tags.py) uses the nine files and digest checks of the [time-direction study](a-test-of-time-direction-in-detector-records.md#5-data-and-verification). The optional tests include 114,777 small inputs and 30 boundary cases, including simultaneous wraps, full capacity and the overflow flag. Both alternatives are compared with the exact time lists for every frame.

~~~sh
python3 certificates/prime-birth/busy_time_tags.py /tmp/fermi --fetch --check > /tmp/busy.csv
cmp /tmp/busy.csv certificates/prime-birth/busy_time_tags.csv
~~~

The [per-file scores](../../certificates/prime-birth/busy_time_tags.csv) also include the numbers of immediately neighboring rows within four ticks before and after PHA 127. For the two initial bursts this gives 708 and zero, the observation behind the [time-direction test](can-we-tell-which-way-the-recording-runs.md). These are direct gap counts. The primary test uses the more restricted information of adjacent bins.
