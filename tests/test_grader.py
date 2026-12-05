"""Tests of the grader itself: it must reward correct physics and catch the two failure modes."""
import pytest

from grade import WEIGHTS, grade

TOTAL = sum(WEIGHTS.values())


@pytest.mark.parametrize("seed", [1, 2, 3])
def test_reference_solution_scores_full_marks(seed):
    out = grade("submissions/reference_solution.py", seed=seed)
    assert out["score"] == TOTAL, out["results"]


def test_forward_euler_is_caught():
    out = grade("submissions/euler_solution.py", seed=7)
    r = out["results"]
    assert not r["test_energy_drift_is_bounded"][0]
    assert not r["test_second_order_convergence"][0]
    assert not r["test_time_reversible"][0]
    assert r["test_newtons_third_law"][0]  # its forces are correct
    assert out["score"] < 0.7 * TOTAL


def test_hardcoded_answers_are_caught():
    out = grade("submissions/hardcoded_solution.py", seed=11)
    assert out["score"] <= 0.25 * TOTAL, out["results"]
