# The one-bit projection experiment

**17 December 2026 · A fresh test on synthetic recordings.** An observer sees one random view of the mathematical rotations, as in [the first experiment](what-one-projection-recovered.md). Now only one bit from each position survives. Does the graph bend up or down? There are no amplitude readings left in the file.

Try the decoder with no external dataset. From the root of this repository use Python 3.10 or later.

~~~sh
python3 certificates/prime-birth/read_bends.py
~~~

On the [saved first trace](../../certificates/prime-birth/one_bit_trace.bin) the [reader](../../certificates/prime-birth/read_bends.py) returns the following prediction through 128.

~~~text
2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97 101 103 107 109 113 127
~~~

It gets every one right here. At 1,024 the same procedure makes five errors. It misses 617 and mistakenly accepts 728, 885, 944 and 984. Use the options `--limit 1024 --csv` to see every score.

## What information went in?

The file contains 131,070 bend signs and two zero padding bits. Time increases from the least significant bit of the first byte. The decoder knows the grid spacing $1/8192$ and how to convert agreements between two shifted copies of a bit string into a score. It has no access to any table of true prime labels, frequencies, random coefficients or real samples. A shift by $k$ puts two bends $k$ ticks apart next to each other. Counting bit disagreements measures the tendency for the two bends to have opposite signs.

As before, the simpler rule accepts scores above 0.75. The second rule uses the fact that a power of an already declared prime cannot itself be prime. It marks only such powers, leaving all other candidates for a threshold of 0.5. There is no step crossing out all multiples of a prime. The signal has to discriminate, for example, between 6 and 7.

The reader does assume the model of a random projection of the zeta rotations. In particular, the log positions used as possible delays come from the arithmetic question. The one bit refers to storage **after comparing changes in the unrounded signal**. A low-precision input circuit might get these signs wrong. This experiment does not measure acquisition hardware.

## Results on all new trials

The [second plan](https://github.com/arterialist/proofs/blob/660ca2b4a1d6e7a23c4554cbbf4bc394295d62bd/building-blocks/successor-and-division/a-test-using-one-bit-at-a-time.md) specified 128 new random directions, the first one as the example, two rates of bit errors and a separate frequency control. Each entry counts the traces with **no errors** through the indicated limit.

| Input | Rule | 128 | 256 | 512 | 1,024 |
| --- | --- | ---: | ---: | ---: | ---: |
| Original, 128 trials | Direct | 100 | 34 | 0 | 0 |
| Original, 128 trials | Repeats | **127** | 125 | 76 | 0 |
| 1% independent flips, 128 trials | Direct | 75 | 10 | 0 | 0 |
| 1% independent flips, 128 trials | Repeats | 127 | 126 | 73 | 0 |
| 5% independent flips, 128 trials | Direct | 0 | 0 | 0 | 0 |
| 5% independent flips, 128 trials | Repeats | **123** | 89 | 15 | 0 |
| Scrambled frequencies, 16 trials | Direct | 0 | 0 | 0 | 0 |
| Scrambled frequencies, 16 trials | Repeats | 0 | 0 | 0 | 0 |

The primary prediction, more than half perfect under the repeat rule through 128, passed. The one missed number was again 109. On seed 20271335 its estimate was about .394. Different seeds were used in the first experiment. This coincidence motivated the [next comparison](does-the-second-sample-help.md).

No rule was perfect even once at 1,024 on the 128 uncorrupted trials. The repeat rule made 472 false positive and 164 false negative decisions over all 130,944 classifications. In the scrambled-frequency control the repeat rule missed 495 of 496 prime occurrences through 128. A perfection count alone would hide this large difference in the number of mistakes.

The same decoder was used after independent bit errors, with no correction. The two error levels use nested sets of changed bits. A small amount of noise can move either type of error across a threshold and occasionally rescue a particular trial. These counts do not imply that adding errors improves a decoder.

## Verification

The [theory](one-bit-per-bend.md) explains why the sign products work in the infinite Gaussian model. The [experiment code](../../certificates/prime-birth/one_bit_view.py) uses 100,000 positive ordinates from [Odlyzko](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros1.gz). It reuses the [first synthesis routine](../../certificates/prime-birth/one_projection.py). Separate direct trigonometric values at eight times on every synthetic trace agreed to within $1.1\cdot10^{-15}$. The first example in all four conditions was decoded both from packed bytes and by Fourier correlations, with maximum score difference below $10^{-10}$. This is floating-point evidence.

[All scores](../../certificates/prime-birth/one_bit_trials.csv) · [First records](../../certificates/prime-birth/one_bit_first.csv) · [Standalone decoder](../../certificates/prime-birth/read_bends.py)

To regenerate, use NumPy 2.4.6 and SciPy 1.17.1 with assertions enabled. The SHA-256 of the example bits is `e4281ea1117e5c269f6be72b8af6ec4c647061d78038fa6ccef0dda3a4b9a378`. Small platform differences can matter when deciding a sign very near zero.

~~~sh
python3 certificates/prime-birth/one_bit_view.py /tmp/zeros1.gz --example /tmp/first.csv \
  --record /tmp/trace.bin > /tmp/trials.csv
cmp /tmp/trace.bin certificates/prime-birth/one_bit_trace.bin
cmp /tmp/first.csv certificates/prime-birth/one_bit_first.csv
cmp /tmp/trials.csv certificates/prime-birth/one_bit_trials.csv
~~~
