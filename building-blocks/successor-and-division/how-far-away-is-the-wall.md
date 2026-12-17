# How far away is the wall?

**17 December 2026 · A failed prediction with an informative comparison.** We used real microwave sweeps to estimate a physical distance. We fixed the method and prediction before checking the geometry. The returned number from 601 signs was **20.66 cm**. The geometric distance was **18 cm**. The error was **14.8%**, outside the planned 10% tolerance. Keeping the full measured values gave 20.79 cm.

The signs retained the main delay. We made a mistake in interpreting the delay as entirely due to the space between the antenna and the wall.

## The experimental quantity

In [Min Zhou's archive](https://doi.org/10.13016/hozi-03g2), a network analyzer measured a cavity in which microwave-absorbing material covered the walls. Removing material from just wall A allows a strong return along a short path. At every frequency compare the real part of the input impedance in the two configurations. The binary reader gets only which was larger. The sign alternates as the returning wave adds to the incoming one in different phases. The frequency spacing between alternations is a clue to travel time.

We used 601 comparisons, from 4 to 10 GHz at 10 MHz intervals. We transformed the complex reflection coefficient $S$ to normalized impedance $(1+S)/(1-S)$ **before** taking the sign of the difference of the real parts. The decoder estimated the strongest repetition using a tapered Fourier transform. It assumed a path straight out and back at the vacuum speed of light. The experiment required a reference sweep and accurate analog inputs. Encoding the result in 601 bits does not make the acquisition a 601-bit network analyzer.

The [method and tolerance](https://github.com/arterialist/proofs/blob/706c398d012d6e4d7a87c68ab2acedfeabf1bf36/building-blocks/successor-and-division/a-distance-prediction-from-a-single-bit.md) came first. The [saved prediction](https://github.com/arterialist/proofs/blob/8bb67725d53a98865327762ccb5e322e6e1edfe0/building-blocks/successor-and-division/an-810-bit-test-and-a-distance-estimate.md) and [all fifteen estimates](../../certificates/prime-birth/one_bit_wall.csv) preceded the geometry lookup. We had read about the apparatus and the effect of power, and had worked with other files in the archive. This was a holdout of the short-return measurements and their distance, not a blinded trial under outside supervision.

| Power at device | Paired sign, cm | Paired full values, cm | Bend sign of exposed sweep only, cm |
|---:|---:|---:|---:|
| −5 dBm, primary | 20.66 | 20.79 | 20.57 |
| +5 dBm | 20.69 | 20.77 | 20.42 |
| +15 dBm | 20.49 | 20.47 | 20.36 |
| +25 dBm | 18.64 | 20.61 | 21.27 |
| +30 dBm | 17.57 | 23.03 | 21.99 |

The higher powers include some closer answers. We did not change the primary power after seeing them.

## Two path lengths, independently documented

[Zhou's dissertation, printed p. 39, equation (3.2)](https://anlage.umd.edu/Zhou_umd_0117E_19870.pdf#page=56) describes the round trip $L$ as 36 cm, twice the port-to-wall distance. Its phase model has an additional path term $L_{\rm port}$. The discussion gives a typical size of 1–2 cm for that extra path and explains the reference-plane issue. The next page notes that the diode and antenna together are an extended object. The [paper](https://doi.org/10.1063/1.5085653) studies the dependence on drive power.

There is a useful cross-check in the authors' [data archive](https://doi.org/10.13016/hozi-03g2). In the file named **matlab codes/get_figures.m**, lines 82 and 84 use a total length of **42.4 cm** plus a constant phase in the comparison curve. We read the source as text. The [diagnostic script](../../certificates/prime-birth/wall_diagnostics.py) verifies those lines without running the downloaded code. Our primary **effective round-trip** estimate was 41.32 cm, about 2.55% below that plotting parameter. This agreement is a retrospective comparison with a curve based on the same experiment. The 42.4 cm parameter is not an independent physical measurement of the wall.

The difference of 5.32 cm from the geometric round trip is larger than the typical connector term alone. We cannot assign the whole discrepancy to a known cause. We also tried a parallel-admittance correction, motivated by the authors' diode model. With $z_A,z_R$ the two impedances and $z_0$ the no-diode reference, the trial difference was
$$
  (1/z_A-1/z_R+1/z_0)^{-1}-z_0 .
$$
The sign estimate at lowest power moved to 24.11 cm. The uncorrected admittance difference alone gave 22.67 cm. Neither helped. The [full diagnostic table](../../certificates/prime-birth/wall_diagnostics.csv) includes both quadratures and all powers. These checks were made after the primary result.

## A limit on what any reader can infer

In the idealized single-return model the measured phase varies with frequency as
$$
 \phi(f)=\phi_0 - 2\pi f(2d+\ell_{\rm extra})/v .
$$
The same function results if $d$ is increased by $a$ and $\ell_{\rm extra}$ decreased by $2a$, for every $a$ that keeps the lengths admissible. Thus **even perfect phase data at all frequencies cannot uniquely identify $d$ in this model** when the other length is unknown. Taking a different Fourier transform, extra tensor products of the same data or more bits cannot break that equality. An independent calibration, or a second placement with a known common offset, can. If the offset stays fixed, subtracting two effective lengths cancels it and gives twice the physical displacement.

This distinction also matters in arithmetic. Showing that a one-dimensional observation carries information about an underlying rule requires specifying what else is allowed to vary. See [an exact counting ambiguity](the-first-different-integer-count.md) and [a case where a single random view suffices](the-primes-in-one-random-projection.md). The measurement here uses ordinary wave physics and Fourier analysis. RH plays no role in this calibration test.

## Reproduce

Use the [primary reader](../../certificates/prime-birth/one_bit_wall.py) and [later diagnostic](../../certificates/prime-birth/wall_diagnostics.py) with the same Python dependencies as the [loss comparison](what-a-bit-reveals-about-loss.md). These programs fetch only the needed verified byte ranges. Both compare against stored checksums and verify archive members before reading data.

~~~sh
python3 certificates/prime-birth/one_bit_wall.py /tmp/zhou --fetch > /tmp/wall.csv
cmp /tmp/wall.csv certificates/prime-birth/one_bit_wall.csv
python3 certificates/prime-birth/wall_diagnostics.py /tmp/zhou --fetch > /tmp/diagnostics.csv
cmp /tmp/diagnostics.csv certificates/prime-birth/wall_diagnostics.csv
~~~
