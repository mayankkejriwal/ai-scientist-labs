#!/usr/bin/env python3
"""Presenter only. Simulates what a good and a poor experiment conclude in Lab 1 (needs numpy, scipy).

Crosses two designs (the same 16 client counts in ascending or in random order) with two analyses (one that
only compares saturation with a retrograde fall at high load, one that also allows drift over the session), in each of the four
hidden worlds. Models are compared with BIC. Prints how often each analysis reports each effect.
The 16 values are the ones a Claude Haiku 5.5 agent chose, in ascending order, when we tested the lab.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import lab

data = lab.sealed()
VALUES = np.array([1, 2, 3, 5, 8, 12, 18, 25, 35, 50, 70, 90, 120, 150, 180, 200], float)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 200


def bic(n, t, v, retro, drift):
    def model(q):
        kr = np.exp(np.clip(q[2], 2, 12)) if retro else np.inf
        return np.exp(q[0]) * n / (np.exp(q[1]) + n * (1 + n / kr)) * (np.exp(-q[3] * t) if drift else 1)
    r = least_squares(lambda q: np.log(model(q) / v), [np.log(v.max()), 2.5, 6.0, 0.0])
    return len(v) * np.log(np.mean(r.fun ** 2)) + (2 + retro + drift) * np.log(len(v))


for design in ("ascending", "random order"):
    for analysis, options in (("ignores drift", [(0, 0), (1, 0)]), ("allows drift", [(0, 0), (1, 0), (0, 1), (1, 1)])):
        for c in data["cells"]:
            hits = np.zeros(2)
            for rep in range(N):
                g = np.random.default_rng(rep)
                p = {k: g.uniform(*v) for k, v in data["ranges"].items()}
                n = VALUES if design == "ascending" else g.permutation(VALUES)
                t = np.arange(16)
                v = np.array([lab.formula(c["signal"].format(**p), {"N": float(m), "t": int(k)}) for m, k in zip(n, t)])
                v = v * (1 + g.normal(0, data["noise"], 16))
                hits += min(options, key=lambda o: bic(n, t, v, *o))
            f = c["facts"]
            print(f"{design:12s} | {analysis:13s} | truth: retrograde={int(f['retrograde'])} drift={int(f['drift'])} | "
                  f"reports retrograde {hits[0] / N:4.0%}, drift {hits[1] / N:4.0%}")
