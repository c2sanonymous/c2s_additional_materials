from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, v2.grpid - v1.grpid >= 2, and v2.timestamp - v1.timestamp is positive and within a certain time window"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the product of (1) the straight-line distance between v1's position (computed from v1.longitude and v1.latitude) and v2's position (computed from v2.longitude and v2.latitude) divided by v2.timestamp - v1.timestamp, and (2) the smaller angular difference between v1.direction and v2.direction modulo 360 degrees divided by v2.timestamp - v1.timestamp, does not exceed a certain upper bound"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (((111.32 * sqrt(pow(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"], 2) + pow((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) * cos(radians(var_bindings["v1"]["latitude"])), 2))) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) * (min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) <= _N_THRESHOLD_2)

