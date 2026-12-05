"""Grade one submission and print a weighted score report.

Usage:  python grade.py submissions/reference_solution.py
"""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent

WEIGHTS = {
    "test_energy_drift_is_bounded": 20,
    "test_period_matches_theory": 10,
    "test_second_order_convergence": 15,
    "test_time_reversible": 10,
    "test_two_body_force_magnitude": 15,
    "test_newtons_third_law": 10,
    "test_momentum_conserved": 15,
    "test_bodies_actually_move_under_gravity": 5,
}


def grade(submission: str | Path, seed: int | None = None) -> dict:
    env = dict(os.environ, SUBMISSION=str(Path(submission).resolve()))
    if seed is not None:
        env["GRADER_SEED"] = str(seed)
    with tempfile.TemporaryDirectory() as tmp:
        report = Path(tmp) / "report.xml"
        subprocess.run(
            [sys.executable, "-m", "pytest", str(HERE / "grader" / "checks"), "-q", "-p", "no:cacheprovider",
             f"--junitxml={report}", "--rootdir", str(HERE / "grader")],
            env=env, cwd=HERE, capture_output=True, text=True, timeout=600,
        )
        results = {}
        for case in ET.parse(report).getroot().iter("testcase"):
            failed = case.find("failure") is not None or case.find("error") is not None
            msg = ""
            if failed:
                node = case.find("failure") if case.find("failure") is not None else case.find("error")
                msg = (node.get("message") or "").splitlines()[0][:120]
            results[case.get("name")] = (not failed, msg)
    score = sum(WEIGHTS[name] for name, (ok, _) in results.items() if ok)
    return {"score": score, "total": sum(WEIGHTS.values()), "results": results}


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    out = grade(argv[1])
    print(f"\nSubmission: {argv[1]}\n")
    for name, (ok, msg) in out["results"].items():
        mark = "PASS" if ok else "FAIL"
        print(f"  [{mark}] {name:<42} {WEIGHTS[name]:>3} pts  {'' if ok else msg}")
    print(f"\nScore: {out['score']} / {out['total']}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
