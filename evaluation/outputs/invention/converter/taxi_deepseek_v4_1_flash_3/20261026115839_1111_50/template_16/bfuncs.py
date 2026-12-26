from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to different taxis"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are within the same time period (their timestamps differ by no more than a certain value)"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the GPS positions of v1 and v2 are spatially close (the distance between them does not exceed a certain value)"""
    return pow(abs(var_bindings["v1"]["latitude"] - var_bindings["v2"]["latitude"]), 2) + pow(abs(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"]), 2) <= _N_THRESHOLD_2

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the directions of v1 and v2 differ significantly (the absolute angular difference between their directions exceeds a certain threshold)"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) >= _N_THRESHOLD_3

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 has a sufficiently high instantaneous speed (exceeds a certain high-speed threshold)"""
    return var_bindings["v1"]["speed"] > _N_THRESHOLD_4

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 has a sufficiently high instantaneous speed (exceeds a certain high-speed threshold)"""
    return var_bindings["v2"]["speed"] > _N_THRESHOLD_4

