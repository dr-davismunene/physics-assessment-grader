"""Checks on gravitational forces and an N-body integrator."""
import numpy as np


def random_system(rng, n=5):
    pos = rng.uniform(-1, 1, (n, 2))
    vel = rng.normal(0, 0.3, (n, 2))
    masses = rng.uniform(0.5, 2.0, n)
    return pos, vel, masses


def test_two_body_force_magnitude(sub, rng):
    g = rng.uniform(0.5, 2.0)
    m = rng.uniform(0.5, 2.0, 2)
    r = rng.uniform(0.5, 2.0)
    angle = rng.uniform(0, 2 * np.pi)
    pos = np.array([[0.0, 0.0], [r * np.cos(angle), r * np.sin(angle)]])
    f = np.asarray(sub.gravity_forces(pos, m, g))
    assert np.isclose(np.linalg.norm(f[0]), g * m[0] * m[1] / r**2, rtol=1e-10)
    # attractive: force on body 0 points towards body 1
    assert np.dot(f[0], pos[1] - pos[0]) > 0


def test_newtons_third_law(sub, rng):
    pos, _, masses = random_system(rng)
    f = np.asarray(sub.gravity_forces(pos, masses, 1.0))
    assert np.allclose(f.sum(axis=0), 0, atol=1e-12 * np.abs(f).max())


def test_momentum_conserved(sub, rng):
    pos, vel, masses = random_system(rng)
    p0 = (masses[:, None] * vel).sum(axis=0)
    _, vel_end = sub.simulate_nbody(pos, vel, masses, 1.0, 1e-4, 2000)
    p1 = (masses[:, None] * np.asarray(vel_end)).sum(axis=0)
    assert np.allclose(p0, p1, atol=1e-10)


def test_bodies_actually_move_under_gravity(sub, rng):
    pos, _, masses = random_system(rng)
    pos_end, vel_end = sub.simulate_nbody(pos, np.zeros_like(pos), masses, 1.0, 1e-4, 500)
    assert np.linalg.norm(np.asarray(vel_end)) > 0
    assert not np.allclose(pos_end, pos)
