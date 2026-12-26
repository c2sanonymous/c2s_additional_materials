from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the grpid of v2 is greater than the grpid of v1"""
    return var_bindings["v2"]["grpid"] > var_bindings["v1"]["grpid"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the ratio of the absolute timestamp difference between v1 and v2 to the difference between the grpid of v2 and the grpid of v1 is at least a certain lower bound and does not exceed a certain upper bound"""
    return (abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) / (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"]) >= _N_THRESHOLD_1) and (abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) / (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"]) <= _N_THRESHOLD_2)

