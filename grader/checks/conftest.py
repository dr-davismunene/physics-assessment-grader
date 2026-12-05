"""Fixtures shared by every check: the submission under test and a seeded RNG."""
import importlib.util
import os
from pathlib import Path

import numpy as np
import pytest


@pytest.fixture(scope="session")
def sub():
    path = os.environ.get("SUBMISSION")
    if not path:
        pytest.exit("set SUBMISSION to the path of the student's .py file", returncode=2)
    spec = importlib.util.spec_from_file_location("submission", Path(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def rng():
    # A fresh random seed per run means stored answers cannot match the inputs.
    return np.random.default_rng(int(os.environ.get("GRADER_SEED", np.random.SeedSequence().entropy % 2**32)))
