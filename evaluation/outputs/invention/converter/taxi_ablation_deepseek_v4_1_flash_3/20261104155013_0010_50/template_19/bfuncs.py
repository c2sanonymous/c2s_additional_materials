from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v1 is greater than or equal to zero"""
    return var_bindings["v1"]["speed"] >= 0

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v1 does not exceed a certain maximum plausible speed bound for taxis in the city"""
    return var_bindings["v1"]["speed"] <= _N_THRESHOLD_1

