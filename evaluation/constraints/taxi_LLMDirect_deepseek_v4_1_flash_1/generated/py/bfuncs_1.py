from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (v1.carid equals v2.carid)"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are consecutive records of that taxi (v2.grpid equals v1.grpid + 1)"""
    return var_bindings["v1"]["grpid"] + 1 == var_bindings["v2"]["grpid"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1.speed and v2.speed are sufficiently high"""
    return (var_bindings["v1"]["speed"] >= 75.0) and (var_bindings["v2"]["speed"] >= 75.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between v1.direction and v2.direction does not exceed a speed-dependent upper bound determined by v1.speed and v2.speed"""
    return abs(180 - abs(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) - 180)) <= 50.0 - 0.05 * ((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2)

