# Can you hear a missing prime?

**17 December 2026 · Experiment with two public collections.** Imagine a pipe vibrating at all the multiples of its lowest tone. Now remove the prime 2 from arithmetic. If you can only multiply the primes that are left, the numbers you can make are exactly 1, 3, 5, 7, … . The two lists are also the harmonic numbers for an ideal open pipe and an ideal pipe closed at one end. A comparison between a sound and a frequency-scaled copy of itself should be sensitive to the difference.

This led from a [mathematical calculation about counting products](the-tensor-in-the-counting-errors.md) to a test on real instruments. In **every lower matched pair** in the two follow-up tests, the clarinet scored lower than the other woodwind without telling the formula what note was being played. The main results are 32 of 32 against bassoon in the quieter Iowa selections and 38 of 38 in Philharmonia. The same pattern held against oboe. Deciding from one note alone was harder. The simple amplitude comparison with the pitch provided did better on the second collection. The result depended heavily on register.

The physical common ground is a selection rule, a restriction on which modes can appear. [UNSW's pipe explanation](https://www.phys.unsw.edu.au/~jw/pipes.html) and [clarinet acoustics](https://newt.phys.unsw.edu.au/jw/clarinetacoustics.html) explain how a roughly cylindrical bore with a reed can favor odd resonances in the lower register. [Conical bores](https://newt.phys.unsw.edu.au/jw/bore-angle.html) behave differently. The amplitude of a radiated harmonic is also affected by reed motion, the instrument body, playing technique and the recording process. Real clarinets can have strong even harmonics.

Odd/even balance and its limitations are [long-established in instrument identification, see p. 10](https://sound.media.mit.edu/Papers/kdm-asa98.pdf#page=10). Signal processing already has sophisticated [methods for comparing sounds on a logarithmic frequency axis](https://www.di.ens.fr/~mallat/papiers/AudioScatSpectrum.pdf). The question here is how far **two specific simple measurements** get, including the cases where they fail. No novelty claim, use of RH in the classifier, or inference about the origin of physical laws is intended.

## A calculation that led to the first test

Take spectral lines at the integers in units of the fundamental. Give each odd line amplitude $a$ and each even one amplitude $b$, with $a+b=2$. For $y\ge0$ the cumulative amplitude up to $y$ is
$$
a\lfloor y\rfloor+(b-a)\lfloor y/2\rfloor .
$$
Remove the unit slope and center the result. Writing $f(y)=1/2-\{y\}$, this gives $a f(y)+(b-a)f(y/2)$ on a whole number of periods. The correlation of $f(y)$ with $f(uy/v)$, with coprime positive $u,v$, is $1/(uv)$ over a common period. Indeed the Fourier modes that match are indexed by $uh$ and $vh$, and their contributions to covariance are $1/(uv)$ times those for the original variance.

Expanding the correlation of the centered count at $y$ and $my$ over $[0,4]$ now gives
$$
K_2=\frac{(2b-a)(a+b)}{4(a^2-ab+b^2)},\qquad
K_3=1/3,\qquad K_4=K_2/2.
$$
At two, uniform amplitudes give $1/2$ and odd-only gives $-1/4$. These are exactly the keep and delete predictions for 2 in the arithmetic model. We used the midpoint $1/8$ as a cutoff. The matching elementary classifier compares the total even amplitude to the total odd amplitude among the first eight harmonics. The corresponding cutoff on that ratio is $(\sqrt5-1)/2$. In both cases a smaller value predicts clarinet.

On recordings we used the actual peak locations around a fitted harmonic grid. Adjacent odd-even pairs were rescaled to sum to two for the staircase, while the simple ratio used raw amplitudes. The staircase statistic used mean subtraction after removing the prescribed slope. The ideal calculation does not require a fitted slope.

**Results on the initial Iowa loud sample.** Against bassoon in the lower register, $K_2$ ordered 15/15 pairs correctly, but classified 23/30 single notes, compared with 27/30 for the elementary amplitude ratio. Against oboe it ordered 8/8 and classified 13/16, versus 16/16 for the ratio. In the higher range it ordered just 3/6 pairs correctly against each instrument. The lower clarinet and bassoon medians of $(K_2,K_3,K_4)$ were $(-.242,.237,-.120)$ and $(.155,.147,-.034)$. In the lower oboe comparison the two $K_3$ medians were $.168$ and $-.045$. The common $1/3$ prediction at three and exact halving at four **fail as quantitative models**. This is a reason to avoid treating the ideal pipe as a faithful model for all the line strengths.

## A simpler follow-up without a supplied pitch

For frequency ratio $m$, look for pairs of peaks near $f$ and $mf$. Sum the products of the linear amplitudes, using the strongest matching partner for each starting peak. Call this $P_m$. Use
$$
S=\frac{2P_2}{2P_2+3P_3}.
$$
On a complete exact list of $N$ equally weighted harmonics starting at one with $6\mid N$, $P_2$ and $P_3$ are proportional to $N/2$ and $N/3$. Thus $S=1/2$. On an odd-only list with at least one triple, $S=0$. Use their midpoint $1/4$. The score ignores overall gain. For an ideal list the ratios also survive a common change of pitch. In the actual algorithm band limits, peak spacing and tolerances break exact pitch invariance. The program does not estimate a fundamental. This statistic compares the **jumps** of the two counts directly, so it is different from $K_2$.

We designed this second score after seeing the initial loud Iowa recordings. We fixed its definition before scoring the other Iowa scales, then applied it unchanged to another collection. Both procedures use the middle half-second of isolated notes. The design files below specify the FFT, tolerances, exclusions, segmentation and source hashes. The lower range is D3–F4, the higher A4–D5. The two instruments in a pair have the same pitch and dynamic **labels**. That does not imply equal measured sound pressure.

| Collection and register | Other instrument | Pairs with lower clarinet $S$ | Correct notes using $S$ | Using $K_2$ | Even/odd given pitch | Even/odd estimating pitch |
|---|---|---:|---:|---:|---:|---:|
| Iowa pp, mf lower | Bassoon | 32/32 | 61/64 | 50/64 | 57/64 | 53/64 |
| Iowa pp, mf lower | Oboe | 15/15 | 30/30 | 25/30 | 29/30 | 29/30 |
| Philharmonia lower | Bassoon | 38/38 | 69/76 | 48/76 | 73/76 | 71/76 |
| Philharmonia lower | Oboe | 24/24 | 41/48 | 28/48 | 43/48 | 43/48 |
| Iowa pp, mf higher | Bassoon | 9/12 | 11/24 | 12/24 | 14/24 | 14/24 |
| Iowa pp, mf higher | Oboe | 6/12 | 11/24 | 17/24 | 18/24 | 19/24 |
| Philharmonia higher | Bassoon | 14/14 | 23/28 | 16/28 | 21/28 | 19/28 |
| Philharmonia higher | Oboe | 12/13 | 22/26 | 17/26 | 19/26 | 19/26 |

The loud Iowa development samples are excluded from this table. Their zipped and older versions may duplicate performances. An aligned half-second of bassoon C4 has a normalized dot product above 0.9999999. For the quieter Iowa scales one oboe pitch was missing. In the Philharmonia sample 154 of 155 files lasted at least half a second. The short bassoon A-sharp 4 forte cost one high pair. Two high clarinet labels (C-sharp 5 and D5 at fortissimo) differed by about a semitone from the broad tuning diagnostic and hit the narrower search boundary. We kept them as planned. The lower comparison had no such flags. There were no missing ratio scores in the analyzed pairs.

**Reading the table.** Each pair counts twice in the single-note columns. A pair can be ordered correctly while both scores are on the same side of the cutoff. Seven low clarinet notes in the Philharmonia bassoon comparison scored at least $1/4$, while all 38 bassoon scores were on the correct side. Medians were $.149$ and $.603$. Some clarinet recordings appear against both instruments. Notes and volumes share sessions and may share players. They cannot be pooled as independent trials. These samples do not estimate performance across performers, rooms or arbitrary recordings.

**Was access to the pitch the only difference?** As a further check after the scores were known, we tried the same amplitude rule using a single-window lag estimator inspired by [de Cheveigné and Kawahara's YIN](https://pubmed.ncbi.nlm.nih.gov/12002874/). We used its normalized difference, the first minimum below 0.1 or a global minimum, then parabolic interpolation over a range of 80–1,000 Hz. No temporal tracking. On Iowa mf middle C the bassoon's pitch estimate was nearly an octave high, giving an even/odd ratio of .016, a wrong answer. The pitch-free $S$ was .819 on bassoon and .061 on clarinet. On the other hand, the estimated-pitch route did better on single lower notes in the Philharmonia comparisons. Its lower paired scores were 29/32 and 15/15 in Iowa and 37/38 and 24/24 in Philharmonia. A standard signal-processing approach is competitive.

## Reproduction and limits

The recorded designs are [Iowa staircase](../../certificates/prime-birth/octave-count-design.md) at [f03f4bd](https://github.com/arterialist/proofs/commit/f03f4bd63f0ef723159fe347fe3d7cc9d7b738a1), [Iowa ratio](../../certificates/prime-birth/ratios-without-pitch-design.md) at [912e053](https://github.com/arterialist/proofs/commit/912e053b3a5caa506120489eaf3543cb3842390f) and [Philharmonia transfer](../../certificates/prime-birth/philharmonia-ratios-design.md) at [a0acadb](https://github.com/arterialist/proofs/commit/a0acadb7cca8d7647c93aa4957900cbe6d60e801). These are local design commits with outcomes reported later, without external registration or blinding. The [estimated-pitch comparison](../../certificates/prime-birth/estimate_pitch_first.py) is exploratory.

Credit [Lawrence Fritts and the University of Iowa Electronic Music Studios](https://theremin.music.uiowa.edu/MIS.html) and the [Philharmonia Orchestra](https://philharmonia.co.uk/resources/sound-samples/). No recordings are bundled. Consult each source's terms. With Python 3.10+, NumPy, curl and FFmpeg, run the commands below from the repository root. They fetch the specified samples into a temporary directory, check them and print breakdowns by dynamic. The run here used NumPy 2.4.6 and FFmpeg 9.0.1. Remove the fetch flags to reuse a populated cache.

```sh
cache=$(mktemp -d)
cd certificates/prime-birth
python3 octave_count.py "$cache" --fetch
python3 ratios_without_pitch.py "$cache" --fetch
python3 philharmonia_ratios.py "$cache" --fetch --check-pitch
python3 philharmonia_ratios.py "$cache"
python3 estimate_pitch_first.py "$cache"
```

**Most credible use today.** A low-cost, interpretable comparison for two isolated sounds in a known range, or one feature in a larger analysis. The repeated lower-register ordering is encouraging. The mixed single-note results and weak performance on high Iowa notes are evidence against a universal decision threshold. A useful product claim would require many held-out players, other instruments, mixtures, noise, and stronger baselines.
