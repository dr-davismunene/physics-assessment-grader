"""Mutation analysis and tolerance calibration of the grader.

Reproduces the results of the accompanying paper:

    python study/mutation_study.py scores 40     # grade every submission over 40 seeds
    python study/mutation_study.py metrics       # raw quantities behind the oscillator checks
    python study/mutation_study.py nbody         # proposed N-body checks

Results are written as JSON next to this script.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from grade import grade  # noqa: E402

SEEDS = range(1000, 1040)


def submissions() -> dict[str, Path]:
    subs = {
        "reference": ROOT / "submissions" / "reference_solution.py",
        "forward_euler": ROOT / "submissions" / "euler_solution.py",
        "stored_output": ROOT / "submissions" / "hardcoded_solution.py",
    }
    for path in sorted((ROOT / "study" / "submissions").glob("*.py")):
        subs[path.stem] = path
    return subs


def load(path: Path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_scores(n_seeds: int) -> dict:
    out = {}
    for name, path in submissions().items():
        runs = []
        for seed in list(SEEDS)[:n_seeds]:
            result = grade(path, seed=seed)
            runs.append({"score": result["score"], "passed": {k: v[0] for k, v in result["results"].items()}})
        out[name] = runs
        scores = [r["score"] for r in runs]
        print(f"{name:24s} min {min(scores):3d} max {max(scores):3d} mean {np.mean(scores):6.1f}")
    return out


def oscillator_metrics(module, seed: int) -> tuple[float, float, float]:
    """Peak energy error, observed order and reversal error, with the grader's parameter distributions."""
    rng = np.random.default_rng(seed)
    omega = rng.uniform(0.5, 3.0)
    dt = 0.01 * 2 * np.pi / omega
    with np.errstate(all="ignore"):
        xs, vs = module.simulate_oscillator(rng.uniform(0.5, 2.0), 0.0, dt, 50_000, omega)
        e = 0.5 * np.asarray(vs) ** 2 + 0.5 * (omega * np.asarray(xs)) ** 2
        energy = float(np.nanmax(np.abs(e / e[0] - 1)))
    omega = rng.uniform(0.5, 3.0)
    t_end = 5.25 * 2 * np.pi / omega
    errors = []
    for n in (400, 800, 1600):
        xs, _ = module.simulate_oscillator(1.0, 0.0, t_end / n, n, omega)
        errors.append(abs(xs[-1] - np.cos(omega * t_end)))
    order = float(np.log2(errors[0] / errors[1]))
    omega = rng.uniform(0.5, 3.0)
    x0, v0 = rng.uniform(-1, 1), rng.uniform(-1, 1)
    dt = 0.02 / omega
    xs, vs = module.simulate_oscillator(x0, v0, dt, 2000, omega)
    xb, vb = module.simulate_oscillator(xs[-1], -vs[-1], dt, 2000, omega)
    reversal = float(max(abs(xb[-1] - x0), abs(-vb[-1] - v0)))
    return energy, order, reversal


def total_energy(pos, vel, m, g):
    kinetic = 0.5 * np.sum(m * np.sum(vel**2, axis=1))
    potential = 0.0
    for i in range(len(m)):
        for j in range(i + 1, len(m)):
            potential -= g * m[i] * m[j] / np.linalg.norm(pos[i] - pos[j])
    return kinetic + potential


def nbody_metrics(module, seed: int) -> tuple[float, float, float]:
    """Proposed checks: orbit energy, N-body reversal and half-orbit position."""
    rng = np.random.default_rng(seed)
    m = rng.uniform(0.5, 2.0, 2)
    r = rng.uniform(0.8, 1.5)
    g, total_mass = 1.0, m.sum()
    pos = np.array([[-m[1] / total_mass * r, 0.0], [m[0] / total_mass * r, 0.0]])
    v_rel = np.sqrt(g * total_mass / r)
    vel = np.array([[0.0, -m[1] / total_mass * v_rel], [0.0, m[0] / total_mass * v_rel]])
    period = 2 * np.pi * np.sqrt(r**3 / (g * total_mass))
    with np.errstate(all="ignore"):
        half, _ = module.simulate_nbody(pos, vel, m, g, (period / 2) / 1000, 1000)
        half_orbit = float(np.max(np.abs(np.asarray(half) + pos)))
        vel = 0.8 * vel  # eccentric orbit, e = 0.36
        a = r / (2 - 0.64)
        period = 2 * np.pi * np.sqrt(a**3 / (g * total_mass))
        n = 4000
        dt = 5 * period / n
        p_end, v_end = (np.asarray(x) for x in module.simulate_nbody(pos, vel, m, g, dt, n))
        energy = float(abs(total_energy(p_end, v_end, m, g) / total_energy(pos, vel, m, g) - 1))
        p_back, _ = module.simulate_nbody(p_end, -v_end, m, g, dt, n)
        reversal = float(np.max(np.abs(np.asarray(p_back) - pos)))
    return energy, reversal, half_orbit


def run_metrics(function) -> dict:
    out = {}
    for name, path in submissions().items():
        module = load(path)
        values = np.array([function(module, seed) for seed in SEEDS])
        out[name] = values.tolist()
        print(f"{name:24s} median {np.median(values, axis=0)}  max {values.max(axis=0)}")
    return out


def main(argv):
    mode = argv[1] if len(argv) > 1 else "scores"
    if mode == "scores":
        result = run_scores(int(argv[2]) if len(argv) > 2 else 40)
    elif mode == "metrics":
        result = run_metrics(oscillator_metrics)
    elif mode == "nbody":
        result = run_metrics(nbody_metrics)
    else:
        print(__doc__)
        return 2
    (ROOT / "study" / f"{mode}.json").write_text(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
