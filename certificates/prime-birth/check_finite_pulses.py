#!/usr/bin/env python3
"""Check the nonideal seven-node pulse protocol by independent ngspice runs."""
from argparse import ArgumentParser
import csv
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np

from test_seven_capacitors import EDGES, EXPECTED, TIME, predicted_b


def deck(name, r, c, g, cap, charge, clock):
    """Each copy contains a single current pulse and starts at zero."""
    pins = " ".join(f"p{j}" for j in range(1, 8))
    lines = [f"Network {name} - finite pulses, loaded nodes and center capacitance",
             "* Seven independent tests. Run with ngspice -b.",
             ".options reltol=1e-9 abstol=1e-13 vntol=1e-10",
             f".subckt net {pins}", f"Ccenter center 0 {cap:.15g}n"]
    for j in range(7):
        lines.extend([f"R{j+1} p{j+1} center {r[j]:.15g}k",
                      f"C{j+1} p{j+1} 0 {c[j]:.15g}u",
                      f"Rload{j+1} p{j+1} 0 {1/g[j]:.15g}meg"])
    for j, (a, b) in enumerate(EDGES[name], 7):
        lines.append(f"R{j+1} p{a+1} p{b+1} {r[j]:.15g}k")
    lines.append(".ends net")
    for i in range(1, 8):
        nodes = " ".join(f"d{i}v{j}" for j in range(1, 8))
        lines.append(f"X{i} {nodes} net")
        # Area = (98 us + 2*0.5 us) times amplitude. Center at 51 us.
        lines.append(f"I{i} 0 d{i}v{i} PULSE(0 {charge/99:.16g} 1u 1u 1u 98u 2m)")
    lines.append(".tran 0.25u 770u 0 0.25u")
    for i in range(1, 8):
        lines.append(f".meas tran local_{i} FIND v(d{i}v{i}) AT={.051+clock*TIME:.16g}m")
    lines.append(".end")
    return "\n".join(lines)+"\n"


def cases(n):
    yield (np.ones(11), np.ones(7), np.ones(7), 10., 1., 1.)
    rng = np.random.default_rng(17122027)
    for _ in range(n):
        yield (rng.choice([.99, 1.01], size=11), rng.choice([.99, 1.01], size=7),
               rng.choice([.01, 1.], size=7), rng.choice([.1, 10.]),
               rng.choice([.995, 1.005]), rng.choice([.99, 1.01]))


def bounds():
    # Section 5 of the accompanying proof. Rounded outwards.
    p = .05
    t_min, t_max = TIME*.99-p, TIME*1.01+p
    delta = -np.log(.99)*(.5+np.sqrt(TIME*3/(2*.99**2))+1/np.e)
    pulse = 2*p**2/(np.e*t_min)**2
    center = .01*1.01/7*(.99**-2+t_max*3/.99**2*(.99**-2-1.01**-2))*1.01**2/(7*.99**2)
    load = t_max*.001/.99
    assert delta < .01908 and pulse < .00168 and center < .00024 and load < .00076
    return .01908+.00168+.00024+.00076


def run():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--spice", default="ngspice")
    parser.add_argument("--deck", choices=("F", "B"))
    parser.add_argument("--draws", type=int, default=64)
    args = parser.parse_args()
    if args.deck:
        print(deck(args.deck, *next(cases(0))), end="")
        return
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("network", "sample", "center_nF", "charge_uC", "time_ratio",
                  *[f"v{j}" for j in range(1, 8)], "min_margin_with_5mV_error"))
    with TemporaryDirectory() as temp:
        path = Path(temp)/"pulse.cir"
        for name in EDGES:
            e = bounds()
            low = (EXPECTED[name]-e)*.995/1.01-.005
            high = (EXPECTED[name]+e)*1.005/.99+.005
            assert np.all(predicted_b(low) == (name == "B"))
            assert np.all(predicted_b(high) == (name == "B"))
            print(name, "bounds", list(zip(low.round(6).tolist(), high.round(6).tolist())),
                  file=sys.stderr)
            for j, params in enumerate(cases(args.draws)):
                path.write_text(deck(name, *params))
                if not j:
                    original = Path(__file__).with_name(f"pulse_{name}.cir")
                    assert path.read_text() == original.read_text()
                s = subprocess.run([args.spice, "-n", "-b", str(path)],
                                   text=True, capture_output=True)
                readings = dict(re.findall(r"(?m)^local_(\d)\s*=\s*([-+\deE.]+)", s.stdout))
                if s.returncode or len(readings) != 7:
                    raise RuntimeError(s.stdout[-1800:]+"\n"+s.stderr[-1000:])
                v = np.array([float(readings[str(i)]) for i in range(1, 8)])
                assert np.all(v-.005 >= low) and np.all(v+.005 <= high)
                margin = np.where(EXPECTED[name] < .302, .302-v,
                                  np.where(EXPECTED[name] > .475, v-.475, np.minimum(.475-v, v-.302)))
                assert min(margin) > .005
                out.writerow((name, j, *params[3:], *v, f"{min(margin)-.005:.8f}"))


if __name__ == "__main__":
    run()
