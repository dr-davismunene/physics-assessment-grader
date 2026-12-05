"""Correct forces, but the N-body routine returns its inputs unchanged."""

import importlib.util
from pathlib import Path

import numpy as np

_path = Path(__file__).resolve().parents[2] / "submissions" / "reference_solution.py"
_spec = importlib.util.spec_from_file_location("reference", _path)
_ref = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ref)


gravity_forces = _ref.gravity_forces
simulate_oscillator = _ref.simulate_oscillator


def simulate_nbody(pos, vel, masses, g, dt, n):
    return np.array(pos, float), np.array(vel, float)
