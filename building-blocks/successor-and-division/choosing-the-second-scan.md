# Choosing a second scan on two example surfaces

**17 December 2026 · Simulated probe readings on real profile shapes.** The [first microscope study](a-staircase-at-a-second-microscope.md) used actual scans and published terrace markers. Here we take the observed profiles as examples of what a surface *might* look like, then simulate two other probes. We can thus check the result against a known answer. We make no inference about the actual NIST tips or true specimen shapes.

## 1. Decision and limits

For a fixed model of the first scan, before seeing any second-scan answers, choose a few new positions so that every possible remaining height interval is shorter than a target or equal to it. We count additional positions. The initial 512 readings have already been taken. Both the targeted and regular designs can use the entire first scan.

| Profile | Target width | Pixels exceeding target before rescanning | Minimum new positions | Best regular grid | Worst width after targeted scans | Width on this replay |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 378 pm | 111 | **93** | 462 | 377 pm | 369 pm |
| B | 756 pm | 68 | **68** | 468 | 704 pm | 704 pm |

One thousand picometers (pm) make one nanometer. Targets are roughly half the nominal step heights. A width of 378 pm permits an absolute error of 189 pm if we report each interval midpoint. The collection of midpoints need not itself be a surface compatible with the data. These tolerances would be coarse for a calibration. The test is about locating uncertainty, not performing a calibration.

There are two important qualifications to the apparent savings.

1. The best regular grid is constrained to cover the entire line at nearly constant spacing. A competent alternative is to try measuring each pixel above target. On B this already attains the minimum. On A some probes can help more than one pixel. The regular-grid comparison alone overstates the benefit over an informed operator.
2. With the same second probe and **all 512 positions**, worst-case remaining widths are 204 pm on A and 167 pm on B. A target of 100 pm cannot be guaranteed on either. The program constructs two compatible surfaces producing indistinguishable replies across the entire sharper scan. At 100 pm there are 442 individually unresolved positions on A and 156 on B. This failure is not confined to an edge.

## 2. From the real data to a synthetic instrument

Use the [NIST arrays and units](https://github.com/usnistgov/AFM-Staircase/tree/8be9b873a1235f2d37fc7234bd1d5c23a91b3eae) with the same orientation as the earlier test. Average over rows and scan directions, subtract the first point, and round heights to integer picometers. Treat each resulting vector $z$ as fixed surrogate truth. The following assumptions were selected after inspection, for illustration. The two profiles are not independent validation of the model.

* Heights lie on a line of 512 pixels, with nearest-neighbor differences bounded in absolute value by 235 pm on A and 586 pm on B. Both example vectors obey these limits. The limits approximate a 4% slope for pixel spacings of $3,000/512$ and $7,500/512$ nanometers.
* A probe with curvature coefficient $c$ reads $\max_i(z_i-c(i-y)^2)$ at integer $y$. The initial $c$ is 6 pm on A and 36 pm on B. For the sharper probe it is 69 and 429 pm. These are rounded examples from pixel spacing squared divided by twice an assumed radius of 3,000 or 250 nm respectively. They are stylized choices for the [geometrical probe model](https://pmc.ncbi.nlm.nih.gov/articles/PMC4882144/). Outside pixels do not contribute.
* For either scan allow an error of up to 5 pm per reply. The primary replay happens to have zero error at both stages. There is also a stress run with errors alternating between $+4$ and $-4$ pm on the first scan and reversed on the second. We never tell the planner the truth vector or the realized signs. It receives the first readings, the model and the tolerance. Error magnitudes are assumptions, not estimates of the physical instrument noise.
* We do not assume the surface is a perfect staircase or fit it to the nominal step. There is no cost in the model for jumping between positions. Every candidate position costs one read, and the new positions are fixed in advance.

## 3. What the guarantees use

Use [the exact worst-case formula](what-the-next-scan-can-settle.md#3-exact-uncertainty-after-an-unobserved-second-scan) with $D_{ix}=s|i-x|$, parabolic costs and no gross faults. For each pixel needing attention, compute the set of sharper readings that would meet its target. A pixel may accept a whole range of settings. It may accept none. If every pixel has at least one, the interval covering argument gives a minimum plan. A matching number of disjoint required intervals independently certifies minimum size.

For $k$ regular positions the exact family tested is $\lfloor(512j+t)/k\rfloor$ for $0\le j<k$, $0\le t<512$, with integer offset $t$. The code tries every $k$ from one upward. An interval $[a,b]$ is hit exactly when the offset belongs to $[ka,k(b+1))$ modulo 512. Intersecting allowed offsets by bit masks tests all 512 offsets at once.

The [full scores and selected indices](../../certificates/prime-birth/probe_plans.csv) include four targets and two error patterns for both profiles. With alternating errors the targeted counts for the half-step widths are 86 and 69 versus 478 and 456 for the regular designs. New errors can actually shrink an allowed set if the first measured vector is closer to an extremal configuration. Neither the favorable difference nor the error pattern is a performance prediction.

Run the [program](../../certificates/prime-birth/probe_uncertainty.py) with the data dependencies of the [first study](a-staircase-at-a-second-microscope.md). For each feasible plan it also simulates the chosen replies, recomputes the exact bands from the combined observations, checks inclusion of every known height and verifies the promised width.

~~~sh
python3 certificates/prime-birth/check_probe_uncertainty.py
python3 certificates/prime-birth/probe_uncertainty.py /tmp/nist-stairs --fetch > /tmp/plans.csv
cmp /tmp/plans.csv certificates/prime-birth/probe_plans.csv
~~~

The next meaningful physical check would require observations of the same surface with independently characterized probes and a reference surface that resolves the disputed valleys. A second synthetic blur cannot supply that evidence.
