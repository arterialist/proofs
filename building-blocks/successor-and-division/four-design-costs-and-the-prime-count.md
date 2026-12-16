# Four design costs and the prime count

**17 December 2026 · Research draft.** The mean-square argument uses [RH as proved externally](https://math.mit.edu/~drew/shortgrh/). The Brownian correction for finite sizes is a heuristic. The [test protocol](../../certificates/prime-birth/interaction-protocol.md) separates data used in development from two larger ranges. No independent review or priority claimed.

## 1. Four readings of a price difference

At each ceiling $N$, find the fewest installed dials that preserve all the signals obtainable with at most $h-k$ readings per term. Here $h$ is the number of independent prime directions. Do the design twice. First keep all the dials that added new information when they arrived. Then allow replacements. Let $\Delta_k(N)$ be the number of dials saved by this freedom. These are the two [optimal sizes derived here](the-price-of-leaving-out-more-readings.md), subtracted in that order.

Suppose only the difference survives. We lose the lists of periods, both original sizes and every individual frequency. What can we recover? There is a way to estimate the fluctuation
$$
 A(x)=\frac{\psi(x)-x}{\sqrt x},\qquad
 \psi(x)=\log\operatorname{lcm}(1,\ldots,\lfloor x\rfloor).
$$
The readings use ceilings near $x^2/2,x^2,2x^2$. There are two readings at the middle ceiling. Asymptotically even one difference has information about the fluctuation. The four-reading version gives another route and a more accurate finite experiment.

To specify the limiting formula put $k\ge1$ fixed, $x$ real and sufficiently large. Let $a=a_k(x)$ be the root near $\sqrt k$ of
$$
 a^2\log(x/a)=k\log(xa).
$$
For $k=1$ take $a=1$. Set $z=x/a$, $w=xa$, $C_k(x)=k\operatorname{li}(z)+\operatorname{li}(w)-\operatorname{li}(x)$ with $\operatorname{li}(x)=\operatorname{Ei}(\log x)$, and
$$
 Z_k(x)=\frac{\log x}{\sqrt x}\big(\Delta_k(\lfloor x^2\rfloor)-C_k(x)\big)
   -\left(1-2k+k^{3/4}-k^{1/4}\right).
$$
For functions of $x$ write $f\simeq g$ if $X^{-1}\int_X^{2X}|f(x)-g(x)|^2\,dx\to0$. This permits exceptional sizes. Put
$$
 B_k f(x)=k^{3/4}f(x/\sqrt k)+k^{1/4}f(x\sqrt k).
$$

**Proposed reconstruction.**
$$
 Z_k\simeq (B_k-I)A,\qquad
 \boxed{ A\simeq \frac{Z_k+B_k Z_k-Z_{k^2}}{2k}. } \tag{1}
$$
In the box, $k=2$ uses the four readings above. The second formula follows from the first since $B_k^2=B_{k^2}+2kI$ and fixed changes of scale preserve $\simeq$. In the limiting normalization, four measurement errors each bounded by $\eta$ change the reconstructed value by at most $(2+k^{3/4}+k^{1/4})\eta/(2k)$.

This is a question about information, with no speed claim. The exact price simulator uses a prime table to avoid enumerating astronomically many subsets of periods. It computes $\psi$ separately for the score. The reconstruction receives the size and the price differences alone.
