from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid = v2.carid, meaning v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid = v1.grpid + 1, meaning v2 is the immediate next contextual record after v1 for that taxi"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp > v1.timestamp, meaning v2 occurs later than v1"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1.speed and v2.speed are above a certain speed threshold"""
    return (var_bindings["v1"]["speed"] > 20.0) and (var_bindings["v2"]["speed"] > 20.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smaller angular difference between v1.direction and v2.direction (in degrees, in [0,180]) divided by (v2.timestamp - v1.timestamp) does not exceed a certain maximum turn rate threshold"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 22.5

