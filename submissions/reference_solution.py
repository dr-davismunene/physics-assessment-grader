"""Model answer: velocity Verlet and pairwise Newtonian gravity."""
import numpy as np


def oscillator_step(x, v, dt, omega):
    a = -omega**2 * x
    x_new = x + v * dt + 0.5 * a * dt**2
    v_new = v + 0.5 * (a - omega**2 * x_new) * dt
    return x_new, v_new


def simulate_oscillator(x0, v0, dt, n, omega):
    xs, vs = np.empty(n + 1), np.empty(n + 1)
    xs[0], vs[0] = x0, v0
    for i in range(n):
        xs[i + 1], vs[i + 1] = oscillator_step(xs[i], vs[i], dt, omega)
    return xs, vs


def gravity_forces(pos, masses, g):
    pos = np.asarray(pos, float)
    d = pos[None, :, :] - pos[:, None, :]          # d[i, j] = r_j - r_i
    r = np.linalg.norm(d, axis=-1)
    np.fill_diagonal(r, np.inf)
    mm = masses[:, None] * masses[None, :]
    return g * np.sum((mm / r**3)[:, :, None] * d, axis=1)


def simulate_nbody(pos, vel, masses, g, dt, n):
    pos, vel = np.array(pos, float), np.array(vel, float)
    acc = gravity_forces(pos, masses, g) / masses[:, None]
    for _ in range(n):
        pos += vel * dt + 0.5 * acc * dt**2
        new_acc = gravity_forces(pos, masses, g) / masses[:, None]
        vel += 0.5 * (acc + new_acc) * dt
        acc = new_acc
    return pos, vel
