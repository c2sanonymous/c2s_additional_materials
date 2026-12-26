from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid, v2.carid, and v3.carid are all equal (the three contexts belong to the same taxi)"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid + 1 and v3.grpid equals v2.grpid + 1 (the three contexts are consecutive records of that taxi)"""
    return (var_bindings["v2"]["grpid"] == (var_bindings["v1"]["grpid"] + 1)) and (var_bindings["v3"]["grpid"] == (var_bindings["v2"]["grpid"] + 1))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp and v3.timestamp is greater than v2.timestamp"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"])

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time duration between v2.timestamp and v1.timestamp is sufficiently small, and the time duration between v3.timestamp and v2.timestamp is sufficiently small"""
    return ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 60.0) and ((var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 60.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed, v2.speed, and v3.speed are all sufficiently high"""
    return (var_bindings["v1"]["speed"] >= 40.0) and ((var_bindings["v2"]["speed"] >= 40.0) and (var_bindings["v3"]["speed"] >= 40.0))

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the lateral acceleration estimate for segment v1->v2 and the lateral acceleration estimate for segment v2->v3 does not exceed a certain threshold"""
    return abs((((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) * (min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]))) - (((var_bindings["v2"]["speed"] + var_bindings["v3"]["speed"]) / 2) * (min(abs(var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"])) / (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"])))) <= 500.0

