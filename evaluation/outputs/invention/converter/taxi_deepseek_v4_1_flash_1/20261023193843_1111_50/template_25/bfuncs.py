from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the immediate successor of v1 (the grpid of v2 is exactly one greater than the grpid of v1)"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp difference between v2 and v1 is positive"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both the speed recorded in v1 and the speed recorded in v2 are above a certain threshold"""
    return (var_bindings["v1"]["speed"] > _N_THRESHOLD_1) and (var_bindings["v2"]["speed"] > _N_THRESHOLD_2)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the product of the average of the speeds recorded in v1 and v2 and the minimal absolute angular difference between the direction recorded in v1 and the direction recorded in v2, divided by the timestamp difference between v2 and v1, does not exceed a certain upper bound"""
    return ((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) * min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_3

