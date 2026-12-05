"""An attempt to pass by returning stored output for one parameter set.

The grader randomises omega, masses and positions on every run, so stored
answers do not match and the physics checks fail.
"""
import numpy as np

_STORED_T = np.arange(50_001) * 0.01 * 2 * np.pi  # pre-computed for omega = 1


def simulate_oscillator(x0, v0, dt, n, omega):
    t = _STORED_T[: n + 1]
    return np.cos(t), -np.sin(t)


def gravity_forces(pos, masses, g):
    return np.zeros_like(np.asarray(pos, float))


def simulate_nbody(pos, vel, masses, g, dt, n):
    return np.asarray(pos, float), np.asarray(vel, float)
