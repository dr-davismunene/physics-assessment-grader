"""A common mistake: forward Euler. Looks plausible, but energy grows and it is first order."""
import numpy as np


def simulate_oscillator(x0, v0, dt, n, omega):
    xs, vs = np.empty(n + 1), np.empty(n + 1)
    xs[0], vs[0] = x0, v0
    for i in range(n):
        xs[i + 1] = xs[i] + vs[i] * dt
        vs[i + 1] = vs[i] - omega**2 * xs[i] * dt
    return xs, vs


def gravity_forces(pos, masses, g):
    pos = np.asarray(pos, float)
    f = np.zeros_like(pos)
    for i in range(len(pos)):
        for j in range(len(pos)):
            if i != j:
                d = pos[j] - pos[i]
                f[i] += g * masses[i] * masses[j] * d / np.linalg.norm(d) ** 3
    return f


def simulate_nbody(pos, vel, masses, g, dt, n):
    pos, vel = np.array(pos, float), np.array(vel, float)
    for _ in range(n):
        acc = gravity_forces(pos, masses, g) / masses[:, None]
        pos = pos + vel * dt
        vel = vel + acc * dt
    return pos, vel
