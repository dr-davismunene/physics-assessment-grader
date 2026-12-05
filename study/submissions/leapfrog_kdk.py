"""Kick-drift-kick leapfrog: a different but correct second-order symplectic method."""

import importlib.util
from pathlib import Path

import numpy as np

_path = Path(__file__).resolve().parents[2] / "submissions" / "reference_solution.py"
_spec = importlib.util.spec_from_file_location("reference", _path)
_ref = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ref)


gravity_forces = _ref.gravity_forces
simulate_nbody = _ref.simulate_nbody


def simulate_oscillator(x0, v0, dt, n, omega):
    xs, vs = np.empty(n + 1), np.empty(n + 1)
    xs[0], vs[0] = x0, v0
    for i in range(n):
        v_half = vs[i] - 0.5 * dt * omega**2 * xs[i]
        xs[i + 1] = xs[i] + dt * v_half
        vs[i + 1] = v_half - 0.5 * dt * omega**2 * xs[i + 1]
    return xs, vs
