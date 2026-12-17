# Distinguishing two electrical networks with the same decay rates

**17 December 2026 · Simulations and a testable circuit proposal.** [Predictions recorded before simulation](https://github.com/arterialist/proofs/commit/a1c1c398) · [Derivation from crystal-cell rotations](what-a-pair-of-returns-reveals.md) · [Uniform error estimates](a-voltage-error-bound.md)

## The experiment in plain language

How much can we learn about hidden wiring from the rates at which stored charge spreads? Here are two different wirings with exactly the same ideal list of rates. Even the average voltage recorded back at the excited node, averaged over the seven choices of that node, agrees at **every** time.

Each design uses seven equal capacitors to ground. From each capacitor an equal resistor leads to a common floating center. Add four resistors of the same value.

| Network | Four added connections |
|---|---|
| F | 1–2, 3–4, 1–3, 2–4. These make a square. |
| B | 1–2 twice in parallel, 3–4, 5–6. These make three separate pairs. |

The two networks come from [two ways a pair of cubic rotations can act on seven objects](what-a-pair-of-returns-reveals.md#4-the-seven-node-case). Both have ideal rates $0,1,1,1,3,3,5$ per millisecond with $1\,\mathrm{k}\Omega$ resistors and $1\,\mu\mathrm F$ capacitors. The zero rate represents conservation of total charge. The other rates describe exponential decay of voltage differences. They are not oscillation frequencies.

**To tell them apart, test any two different outer nodes.** For each, reset and start just its capacitor at one volt. About 0.693147 ms later measure the same node. Classify as B if either reading is between 0.302 and 0.475 volts inclusive, and as F otherwise. One arbitrary node cannot guarantee an answer. Both networks have a node with identical response for all times. Two distinct nodes suffice in this specified pair, even if node numbering is unknown.

## Measured in simulation

The [F](../../certificates/prime-birth/seven_F.cir) and [B](../../certificates/prime-birth/seven_B.cir) ngspice inputs each contain seven independent copies so that every choice of test node is evaluated in one run. There is one initial condition per copy. A separate implementation diagonalizes the reduced capacitance and conductance matrices. Both methods agree with the predicted response. For ngspice 47, the largest discrepancy across the [14 printed measurements](../../certificates/prime-birth/capacitor_readings.csv) was $4.29\times10^{-7}$ volt, below the advance threshold of 0.0001 volt. The simulator printed six significant digits.

| Network and node | Predicted voltage | ngspice |
|---|---:|---:|
| F, 1 through 4 | 0.2667410714 | 0.266741 |
| F, 5 through 7 | 0.5714285714 | 0.571429 |
| B, 1 and 2 | 0.3370535714 | 0.337054 |
| B, 3 through 6 | 0.3839285714 | 0.383929 |
| B, 7 | 0.5714285714 | 0.571429 |

### Component variation

For each network and scale we drew 4,096 sets of variations with NumPy seed 17122026. At scale one, every resistance and capacitance varied uniformly by up to 1%, each timing error by up to 1%, and each readout error by up to 0.010 volt. At the other scales all these half-widths were multiplied together by the scale number. Each draw tests all 21 distinct pairs. The pairs share components and readings, so there are fewer independent draws than pairs.

| Scale | Errors on F out of 86,016 pairs | Errors on B out of 86,016 pairs |
|---:|---:|---:|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 5 | 14,327 | 1,316 |
| 10 | 34,003 | 8,880 |

The [full table](../../certificates/prime-birth/capacitor_stress.csv) includes the number of draws with at least one failure. The [analytical estimate](a-voltage-error-bound.md#3-clock-and-voltage-errors) limits initial-model error to 0.02908 volt at scale one for every permitted combination. No guarantee is inferred at scale two from the absence of observed errors there. Ideal spectra need not remain equal when real components vary separately.

### A finite pulse and a loaded circuit

The exact starting condition is awkward to impose physically. We therefore changed the simulation to a 100 µs trapezoidal current pulse carrying 1 µC, starting with the entire network discharged. The reading is taken 0.693147 ms after the pulse center. We included a 10 nF center capacitance and a $1\,\mathrm M\Omega$ shunt at each outer node in the nominal loaded [F](../../certificates/prime-birth/pulse_F.cir) and [B](../../certificates/prime-birth/pulse_B.cir) decks. The nominal voltages became 0.266685 and 0.571004 for F, and 0.336850, 0.383762 and 0.571004 for B.

This follow-up came **after** the primary measurements. We also ran 64 sampled combinations of endpoint values per design, with the same component and clock tolerances, pulse charge varying by up to 0.5%, shunts of 1 or 100 megohms, and center capacitance of 0.1 or 10 nF. The [130 runs](../../certificates/prime-birth/pulse_corners.csv) comprise 910 node readings, including the two nominal runs. All retained the required classification, with a minimum remaining margin of 0.02381 volt after reserving 0.005 volt of measurement error. The [loaded model's guarantee](a-voltage-error-bound.md#5-finite-pulse) has explicit limits and a smaller readout allowance than the initial model.

## What connects this to arithmetic?

Every outer node represents a possible sublattice, and two rotations specify the added connections. Extending the design to cells of index $2m$ for odd $m$ gives much larger circuits. The rate lists still agree at matched ideal component values. The difference of the **mean squared** local returns now measures the number of ordered factorizations of $m$ into three positive integers, up to a known multiplier. This part is [an exact calculation in the model](what-a-pair-of-returns-reveals.md#3-what-one-local-pulse-reads), with no need to simulate a large circuit.

We used [Cartesian bases](../../certificates/prime-birth/from_rotations_to_returns.py) to check [all 32 odd values through 63](../../certificates/prime-birth/joint_rotation_returns.csv). The two parents always had identical counts for every individual rotation and a joint fixed-count difference exactly twice the triple count. The mean squared return difference also matched by exact integer arithmetic after clearing denominators. This tests the correspondence in the finite construction. It is not a measurement of any naturally occurring crystal's electrical response.

## Scope of the application

These two networks give a small benchmark for testing a claim that a method can recover wiring from decay rates. A local measurement can resolve an ambiguity that persists under perfectly accurate global spectral data. The principle is useful for experiment design. The seven-node decision rule assumes exactly these two possible designs. No electronics were built, and no deployment or improvement over commercial test equipment has been demonstrated. The local distinction follows from elementary simultaneous symmetry constraints, without using RH.

## Reproduce

Use Python 3 with NumPy. Use [ngspice](https://ngspice.sourceforge.io/docs.html) in batch mode for the circuit checks. We used version 47. The [matrix tests](../../certificates/prime-birth/test_seven_capacitors.py) and [pulse tests](../../certificates/prime-birth/check_finite_pulses.py) include the netlist generators. From `certificates/prime-birth` run

```sh
python3 test_seven_capacitors.py > /tmp/stress.csv
python3 test_seven_capacitors.py --spice ngspice > /tmp/ideal.csv
python3 check_finite_pulses.py --spice ngspice > /tmp/pulses.csv
python3 from_rotations_to_returns.py > /tmp/joint.csv
diff -u capacitor_stress.csv /tmp/stress.csv
diff -u capacitor_readings.csv /tmp/ideal.csv
diff -u pulse_corners.csv /tmp/pulses.csv
diff -u joint_rotation_returns.csv /tmp/joint.csv
```

For a single circuit use `ngspice -b pulse_F.cir` or any of the other three decks. Numerical libraries and simulator versions can change the final digits.
