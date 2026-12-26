from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (v1.carid = v2.carid) and v2 is non-consecutive after v1 (v2.grpid - v1.grpid >= 2)"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] >= 2)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp - v1.timestamp is positive and within a certain time window"""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed is sufficiently high and v2.speed is sufficiently high, and the smaller angular difference between v1.direction and v2.direction modulo 360 degrees is sufficiently small"""
    return (var_bindings["v1"]["speed"] >= _N_THRESHOLD_2) and ((var_bindings["v2"]["speed"] >= _N_THRESHOLD_3) and (min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_4))

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the straight-line distance between v1's position (computed from v1.longitude and v1.latitude) and v2's position (computed from v2.longitude and v2.latitude) divided by v2.timestamp - v1.timestamp is at least a certain lower bound"""
    return (6371 * sqrt(pow(radians(var_bindings["v2"]["longitude"]) - radians(var_bindings["v1"]["longitude"]), 2) * pow(cos((radians(var_bindings["v1"]["latitude"]) + radians(var_bindings["v2"]["latitude"])) / 2), 2) + pow(radians(var_bindings["v2"]["latitude"]) - radians(var_bindings["v1"]["latitude"]), 2))) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) >= _N_THRESHOLD_5

