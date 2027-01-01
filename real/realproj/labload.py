"""Load a student file from the lab folder named in the LAB_DIR environment variable."""

import importlib.util
import os
import sys
from pathlib import Path


def load(filename):
    path = Path(os.environ["LAB_DIR"]) / filename
    name = "lab_student_" + path.stem
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod
