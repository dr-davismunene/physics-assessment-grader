"""Correct Verlet, but each step advances by dt/2 (a bookkeeping slip)."""

import importlib.util
from pathlib import Path

_path = Path(__file__).resolve().parents[2] / "submissions" / "reference_solution.py"
_spec = importlib.util.spec_from_file_location("reference", _path)
_ref = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ref)


gravity_forces = _ref.gravity_forces
simulate_nbody = _ref.simulate_nbody


def simulate_oscillator(x0, v0, dt, n, omega):
    return _ref.simulate_oscillator(x0, v0, dt / 2, n, omega)
