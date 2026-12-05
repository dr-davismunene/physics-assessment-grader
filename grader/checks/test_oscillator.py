"""Checks on a harmonic-oscillator integrator, x'' = -omega^2 x.

Each check tests a physical or numerical property of the answer, with a
tolerance derived from the method, rather than comparing with one stored output.
"""
import numpy as np


def energy(x, v, omega):
    return 0.5 * v**2 + 0.5 * (omega * x) ** 2


def test_energy_drift_is_bounded(sub, rng):
    """A symplectic integrator keeps energy error bounded over 500 periods."""
    omega = rng.uniform(0.5, 3.0)
    dt = 0.01 * 2 * np.pi / omega
    xs, vs = sub.simulate_oscillator(rng.uniform(0.5, 2.0), 0.0, dt, 50_000, omega)
    e = energy(np.asarray(xs), np.asarray(vs), omega)
    # Velocity Verlet peak relative energy error is (omega dt)^2 / 4 ~ 9.9e-4 here; allow 2x margin.
    assert np.max(np.abs(e / e[0] - 1)) < 2e-3


def test_period_matches_theory(sub, rng):
    omega = rng.uniform(0.5, 3.0)
    dt = 1e-3 * 2 * np.pi / omega
    xs, _ = sub.simulate_oscillator(1.0, 0.0, dt, 20_000, omega)
    xs = np.asarray(xs)
    up = np.where((xs[:-1] < 0) & (xs[1:] >= 0))[0]
    # linear interpolation of upward zero crossings
    t_cross = (up + xs[up] / (xs[up] - xs[up + 1])) * dt
    period = np.mean(np.diff(t_cross))
    assert abs(period / (2 * np.pi / omega) - 1) < 5e-4


def test_second_order_convergence(sub, rng):
    omega = rng.uniform(0.5, 3.0)
    t_end = 5.25 * 2 * np.pi / omega  # end near a zero crossing, where phase error shows
    errors = []
    for n in (400, 800, 1600):
        xs, _ = sub.simulate_oscillator(1.0, 0.0, t_end / n, n, omega)
        errors.append(abs(xs[-1] - np.cos(omega * t_end)))
    orders = np.log2(np.array(errors[:-1]) / np.array(errors[1:]))
    assert np.all((orders > 1.8) & (orders < 2.2)), f"observed orders {orders}"


def test_time_reversible(sub, rng):
    """Velocity Verlet is time-symmetric: run forward, flip v, run back."""
    omega = rng.uniform(0.5, 3.0)
    x0, v0 = rng.uniform(-1, 1), rng.uniform(-1, 1)
    dt = 0.02 / omega
    xs, vs = sub.simulate_oscillator(x0, v0, dt, 2000, omega)
    xb, vb = sub.simulate_oscillator(xs[-1], -vs[-1], dt, 2000, omega)
    assert abs(xb[-1] - x0) < 1e-9 and abs(-vb[-1] - v0) < 1e-9
