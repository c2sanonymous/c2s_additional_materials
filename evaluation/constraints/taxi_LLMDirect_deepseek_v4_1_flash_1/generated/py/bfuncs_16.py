from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid equals v2.carid"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid + 1"""
    return var_bindings["v1"]["grpid"] + 1 == var_bindings["v2"]["grpid"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the duration between v2.timestamp and v1.timestamp is sufficiently small"""
    return abs(var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 65.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1.speed and v2.speed are sufficiently high"""
    return (var_bindings["v1"]["speed"] >= 30.0) and (var_bindings["v2"]["speed"] >= 30.0)

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the lateral acceleration estimated as the circular absolute angular difference between v1.direction and v2.direction divided by (v2.timestamp - v1.timestamp), multiplied by the arithmetic mean of v1.speed and v2.speed, does not exceed a certain maximum lateral acceleration threshold"""
    return (min(abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]) % 360, 360 - (abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]) % 360)) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) * ((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) <= 491.0

