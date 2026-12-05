# Physics Assessment Grader

[![tests](https://github.com/dr-davismunene/physics-assessment-grader/actions/workflows/tests.yml/badge.svg)](https://github.com/dr-davismunene/physics-assessment-grader/actions/workflows/tests.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24863494.svg)](https://doi.org/10.5281/zenodo.24863494)
![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)
![Code style: ruff](https://img.shields.io/badge/lint-ruff-informational)

A Docker-based, pytest-driven grader for computational physics assignments. It marks a student's code on **physical and numerical properties of the answer**: energy drift, convergence order, time reversibility, Newton's third law and momentum conservation. It does not compare against one stored output, so a submission cannot pass by returning pre-computed numbers.

**Origin.** This is an open reference implementation of the assessment approach I use as Lecturer in Physics at Kenyatta University (2025 to present), where I build Docker-based, pytest-graded Python practicals. The code here was written in 2026 as a clean, self-contained version. It contains no student work.

## How it grades

Every run draws fresh random parameters (frequencies, masses, positions), and each check has a tolerance derived from the numerical method:

| Check | Property tested | Tolerance and reason | Points |
|---|---|---|---|
| Energy drift | Energy error stays bounded over 500 periods | `< 2×10⁻³`; velocity Verlet peak error = (ωΔt)²/4 ≈ 9.9×10⁻⁴ | 20 |
| Period | Measured period equals 2π/ω | `< 5×10⁻⁴` relative | 10 |
| Convergence order | Halving Δt cuts the error by about four times | observed order 1.8–2.2 | 15 |
| Time reversibility | Running forward then backward returns to the start | `< 10⁻⁹` | 10 |
| Force magnitude | Two-body force equals Gm₁m₂/r² and is attractive | `10⁻¹⁰` relative | 15 |
| Third law | Internal forces sum to zero | `10⁻¹²` of the largest force | 10 |
| Momentum | Total momentum conserved over 2,000 steps | `10⁻¹⁰` | 15 |
| Motion | Bodies released from rest actually move | non-zero | 5 |

## The grader is tested too

`tests/test_grader.py` runs the grader on three included submissions and checks that it behaves as intended:

| Submission | What it is | Score |
|---|---|---|
| `reference_solution.py` | Velocity Verlet and pairwise gravity | **100 / 100**, on every seed tried |
| `euler_solution.py` | Forward Euler: a common, plausible mistake | **55 / 100**: fails energy drift, convergence order and reversibility |
| `hardcoded_solution.py` | Returns stored output for one parameter set | **25 / 100**: fails every check that depends on the random inputs |

Abbreviated report for the forward-Euler submission (full output in `docs/example_report.txt`):

```
  [FAIL] test_energy_drift_is_bounded      20 pts  energy error grows to ~10^85
  [FAIL] test_second_order_convergence     15 pts  observed orders [2.97 2.49]
  [FAIL] test_time_reversible              10 pts
Score: 55 / 100
```

## Installation

```bash
git clone https://github.com/dr-davismunene/physics-assessment-grader.git
cd physics-assessment-grader
pip install -r requirements.txt
```

## Run it

```bash
python grade.py submissions/euler_solution.py     # grade one file
pytest -q                                         # test the grader itself
```

With Docker, every student is graded in an identical environment:

```bash
docker build -t physics-grader .
docker run --rm physics-grader submissions/reference_solution.py
docker run --rm --network none -v "$PWD/my_answer.py:/grader/answer.py" physics-grader answer.py
```


## Submission interface

A submission is one Python file that defines:

```python
simulate_oscillator(x0, v0, dt, n, omega)        # -> (xs, vs), arrays of length n + 1
gravity_forces(pos, masses, g)                   # -> (N, 2) array of forces
simulate_nbody(pos, vel, masses, g, dt, n)       # -> (final_pos, final_vel)
```

## Project structure

```
physics-assessment-grader/
├── grade.py                     runs the checks and prints a weighted report
├── grader/checks/               the physics checks (oscillator and N-body)
├── submissions/                 reference, forward-Euler and hard-coded examples
├── tests/test_grader.py         tests that the grader rewards and catches the right things
├── Dockerfile                   identical grading environment for every student
├── docs/example_report.txt
└── .github/workflows/           runs lint and tests on every push
```

## Scope and limitations

- Submissions run with the grader's own permissions; for untrusted code, run each one in the Docker container with no network access.
- Covers one assignment (oscillator and N-body); new assignments need their own checks and weights.
- Randomised inputs stop stored answers, but a determined student could still copy a correct method from elsewhere.

## Citation

If this code helps your work, please cite it using the metadata in [`CITATION.cff`](CITATION.cff), or use GitHub's **Cite this repository** button.

## Author

Dr. Davis Munene, PhD Physicist and Computational Researcher
[Portfolio](https://dr-davismunene.github.io) · [LinkedIn](https://www.linkedin.com/in/dr-davis-munene-449544447/)

Licence: MIT
