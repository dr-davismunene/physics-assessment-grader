"""Force falls off as 1/r instead of 1/r^2."""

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
    d = pos[None, :, :] - pos[:, None, :]
    r = np.linalg.norm(d, axis=-1)
    np.fill_diagonal(r, np.inf)
    mm = masses[:, None] * masses[None, :]
    return g * np.sum((mm / r**2)[:, :, None] * d, axis=1)
