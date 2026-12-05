"""Force sign reversed: gravity repels."""

import importlib.util
from pathlib import Path

import numpy as np

_path = Path(__file__).resolve().parents[2] / "submissions" / "reference_solution.py"
_spec = importlib.util.spec_from_file_location("reference", _path)
_ref = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ref)


simulate_oscillator = _ref.simulate_oscillator


def gravity_forces(pos, masses, g):
    return -_ref.gravity_forces(pos, masses, g)


def simulate_nbody(pos, vel, masses, g, dt, n):
    pos, vel = np.array(pos, float), np.array(vel, float)
    acc = gravity_forces(pos, masses, g) / masses[:, None]
    for _ in range(n):
        pos += vel * dt + 0.5 * acc * dt**2
        new_acc = gravity_forces(pos, masses, g) / masses[:, None]
        vel += 0.5 * (acc + new_acc) * dt
        acc = new_acc
    return pos, vel
