# Two readings on seven capacitors

**17 December 2026 · Test plan before simulating either network.** The proposed networks come from the [seven choices of index-two sublattices](when-two-crystals-differ-by-one.md#seven-choices-at-index-two) in the two centered cubic parents. This is a designed test of measurement ambiguity. It is unrelated to any actual electrical property of either crystal. The intended experiment is computational, with no lab measurement in hand.

## Two networks and one readout

Each network has seven nodes with equal capacitors to ground. Seven equal resistors connect these nodes to a floating center with zero capacitance. Add four more resistors of the same value.

* Network F adds a square on four nodes. The other three have only their central connection.
* Network B adds three disjoint pairs, with two resistors in parallel on one of the pairs. The seventh node has only its central connection.

The nominal units are $1\,\mathrm{k}\Omega$ and $1\,\mu\mathrm F$. For each reading start with one capacitor at one volt and all others at zero. Read the same capacitor after $(\log 2)$ milliseconds. Reset before every reading. The proposed classifier uses **any two distinct** nodes. Say B when at least one reading is between 0.302 and 0.475 volts inclusive. Otherwise say F.

## Predictions

1. With ideal components both networks have precisely the decay rates $0,1,1,1,3,3,5$ in inverse milliseconds. Changing the two half-turn weights together across networks should leave the two spectra identical, including for unequal positive weights. A specified rotation keeps the same number of cells in both parents. Two rotations keeping the **same** cell can break this equivalence.
2. At the ideal read time predict voltages $1/14+25/128$ at four F nodes and $4/7$ at the other three. For B predict $1/14+34/128$ at two nodes, $1/14+40/128$ at four, and $4/7$ at the last. Test all 14 readings with a general circuit simulator. Require maximum absolute discrepancy below $0.0001$ volt.
3. Predict every pair is classified correctly even with separate, simultaneous errors of up to 1% in all resistances, 1% in all capacitances, 1% in the sampling time and 0.010 volt absolute readout error. Attempt a uniform analytical bound. As a separate numerical check, use 4,096 independent component draws per network with all tolerances uniform, including both timing and readout. Test all 21 node pairs on each draw. Fix the NumPy random seed at 17122026. Run extra stress checks with those four allowances multiplied by two, five and ten. These larger ranges are diagnostics with no success target.
4. Check the proposed arithmetic relation by generating the rotations on actual sublattices. At volume factor $2m$ for each odd $m\le63$, the difference, F minus B, between counts fixed by both the $x$-axis and $y$-axis half-turns should be $2\tau_3(m)$ where $\tau_3$ counts ordered triples with product $m$. Check separately that single counts agree for all 24 parent rotations. Derive the corresponding difference in the mean square of a local return voltage.

No unknown stimulus, unknown time scale, center capacitance, loading, leakage or unknown class of wiring is included in the proposed guarantee. Any credible physical test must address those limitations.
