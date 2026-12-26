from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the id recorded in v1 is strictly less than the id recorded in v2"""
    return var_bindings["v1"]["id"] < var_bindings["v2"]["id"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp recorded in v1 does not exceed the timestamp recorded in v2 by more than a certain tolerance"""
    return var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"] <= _N_THRESHOLD_1

