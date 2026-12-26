from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed value recorded in v1 is not negative."""
    return var_bindings["v1"]["speed"] >= 0

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed value recorded in v1 does not exceed a sufficiently high value representative of plausible urban driving speeds."""
    return var_bindings["v1"]["speed"] <= _N_THRESHOLD_1

