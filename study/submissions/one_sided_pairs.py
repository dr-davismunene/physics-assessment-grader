"""Loops over pairs i < j but updates only body i, so the third law is broken."""

import importlib.util
from pathlib import Path

import numpy as np

_path = Path(__file__).resolve().parents[2] / "submissions" / "reference_solution.py"
_spec = importlib.util.spec_from_file_location("reference", _path)
_ref = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ref)


simulate_oscillator = _ref.simulate_oscillator
simulate_nbody = _ref.simulate_nbody


def gravity_forces(pos, masses, g):
    pos = np.asarray(pos, float)
    f = np.zeros_like(pos)
    for i in range(len(pos)):
        for j in range(i + 1, len(pos)):
            d = pos[j] - pos[i]
            f[i] += g * masses[i] * masses[j] * d / np.linalg.norm(d) ** 3
    return f
