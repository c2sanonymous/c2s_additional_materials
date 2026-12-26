from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the grpid of v1 and the grpid of v2 is greater than a certain threshold"""
    return abs(var_bindings["v1"]["grpid"] - var_bindings["v2"]["grpid"]) > _N_THRESHOLD_1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the timestamp of v1 and the timestamp of v2 is greater than a certain lower bound"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) > _N_THRESHOLD_2

