from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the direction recorded in v1 is greater than or equal to 0 degrees and less than or equal to 360 degrees"""
    return (var_bindings["v1"]["direction"] >= _N_THRESHOLD_1) and (var_bindings["v1"]["direction"] <= _N_THRESHOLD_2)

