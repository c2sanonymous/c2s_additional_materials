from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the timestamps of v1 and v2 is positive"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) > 0

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the ratio of the absolute difference between the ids of v1 and v2 to the absolute difference between their timestamps is within a certain range (at least a lower bound and at most an upper bound)"""
    return ((abs(var_bindings["v1"]["id"] - var_bindings["v2"]["id"]) / abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"])) >= _N_THRESHOLD_1) and ((abs(var_bindings["v1"]["id"] - var_bindings["v2"]["id"]) / abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"])) <= _N_THRESHOLD_2)

