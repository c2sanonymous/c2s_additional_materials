from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi and v2 is the consecutive context immediately after v1 (carid of v1 equals carid of v2, and grpid of v2 equals grpid of v1 plus one)"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the difference obtained by subtracting the speed recorded in v1 from the speed recorded in v2 exceeds a certain significant threshold indicating hard acceleration"""
    return var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"] > _N_THRESHOLD_1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the minimum angular difference between the direction recorded in v1 and the direction recorded in v2 does not exceed a certain moderate upper bound"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_2

