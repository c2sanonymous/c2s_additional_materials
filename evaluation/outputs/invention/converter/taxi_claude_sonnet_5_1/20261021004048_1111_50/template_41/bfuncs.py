from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi and are three consecutive contexts of that taxi (the carid of v1 equals the carid of v2 and the carid of v3, the grpid of v2 equals the grpid of v1 plus one, and the grpid of v3 equals the grpid of v2 plus one)"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v2 exceeds the speed recorded in v1 by at least a certain significant margin, and the speed recorded in v2 exceeds the speed recorded in v3 by at least a certain significant margin"""
    return ((var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) >= _N_THRESHOLD_1) and ((var_bindings["v2"]["speed"] - var_bindings["v3"]["speed"]) >= _N_THRESHOLD_1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the minimum angular difference between the direction recorded in v1 and the direction recorded in v3 does not exceed a certain moderate upper bound"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v3"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v3"]["direction"])) <= _N_THRESHOLD_1

