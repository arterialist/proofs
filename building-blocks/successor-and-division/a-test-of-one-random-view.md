# A test of one random view

**17 December 2026 · Plan specified before simulating the projected traces.** We have used these frequencies before to [compute a known distance formula](reading-a-thousand-steps-from-zeros.md). The question now is whether the arithmetic can be identified from one random linear projection, without giving the decoder a frequency list or averaging over new directions. This is a synthetic experiment. The asymptotic recovery argument suggested the design. The finite performance is to be measured.

## Inputs and measurement

Use [Odlyzko's first 100,000 positive ordinates](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/), with the same file hash as the earlier test. For each independent trial supply the decoder only samples of
$$
 Z(t)=\sqrt 2\sum_{\gamma>0}
   \frac{A_\gamma\cos(\gamma t)+B_\gamma\sin(\gamma t)}{\gamma^2}
$$
over this finite list, with independent standard normal $A_\gamma,B_\gamma$. No prime table or chosen phases enter the simulator. Use NumPy's PCG64 with integer seeds 20261217 through 20261280, taking the array of $A$ first and then the array of $B$ for each of the 64 trials. Use the first seed as the illustrative example regardless of its outcome.

Sample 131,072 times starting at zero, at step $h=1/8192$, and round to the nearest multiple of $2^{-26}$. Check the synthesis against direct trigonometric evaluation at a selection of points. Also measure how performance changes with 22 and 18 fractional bits and without imposed rounding. Floating-point synthesis is an experiment, with no claim of interval certification.

## Decision rule

Use the second difference $Y_i=(Z_{i+2}-2Z_{i+1}+Z_i)/h$ and $J=\lfloor\log(1/h)/h\rfloor$. For every $n=2,\ldots,1024$ use the nearest integer $k$ to $\log(n)/h$, $u=k-\log(n)/h$ and form
$$
 R_n=-\frac{\sqrt n}{\log n}\frac{\sum_{j=0}^{J-1}Y_jY_{j+k}}
               {J h (2/3-u^2+|u|^3/2)} .
$$
The primary classifier calls $n$ prime exactly when $R_n>3/4$. No background subtraction or repeat list enters this classifier. The label is checked against direct arithmetic only afterward.

* Primary outcome — how many of 64 separate traces classify every integer through 128 correctly. We predict that **more than half** do so.
* Also report errors through 256, 512 and 1,024 at the four precisions. For comparison, in increasing order mark the higher powers of each newly declared prime. Never call an already marked number prime. For unmarked numbers use threshold $1/2$ instead. Score this second rule separately, with no correcting it from known labels.
* Control — for the first 16 seeds independently replace each ordinate by a draw uniform in its width-128 frequency bin, truncating the bins at 14 and 74,921. Keep the Gaussian coefficients. Use seed plus one million for the replacement generator. Report at 26 fractional bits. We expect fewer fully successful traces under this control, which keeps the counts of frequencies in broad bands.

All reported results must distinguish the finite synthetic run, the asymptotic probability theorem and a real measurement. Detection of an isolated event in an unrelated instrument is a separate application.
