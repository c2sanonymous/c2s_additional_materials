from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, and the group number of v2 is exactly one greater than that of v1"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp of v2 is later than the timestamp of v1, and the timestamp interval between v1 and v2 is sufficiently short"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 30.0)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the recorded speeds in both v1 and v2 are sufficiently high"""
    return (var_bindings["v1"]["speed"] >= 40.0) and (var_bindings["v2"]["speed"] >= 40.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the magnitude of the change between the two-dimensional velocity vectors derived from the recorded speeds and directions in v1 and v2, divided by the timestamp interval between v1 and v2, does not exceed a certain maximum plausible resultant acceleration"""
    return sqrt(pow((var_bindings["v2"]["speed"] * sin(radians(var_bindings["v2"]["direction"]))) - (var_bindings["v1"]["speed"] * sin(radians(var_bindings["v1"]["direction"]))), 2) + pow((var_bindings["v2"]["speed"] * cos(radians(var_bindings["v2"]["direction"]))) - (var_bindings["v1"]["speed"] * cos(radians(var_bindings["v1"]["direction"]))), 2)) * 1000 / 3600 / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 2.0

