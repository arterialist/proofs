# A second test of the event counter

**17 December 2026 · Decisions before scoring a different burst.** The [first replay](an-instrument-for-sparse-events.md) measured an advantage over ordinary binary subdivision. A fairer question is how much we can recover while holding the size of a reply fixed, and whether any advantage remains if the device can send a list.

## What we know already

We used all three original files from GRB 170817A for development. We tried several block sizes, including values from 251 through 16,411, by counting how many subdivisions each frame would require with a two-event rule. We saw that 1,367 gives 634,523 requests in total against 872,114 for the linear counter. We know GRB 090510 was a bright, short burst from the [discovery circular](https://gcn.nasa.gov/circulars/9336). We have not examined its individual time tags or computed occupancy or readout scores on them.

## Second sample

Use Fermi GBM trigger 090510016 in the [NASA archive](https://heasarc.gsfc.nasa.gov/FTP/fermi/data/gbm/bursts/2009/bn090510016/current/). Use every TTE row from the same three detector identifiers n1, n2 and n5, including background, taking the highest available file version per detector. Preserve all ties. Report any missing data or format issue. Targets are times relative to trigger, rounded to the nearest two microseconds. Exclude energy and residual sub-tick times.

As before use 16,384 slots per frame, with boundaries aligned on the trigger, and every frame from the first recorded event through the last for each detector. Capacity is 128 events. Query the full frame first. A larger count raises an overflow flag. **Report all overflows** by frame count, event count and maximum occupancy. A real device without a fallback would lose those frames. For a separate hybrid cost, charge one 28-bit flag, a 32-bit count and 14 bits per event in an overflow frame to each 28-bit approach. This requires an independent raw archive.

## Devices

All replies in the primary comparison are exact digital 28-bit words. A query is for one prefix of one frame at a chosen index. Charge no extra query for using the difference of two known endpoints. The original linear counter receives the same error-free access.

For $q=1367$, write a slot $j=qb+x$, $0\le x<q$. Accumulate a count and the two sums of $x$ and $x^2+b$ modulo $q$. Pack them into a single integer by mixed radix. Split initially by bisection of the 12 blocks, with the final block shortened. A single event can be read anywhere. Within one block, two events can be read directly. Otherwise bisect the remaining slots within that block and continue. Stop also on empty intervals and single slots.

## Scores

1. Compare all recovered times with the original integer lists, including order and multiplicities. One discrepancy on a within-capacity frame fails the test.
2. Primary prediction on the combined within-capacity frames of GRB 090510 is **fewer than 0.80 paired requests per linear request**. We do not predict that this holds on every frame. Report peak occupancy, individual detector results, empty frames and the largest number of successive dependent rounds.
3. Compare total bits with the ordinary bisection and linear rank formats in the first replay. Include a raw list with an 8-bit count, and a compressed list with the same count and four bits for the Rice parameter on nonempty frames. Encode nonnegative gaps from zero and then the previous event, using the shortest Rice code across parameters 0 through 14 for the entire frame. Round each frame separately to count the number of 28-bit words needed by the compressed list. We expect a local compressed logger to beat the paired counter on bits. Include a separate calculation of the cost of sending a 14-bit address per prefix request.
4. Report the development and second sample separately. A simulated query advantage is a statement about the types of memories being compared. We cannot infer timing, energy, reliability or an astronomical discovery from this replay.

No conclusions about measuring an arbitrary burst follow from one second burst. The chosen time grid, capacity and detector selection remain fixed even if the prediction fails.
