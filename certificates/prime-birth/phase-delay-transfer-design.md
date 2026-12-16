# Follow-up before scoring the third loudspeaker

**17 December 2026.** Keep all scores and definitions from the [original design](phase-delay-design.md). We have evaluated the first two loudspeaker types on 480 pairs in 32 configurations. All archives are present and their setup formats have been checked. No signals from the third type have been scored or visually examined. The original design and this follow-up are local records.

## Reason to add a comparison

Only 81 of 480 geometric references fit at least five peak readings within 1.875 samples. The six-peak decision answered 202 times, with just 91 answers within two samples of the geometric reference. Even the full broadband correlation scored only 202 of 480. In configuration 1120 with microphones 1 and 9, the positions give about +42 samples. Broadband correlation and a direct onset check of the waveforms both give about −17. We cannot infer the cause. The geometric comparison remains the primary result.

A different question is whether the six readings can **predict what the broadband signal processing would return**, and whether the answer agrees with a simple measurement made in time. This is a question about data reduction. A correct prediction of the broadband peak can still be the wrong physical distance.

## Frozen transfer test

Evaluate all remaining 240 pairs on the original procedure. In addition measure the following.

* For every microphone response separately take the first sample attaining at least 20% of the maximum absolute value, using absolute values on both sides. Take the second onset minus the first. This definition was chosen after inspecting the early part of several responses in the first set and checking comparisons on all 480 pairs. It uses the same responses as the estimators and is a second proxy, with possible bias.
* Repeat the existing continuous small-error decision requiring **all six** peaks to agree, with the same tolerance and interval. Report the number of answers and agreement within two samples relative to the geometry, onset and broadband phase-only peak. Also report the original five-of-six answers relative to these references. Keep the count above eight samples for each.
* For the random 96-frequency baseline, the sum of the six curves and the sum of the best five curves, rank pairs by the gap between their best score and the highest score more than eight samples from that peak. Use input order to break equal gaps. Compare these selective baselines on the same **number** of answered pairs as each of the two peak decisions, ranking within each evaluation set. The pairs may differ. No labels or reference values are used for ranking. Report even if they win. Also compare the best-to-second gap for each individual curve, averaged across the six periods, using circular distance over eight samples for the exclusion, and the pooled estimate for the answer.
* Report the hypothetical fraction of requests that could stop after the first 96 frequency observations with a full six-peak agreement. For the others substitute the full-band estimator. Count the changed answers, treating gains and losses against both onset and geometry separately. The measure of success at emulating the broadband peak is agreement within two samples. Also look at all six synthetic half-cycle corruptions in the original one-error decoder against the original broadband peak.

In the first set the strict test answered 121 of 480, agreed with broadband on 121 answers, with onset on 120, and with geometry on 57. The first two tests must not be interpreted as independent correct assignments. The comparison with the score gaps is new even on this first set. Frequency counts omit overheads, number of shots, transforms and device physics. No data from another room are included.
