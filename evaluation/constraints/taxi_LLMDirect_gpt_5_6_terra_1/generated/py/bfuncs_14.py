from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is consecutive to v1 within that taxi's contexts"""
    return var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp recorded in v2 is later than the timestamp recorded in v1"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1 and v2 report sufficiently high speeds"""
    return (var_bindings["v1"]["speed"] >= 30.0) and (var_bindings["v2"]["speed"] >= 30.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular difference between the directions recorded in v1 and v2 divided by the elapsed time between their timestamps does not exceed a certain upper bound"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) % 360, 360 - (abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) % 360)) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 45.0

