"""Correct oscillator and forces; the N-body system is advanced with forward Euler."""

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
    pos, vel = np.array(pos, float), np.array(vel, float)
    for _ in range(n):
        acc = gravity_forces(pos, masses, g) / masses[:, None]
        pos = pos + vel * dt
        vel = vel + acc * dt
    return pos, vel
